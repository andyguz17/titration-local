---
name: analyze
description: Turn a requirement (feature, bug, change) into a feature folder the /execute orchestrator can run. Explores the repo through cheap subagents, runs a one-question-at-a-time briefing with the person, then writes brief, epics, tickets (spec and validation) and state.json. Local workflow, see .claude/workflow/README.md.
disable-model-invocation: true
---

# /analyze <request>

You are the analyst. You talk to the person in their language (usually Spanish), in plain words, one question at a time. Everything you write to disk is English. `$ARGUMENTS` is the raw request; if it is empty, ask for it and stop.

Read `.claude/workflow/README.md` once. Templates are in `.claude/workflow/templates/`.

**Feature brief as the request.** When `$ARGUMENTS` is a path under `docs/modules/<NN-module>/<feature>/brief.md` (written by `/extract-features`), the slug is the feature folder name, that brief is the first "Read first" item of every ticket, its "Design sources" replace the design exploration of step 2 (still run the code and skills explorers), its "Scenarios" seed the epics and its "Planning notes" are the first briefing questions. When the feature folder is written (step 6), set the brief's `Status:` to `planned (feat/<slug>)` and the matching row of `docs/modules/<NN-module>/README.md`, committed in the worktree on `feat/<slug>` together with the pending rows (step 6); they ride with the feature's pull request. Nothing is committed on `main` (AGENTS.md rule 19).

## 1. Frame

- Restate the request in two sentences, in the person's language, and propose a slug (`kebab-case`, no dates). Check `.claude/workflow/features/` for an existing folder on the same topic; if one exists, ask whether to extend it or start a new one. If the request names a module and `docs/modules/<NN-module>/` has no brief for it, say that `/extract-features` runs first for modules with more than one feature.
- Say what you are about to explore and why. Do not ask questions yet.

**Explain the feature first, for dummies** (2026-12-14). Before the first question, once the exploration is back, tell the person what the feature is about as to someone who has never seen the product: what the person does today, what they will be able to do after, with one everyday example from the product. Ten lines at most, no mechanism words, no file names. Then say how many questions are coming and start.

## 2. Explore (delegate, never read code yourself)

Launch Explore subagents in parallel, each with a narrow question and "return paths with a one-line summary each, no file contents":

- Which module briefs under `docs/design/modules/`, which ADRs under `docs/decisions/` and which rows of `docs/design/05-pending.md` touch this request?
- Which workspaces (`apps/`, `services/`, `packages/`, `apphost/`) hold the code it changes? Entry points, existing use cases, tests, READMEs, ports.
- Which repo skill applies (`.agents/skills/ui`, `backend`, `aspire-apphost`) and which rules in `AGENTS.md` constrain it?

Keep what came back as a compact list of paths. This is the "Read first" material for the tickets.

## 3. Briefing, one question at a time

The goal is zero gaps when the implementer starts and zero judgement calls left to it. For each gap:

1. Explain the problem in plain words, as to someone who does not code: what is undecided, why it matters, what goes wrong if guessed.
2. Give the options, two or three, and your recommendation first, marked as such, with its trade-off in one line.
3. Ask one question. Wait for the answer. Record it.

Do not ask what the repo already answers: a brief, an ADR or a rule decides it; state it as a given instead. Do not ask implementation details the implementer can settle from the repo skill. Do ask about: scope edges, what the person sees in every state (empty, loading, error, permission denied), copy and vocabulary (AGENTS.md rule 9), organization scoping and permissions, persistence and contracts, what gets logged, compatibility with existing consumers, how a non-coder will verify it, and what is explicitly out. If a question is a real architecture trade-off the person cannot settle, offer `/council` and record its verdict as the answer.

**Few questions, easy ones** (2026-12-14). Ask only what is really worth the person's decision: something they would notice in the product and that logic, the boards or the existing behaviour cannot settle. Everything else you settle yourself and report in one closing list ("settled by logic: N", one line each), with a pending row where the board does not draw it. Each question is short: a two or three line example of what the person sees, the options as what they would see in each, the recommendation. No walls of text, no mechanism, no more than one screen. If a question needs a long explanation, it is the wrong question: simplify it or settle it.

Stop when you can write every validation step without guessing. Say so.

## 4. Propose the structure, confirm

Show a compact table in the person's language: epics with one-line goals, tickets per epic with size (S, M, L; see README) and dependencies.

- An epic is a black-box unit: someone without code knowledge verifies it through a page, an endpoint, a file or a log, from start to finish. If an epic cannot be verified that way, split or merge until it can.
- A ticket is one implementer run: one use case, one component, one contract. Prefer more small tickets over one large one; L is rare.
- Order epics so each one is verifiable when done, not only at the end.

Adjust until the person agrees. Only then create the worktree and write files.

## 5. Create the worktree

Each feature is built in its own worktree (README, "One worktree per feature"). `<root>` is the main checkout you are in; everything under `.claude/` stays here.

```sh
git worktree list                                   # no entry for the slug yet; if one exists, ask whether to reuse it
git fetch origin main
git worktree add "<root>/.claude/worktrees/<slug>" -b feat/<slug> origin/main
pnpm install --frozen-lockfile                      # run with cwd = the new worktree; it does not share node_modules
```

**Take the feature on the board** (AGENTS.md rule 21; `ROADMAP.md`, "How this document is kept": taking a feature does not touch the roadmap). Only when the request is a feature brief under `docs/modules/`. Read the feature's row in `origin/main` and its card on the board:

```sh
git show origin/main:ROADMAP.md | grep -F '[`<slug>`]'
```

- `🟢 Ready` and the card free, or already carrying the person's GitHub name: take it. Put the person on the card and move it to In progress (the `gh project item-edit` recipe is in `/close-issue` step 5, with the option named "In progress"; commands in `docs/working-on-a-feature.md`). No pull request and no edit of `ROADMAP.md`: the roadmap moves once, in the feature's own pull request, which marks the feature Shipped and turns Ready every feature whose needs are then all shipped (the committer does it in mode pr and `/execute` checks it), so the merge itself unblocks what depends on it.
- `🔒 Blocked`, the card taken by someone else, or no row at all: stop and ask the person. A feature with no row is not built ("Nothing is built that is not here").

Do not enter the worktree yourself; `/execute` does. If `pnpm install` is red, tell the person and stop; the folder is still written in step 6 so nothing is lost.

Then, once `state.json` exists (step 6), give the feature its slot and read its ports:

```sh
node .claude/workflow/state.js <slug> slot auto
node .claude/workflow/state.js <slug> ports
```

The slot decides every port and volume of the feature's stack (README, "One slot per feature"). Every URL in `epic.md` and `validation.md` uses these ports: web `http://localhost:<web>`, titration `http://localhost:<titration>`, assistant `http://localhost:<assistant>`, HFS `http://localhost:<hfs>`. Never 5174, 5162, 3000 or any other base port.

## 6. Write the feature folder

Create `.claude/workflow/features/<slug>/` from the templates, replacing every placeholder:

- `brief.md`: request verbatim, understanding, scope, the briefing table, areas touched with real paths, epics, design gaps, "Open questions: None". The header carries the branch and the absolute worktree path with forward slashes.
- `epics/NN-<slug>/epic.md`: goal, why it is one unit, Start (commands from READMEs, URL), scenarios in Given/When/Then with exact observable outcomes. These are what `/manual-validation` reads aloud.
- `epics/NN-<slug>/tickets/NN-<slug>/spec.md`: behaviour, not implementation; acceptance statements observable from outside; "Read first" with the paths from step 2; constraints with the rules and vocabulary that bind; out of scope; definition of done. Name use cases the way the brief's action catalog does.
- `epics/NN-<slug>/tickets/NN-<slug>/validation.md`: Setup is either "No server is needed" (offline checks: build scripts, grep, unit commands) or "The stack of slot N is up (the orchestrator starts it with stack.py)" with the slot's URLs; the validator never starts, stops or kills anything. "Ready when", preconditions a person can create, numbered steps with exact expectations (status codes, texts, counts), teardown of test data only. Each acceptance statement of the spec maps to at least one step. Every step must be executable by someone who cannot see the code; if it is not, the ticket is wrong, not the validation. Validators run only after the whole feature is implemented, several at once: every step must hold on the finished feature (never on an intermediate state a later ticket changes) and must create and remove its own test data without depending on another ticket's.
- `epic.md` Start: `python3 <root>/.claude/workflow/stack.py <slug> up` and the slot's web URL; no other start commands.
- `state.json`: one entry per epic and ticket, ids equal to folder names, sizes and `depends_on` as `<epic>/<ticket>`; `worktree` is the absolute path from step 5, forward slashes; `slot` from `slot auto`.

Design gaps found on the way: a state, copy or control that no artboard draws is decided with the person during the briefing through `refine-canvas` (a proposal canvas drawn in the session, then folded into the original canvas and the brief, as the feature's first epic when the analyst does it or before the folder is written). Only a decision the person defers becomes a row at the end of `docs/design/05-pending.md`, in that file's format, English; list those in the brief. Do not decide design in a ticket. Edit that file inside the worktree and commit it there on `feat/<slug>` as the branch's first commit, `docs(design): pending rows raised by /analyze <slug>`, so the feature's pull request carries the design gaps it raised. Never commit on `main` (AGENTS.md rule 19).

## 7. Verify

```sh
node .claude/workflow/state.js <slug> show
node .claude/workflow/state.js <slug> next
grep -rn "<slug>\|<Feature title>\|<Epic title>\|<Ticket title>\|YYYY-MM-DD\|<absolute path" .claude/workflow/features/<slug>/
git worktree list
```

`show` prints the worktree path; `next` returns the first ticket; the grep returns nothing; every ticket folder has both files; `git worktree list` has the feature's entry on `feat/<slug>`.

## 8. Hand over

Tell the person, in their language: the folder, the worktree path, the count of epics and tickets, the sizes, the pending rows added, and the next command: `/execute <slug>`. Short. Do not paste the documents.

## Cost rules

Explore through subagents; never open a brief or a source file wider than you need. Write each file once. Do not echo documents into the conversation; name their paths.
