# Ticket 04 · Take it out

Feature: `analysis-preview-in-conversation` · Epic: `03-add-and-take-out` · Size: M · Depends on: `03-add-and-take-out/02-after-add-in-the-conversation`, `03-add-and-take-out/03-asked-in-words`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/analysis-add-from-preview/brief.md`, "Take it out" and S6, S7
- What ticket `01-add-makes-the-next-version` built in `services/titration` and `services/assistant`

## Requirement

Take it out makes the next version of the analysis without the part, whether it came from a preview, from asking or from an option. Titration command `TakePartOutOfAnalysis`, by the id of the part, on the **latest** version; the Assistant service exposes it for the conversation and records the action.

- Exactly one new version, equal to the latest without that part. No version is changed, removed or renumbered. Its calculations stay in the analysis.
- The sentence of the version is `Took out the table <name>` (`chart`, `number`, `text`).
- In the conversation, after the last turn: the tag `You chose Take it out` and a list with `Took out the table **<name>** · Version N`.
- The row that added the part stays with its words and loses the link. The link is offered only while the latest version has the part, however it left.
- The link is busy while it works; pressed twice it makes one version. The latest version is then open on the right.
- If it fails: `The part could not be taken out of the analysis. Try again.`, and nothing changes.

## Acceptance

1. After adding as version 2, Take it out makes version 3, open, without the part, with no mark and no count of new parts.
2. Versions 1, 2 and 3 are listed, and version 2 still shows the part.
3. The conversation shows the tag and the line; the earlier row has no link.
4. It works the same for a part added by asking.
5. With other versions made in between, the next one keeps their changes and lacks only the part.
6. After a reload everything reads the same.

## Constraints

- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- Putting the part back
- Removing calculations nothing uses

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- The build and the tests of `services/titration` are green, with the commands of its README; `services/titration/openapi/titration.json` and its consumers are regenerated when a route changes.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
