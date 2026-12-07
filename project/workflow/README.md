# Local delivery workflow

Personal, untracked workflow for this repository (`.claude/` is git-ignored; AGENTS.md rule 6). It turns a requirement into epics and tickets, runs them through an orchestrator with implementer and validator subagents, and ends with a guided manual validation. Nothing here is "the way the team works"; it is one person's tooling.

Conversation with the person happens in their language (usually Spanish). Every file here, every prompt to a subagent, every commit and pull request is English.

## Skills

| Skill | Who starts it | What it does |
|---|---|---|
| `/extract-features <module brief>` | person | Splits a module's design into features, one brief each in `docs/modules/<module>/<feature>/brief.md` (repo content, on a `docs/` branch with its own pull request) |
| `/analyze <request>` | person | Explores the repo, runs a one-question-at-a-time briefing, writes the feature folder. Takes a feature brief from `docs/modules/` as the request |
| `/execute <feature>` | person | Implements every ticket (implementer and committer per ticket), then validates the whole feature with parallel validators and fixes what fails, then opens the PR |
| `/manual-validation <feature>` | person, new session | Guides the person through each epic's scenarios, records pass or fail |
| `/close-issue <feature>` | person, after the merge | Stops and purges the feature's stack, removes its worktree and branch, marks it closed |
| `/council <question>` | person or `execute` | Three Opus members debate an architecture decision; the orchestrator synthesizes |

Pipeline for a module with several features: module brief → `/extract-features` → `/analyze <feature brief>` → `/execute` → `/manual-validation` → (merge) → `/close-issue`, one feature at a time. The feature briefs are the only part of this workflow that lives in the repo: they describe what gets built, not how we work.

## Agents (`.claude/agents/`)

| Agent | Model | Role |
|---|---|---|
| `implementer` | sonnet (opus for size L) | Implements one ticket, writes tests, runs checks. Never commits. |
| `validator` | sonnet | Black box: runs the ticket's `validation.md`, answers PASS or FAIL. A hook denies access to source code. |
| `committer` | haiku (sonnet for the PR) | One commit per implemented ticket and one per fix; the push and the pull request at the end (no local gate). |
| `council-member` | opus, effort max | One assigned stance in a council debate. Read-only. |

## One worktree per feature

Every feature is implemented in its own git worktree so several features can be analysed and built in parallel without sharing a working tree:

- `/analyze` creates it once the structure is agreed: `git worktree add "<root>/.claude/worktrees/<slug>" -b feat/<slug> origin/main`, then `pnpm install --frozen-lockfile` inside it (worktrees do not share `node_modules`). The absolute path goes to `state.json` (`worktree`).
- `/execute` enters it with the `EnterWorktree` tool (`path`) before the first ticket. From then on the session, its subagents and every command run inside the worktree; the committer's branch check and the push happen there.
- `/manual-validation` tells the person to run the Start commands in the worktree folder.
- The worktree is removed after the pull request is merged by `/close-issue <slug>`, never before: manual validation runs there.

`<root>` is the main checkout (`/home/andres/Helios/titration`). It never changes: this folder (`.claude/workflow`, features, helper, agents, skills) is git-ignored and therefore absent from every worktree. Rules that follow from that:

- Every path handed to a subagent or to the helper is **absolute under `<root>`**: `node "<root>/.claude/workflow/state.js" <slug> ...`, `"<root>/.claude/workflow/features/<slug>/...`. Relative `.claude/...` paths only work from the main checkout.
- Skills and agents of the main checkout load inside the worktree (Claude Code ≥ 2.1.277 falls through to the main checkout when the worktree has no `.claude/skills` or `.claude/agents`).
- A feature with `"worktree": null` (the ones written before 2026-10-20) is built in the main checkout on its branch, as before.

## One slot per feature: isolated stacks

Several sessions build several features at once on one machine. They never share a port, a database or a volume, and nobody waits for anybody.

- `/analyze` gives the feature a **slot** (1-9) with `node state.js <slug> slot auto` and records it in `state.json`. Every fixed port of the stack moves by `slot*100` (web 5174 → 5274 on slot 1, titration 5162 → 5262, assistant 3000 → 3100, postgres 5432 → 5532, and so on; `state.js <slug> ports` prints the full list) and the four data volumes become `titration-<kind>-data-<slug>`. Slot 0 is the main checkout on the apphost's own ports; a feature never uses it.
- Every `epic.md` and `validation.md` is written with the slot's ports, taken from `ports`, never with the base ports.
- **`stack.py` is the only way a stack starts or stops** (`python3 <root>/.claude/workflow/stack.py <slug> up|down|status|revert|preflight`):
  - `up` sweeps orphans left by dead sessions (build nodes, test hosts, unowned test containers), checks that the slot's ports are free, applies the port shift as uncommitted edits to eight files of the worktree, starts `aspire run` detached (Assistant on, samples seeded, log in `features/<slug>/stack.log`) and waits until web, titration and assistant answer. The orchestrator runs it for the validation phase, once every ticket is implemented; validators and implementers never start or stop the stack, they use the ports `show` prints.
  - `down` stops that stack with `aspire stop --apphost`, kills every process left with its working directory in the worktree, removes the stack's containers, reverts the shift and confirms the slot's ports are free ("pristine"). Data volumes stay so `/manual-validation` finds the seeded data; `down --purge` removes them (`/close-issue` does), `down --prune` also prunes dangling Docker volumes when no other stack or test run is alive.
  - The python-runtime container is **shared by every stack**: its provisioning reuses a running container when the inputs match, and the inputs include two consumer tokens that `stack.py` passes identically to every worktree from `secrets/secrets.json` (with the Anthropic key and the Postgres password; the file is created on first use and never printed). So only the first stack of the day pays the 15 minute provisioning; `down` never stops the runtime. A feature that changes the runtime inputs (`apphost/python_runtime_setup.py`, `build_helpers.sh`, `helpers.Dockerfile`, `python-runtime.compose.yaml`, `python-runtime.release.json`, `packages/titration-transforms`) re-provisions it; `up` warns.
- `/execute` and `/manual-validation` always end with `down`. Nothing of a feature stays running after its session. A session must leave the machine as it found it, minus its own work.
- The shift must never be committed: `gate.js` refuses to run while it is applied, and the committer never stages those eight files unless the implementer listed them.

## CI is the gate; the local gate is optional

Rule (2026-11-22): `/execute` does not run a local gate before pushing. When every ticket is validated the committer pushes the branch and opens the pull request, and the orchestrator watches CI (`gh pr checks <n> --watch`). A CI red is a real failure and goes back to an implementer; nothing is blamed on the environment of this machine. The local run only delayed the pull request.

`gate.js` below stays as a tool the person can run by hand:

`node <root>/.claude/workflow/gate.js <slug>` reproduces CI locally. It reads the `changes` filters of `.github/workflows/ci.yml`, maps the files changed since `origin/main` to CI's areas (web, titration, ingest, mcp-assistant, packages, compose) and runs exactly the commands those CI jobs run, after `pnpm install --frozen-lockfile`, plus the artboard check for changed mockup folders. A frontend-only change never runs the backend suites. The titration and ingest test suites (PostgreSQL containers) run under a machine-wide lock (`locks/gate.lock`): a second worktree waits instead of competing for the box. `--dry-run` prints the plan. CI remains the full gate on GitHub; the repo's `pre-push` skill describes the team procedure and is untouched.

## Implement first, validate last

`/execute` runs in two phases (2026-11-11). Phase A implements every ticket in order, one implementer and one commit each, with no validator in between. Phase B starts the stack once and launches one validator per ticket in parallel over the finished feature; a `FAIL` goes back to an implementer with the failure line, is committed as a fix and is validated again. So every `validation.md` describes the finished feature, never an intermediate state that a later ticket changes.

## Feature folder

```
features/<slug>/
  brief.md                      requirement as agreed in the briefing
  state.json                    status, attempts and commits per ticket (see below)
  epics/NN-<slug>/epic.md       black-box scenarios of the epic
  epics/NN-<slug>/tickets/NN-<slug>/spec.md        what to build (spec-driven)
  epics/NN-<slug>/tickets/NN-<slug>/validation.md  how to check it from the outside
  council/YYYY-MM-DD-<topic>.md debates, when any
```

Ticket ids are `<epic>/<ticket>`, for example `01-run-list/02-empty-state`. Epics are ordered; tickets inside an epic are ordered and may declare `depends_on`.

## Sizes and models

| Size | Meaning | Implementer model |
|---|---|---|
| S | One file or one component, no new contract, under an hour for a person | sonnet |
| M | A use case end to end inside one workspace, or a small contract change with known consumers | sonnet |
| L | Crosses workspaces, introduces a contract or pattern, or touches persistence or auth | opus |

The orchestrator itself (the session running `/execute`) is the expensive model. It reads state and reports, never source code, and passes file paths instead of contents.

## state.json

```json
{
  "feature": "<slug>",
  "title": "<short title>",
  "branch": "feat/<slug>",
  "worktree": "/home/andres/Helios/titration/.claude/worktrees/<slug>",
  "slot": 1,
  "pr": null,
  "closed": null,
  "created": "YYYY-MM-DD",
  "paused": null,
  "epics": [
    {
      "id": "01-<slug>",
      "status": "todo",
      "manual": null,
      "tickets": [
        { "id": "01-<slug>", "size": "S", "depends_on": [], "status": "todo", "attempts": 0, "last_failure": null, "commit": null }
      ]
    }
  ]
}
```

Ticket `status`: `todo`, `in_progress`, `implemented` (built and committed, waiting for the validation phase), `validating`, `done` (validator said PASS), `failed` (validator said FAIL; execute fixes and validates again) or `blocked` (three failures or a design question; needs the person or the council). Epic `status`: `todo`, `in_progress`, `done`. Epic `manual`: `null`, `pass`, `fail`. `paused` is `null` or `{ "ticket": "<id>", "reason": "<one line>" }`. `worktree` is the absolute path with forward slashes, or `null` for a feature built in the main checkout. `slot` is 1-9 (see "One slot per feature"); `closed` is the date `/close-issue` ran, or `null`.

Update it only through the helper, one short command per change (from inside a worktree, call it by its absolute path under `<root>`):

```sh
node .claude/workflow/state.js <feature> show                 # compact table
node .claude/workflow/state.js <feature> next                 # next ticket to implement or fix, VALIDATE <ids> when all are implemented, or DONE / BLOCKED / PAUSED
node .claude/workflow/state.js <feature> set <ticket> status done
node .claude/workflow/state.js <feature> set <ticket> commit abc1234
node .claude/workflow/state.js <feature> fail <ticket> "<one line from the validator>"
node .claude/workflow/state.js <feature> pause <ticket> "<reason>"
node .claude/workflow/state.js <feature> resume
node .claude/workflow/state.js <feature> manual <epic> pass|fail|clear ["<what the person observed>"]
node .claude/workflow/state.js <feature> pr <url>
node .claude/workflow/state.js <feature> worktree <absolute path>
node .claude/workflow/state.js <feature> slot auto|<1-9>     # the lowest free slot among open features
node .claude/workflow/state.js <feature> ports [--json]      # ports and volume names of the slot
node .claude/workflow/state.js <feature> close               # after /close-issue
```

`fail` increments `attempts`, stores `last_failure` and sets `failed`; at the third failure it sets `blocked` and `paused`. `set <ticket> status done` also marks the epic `done` when every ticket of it is done. `manual <epic> fail` sets every ticket of the epic back to `failed` so `execute` picks them up.

## Rules that every prompt repeats

- English in files, commits and pull requests. Vocabulary from AGENTS.md rule 9 (Assistant, Conversation, transform, receiving, Organization).
- The validator never sees code and never investigates. It executes `validation.md` and says PASS or FAIL with one observed-versus-expected line.
- The implementer never commits, never decides design, never widens the ticket. It reports in five lines.
- Three failures on one ticket stop the loop; a design question goes to the council, anything else to the person.
- Nothing from this folder is committed. Durable decisions go to `docs/decisions/` as English ADRs; design gaps go to `docs/design/05-pending.md`.
- `main` never takes a direct commit (AGENTS.md rule 19): feature work on `feat/<slug>` in its worktree, feature briefs on a `docs/` branch; both reach `main` through a pull request.
- A stack runs only on its slot and only through `stack.py`; every session ends with `stack.py <slug> down`. Nobody touches a process, container or stack of another worktree.
