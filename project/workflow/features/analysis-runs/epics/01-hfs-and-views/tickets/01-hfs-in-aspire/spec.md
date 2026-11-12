# Ticket 01 · HFS in Aspire

Feature: `analysis-runs` · Epic: `01-hfs-and-views` · Size: M · Depends on: none

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (Contracts and data)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 1, 2, 7 and the Contract section
- `AGENTS.md` (rules 1, 2, 11, 12, 13, 14)
- `.agents/skills/aspire-apphost/SKILL.md`, `.agents/skills/backend/SKILL.md`
- `apphost/apphost.cs`, `apphost/README.md`
- `F:/Helios/hfs/README.md` (the `HFS_*` environment variables, the Docker image, the health endpoint) and `F:/Helios/hfs/Dockerfile`
- `services/titration/Titration.Application/Health/GetHealthHandler.cs`, `services/titration/Titration.Infrastructure/Database/ProductDatabaseOptions.cs` (how typed options and the health field are done today)
- `docs/decisions/0014-titration-service.md` item 3 (amended by ADR 0019 in epic 02; this ticket does not wait for it)

## Requirement

HFS is a resource of the stack and the service knows where it is:

- `apphost/apphost.cs` adds a container resource named `hfs` from the HFS image (`ghcr.io/heliossoftware/hfs`, pinned to the tag that matches the local `F:/Helios/hfs` version; the image reference is a parameter so a locally built image can be used), host port **5170** fixed, `HFS_SERVER_HOST` bound to all interfaces, the SQLite backend with its database file in a Docker volume `titration-hfs-data`, auth off, and a health check on `/health`. `titration` references it (so `Hfs__BaseUrl` is injected) and waits for it. One row in `apphost/README.md`, including that Docker is needed and how to build the image locally from `F:/Helios/hfs` when the registry cannot be pulled (`docker build -t hfs:local F:/Helios/hfs`).
- `services/titration` gains typed options `Hfs` (`BaseUrl`, `TimeoutSeconds` default 35, which is HFS's statement timeout plus a margin) validated at start-up: a missing `BaseUrl` means HFS is not configured and every HFS-backed read answers 503 `hfs_unavailable`; the service still starts.
- `GET /health` adds `"hfs": "ready" | "unavailable"`, probed with `GET {BaseUrl}/health` the way `database` is probed (cached for a few seconds, never blocking the request for long). `status` stays `ok` either way.
- `services/titration/README.md` gains a section "HFS": what HFS is to the service (a private dependency, reached only through the service), the options, the health field, and one exact `docker run` command that starts HFS standalone with no persistence for local validation, parameterised only by container name and host port. That command must work as written.
- Logging: one structured line when HFS changes between ready and unavailable, with no URL secrets (there are none).

## Acceptance

1. Given the service started with `Hfs__BaseUrl` pointing at a running HFS, when `GET /health` is read, then it answers 200 with `"hfs":"ready"`.
2. Given HFS stopped, when `GET /health` is read within 15 seconds, then `"hfs":"unavailable"` and `"status":"ok"`; after HFS starts again, `"hfs":"ready"` within 15 seconds.
3. Given no `Hfs__BaseUrl`, when the service starts, then it starts and `/health` reads `"hfs":"unavailable"`.
4. Given the README's standalone command, when it is run as written with a container name and a host port, then `curl http://localhost:<port>/health` answers 200 with `"service":"hfs"`.
5. Given `apphost/apphost.cs`, then it declares the `hfs` container with port 5170, the volume, the health check and `titration` referencing and waiting for it; `apphost/README.md` has the row.

## Constraints

- Rule 14: fixed port, health check, README row in the same change. No other port is taken; 5170 is documented as HFS's.
- Typed options, no literal URL in code (rule 11). The service never exposes HFS to the web; no proxy route.
- Vocabulary: Organization, never tenant, in every message or doc of this repo; HFS's own header name `X-Tenant-ID` is quoted only where the adapter sets it (ticket 03).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any call to HFS beyond the health probe (ticket 03).
- Loading data (ticket 02).
- Authentication, tokens, tenants provisioning.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: health with HFS ready, unavailable and not configured (a fake probe), options validation.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `aspire run` reaches Running for `hfs` and `titration` (report the observation; if Aspire cannot be run on the machine, say so in the report).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
