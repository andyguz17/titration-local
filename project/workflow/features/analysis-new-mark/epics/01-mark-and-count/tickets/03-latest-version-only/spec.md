# Ticket 03 · Only the latest version marks; the web stops keeping Seen

Feature: `analysis-new-mark` · Epic: `01-mark-and-count` · Size: S · Depends on: `01-mark-and-count/02-count-goes-to-part`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/analysis-new-mark/brief.md` ("Which version", "Nothing to settle", S3, S4, S7)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-new-mark/brief.md` (decisions 6 to 8)
- `apps/web/src/pages/conversation/AnalysisVersionView.tsx`, `AnalysisPageFrame.tsx`, `ShownPageFrame.tsx`, `PlaybookStoredVersion.tsx`, `PlaybookPanel.tsx`
- `apps/web/src/stores/block-seen.ts`, `page-analysis.ts`, `page-version.ts`; `apps/web/src/services/analyses/index.ts` (`markBlockSeen`)
- `apps/web/src/artifact-frame/messages.ts` (`SeenMessage`, the `seen` key of a differing block, `what`), `useArtifactFrameHost.ts`, `frame/main.tsx`
- The tests of all of them, among them `apps/web/src/shell/ConversationAnalysisPanel.test.tsx` and `ConversationAnalysisVersions.test.tsx`

## Requirement

The mark and the count show with the latest version open only, and nothing in the web keeps, sends or speaks of Seen.

## Acceptance

1. With the latest version of an analysis open, what that version differs in is marked and counted. Version 1 marks nothing and shows no count.
2. With an earlier version open, no part is marked and the line shows no count, whatever that version differed in.
3. When a next version is made, the parts the version before marked carry nothing; only what the new latest differs in is marked, tagged with its number.
4. In the playbook studio the latest version marks what it differs in with the same rule and tag; a stored earlier version marks nothing.
5. The web sends no request to keep Seen, the frame posts no `seen` message, and the text "The mark could not be kept" appears nowhere.
6. The mark is the same for every person and after a reload.

## Constraints

- Remove the host side of Seen completely: the `block-seen` store, the Seen fields of the page stores, `markBlockSeen`, `SeenFailure`, the `seen` message and the `seen` key of a differing block in the frame contract, and the sentence `what` if the frame no longer reads it. Update `apps/web/README.md` where it describes them.
- The web still compiles against the generated API client as it is; the server contract changes in epic 02.
- Pages that pass no differing blocks on purpose (`CheckFrames`, `ReportFigure`) stay as they are.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The bar of an earlier version and its wording (`analysis-earlier-version`).
- The server (epic 02).
- A count on the playbook's line.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that asserted what this ticket retires is changed or removed here (AGENTS.md rule 20), with no compatibility path left.
- `pnpm check`, `pnpm test` and `pnpm build` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that describes what was removed.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
