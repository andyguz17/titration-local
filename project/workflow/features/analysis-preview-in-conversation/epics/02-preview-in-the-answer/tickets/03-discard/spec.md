# Ticket 03 · Discard a preview

Feature: `analysis-preview-in-conversation` · Epic: `02-preview-in-the-answer` · Size: S · Depends on: `02-preview-in-the-answer/02-the-preview-box`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/analysis-preview-in-conversation/brief.md`, "Discard" and S3
- `services/assistant/src/conversation/`, the store and the routes of a turn

## Requirement

The cross discards a waiting preview. Use case `DiscardPreview`, `POST /conversations/{id}/turns/{turnId}/previews/{previewId}/discard`.

- The box goes and in its place stays one line, small and muted, with no box and no check: `Preview discarded`. The words of the answer stay.
- It is final: a discarded preview cannot be added. Discarding it again answers the same. Discarding an added one answers 409.
- Its own calculations are removed. No version, no tag and no list: nothing changed.
- If it fails, the person is told and the preview stays with its controls.

## Acceptance

1. The cross replaces the box with "Preview discarded"; the analysis keeps its version.
2. A second preview of the same answer stays as it was.
3. After a reload the line is still there.
4. The route answers 200 and 200 for the same preview twice, and 404 for one that does not exist or belongs to another Organization.

## Constraints

- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- Bringing a discarded preview back

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
