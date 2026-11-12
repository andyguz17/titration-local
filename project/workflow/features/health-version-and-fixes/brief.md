# Aggregate health, version under the brand, add block from the list, origin-less Conversations

Slug: `health-version-and-fixes` · Created: 2026-11-09 · Branch: `feat/health-version-and-fixes` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes`

## Request

"github issues: 29, 126 y 42" (GitHub issues 29, 126 and 42):

- #29 "web: Assistant crashes when a Conversation has no origin": opening All conversations crashes the whole web app when the Assistant service returns a Conversation whose `origin` is null (rows stored before migration `0003_conversation_title_origin.sql`). Expected: one Conversation with missing data never takes the page down.
- #126 "Add /health and version info": "Add the version of the app under the name of the product in the upper left menu. Also, add a /health api endpoint similar to https://hfs.heliossoftware.com/health".
- #42 "No way to add a block by hand from the block list": the only entry is "Add block after" in the head of an already selected block; expected an Add block action in the Blocks list that opens the same kind choice, also when the analysis is empty.

## Understanding

Three independent fixes that ship in one pull request and close the three issues. The hosted site answers `GET /health` with one JSON that names every service of the stack, its availability and its version, in the shape HFS uses, so a future status page can read it. The sidebar shows the running version under "Titration" the way HFS shows "hfs v0.2.8" under its name; outside a release it reads "dev". The Blocks list of an analysis ends with an "Add block" button that offers the five block types and appends after the last block. Conversations without an origin are removed by a migration of the Assistant service and the list tolerates a missing origin so a bad row can never take the page down.

## Scope

In:
- `GET /health` of the titration service is the aggregate: `status`, `service`, `version`, `uptime_seconds`, `started_at`, `timestamp`, `services` (one entry per service with `status` and `version`) and `runs`.
- The public `/health` of the web (Caddy, and the dev server) answers that aggregate.
- Every service of the repo (titration, ingest, mcp, assistant) reports `version`, `uptime_seconds`, `started_at` and `timestamp` in its own `/health`; the version comes from the release tag through the image, `dev` otherwise.
- The sidebar brand shows the version as a quiet second line under "Titration"; the user menu footer stops repeating it.
- The Blocks list ends with "Add block", which opens the five types and appends after the last block.
- A migration deletes Conversations without origin (and their turns); the column becomes mandatory; the web guards the one read that crashed.
- The Shell and Analysis briefs, the pending row 59 and the affected artboards record the two design decisions.

Out:
- A general error boundary in the web (not asked; the guard and the migration remove the only known crash).
- The git commit in the local version (`dev` is enough locally; the commit already travels as the image's `REVISION` label).
- "Ask to add" at the foot of the Blocks list (Andy: redundant; the Assistant is the place to ask); the per-block "Ask to add" in the block head is untouched.
- A status page in the UI that reads the aggregate (idea kept for later; this feature only produces the endpoint).
- Any change to the `/health` of HFS, HIE or CDS (they are only probed).
- Backfilling an origin for legacy Conversations (Andy: delete them; the sandbox is recreated on every release).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Where does the version go: under the brand (issue) or in the user menu (Shell brief)? | Under the brand as a quiet second line, like HFS ("hfs v0.2.8" under the product name); the organization stays below; the user menu footer keeps only "Helios FHIR Server". Shell brief and pending row 59 are updated. | Andy: "debe seguir la idea que tiene hfs hoy". One place per thing. |
| 2 | What answers the public `/health`? | The web forwards `/health` to titration, whose `/health` becomes an aggregate of every service in the HFS shape plus a `services` map. Each service also gains `version`, `uptime_seconds`, `started_at`, `timestamp`. HTTP 200 always; `status` is `ok` or `degraded`. | Andy: one endpoint that returns every service, so the UI (or a later status page) decides what to use. |
| 3 | What to do with Conversations without origin? | They exist only in local databases older than migration 0003 (the service requires an origin on create; the sandbox is reseeded on each release). A migration deletes them and makes the column mandatory; the web keeps a one-line guard with a test. | Andy: "lo más correcto es que cuando existan ese tipo de records, sean eliminados o limpiados". |
| 4 | Foot of the Blocks list: "Add block" and "Ask to add" (artboard) or only "Add block"? | Only "Add block", opening the same five-type choice as "Add block after", appending after the last block. The artboard and the Analysis brief are updated. | Andy: "Ask to add" at the foot is redundant and overkill; adding with the Assistant happens in the Assistant. |
| 5 | What version is shown outside a release? | `dev`, in the sidebar and in every `/health`. The web's `package.json` goes to `0.0.0` like the other workspaces; nothing reads a version from a file. | Andy: "no necesitamos versionamiento en local… local basta con decir que es dev". RELEASING.md: the tag is the only source. |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/assistant` | Migration that removes origin-less Conversations; `/health` gains version and uptime fields | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, `services/assistant/migrations/`, `services/assistant/src/health/`, `services/assistant/src/conversation/conversation.ts`, `docs/decisions/0018-assistant-contract.md` |
| `services/titration` | `/health` becomes the aggregate with version and uptime | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` (Endpoints, HFS, Documents, Runs), `services/titration/Titration.Application/Health/`, `services/titration/Titration.Api/Health/HealthEndpoint.cs`, `services/titration/Titration.Tests/Health/` |
| `services/ingest`, `services/mcp` | Their `/health` gains version and uptime fields | `services/ingest/Ingest.Api/Host/HostDiagnostics.cs`, `services/mcp/Program.cs` |
| `apphost`, `infra/compose`, Dockerfiles | The version reaches each service at runtime; titration receives the URL of every service it probes; the web's compose healthcheck moves off `/health` | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/apphost.cs`, `infra/compose/compose.yaml`, `services/*/Dockerfile`, `apps/web/Dockerfile`, `.github/workflows/release.yml`, `RELEASING.md`, `docs/decisions/0023-ci-release-and-compose-stack.md` |
| `apps/web` | Version under the brand, user menu footer, `/health` dev proxy, Caddy route, Add block at the foot of the Blocks list, origin guard | `.agents/skills/ui/SKILL.md`, `apps/web/README.md`, `apps/web/src/shell/AppSidebar.tsx`, `apps/web/src/shell/UserMenu.tsx`, `apps/web/src/stores/session.ts`, `apps/web/src/app.config.ts`, `apps/web/vite.config.ts`, `apps/web/Caddyfile`, `apps/web/src/pages/analyses/BlockList.tsx`, `apps/web/src/pages/analyses/BlockActionsMenu.tsx`, `apps/web/src/shell/AllConversations.tsx` |
| `packages/ui` | A `BrandVersion` line next to `BrandOrganization` | `packages/ui/src/components/sidebar/brand.tsx`, `docs/design/01-design-system.md` §4.1 |
| `docs/design` | Shell brief points 1 and 9, Analysis brief point 4, pending row 59, artboards `shell/build_shell.py` and `analysis/build_analysis.py` | `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/modules/00-shell/brief.md`, `docs/design/modules/02-analysis/brief.md`, `docs/design/05-pending.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-conversation-origin` | A database with origin-less Conversations no longer takes the web down: the migration removes them and the list always renders | 2 |
| `02-add-block` | The Blocks list ends with "Add block", which offers the five types and appends after the last block | 2 |
| `03-service-health` | `GET /health` of titration returns the aggregate in the HFS shape with every service; the public URL forwards to it | 4 |
| `04-brand-version` | "dev" locally and "v0.1.8" on the sandbox under "Titration"; the user menu no longer repeats the version | 2 |

## Design gaps recorded

None. Both design changes were decided in the briefing and are folded into the briefs and artboards by tickets `02-add-block/02-analysis-brief-and-artboard` and `04-brand-version/02-shell-brief-and-artboard`.

## Notes for /execute

- The pull request closes #29, #42 and #126 (one `Closes #N` line each, AGENTS.md rule 16).
- ROADMAP.md: once the committer has opened the pull request and its number is known, the orchestrator moves the `#42` line ("Hand-add a block from the block list") out of Next › 0 into Shipped › Analysis with the date and the pull request number (the `#43` half of that line stays in Next), adds one Shipped line under Shell for the aggregate `/health` and the version under the brand (#126, #29), updates the "Last updated" line, and the committer commits it as `docs(roadmap): …` on the branch.
- `.claude/workflow/stack.py` `healthy()` already accepts both shapes of titration's `/health` (the flat `"database":"unavailable"` and the aggregate `"database":{"status":"unavailable"}`), patched by the analyst on 2026-11-09.

## Open questions

None. The briefing does not end with open questions.
