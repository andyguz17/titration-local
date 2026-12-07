# HFS native `$sql-run`: PostgreSQL dialect and what the Assistant reads

Slug: `hfs-native-sql-run` · Created: 2026-11-26 · Branch: `feat/hfs-native-sql-run` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/hfs-native-sql-run` · Slot: 2 · Issue: #460

## Request

"Vamos con el analyze de 460." Issue #460: move Titration to the HFS version whose `$sql-run` runs the SQL in the primary database (HeliosSoftware/hfs#2958), and make the changes Titration needs today so the Assistant explores data quickly and reads results without blind spots, sized for a small real database of 10,000 patients, about 20 million resources. The person added: build it now as if the HFS fix were already released, so it is ready when the release comes out (planned for 2026-11-29).

## Understanding

Titration stops assuming that HFS runs SQL in SQLite: HFS runs on PostgreSQL in every stack, Titration's own statements and its SQL check speak PostgreSQL, and the texts given to the Assistant say so. A calculation may take longer than the 30 seconds an interactive read gets, and making a view no longer removes a good view because its test read was slow. The Assistant sees a richer shape of each resource type (kinds, reference targets, closed-list values, ranges, extensions) from a sample spread across the sources, and a summary per column with every calculation result. The numbers on about 19 million resources are measured and written down, and the calculation limit is set from them.

## Scope

In:
- HFS on PostgreSQL under Aspire and in the HFS integration tests, as it already is in the Compose stack.
- Titration's own SQL to HFS valid on PostgreSQL; the SQL check of the code service done by PostgreSQL.
- A limit of their own for calculations; interactive reads stay at 30 s.
- Making a view keeps the view when its test read ran out of time.
- Resource shape: kinds, reference targets, closed-list values by FHIR's definition, date and number ranges, extensions by url; sample across HIE sources.
- A per-column summary of a calculation result, for the Assistant.
- The pin to the first HFS release that contains hfs#2958, and the measurement on the HFS Synthea corpus.
- One ADR for the dialect change; amendments to ADR 0037 point 5.

Out:
- Sampling in HFS, an analytic store, views HFS keeps built, research subagents, the review of what the model may see, tenant isolation in the HFS database: issue #461.
- The kept data profile and shape (`DataProfileKeeper` and its siblings): issue #450.
- Any page or web change: no control or copy of the product changes.
- Support for HFS on SQLite: after this feature Titration targets HFS on PostgreSQL only.
- A release of Titration: the feature ends at its pull request.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | One feature or two (the half that needs the new HFS, the half that does not)? | One feature, one pull request. | The person's choice. |
| 2 | Build before the HFS release exists? | Yes. Everything is implemented and validated against an HFS image built from HFS `main` (commit `93ca017e4` or later); the repository pin moves in the ticket `05-release-pin-and-measure/01-pin-hfs-release` once the release exists. | Ready on release day; CI stays green meanwhile because the repository still pins 0.2.10. |
| 3 | Which dataset for the 20 million measurement? | The HFS Synthea R4 corpus: 18,955,865 resources, 11,704 patients, public at `https://hfs-manual-test.s3.us-east-1.amazonaws.com/manifest.json` (Bulk Data manifest, 24 NDJSON files; `fhir2.tar.gz`, 3.6 GB, 35 GB unpacked). | It exists, it is public, the HFS team measured on it (hfs#1473), and it matches the person's sizing. |
| 4 | A calculation needs four minutes. What happens? | Calculations get their own configurable limit, much longer than 30 s. Interactive reads (sample rows, trying a SELECT, the test read of a new view, the catalog) keep 30 s. The default is 600 s until the measurement sets it. | The Assistant already waits and asks again; a bad statement must still end. HFS has only server-wide limits, so they are raised there and Titration cuts its interactive reads itself. |
| 5 | Which text elements show their values in the resource shape? | Only elements FHIR declares of type `code`. | Exact, and never lets a name or a city through. |
| 6 | Where do FHIR's definitions come from? | Bundled in Titration: a compact file generated from the official FHIR R4 definitions. HFS 0.2.10 holds no StructureDefinition (checked: `StructureDefinition?_summary=count` answers 0). | The rule of decision 5 needs them and HFS does not serve them. |

Givens, stated to the person and not objected:

- The SQL check is done by PostgreSQL itself in Titration's own database, preparing the statement against empty tables shaped like the views, never running it.
- A new view whose test read times out is kept and the answer says the read did not finish; only a view HFS rejects is removed.
- The shape sample stays 200 resources (`Analyses:ShapeSampleSize`), spread across the HIE sources that loaded the type.
- The per-column summary is computed over the whole stored result and is always answered.
- No migration of stored content: everything stored is wiped on deploy.
- Until the pin moves, Titration's own SQL must also run on HFS 0.2.10 (whose engine is SQLite), so it uses only constructs both accept (for example `cast(x as text)`).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apphost` | HFS on PostgreSQL, HFS limits | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/README.md` |
| `services/titration` | SQL to HFS, SQL check, calculation limit, view creation, resource shape, result summary | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` |
| `services/mcp` | Tool texts, summary in `titration_run_calculation`, generated client | `services/mcp/README.md` |
| `infra/compose` | HFS pin, limits, measurements | `infra/compose/README.md` |
| `docs/decisions` | New ADR, amendments | `.agents/skills/design-brief/SKILL.md`, ADR 0019, 0023, 0031, 0035, 0037 |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-postgresql-dialect` | HFS on PostgreSQL everywhere; Titration's SQL, its check and its texts speak PostgreSQL | 4 |
| `02-long-calculations-and-views` | A calculation may run past 30 s; a slow test read does not remove a view | 2 |
| `03-resource-shape` | A richer shape from a sample across sources | 3 |
| `04-calculation-summary` | A summary per column with every calculation result | 2 |
| `05-release-pin-and-measure` | The pin to the HFS release; the numbers on 19 million resources | 2 |

## Notes for the orchestrator of `/execute`

- **HFS image.** Before the validation phase build `hfs:local` from `HeliosSoftware/hfs` at `main` (must contain `93ca017e4`; clone outside the worktree, `docker build -t hfs:local .`), and start the stack with it: `Hfs__Image=hfs Hfs__ImageTag=local python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-native-sql-run up` (the apphost reads `Hfs:Image` and `Hfs:ImageTag`; `stack.py` passes the environment through). When the release exists, the pin of ticket 05/01 replaces the override.
- **Ticket 05/01 waits for the release.** `gh release list --repo HeliosSoftware/hfs` shows no tag after v0.2.10 on 2026-11-26. If none contains hfs#2958 when the loop reaches it, pause there (`state.js ... pause`) and tell the person; every other ticket is implemented and validated first.
- **`stack.py` shifts ports by editing eight files**, `apphost/apphost.cs` among them. Ticket 01/01 changes the HFS block of that file: run `stack.py hfs-native-sql-run preflight` after it and repair the shift in `stack.py` (local tooling) if it no longer applies.
- **The 19 million load takes hours.** Start it for ticket 05/02 in the background on the Compose stack as soon as epic 01 and ticket 02/01 are committed (project `titration-hfs-native-sql-run`, `WEB_PORT=5380`, seed output to `features/hfs-native-sql-run/seed.log`), so the measurement does not hold the other validations.
- ADR numbers: the last ADR on `origin/main` is 0037; another open feature may take 0038. Take the next free number at execution and at every merge of `main`.

## Design gaps recorded

None. No page, control or copy of the product changes.

## Open questions

None. The briefing does not end with open questions.
