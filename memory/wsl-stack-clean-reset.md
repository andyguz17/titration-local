---
name: wsl-stack-clean-reset
description: "2026-11-04 WSL stack reset: stale worktree stack hogged fixed ports; postgres volume password lived only in the Windows store 4c58; full clean recipe and what file-guard blocks"
metadata:
  node_type: memory
  type: project
  originSessionId: 345db2c2-cb54-41e3-95cb-fc29890855c5
  modified: 2026-11-05T05:17:13.113Z
---

2026-11-04 (night): `aspire start -- --Assistant:Enabled=true` on main showed most resources broken. Two causes, both environmental, no config missing:

1. An orphaned `aspire run` from `.claude/worktrees/plan-feedback` (its Claude session was gone, processes hung off /init) still held every fixed port (5432, 5174, 3000, 5160-5163, 5170-5171, 6006, 1433, 8792). The new stack's proxies all failed with `bind: address already in use`; python-runtime-package published against the OLD registry on 8792 and failed, so python-runtime-setup, titration and ingest went FailedToStart.
2. After stopping both stacks, postgres stayed "Running (Unhealthy)": `password authentication failed for user "postgres"`. The volume `titration-postgres-data` (created 2026-10-28 from Windows) only opened with the password in the Windows store `apphost-4c58c070…` (`/mnt/c/Users/andyg/AppData/Roaming/Microsoft/UserSecrets/`); none of the three WSL stores (`~/.microsoft/usersecrets/apphost-*`) matched. The user-secrets id of the file-based apphost differs per checkout (main vs worktree), so each checkout gets its own generated password.

Andy chose a full reset instead of copying passwords. Done by me: `aspire stop` of both stacks, `docker compose -p python-runtime down -v` (aspire stop does NOT stop the python-runtime compose project, state in `~/.local/share/Titration/python-runtime`), removal of every `titration-*` volume, Aspire networks, and `docker volume prune -f` (2,161 dangling anonymous volumes, 174.6 GB reclaimed). Left for Andy with `!` because file-guard blocks deletes outside the repo: the three WSL user-secrets stores, `~/.local/share/dotnet/runfile/apphost-*`, `~/.local/share/Titration`.

Follow-ups the same night: the web came up blank because `packages/ui/dist` was older than the web's imports (the `ui` apphost resource only runs Storybook, nothing rebuilds the library; `pnpm --filter ./packages/ui build` fixes it, Andy wants it automatic, no issue opened). Doug's TPAD v3 (public S3 bucket, same URLs as `infra/compose/seed/load.sh`) was loaded into the Aspire HFS in 46 min (2,770 s, 24 files, 1,511,579 resources, 3,045 patients, SQLite ~6 GB) after creating `/app/data/submit` as root inside the running HFS container: the apphost lacks `HFS_BULK_SUBMIT_OUTPUT_DIR` (issue #107, Andy wants no repo change from me). Home's data line still says "Could not load the data line": it needs a started Source with a receipt (`no_source_receipt`), independent of HFS data. After the load HFS reindexes the search index for ~24 min (job finished 01:15). Then, with HFS idle on SQLite, `select count(*) from lab_results` (656,168 rows) takes 23 s through `$sql-run`, and the Assistant's data profile (`GET /analyses/views/profile`, count + per-column sum/count distinct) answers 503 `hfs_unavailable` at the 30 s `$sql-run` limit (`HFS_SOF_SQLQUERY_TIMEOUT_SECS`, default 30; titration `Hfs:TimeoutSeconds` 35, max 300). So on this box the v3 dataset makes `titration_get_data_profile` time out every time; the Assistant then refuses to plan. Options discussed, none applied: raise both timeouts locally, bound the profile (sample/period), or use Doug's v2 (412 patients) locally.

**Why:** a fresh DB then needs fhir-load + one full run again (see [[local-delivery-workflow]]).
**How to apply:** before diagnosing a "broken" stack, check `ss -ltnp | grep dcp` and `ps -eo pid,etime,cmd | grep 'aspire run'` for a stale stack first; `aspire stop --apphost <path>` stops it even without its session. Stacks run from a worktree persist data in the shared `titration-postgres-data` volume with that worktree's own password, so a later main run cannot open it: use the per-stack volume from [[parallel-stacks-temp-ports]] or reset. Never print the API key: old `aspire run` command lines carry it in `ps`.
