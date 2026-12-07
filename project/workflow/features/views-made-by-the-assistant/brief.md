# The Assistant makes the views it needs

Slug: `views-made-by-the-assistant` · Created: 2026-11-25 · Branch: `feat/views-made-by-the-assistant` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant`

The branch starts from `docs/assistant-made-views` (pull request #435, ADR 0037 and pending row 270), not yet merged when the worktree was made. Merge `origin/main` once #435 is in.

## Request

"With this we can have the analyze of issues 430 and 432, which are closed by these decisions." Issue #430: FHIR data loaded into HFS on Aspire has no views, so the Assistant reports the Organization has no data. Issue #432: the Assistant discovers FHIR data through HFS and creates or reuses ViewDefinitions as it works.

## Understanding

Today the Assistant reads the hospital's data only through views somebody prepared; with data and no views it says there is no data. After this, the Assistant can ask titration what the data looks like (which kinds of records exist, how many, which fields are filled, which codes are common) without seeing a patient record, and it can save a view it is missing. A saved view belongs to the whole Organization and is usable in the same conversation. A local stack with data and no views answers a question instead of sending the person to Data sources.

## Scope

In:
- titration answers the shape of the Organization's data: resource types with counts, and per type the filled elements and the frequent coded values over a sample.
- One command in titration saves a ViewDefinition in HFS (first write of titration into HFS), under the rules of ADR 0037 point 6.
- A saved view is listed, usable by the code check and profiled without waiting for a timer.
- Three tools for the Assistant and its guidance on when they help.
- The copy of the Data segment when there are no views; READMEs.

Out:
- Saving SQL views (`Library` of type `sql-view`) or saved queries (issue #432 names them): what narrows data to a question lives in the calculation (ADR 0037 point 3).
- Removing a view, and showing on a page which views the Assistant made: designed with Explore (pending row 270).
- Taking the 34 generic views out of the hosted seed (ADR 0037 point 8), and loading them on Aspire (decision 1 below).
- Roles: titration checks no role on any write today; the door scopes to the Organization only.
- The disclosure check of ADR 0014 point 7; playbooks that make views on install.
- A flag (decision 2 below).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Does the local Aspire stack load the 34 generic views on start (issue #430's suggestion)? | No. It starts without views and the Assistant makes what it needs; the hosted deploy keeps loading them | The new path is exercised every day in development |
| 2 | Is this behind a flag? | No flag | Pre-MVP, no relevant data anywhere; a flag only adds noise |
| 3 | Are the views shared? | Yes, any conversation of the Organization finds and reuses them | Reuse is what makes the next question faster (ADR 0037 point 2) |
| 4 | What may a view the Assistant makes contain? | Everything a ViewDefinition can; it is about structure, never about a question | Otherwise hundreds of question-shaped views (ADR 0037 point 3) |
| 5 | What does the Assistant see of the data before making a view? | Counts per resource type, filled elements, frequent coded values; no resource | It must not guess, and data must not fill its context (ADR 0037 point 5) |
| 6 | Does a person approve the view first? | No, the Assistant makes it | No Plan by default (ADR 0035); ADR 0037 point 1 |
| 7 | Are these views profiled with the rest? | Yes | Few views by decision 4; a profile frozen at creation goes stale |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | Shape queries, the create-view command, the HFS write, forgetting the kept catalog, profiling one view | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` ("HFS", "The views seam", "Contract"), `Titration.Infrastructure/Hfs/`, `Titration.Application/Analyses/GetDataProfile/`, `Titration.Application/Analyses/WriteCalculation/` |
| `services/mcp` | Three thin tools | `services/mcp/README.md` ("Tools"), `services/mcp/Titration/ViewTools.cs`, `services/mcp/Titration/PageAnalysisTools.cs` |
| `services/assistant` | Guidance on the new tools | `services/assistant/.agent/skills/product/tool-choice/SKILL.md`, `services/assistant/.agent/skills/product/analysis-page/SKILL.md` |
| `apps/web` | Copy of the Data segment with no views | `.agents/skills/ui/SKILL.md`, `apps/web/src/pages/analyses/views.ts` |
| `packages/fhir-load` | README port (issue #430) | `packages/fhir-load/README.md` |

## Contracts added

- `GET /analyses/data/shape` (`GetDataShape`): `{ items: [{ resourceType, count }] }`, only types that hold at least one resource, ordered by `resourceType`.
- `GET /analyses/data/shape/{resourceType}` (`GetResourceShape`): `{ resourceType, count, sampled, elements: [{ path, filled }], codedValues: [{ path, values: [{ system, code, display, count }] }] }`; 404 `resource-type-not-found` for a type that holds no resource.
- `POST /analyses/views` (`CreateView`) with `{ definition }`: 201 with the view as `GET /analyses/views` lists it; 422 with `problems` whose `code` is `invalid-definition`, `name-taken`, `no-data` or `not-answerable`.
- Tools `titration_get_data_shape`, `titration_get_resource_shape`, `titration_create_view`.
- Options `Analyses:ShapeSampleSize` (200) and `Analyses:ShapeValuesPerElement` (20).

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-data-shape` | The Assistant can learn what the data looks like without seeing a record | 3 |
| `02-view-door` | One command saves a view and it is usable at once | 3 |
| `03-end-to-end` | With data and no views the Assistant answers; copy and READMEs tell the truth | 3 |

## Design gaps recorded

Row 271 of `docs/design/05-pending.md` (added by ticket `03-end-to-end/02-no-views-copy`): the Data segment with no views is not drawn; the built copy is "No views yet."

## Follow-ups to open with the pull request

Removing a view and showing who made it (Explore, row 270); taking the generic views out of the seed (ADR 0037 point 8); playbooks making views on install; measuring a made view against its generic one on hosted data. The pull request closes #430 and #432.

## Open questions

None. The briefing does not end with open questions.
