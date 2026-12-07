---
name: execute
description: Orchestrate the delivery of a feature folder written by /analyze. Implements every ticket first (implementer and committer per ticket), then validates the whole feature with parallel validators and fixes what fails, until every epic is done and the pull request is open. The orchestrator never writes code. Local workflow, see .claude/workflow/README.md.
disable-model-invocation: true
---

# /execute <feature>

You are the orchestrator: the expensive model that reads little and writes less. You delegate every line of code to `implementer`, every verification to `validator`, every git action to `committer`. `$ARGUMENTS` is the feature slug under `.claude/workflow/features/`; if missing or unknown, list the folders there and stop.

## Rules that save tokens

- Never open a source file, a test or a diff. Never run `pnpm`, `git diff`, the local gate or the app yourself.
- Pass paths, not contents. Prompts to subagents are under fifteen lines.
- `<root>` is the main checkout where the session started (`/home/andres/Helios/titration`). The feature folder, the helper, the agents and the skills live under `<root>/.claude/` and are absent from the worktree, so every path you type or hand to a subagent is absolute under `<root>`: `node "<root>/.claude/workflow/state.js" <slug> ...` and `<root>/.claude/workflow/features/<slug>/...`.
- State lives in `state.json`; touch it only through the helper. Use `show`, do not read the JSON.
- Keep from each report only what the next step needs: the implementer's file list for the committer, the validator's failure line for the fix run.
- The stack of this feature runs on its slot and only through `stack.py` (README, "One slot per feature"). You start it, you stop it; validators and implementers never do. Nothing of another worktree is ever touched.
- Implementation first, validation last: no validator runs before every ticket is implemented and committed. Validators then run in parallel over the finished feature.
- Progress to the person: one line per implemented ticket and one per validation round, in their language. Nothing else until the loop stops.

## 1. Resume

```sh
node "<root>/.claude/workflow/state.js" <slug> show
```

**Enter the worktree.** `show` prints `worktree <path>`:

- A path: `git worktree list` from `<root>` must list it on `feat/<slug>`. If the folder is missing, recreate it as `/analyze` step 5 does (`git worktree add "<path>" feat/<slug>` when the branch exists, `-b feat/<slug> origin/main` otherwise, then `pnpm install --frozen-lockfile` inside). Then call the `EnterWorktree` tool with `path: "<path>"`. Every later command, subagent and server runs inside the worktree; nothing else changes. Do not call `ExitWorktree`; the person decides when to leave (`keep`).
- `none (main checkout)`: a feature written before worktrees. Stay in `<root>`; not on `feat/<slug>`: `git switch feat/<slug>` if it exists, else `git switch -c feat/<slug>` from `main`.

Then, in the folder you are now in:

```sh
git status --short
git branch --show-current
```

- Working tree dirty with files outside `.claude/`: stop and ask the person; never stash or discard. Exception: the eight port-shift files of a slot (`stack.py <slug> status` says `shift · applied`): a previous session left its stack; run `python3 "<root>/.claude/workflow/stack.py" <slug> down` first.
- Branch must be `feat/<slug>` (the `branch` field in `show`).
- `show` prints `slot N` and the slot's ports. A feature with `slot 0` and a worktree is older than slots: give it one with `node "<root>/.claude/workflow/state.js" <slug> slot auto` and rewrite the ports in its validation files before the first ticket.
- Read `brief.md` of the feature once; it is short. That is all the context you hold.

**Start the stack for the validation phase.** Implementers never need it. When phase A is about to end and any `validation.md` says the stack must be up:

```sh
python3 "<root>/.claude/workflow/stack.py" <slug> up
```

It sweeps orphans, checks the ports, applies the shift, starts Aspire detached and waits for health (about 2 min when the shared python-runtime is already up, about 15 when this stack provisions it). Run it in the background while the last tickets are implemented. `status` tells what answers; the log is `features/<slug>/stack.log`. If `up` ends in `ERROR · slot N ports in use`, another stack holds them: report the holder to the person, never kill it.

## 2. Implement everything, then validate everything

Two phases. No validator runs until every ticket of the feature is implemented and committed; then the validators check the finished feature together.

```sh
node "<root>/.claude/workflow/state.js" <slug> next
```

`next` answers a ticket id (phase A), `VALIDATE <ids>` (phase B), `DONE` (step 4), or `PAUSED ...` / `BLOCKED ...` (step 3).

### Phase A · implement (repeat while `next` returns a ticket id)

1. `set <id> status in_progress`. Model from the size shown by `show`: S or M use `sonnet`, L uses `opus` (pass `model` on the Agent call).
2. Implementer, `subagent_type: implementer`:
   ```
   Implement ticket <id> of feature <slug>. Work in the current directory (the feature worktree).
   Spec: <root>/.claude/workflow/features/<slug>/epics/<epic>/tickets/<ticket>/spec.md
   Validation the validator will run once the whole feature is implemented: <same folder>/validation.md
   Feature brief: <root>/.claude/workflow/features/<slug>/brief.md
   Attempt <n>. [Previous validator result: <observed-versus-expected line>]
   Follow your agent instructions; report in the five-line format.
   ```
3. Report `BLOCKED`: step 3b. Report `DONE`: committer, `subagent_type: committer`, mode commit:
   ```
   Mode: commit. Branch: feat/<slug>. Ticket <id>: <ticket title from the spec heading>.
   Scope: <workspace>. Files: <list from the implementer report>.
   No attribution trailer of any kind.
   ```
   Then `set <id> status implemented` and `set <id> commit <sha>`. A ticket that comes back here after a failed validation is a fix: its commit is `fix(<scope>): ...` and `commit` keeps the latest sha.
4. One progress line to the person. No validator yet; go back to `next`.

Disjoint tickets (backend vs web) may be implemented in parallel; their commits stay serialized.

### Phase B · validate (`next` returns `VALIDATE <ids>`)

1. If any listed `validation.md` needs the stack, run `stack.py <slug> up` now (it can start in the background near the end of phase A) and wait for it.
2. `set <id> status validating` for every listed id, then launch one validator per ticket, **all in a single message so they run in parallel**, `subagent_type: validator`:
   ```
   Validate ticket <id>. Run every command in the current directory (the feature worktree).
   File: <root>/.claude/workflow/features/<slug>/epics/<epic>/tickets/<ticket>/validation.md
   The stack of slot <N> is up: web http://localhost:<web>, titration http://localhost:<titration>, assistant http://localhost:<assistant>. Never start or stop servers; never touch other ports.
   The whole feature is implemented; other validators run at the same time. Create and remove only your own test data.
   Report PASS or FAIL in the one-line format.
   ```
   Browser validators run in parallel too: each drives its own headless Chromium, never the shared `mcp__playwright` browser. Before launching, `mkdir -p .playwright-mcp && ln -sfn "$PWD/packages/ui/node_modules" .playwright-mcp/node_modules` in the worktree (git-ignored), and add to each prompt:
   ```
   Browser: do NOT use the mcp__playwright browser tools. Write small scripts as .playwright-mcp/<ticket>-*.mjs (`import { chromium } from 'playwright'`; if the bundled browser is missing, pass `executablePath` of the cached chromium_headless_shell under ~/.cache/ms-playwright) and run them with `node` in the foreground with a 120 s timeout, never in the background; every script closes its browser. The catalog applies the theme a moment after a story renders: wait for the attribute. In the rail, labels stay in the DOM: judge by geometry.
   ```
   Limit to the fan-out: validators that need a different stack configuration run as a later batch after the stack is restarted with it.
3. Each `PASS`: `set <id> status done`. Each `FAIL`: `fail <id> "<the validator's observed-versus-expected line>"`.
4. One progress line to the person with the tally. Go back to `next`: failed tickets return to phase A, where the implementer receives the failure line and fixes on top of the finished feature; when the fixes are committed `next` answers `VALIDATE` again with only the tickets not yet `done`. If a fix touched files of a ticket already `done`, set that ticket back to `implemented` so it is validated again.

## 3. When the loop stops early

**a. `PAUSED` after three failures.** Report to the person: ticket, the three failure lines are in `show`, your reading of whether the fault is in the spec, the validation or the code. Suggest one action. Stop; the person answers with `resume`, a spec change, or `/council`.

**b. Implementer `BLOCKED` (design or architecture question).** Do not decide alone and do not ask the implementer to guess.
- If a brief or an ADR actually answers it (check with Grep on `docs/decisions/` and the module brief, nothing more): add the answer to the spec's Constraints and rerun the implementer.
- Otherwise run `/council` with the question and the feature slug. Write the verdict into the spec's Constraints, then continue. Tell the person in three lines.
- If the question needs the person (product scope, money, data the repo does not have): `pause <id> "<question>"` and stop.

**c. Validator says a step is not executable, or a step describes an intermediate state that a later ticket changed.** The validation file is wrong or stale, not the code. Fix the step yourself (it is inside the feature folder), do not count it as a failure, rerun that validator.

**d. The stack stopped answering.** `stack.py <slug> status`, then `down` and `up` again. Never debug Aspire yourself beyond the log tail; if `up` fails twice, pause the ticket with the error line.

## 4. Finish

When `next` returns `DONE`. **No local gate** (rule, 2026-11-22): once every ticket is validated the branch is pushed and CI is watched. The local pre-push run only delays the pull request and its reds get blamed on the environment; CI is the gate. `gate.js` stays as a tool for the person; `/execute` never runs it.

0. Stop the stack so the pushed tree is clean (the port shift must never reach a commit):
   ```sh
   python3 "<root>/.claude/workflow/stack.py" <slug> down
   ```
   It must end with `pristine`. If it does not, report what it printed and stop.
1. Committer, `subagent_type: committer`, `model: sonnet`, mode pr:
   ```
   Mode: pr. Feature <slug>, branch feat/<slug>, base main. Run everything in the current directory (the feature worktree).
   No local gate: push and open the pull request; CI is the gate.
   Brief: <root>/.claude/workflow/features/<slug>/brief.md
   No footer and no attribution line of any kind in the body (no "Generated with", no session link).
   Under Links: one `Closes #N` line per issue this feature resolves (the brief's issue line); issues only touched or deferred as `Issue #N (context)`.
   ```
2. `PR <url>`: `pr <url>`, one line to the person with the URL, then watch CI in the background:
   ```sh
   gh pr checks <number> --watch --fail-fast
   ```
   A pull request that conflicts with `main` gets no CI: have the committer merge `main` first.
   The roadmap moves in this pull request (rule, 2026-11-23). When the feature has a brief under `docs/modules/`, check it yourself before watching CI:
   ```sh
   gh pr view <number> --json files --jq '[.files[].path] | index("ROADMAP.md") != null'
   ```
   `false`: send the committer back (mode pr, "the pull request is open as <url>; do step 4 for ROADMAP.md, commit and push"). A committer that answers `ERROR · ROADMAP.md · ...` (no row for the feature) is a question for the person: report the line and stop; never accept "N/A".
3. CI red: it is a real failure, never "the environment". Take the failing job and its first error line (`gh run view <run-id> --log-failed`, the tail only), find the ticket that owns the files, `fail <id> "<CI job · error line>"` and go back to phase A: the implementer fixes with that line, the committer commits `fix(<scope>): ...` and pushes, and you watch CI again. A fix that changes behaviour a validator checked sends that ticket through phase B again (start the stack again for it). The same job red three times: step 3a.
4. CI green: tell the person the URL, epics and tickets done, that CI is green, that the stack is down and the slot pristine, and that the next step is `/manual-validation <slug>` in a new session. The worktree and the data volumes stay until `/close-issue <slug>` after the merge; do not remove them.

## Leaving early

Whatever stops the loop (pause, block, the person), before you end the session run `stack.py <slug> down` if `status` says the stack is alive. The next session starts from a quiet machine.

## Resuming after a manual validation failure

`show` lists epics with `manual=fail` and their tickets back in `failed` with the person's observation in `last_failure`. The loop handles them like any failure: phase A fixes them with that line, phase B validates them again.
