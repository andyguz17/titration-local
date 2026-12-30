# Ticket 01 · The page is checked before it is written

Feature: `external-agents-connector` · Epic: `03-analyses` · Size: L · Depends on: `01-door/01-service-and-door`

## Read first

- `AGENTS.md` (rules 2, 11, 12, 14) and `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md`
- `docs/decisions/0042-page-check-on-the-server-and-pages-drawn-freely.md` and `docs/decisions/0053-one-door-for-external-agents.md`, point 5
- `docs/modules/14-external-agents/connector-analyses/brief.md`: `create_analysis`, "What does not depend on reading"
- `services/assistant/src/page-renderer/` whole (the port `page-renderer.ts`, `infrastructure/*`, their specs) and `services/assistant/README.md`, "Page check" and "Picture of the page"
- `services/assistant/src/conversation/infrastructure/page-check.ts`: how the Assistant reads a check's result (what fails, what is a warning, how the picture is attached)
- `apps/web/src/page-check/` and `apps/web/src/pages/conversation/checkAnalysisPage.ts`: the shape of the check's result
- `services/connector/guides/page.md`, "What the check reports": the words the agent is taught
- `apphost/apphost.cs`, the `page-renderer` container

## Requirement

The connector can render and check a page that is not written yet, with the calculations the analysis already has, and say what is wrong in the door's words.

1. **A renderer client of its own.** Copy the Assistant's page renderer client (the check path only: no PDF export, no offers or previews) into `services/connector/src/page-check/`, adapted to the connector's configuration (`CONNECTOR_PAGE_RENDERER_URL`, the web and Titration addresses) and to `Caller` in place of the turn's identity. Keep the request routing exactly as strict: the check page gets the web's files, and the two calculation result routes of the analysis checked, asked of Titration as the caller; everything else is aborted. Keep the slots (2 checks at a time here), the deadlines, the reuse of a check page per slot and the picture. Its tests come with it.
2. **The use case `CheckPage`**: input `{caller, analysisId, revision, source, calculations: string[], picture: boolean}`; output
   - `{outcome: "passed", warnings, picture?}`
   - `{outcome: "failed", problems, warnings, picture?}`
   - `{outcome: "not_checked", reason}` (renderer not configured, unreachable, all slots busy for 60 s, the page hung).
   `problems` and `warnings` are the door's `DoorProblem {where, why, fix}`: `where` is a part's id or "the page" with the line when there is one, `why` is the check's own sentence, and `fix` is one line per kind of problem, with the same words as the table in `guides/page.md` (a field that is not returned lists the fields the calculation does return). `picture` is `{tiles: Uint8Array[], width, cut}`.
3. **A second renderer container** under Aspire, started only with the connector: the same Dockerfile and runtime arguments as `page-renderer`, named `connector-page-renderer`, on host port 3002, and `CONNECTOR_PAGE_RENDERER_URL` set from it. Row in `apphost/README.md`. The Assistant's own renderer is not touched.
4. **`/health`** reports `renderer` as `available` or `unavailable` when configured, as the Assistant does.
5. **A pinned copy.** `playwright-core` at the lockfile's version, with a test like `page-renderer-image.spec.ts` for the connector's manifest. A test `renderer-copy.spec.ts` holds the SHA-256 of each Assistant file the copy was made from and fails when one changes, saying which file of the connector to review.
6. **Logs:** one `connector.page_check` line per check: `keyId`, `organizationId`, `correlationId`, `analysisId`, `revision`, `outcome`, `durationMs`, the count of problems by kind, the number of picture tiles. Never the source, rows or the picture.

## Acceptance

1. With a fake renderer that answers a passing check, `CheckPage` answers `passed`.
2. A check result with `field-not-returned` answers `failed` with one problem whose `where` is that part's id and whose `fix` names the fields the calculation returns.
3. A check result with only `no-rows` answers `passed` with one warning.
4. With no renderer configured `CheckPage` answers `not_checked` and names why; nothing throws.
5. The request router aborts a request for another analysis's results, for `/api/assistant/…` and for another origin.
6. The copy test fails when a byte of a copied-from file changes.

## Constraints

- Nothing under `services/assistant`, `services/titration`, `services/mcp`, `apps/web` changes. If the check cannot work without such a change, report BLOCKED with the exact reason.
- No tool of the door in this ticket; `CheckPage` is exported for ticket `03-analyses/02-create-and-change`.
- The picture is data: never logged, never stored.

## Out of scope

- Compose (epic 06). The tools that call the check.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/connector check` and `pnpm --filter @titration/connector test` are green; the AppHost still builds.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
