# Validation 01 · Titration documents store

Feature: `analysis-plans` · Epic: `01-documents` · Ticket: `01-titration-documents-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). Docker Desktop with Linux containers.

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true Documents__Path=C:/Users/andyg/AppData/Local/Temp/titration-documents-validate dotnet watch run --project services/titration/Titration.Api -- --urls http://localhost:5192
# (what the `dev` script runs, on 5192 because another session's Titration holds 5192; `--urls` must come after `--`)
```

If `docker ps` already shows `titration-pg-validate` on 5487 and `titration-hfs-validate` on 5172, reuse them and skip the two `docker run` lines (do not remove them). Last command in the background. Ready when: `curl -s http://localhost:5192/health` answers 200 with `"documents":"ready"`.

## Preconditions

- Ports 5487, 5172 and 5192 free. The folder `C:/Users/andyg/AppData/Local/Temp/titration-documents-validate` does not exist or is empty.
- In the scratchpad: `policy.md` containing the line `Potassium is retested after 12 hours.`; `fake.exe` containing `MZ`; `big.bin` of 33 MB (`fsutil file createnew big.bin 34603008` in PowerShell).
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `D` means `http://localhost:5192/documents`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/titration check` then `pnpm --filter @titration/titration test` | `check` exits 0; `test` passes every test whose name contains `Document`. One failure is known and does not count: `ExecutionFailureTests.Lost_cleanup_acknowledgement...` in Transforms (calls `File.SetUnixFileMode`, Windows-only failure that predates this ticket). Any other failing test is a FAIL |
| 2 | `curl -s -i -X POST $D $H -F "file=@policy.md;type=text/markdown"` | `201`; JSON with `"id"`, `"name":"policy.md"`, `"mediaType":"text/markdown"`, `"sizeBytes":38`, `"analysisId":null`, `"createdBy":"andy"`, `"createdAt"` ending in `Z`. Note the id as `ID` |
| 3 | `curl -s $D/$ID $H` | 200 with the same JSON as step 2 |
| 4 | `curl -s -i $D/$ID/content $H` | 200, `Content-Type: text/markdown`, `Content-Disposition: inline; filename="policy.md"`, body `Potassium is retested after 12 hours.` |
| 5 | `curl -s -i $D/$ID -H "X-Organization-Id: other-org" -H "X-User-Id: andy" -H "X-User-Role: editor"` | 400 with `"code":"invalid_organization"` (an Organization not configured for development; the cross-Organization 404 is covered by the `Document` tests of step 1) |
| 6 | `curl -s -i -X POST $D $H -F "file=@fake.exe;type=application/x-msdownload"` | 415 with `"code":"unsupported-media-type"` |
| 7 | `curl -s -i -X POST $D $H -F "file=@big.bin;type=application/pdf"` | 413 with `"code":"document-too-large"` |
| 8 | `curl -s -i -X POST $D/$ID/link $H -H "Content-Type: application/json" -d '{"analysisId":"pending-by-weekday"}'` | 200 with `"analysisId":"pending-by-weekday"` |
| 9 | `curl -s http://localhost:5192/analyses/pending-by-weekday/documents $H` | `{"items":[...]}` with one item whose `id` is `ID` |
| 10 | `curl -s -i -X POST $D/$ID/link $H -H "Content-Type: application/json" -d '{"analysisId":"no-such-analysis"}'` | 404 with `"code":"analysis-not-found"` |
| 11 | `ls C:/Users/andyg/AppData/Local/Temp/titration-documents-validate` | Exactly one file, named with `ID` |
| 12 | Read the titration terminal output since step 2 | Lines with `ID` and `38` exist; no line contains `policy.md` or `Potassium` |
| 13 | Stop titration; start it again with the same command but without `Documents__Path`; `curl -s http://localhost:5192/health` then `curl -s -i -X POST $D $H -F "file=@policy.md;type=text/markdown"` | Health has `"documents":"unavailable"`; the POST is 503 with `"code":"documents-unavailable"` |
| 14 | `grep -n "documents" apphost/apphost.cs` and `grep -n -i "Documents__Path" services/titration/README.md apphost/README.md` | Each returns at least one line |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop titration
docker rm -f titration-pg-validate titration-hfs-validate
rm -rf C:/Users/andyg/AppData/Local/Temp/titration-documents-validate
```
