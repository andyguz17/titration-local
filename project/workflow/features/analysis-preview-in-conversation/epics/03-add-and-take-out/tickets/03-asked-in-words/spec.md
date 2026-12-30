# Ticket 03 · Asked in words, the part has its row

Feature: `analysis-preview-in-conversation` · Epic: `03-add-and-take-out` · Size: S · Depends on: `01-what-you-did-and-what-changed/03-analysis-and-report-lines`, `03-add-and-take-out/02-after-add-in-the-conversation`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/analysis-add-from-preview/brief.md`, "Asked in so many words (A18)"; `docs/design/mockups/conversation-first/project/Asked-To-Add.dc.html` (its row lacks Take it out: decided, it has it)
- `docs/design/05-pending.md` row 353 (the parts of a page have an id and a title); `services/titration/Titration.Domain/Analyses/Pages/PageBlock.cs` (what a version reports as different)

## Requirement

When a turn of the Assistant makes a version that adds parts to the page, the list of the turn has one line per added part, `<Kind> **<title of the part>** added at the end · Take it out`, then the line `Version N`. A part that is not last reads `added` with no place.

- A part is added when its id is on that version and not on the one before. A part that only changed is not: that version keeps the line of its change sentence.
- Version 1 has no such rows: it reads `Analysis made · Version 1`.
- The kind is `Table`, `Number` or `Chart` by what the part draws, and `Text` for a text.
- The same holds for a part added by choosing an option.
- A precise request to add is done at once, with no preview; the knowledge files of the Assistant say so as what a precise request is.
- There is no tag: the person asked in words.

## Acceptance

1. "Add a table of the tests pending most often" makes the next version with no preview, and the turn ends with the row of the part, with Take it out, and "Version N".
2. A turn that only changes a title keeps one line with its sentence and the version.
3. After a reload the rows are the same.

## Constraints

- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- The motion: there is none here

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
