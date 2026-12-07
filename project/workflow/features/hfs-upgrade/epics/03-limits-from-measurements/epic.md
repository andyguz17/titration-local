# Epic 03 · Limits from measurements

Feature: `hfs-upgrade` · Status: see `state.json`

## Goal

The Compose stack stops giving HFS five minutes for everything. Its four raised HFS limits, and the waits of titration, the seed and the MCP that sit above them, are set from what HFS 0.2.10 was measured to need on the seeded dataset, and the measurements are written where the limits are explained. A query that hangs is cut in about the time a healthy one could take, not after 300 seconds.

## Why this is one testable unit

Someone without code knowledge starts the Compose stack, loads the dataset, and sees two things from outside: every view answers inside the limit the README states, and the README's table of measurements matches what the stack is configured with.

## Start

From `/home/andres/Helios/titration/.claude/worktrees/hfs-upgrade/infra/compose`, on empty volumes:

```sh
cp .env.example .env        # fill every empty value; set WEB_PORT=5480
docker compose -p titration-hfs-upgrade build
docker compose -p titration-hfs-upgrade up -d --wait
docker compose -p titration-hfs-upgrade run --rm seed 2>&1 | tee /home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade/seed.log
```

Open: http://localhost:5480. Ready when: the last line of `seed.log` starts with `seed: done`. Stop with `docker compose -p titration-hfs-upgrade down -v`.

The `hfs` service needs outbound internet for the seed (the dataset comes from a public S3 bucket). The load takes about 10 minutes.

## Scenarios

### S1 · Every view answers inside the limit

- Given: the Compose stack of this feature is up and seeded
- When: the person opens http://localhost:5480, goes to the list of views and opens the sample rows of the largest ones (`observations`, `diagnostic_reports`, `document_references`, `provenance_targets`)
- Then: each shows its rows; none shows "Data is not available" or a timeout, and none takes longer than the query time limit written in the "HFS limits" table of `infra/compose/README.md`

### S2 · The README says what the stack runs with

- Given: the worktree
- When: the person reads the "HFS limits" table of `infra/compose/README.md` and runs `docker compose -p titration-hfs-upgrade config | grep -E "HFS_(REQUEST_TIMEOUT|SOF_SQLQUERY_TIMEOUT_SECS|PG_STATEMENT_TIMEOUT_MS|SOF_SQLQUERY_MAX_SOURCE_ROWS_PER_VD)|Hfs__TimeoutSeconds"`
- Then: every limit the table says is set has that value in the output, and every limit the table says is left at HFS's default does not appear in the output

### S3 · The load still ends well

- Given: the Compose stack of this feature was seeded on empty volumes with the final limits
- When: the person reads the end of `seed.log` and runs `docker compose -p titration-hfs-upgrade logs hfs | grep -c -i "statement timeout"`
- Then: the log ends with `seed: done`, and the count is `0`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-measure-and-set-the-limits` | M | `01-hfs-0-2-10-in-both-stacks/02-compose-health-without-a-shell`, `02-a-query-out-of-time-says-so/01-recognise-the-timeout-answer` | Measure the views and the load on HFS 0.2.10, set the limits and the waits by the rule, write the measurements down |
