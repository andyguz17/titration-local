# Ticket 04 · A draft says its versions

Feature: `playbook-versions-and-fixes` · Epic: `04-studio-clarity` · Size: S · Depends on: `01-design/01-fold-boards`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (Request, sixth item; decisions 3 and 7; Scope "A draft says its versions")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20) and `.agents/skills/ui/SKILL.md`
- The board: `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/proposal/project/Draft-Versions.dc.html` and its folded board in `docs/design/mockups/conversation-first/project/` (ticket `01-design/01-fold-boards` names it)
- The published form, which this ticket must not contradict: `Main.dc.html`, `Version-Menu.dc.html`, `Republished.dc.html` in the same proposal folder (header `Playbook · version 1.0.0 published · …`, piece `Analysis · version 3` with `Changed`, line `Version 3 · published with version 2 · preview with …`); they are built by epic `05-playbook-versions`, ticket `04-studio-selector`
- The header: `apps/web/src/pages/conversation/PlaybookPanel.tsx` (`DRAFT_SUBTITLE`, `useSubtitle`)
- The strip and the line: `apps/web/src/pages/conversation/PlaybookPieces.tsx` (`PieceBar`, `PreviewLine`), `packages/ui/src/components/piece-strip/piece-strip.tsx` (`kindTexts`, `Analysis · does not run`) with its story and test
- What a piece carries today: `services/titration/Titration.Application/Playbooks/Drafts/PlaybookDraftDtos.cs` (`PlaybookDraftPieceDto(Kind, Id, Name, Runs)`: no version), `apps/web/src/stores/playbook-draft.ts`; the version of an analysis: `version` of `GET /analyses/{id}` (`services/titration/Titration.Application/Analyses/Pages/PageAnalysisDto.cs`), read in the web by `apps/web/src/stores/page-analysis.ts`
- Which version a publish takes: `services/titration/Titration.Application/Playbooks/PlaybookFiles/PlaybookPackageBuilder.cs` (`FirstVersion = "1.0.0"`, pieces at their newest version)
- The paragraph "The pieces of a playbook" of `apps/web/README.md`

## Requirement

The studio of a playbook that was never published says which version it will be and which version of each analysis it holds.

1. The line under the playbook's name in the header reads `Playbook · draft, not published · will be version 1.0.0`, with or without pieces.
2. In the strip, each analysis piece reads `Analysis · version N` under its name, where N is the newest version of that analysis: the one a publish would take now. Every analysis piece says it, selected or not.
3. With an analysis shown, the line above the strip reads `Version N · preview with <Organization name> data`, N being the version of the analysis shown.
4. N follows the analysis: when a turn that changed the analysis ends, the strip and the line show the new number without a reload.
5. Derived, no board draws them: an analysis that does not run reads `Analysis · version N · does not run`; an analysis whose page is not written yet has no version and reads `Analysis`, and its line stays `Preview with <Organization name> data`. The Guide (`Always`) and a report (`Report`) do not change.

If the draft's pieces must carry the version for this, the piece of kind `analysis` gains a `version` number in `GET /playbook-drafts/{id}` and nothing else of the contract changes; its consumers (`apps/web`, `services/mcp/Titration/PlaybookDraftTools.cs`, `services/assistant/src/conversation/infrastructure/playbook-draft-reader.ts`) are checked and the report says so.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A playbook started with `New playbook` shows `Playbook · draft, not published · will be version 1.0.0` under its name, before and after its first piece.
2. For a draft with an analysis whose `GET /analyses/{id}` answers `version` N, the strip shows `Analysis · version N` for it and, with it shown, the line `Version N · preview with Northgate Health data`; no line reads only `Preview with Northgate Health data`.
3. After the analysis gets a newer version M, the strip and the line read M.
4. A second analysis of the draft shows its own version in the strip while the first one is the piece shown.
5. A report piece still reads `Report`, and with it shown the line is the report's own (`Each section says where its content comes from…`).

## Constraints

- This ticket covers a draft that was never published. The header, the selector, `Changed` and `published with version …` of a published playbook belong to epic `05-playbook-versions`; write the header and the lines so that ticket extends them, and do not show `will be version 1.0.0` for a playbook that has been published.
- The version number of the playbook is not computed here: a never-published draft is always `1.0.0` (decision 7).
- A text the library draws (`Analysis · version N`) is changed in `packages/ui` with its story, never restyled in the web. Tokens, not hex; sentence case; the copy is the board's.
- Every read is scoped by `X-Organization-Id`. Vocabulary of rule 9.
- Rule 20: tests that assert `Playbook · draft, not published`, `Analysis` or `Preview with … data` change with it; copy alone gets no new test.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A version selector, a version list or going back for a draft.
- The version of a report piece; the versions in About or in Source.
- The Playbooks page and its list of drafts.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; `apps/web/README.md` says the new texts.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; when the contract gained `version`, also `pnpm --filter @titration/titration check` and `test`, with the web's generated types regenerated.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
