# HFS 0.2.8 and a view that cannot be read

Slug: `hfs-upgrade-and-view-failures` · Created: 2026-11-11 · Branch: `feat/hfs-upgrade-and-view-failures` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/hfs-upgrade-and-view-failures`

## Request

`gh issues: 98, 82`

- #98: Upgrade HFS from 0.2.5 to the latest release and retire the `test_catalog` send-out workaround (b1d16f1) if the Postgres runner is fixed.
- #82: ListViews answers `hfs_unavailable` for the whole list when one view's count fails with a 5xx.

## Understanding

The stack moves to HFS 0.2.8, the latest release, and the send-out column of `test_catalog` goes back to the expression it had before the v0.1.5 workaround, because 0.2.8 runs it on PostgreSQL. Separately, one view that cannot be read no longer hides every view: it keeps its place in every list, marked "Not available right now", it cannot be picked for a new analysis, and the Assistant sees the same state and neither reads it nor invents its data. The whole list is unavailable only when the FHIR server itself does not answer. The seed also starts checking that every view answers, so a broken view fails the seed by name instead of a green deploy.

## Scope

In:
- The HFS pin is 0.2.8 everywhere it is pinned, and the docs that name the pinned version agree.
- `test_catalog.is_send_out` uses `iif(extension.where(url = '…/send-out').valueBoolean, 'Yes', 'No')` again, in the package and in the committed seed Bundle.
- The seed asks every view for its row count after the load and fails naming the first view that does not answer 200.
- `GET /analyses/views` and `GET /analyses/{id}/views` return every catalog view; one that cannot be read carries `available: false` and no row count. 503 only when HFS is not ready or the catalog itself cannot be listed.
- `GET /analyses/views/profile` keeps profiling the other views when one view fails as unavailable.
- The Data segment, the view's detail and New analysis › Start from the data show the view as the artboards `Workbook-Editor-Data-Unavailable`, `Workbook-Editor-Data-Unavailable-Selected` and `Create-Data-Unavailable` draw it.
- The Assistant's view tools hand over the state, and its instructions forbid reading, planning on or inventing data for such a view.

Out:
- A release. A feature never includes or forces one (owner's rule, 2026-11-11); the pull request closes #98 and #82 and the release is a later, separate step.
- Opening the profile of, creating an analysis from, or running an analysis that reads a view that is not available: these still fail for that view, which is the correct answer.
- The "Ask about it" button the artboards draw in a view's detail: the application has no such button today, and this feature does not add it.
- The note under the Data list that the artboards draw ("The views this analysis reads…"): the application renders no such note today; none is added.
- The `HFS_BULK_SUBMIT_OUTPUT_DIR` comment in `infra/compose/compose.yaml` (it records an observation on 0.2.5 that was not re-tested), the fake version strings in the Health tests, and the dated research notes in `docs/modules/05-sources/new-source-s3/brief.md`.
- A CI job that starts the Compose stack. The seed check runs at deploy time and locally.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What does the person see when a view cannot be read? | The view stays in the list with a state "not available right now". | Honest: the person sees it exists and that the problem is that view's. Needed a drawing and one contract field. |
| 2 | Which failures show that state? | All four (HFS internal error, rejected query, timeout, view not found by HFS) show the same state; the reason goes to the log only. | One rule: a view of the catalog always appears. Today three of them drop the view silently and one hides the whole list. |
| 3 | Is the all-views profile fixed here too? | Yes. | Correction made during the briefing: the web profiles one view at a time and was never affected; the all-views profile is what the Assistant reads before it plans, and without this it could not honour decision 5. |
| 4 | Can a view that is not available be picked in Start from the data? | No: listed, marked, not selectable; unpicked if it was picked and becomes unavailable. | Creating an analysis from it fails on the server; the person must not reach that error. |
| 5 | What does the Assistant do? | It sees the state and never lies: it does not read the view, plan on it or invent its data; it says in plain words that the view is not available right now; it offers another view only when one really answers the question, otherwise it says so and stops. | Owner: "no debería mentir… no debería intentar acceder o inventar nada… debería ser inteligente con esto". |
| 6 | When is HFS 0.2.8 tested against PostgreSQL? | During the analysis, by the analyst, on throwaway containers. Result below. | Tickets with one path instead of two. |
| 7 | Is a release part of the feature? | No, never. | Owner's rule. |
| 8 | How is the row drawn? | Option B: a warning mark in the row's lead and the line "Not available right now" in place of what the view holds and its size. Option A (a "Not available" tag beside the description) was dropped. | Owner's choice on the proposal canvas. |
| 9 | Fold into the Analysis canvas? | Yes, as three new artboards; no existing artboard changes. | Explicit confirmation of the list (refine-canvas). |

Decided by the analyst from the repository (no question needed):

- Target version is 0.2.8 (released 2026-11-09), not the 0.2.7 the issue names.
- Contract: the `View` schema gains `available` (boolean, required); `rowCount` becomes nullable and is null exactly when `available` is false. Returning 0 would be a lie. The only consumers are `apps/web` and `services/mcp`, both generated from `services/titration/openapi/titration.json` (ADR 0015).
- The data-profile contract does not change: a view that could not be profiled already carries `problem`.
- The rule also covers the column discovery of a `sql-view` Library inside the data source: a per-view failure there marks that view, it does not fail the catalog.
- The copy is "Not available right now", the singular of the existing "Views are not available right now."

### Probe of 2026-11-11 (HFS on PostgreSQL 17.11, `$sql-run`, three ActivityDefinitions: extension true, false, absent)

| Column expression | HFS 0.2.5 | HFS 0.2.8 |
|---|---|---|
| `iif(extension.where(url = …).valueBoolean = true, 'Yes', 'No')` (the workaround) | 200 | 200 |
| `iif(extension.where(url = …).valueBoolean, 'Yes', 'No')` (the original) | 500 | 200: Yes, No, No |
| `iif(extension(…).valueBoolean, 'Yes', 'No')` | 500 | 200: Yes, No, No |
| `extension(…).valueBoolean` | 200 | 200 |

0.2.5 reproduced the incident, so the probe measures the defect. On 0.2.5 a plain `extension()` did not fail; the defect was `iif` over the extension's boolean.

### How a view is made to fail on the feature's stack (HFS 0.2.8, SQLite)

HFS accepts a ViewDefinition whose column path is `nope()` (201) and answers 500 to every `$sql-run` over it, the same answer as the incident. Validation files publish `broken_view` that way on the slot's HFS and delete it in Teardown.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `infra/compose`, `apphost` | HFS pin; seed check | `.agents/skills/aspire-apphost/SKILL.md`, `infra/compose/README.md` |
| `packages/fhir-load` | The send-out expression and the generated Bundle | `packages/fhir-load/README.md` |
| `services/titration` | Views list, data profile, contract | `.agents/skills/backend/SKILL.md`, `docs/decisions/0015-openapi-contract-titration-web.md`, `services/titration/README.md` |
| `apps/web` | Data segment, view detail, Start from the data | `.agents/skills/ui/SKILL.md`, `docs/design/modules/02-analysis/brief.md` (walkthrough points 2 and 6, States, Decision log v14) |
| `services/mcp`, `services/assistant` | View tools and the Assistant's instructions | `.agents/skills/backend/SKILL.md`, `services/assistant/.agent/agents/assistant.md` |
| `docs/design` | Canvas v31, brief v14 (done by the analyst, commit `5e158489`) | `.agents/skills/refine-canvas/SKILL.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-hfs-upgrade` | The stack runs HFS 0.2.8, `test_catalog` uses the original expression, the seed checks every view | 3 |
| `02-views-survive-a-broken-view` | The views list and the all-views profile answer with every view when one cannot be read | 2 |
| `03-web-view-not-available` | The Data segment, the view's detail and Start from the data show the view as drawn | 2 |
| `04-assistant-view-not-available` | The Assistant sees the state and does not read, plan on or invent the view | 2 |

## Design gaps recorded

None. The undrawn state was decided on the proposal canvas "Analysis · proposal 2026-11-11 · a view that cannot be read" (deleted after the fold) and is in the Analysis canvas v31, `docs/design/modules/02-analysis/brief.md` v14 and `docs/design/03-artifacts.md`, first commit of the branch.

Notes for the pull request:

- Canvas v30 and brief v13 belong to `feat/analysis-row-windows` (three `Rows-*` artboards), not merged when this was written. Whichever branch merges second regenerates the Analysis artboards after merging `main` and keeps both rows.
- The pull request moves the #98 line of `ROADMAP.md` to Shipped and carries `Closes #98` and `Closes #82`.

## Open questions

None. The briefing does not end with open questions.
