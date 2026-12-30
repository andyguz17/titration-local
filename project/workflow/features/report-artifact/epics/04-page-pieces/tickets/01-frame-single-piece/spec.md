# Ticket 01 · The page frame shows one piece of a page

Feature: `report-artifact` · Epic: `04-page-pieces` · Size: M · Depends on: `01-design-to-repo/01-fold-proposal-boards`

This ticket is built on `main` after `analysis-page-craft` has merged: the orchestrator merges `origin/main` into `feat/report-artifact` before the first ticket, and the code this ticket extends (`PageBlock`, `MarkedBlock`, `page-jsx.ts`, the `differs` list of the load message) does not exist on `main` before that.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` (decisions 5 and 1, the Givens on controls and kept results, "Dependency on `analysis-page-craft`") and `docs/modules/03-report/report-artifact/brief.md`
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`, `docs/decisions/0035-*.md` (the frame, its messages, point 3 and 4)
- `Titration.Domain/Analyses/Pages/PageBlock.cs` (a block: `Fingerprint`, `Line`, `Order`, kept per version), `apps/web/src/artifact-frame/frame/page-jsx.ts` (`markLines`, `MarkedBlock`), `frame/main.tsx`, `frame/page-view.tsx`, `frame/calculation-bridge.ts`, `messages.ts`, `useArtifactFrameHost.ts`, `ArtifactFrame.tsx`, `apps/web/src/pages/conversation/AnalysisPageFrame.tsx` and `keptResult.ts` (how a page is answered from kept results), `packages/ui/src/page/new-mark.tsx`

## Requirement

The sandboxed page frame can show ONE block of an analysis page alone. The whole-page behaviour is unchanged.

The host gives the frame, besides what it gives today: the source of the page of a version, the identity of one block of that version, the kept results of that version's calculations, the theme. The identity of a block is the one `analysis-page-craft` keeps per version: its `fingerprint`, its `line` and its `order` (both from 1). The frame finds the block by its `line` on the page source it was given and draws that block only; the fingerprint and order travel with it so the host and the frame name the block the same way, and a block whose fingerprint is not the one the source has on that line is not found.

Shown alone:

- Only that block is drawn: no page title, no other blocks, no page padding, no mark of a new component, no "N more new components below".
- The page's calculations still run as the page wrote them, but every request the page makes is answered from the kept results the host was given, never from a live read: a calculation with no kept result is answered as not calculated, the same answer a page held on an older version gets today. The host never asks titration for a result for a single piece.
- The page's controls (period, hospital, service and any other) take the default values the page gives them.
- It follows the theme the host gives, light or dark, and changes with it without a reload.
- It tells the host its content height in pixels once the block has drawn the first time and again on every change (data arrives, the theme changes, the container width changes), so the host can give the frame that height and the frame has no scrollbar of its own. The frame's own document adds no margin, border or padding to that height.
- A block that is not in the source (no block of that line, or a fingerprint that differs) draws nothing and reports a failure the host can read: the existing failed message with a new kind `block`, no line and no fields. A source that does not compile or throws while drawing reports the failures it reports today.

## Acceptance

1. Given a page source with two blocks and the identity of the first, when the frame loads it as a piece, then only the first block's text is in the frame's document; the second block's text, the page title and any new-component mark are not.
2. Given the same piece and kept results of a calculation the block reads, then the block shows those values and the host receives no request for a live result; given a calculation the block reads that has no kept result, the block shows its "Not calculated" state and no live read is made.
3. Given a page with a control that has a default value, the block shows that default.
4. Given the host switches the theme between light and dark, the piece is drawn in the new theme without a new load of the frame.
5. Given a piece that has drawn, the host receives its content height on the first render and again each time the height changes, and that height equals the document's content height (`scrollHeight`); the frame's document has no vertical scrollbar.
6. Given an identity that is not in the source, the host receives a failed message of kind `block` and nothing is drawn; given an identity whose line holds a block with another fingerprint, the same.
7. Given a whole-page load (no block), the page is drawn exactly as before, with its marks, and the host receives no height message.
8. Messages stay validated at both ends like the existing ones: an app message with a malformed block (a fingerprint that is not 64 hex characters, a line or order that is not a positive integer) is ignored by the frame, and a height message that is not a positive integer is ignored by the host.

## Constraints

- The frame's messages are the only link to the app (ADR 0035 point 3); the new message and fields are added to `messages.ts` and read by its readers like the others. The new message is `{type: "height", revision, height}`; the load message gains an optional `block: {fingerprint, line, order}`; `failed.kind` gains `block`. No row value or text of the page crosses the boundary (ADR 0035 point 4).
- The host side is an option of `ArtifactFrame` / `useArtifactFrameHost`: `block` and `kept`, and an `onHeight` callback. Without `block` nothing changes.
- A piece is a revision like any other: the 10-second report deadline, the hung mark and the failure kinds apply to it.
- Vocabulary: AGENTS.md rule 9; nothing user-visible is added by this ticket.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The figure's caption, the line under it, the loading and failed forms, and the part that puts the frame inside a report (ticket 03).
- Where the block's line comes from for a report (the report read in epic 02, used in ticket 03).
- Letting a report fix other control values (pending row 293).
- Any change to the whole-page frame, its marks or its checks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: the frame's unit tests cover acceptance 1, 2, 3, 5 (height message), 6, 7 and 8 and the host's reading of the height message.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; `pnpm --filter @helios/ui check` and `test` too if `@helios/ui` was touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
