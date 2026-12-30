# Ticket 02 · The frame draws the block inside the page

Feature: `assistant-options` · Epic: `03-options-in-the-page` · Size: L · Depends on: `03-options-in-the-page/01-ui-option-parts`, `02-offer-and-wait/01-offer-options-tool`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/brief.md` (decisions 2, 3, 6, 7, 9 to 13)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/proposal/P1-Options-In-Place.png`, `P2-Chosen.png`, `P3-Cancelled.png` and, once ticket `01-design-fold/01` is done, `docs/design/mockups/conversation-first/project/Options.dc.html` with the rules it uses in `conversation-first.css`
- `apps/web/README.md` ("Artifact frame")
- `apps/web/src/artifact-frame/messages.ts`, `ArtifactFrame.tsx`, `useArtifactFrameHost.ts`
- `apps/web/src/artifact-frame/frame/main.tsx`, `page-view.tsx`, `piece.tsx`, `compile.ts`, `evaluate.ts`, `calculation-bridge.ts`, `height-reporter.ts`
- `apps/web/src/pages/conversation/AnalysisPageFrame.tsx`, `ReportFigure.tsx` (one block drawn alone)
- `apps/web/frame-test/` (the browser tests of the frame)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the frame has no origin of the app)

## Requirement

The artifact frame can be given an offer together with a page and draws the block of options inside the page.

The offer, as it crosses workspaces (assistant service → web → page frame), has one shape everywhere:

- `analysisId`: the page analysis the options are for.
- `question`: the heading, 1 to 120 characters after trimming.
- `lede`: the line under it, 1 to 200 characters after trimming.
- `after`: the block of the page after which the options are shown and would be added, named the way the product already names a block of a page (the block reference that a version's `blocks` and the frame's single-block load use); `null` means the end of the page.
- `options`: 2 to 6 items, each `id` (unique in the offer), `name` (1 to 60 characters), `bestFor` (1 to 90 characters) and `source` (the JSX of one block of a page, written with the page kit and `useCalculation` over calculations the analysis already has).

The answer to an offer is one of: `{ kind: "chosen", ids: [...] }` with at least one id of the offer, `{ kind: "cancelled" }`, or words typed in the composer.

- The message that loads a page may carry an offer. The frame draws the page as always and, after the block named by `after` (at the end when `null`), the block of options of ticket 01 with the offer's question and line. Each option's slot holds its `source` compiled and drawn as a block of the same page: same page kit, same `useCalculation` bridge, so it shows the analysis's data and follows the page's own filters (changing a filter of the page redraws the options with it).
- An option whose source fails to compile or throws while drawing shows the frame's existing small fallback for a broken block inside its slot; the other options and the page are unaffected.
- Ticks live in the frame and start empty every time the offer is loaded. Add, Add all and Cancel are sent to the host as messages carrying the offer's call id and, for the first two, the ids. The host can tell the frame the answer is being sent (the block disables) and can load the page without an offer (the block goes).
- The frame tells the host where the block is, so the host can scroll it into view, and keeps reporting the page's height with the block included.
- A page loaded without an offer behaves exactly as today, including the single-block load and the server's page check.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a page and an offer of 3 options after its second block, when loaded, then the block of options is drawn between the second and third blocks and each option shows a drawing made with the calculation results the host answers.
2. Given the same with `after` null, then the block is the last thing in the page.
3. Given an offer where one option's source throws, then that option shows the fallback and the other two draw.
4. Given the block, when two options are pressed and Add is pressed, then the host receives one message with the call id and those two ids in the order shown; Cancel sends one cancel message.
5. Given a filter of the page changed, then the options ask the host for results with the new parameters.
6. Given a page loaded without an offer, then the existing frame tests pass unchanged.
7. The web README ("Artifact frame") documents the offer in the load message and the three messages back.

## Constraints

- The frame stays sandboxed without the app's origin; option sources are untrusted and run only inside it.
- Messages are validated at the frame boundary like the existing ones.
- No hand-rolled buttons or inputs: the parts of ticket 01.
- Logs: none from the frame beyond what exists.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The assistant contract, the store, the panel and the composer (ticket 03).
- The server's page check of options (ticket `02-offer-and-wait/03`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
