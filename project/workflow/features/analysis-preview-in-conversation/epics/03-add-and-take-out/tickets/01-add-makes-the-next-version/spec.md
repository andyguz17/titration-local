# Ticket 01 · Adding a preview makes the next version

Feature: `analysis-preview-in-conversation` · Epic: `03-add-and-take-out` · Size: L · Depends on: `01-what-you-did-and-what-changed/02-kept-with-the-conversation`, `02-preview-in-the-answer/01-offer-a-part`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/analysis-add-from-preview/brief.md`, "Contracts and data"
- `services/titration/Titration.Application/Analyses/WritePage/`, `SettleOfferedCalculations/`; `services/titration/Titration.Domain/Analyses/Pages/` (`PageAnalysisWrite.cs`, `PageBlock.cs`, `VersionChange.cs`); `services/titration/Titration.Api`, the routes of analyses
- The ADR of ticket `02-preview-in-the-answer/01-offer-a-part`; `docs/decisions/0041*` and `0042*`

## Requirement

`AddPreviewToAnalysis`: `POST /conversations/{id}/turns/{turnId}/previews/{previewId}/add` in the Assistant service. The product does it; no model takes part.

- Titration gets one command, `AddPartToAnalysis`, that does all of it or nothing: on the **latest** version, the calculations of the preview become calculations of the analysis and the part goes at the end of the page, as exactly one new version.
- The sentence of the version is written by the product: `Added the table <name>`, with `chart` or `number` by its kind, cut to the limit of a change sentence.
- If the page already uses the id of the part, or the analysis a name of its calculations with other SQL, the part gets a free one and still draws.
- The version marks the part as new, as any version does.
- The preview becomes `added`, with its version and the id the part got, and the action `added` is recorded with the changes "part added" and the version.
- Pressed twice, or sent twice, it makes one version: the second answers the first result. A discarded preview answers 409.
- If the page no longer draws with the part in it, or anything fails, there is no new version, the preview stays `waiting` and the answer says what failed.
- Two adds at the same time on one analysis make two versions, each with its part.

## Acceptance

1. The route answers 200 with the version; the versions of the analysis go from N to N+1.
2. The new version has every part of the latest one, in order, and the new part last.
3. The same request again answers 200 with the same version and makes none.
4. A discarded preview answers 409; one that does not exist, or of another Organization, 404.
5. A failure leaves the list of versions and the preview as they were.
6. `GET /conversations/{id}` shows the preview as `added` with its version, and the action.

## Constraints

- Titration owns the page and its versions, the Assistant service owns the conversation; neither writes the store of the other.
- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- The web
- Choosing another place than the end

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- The build and the tests of `services/titration` are green, with the commands of its README; `services/titration/openapi/titration.json` and its consumers are regenerated when a route changes.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
