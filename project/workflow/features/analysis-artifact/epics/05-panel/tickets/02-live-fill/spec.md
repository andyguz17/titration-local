# Ticket 02 · The page, filled as its calculations answer

Feature: `analysis-artifact` · Epic: `05-panel` · Size: M · Depends on: `05-panel/01-panel-open-close`, `01-page-frame/01-artifact-frame`, `01-page-frame/02-page-kit`, `03-calculation-runs/01-run-calculations`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md` ("Conversation pages", "Client tools", "Stores", "Titration types")
- `docs/design/modules/02-analysis/brief.md` (walkthrough 1: being made)
- `docs/design/mockups/conversation-first/project/Artifact-Making.dc.html`
- `apps/web/src/artifact-frame/` (the host and its messages), `packages/ui/src/page/` (the bridge provider and the result of `useCalculation`)
- `apps/web/src/stores/assistant.ts` and `assistant.turns.ts` (the state of a turn: running, stopped, failed; `tool.finished`)
- `apps/web/src/stores/analyses.ts` (how a store polls once a second today; the pattern, not the store)

## Requirement

Use cases: **ShowAnalysisPage**, **AnswerPageRequest**.

The body of the panel shows the analysis' page in the frame (`01-artifact-frame`), in the Visual view.

- **Requests.** Each `request` from the frame is sent to titration (`POST /analyses/{id}/calculations/{name}/results`) with the person's identity; the frame is answered at once with `loading`, and again when the result ends. The app reads the results it is waiting for with one request a second (`GET /analyses/{id}/calculation-results?ids=…`) and stops reading when none is pending. A calculation the analysis does not have answers `none`; a refusal or a failure answers `failed` with the reason titration gave.
- **A new revision.** When a tool of a running turn that writes this analysis finishes, the app reads the analysis again; a higher revision is loaded into the frame, which asks again for what the page uses.
- **The data line** (`ArtifactDataLine`) reads "Data as of <date and time>", the oldest data date among the results on screen, in the product's date form; empty until one result is there.
- **The status beside the title** (`ArtifactStatus`): "Being made" while the turn that created this analysis is running; "Updating" while a later turn that writes it is running; "Not finished" when the last turn that wrote it was stopped or failed. Otherwise none.
- **No page yet.** An analysis that has no page shows "The page is not written yet." in the body.
- The conversation shows its progress and its Stop as it already does; nothing is added there.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the test analysis open, then inside the page the person reads the title "VAL page", "Rows" with a number, "Chosen" with `one`, "Broken" with "This part could not be calculated." and a reason that starts with "Code failed", and "Absent" with "Not calculated".
2. Given that page, then the line under the header reads "Data as of " followed by a date and a time.
3. Given every result has ended, then the app sends no further read of results.
4. Given the person asks for an analysis, then while the Assistant works the header shows "Being made" and parts of the page appear before the Assistant has finished; when it finishes the status is gone.
5. Given the person presses Stop while "Being made" is shown, then the header shows "Not finished", the conversation shows its stopped state, and what the page can calculate is still shown.
6. Given an analysis with no page, then the body reads "The page is not written yet."
7. Requests to titration carry the Organization and the person; the frame never sees them.

## Constraints

- One read a second at most while something is pending, none otherwise; no streaming (ADR 0035 point 6).
- The app never passes a value from the frame into an address or a header other than as the parameters of the request.
- The skeleton is the kit's and does not move.
- State in a store, calls in the service layer, the page only composes (ADR 0013).
- A contract between two workspaces is worth a test (AGENTS.md rule 20): the messages with the frame and the two titration calls.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The fallback when the page cannot be shown and the Assistant's check (`03-render-check`).
- Serving identical requests in the browser and the refusal for too many (`06-page-controls`).
- The mark "New" (`07-change-by-asking`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
