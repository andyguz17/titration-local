# Epic 01 · HFS 0.2.10 in both stacks

Feature: `hfs-upgrade` · Status: see `state.json`

## Goal

The Aspire stack, the Compose stack, the S3 development fixture and the integration tests all run HFS 0.2.10, and each stack comes up healthy. Titration's health answer says which HFS it talks to.

## Why this is one testable unit

Someone without code knowledge starts each stack and reads one health answer: it lists `hfs` as ready with version `0.2.10`. Nothing else has to be understood.

## Start

Aspire stack of slot 3:

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-upgrade up
```

Open: http://localhost:5474. Ready when: `GET http://localhost:5462/health` answers 200.

Compose stack of this feature (its own project and port, so it shares nothing with another stack), from `/home/andres/Helios/titration/.claude/worktrees/hfs-upgrade/infra/compose`:

```sh
cp .env.example .env        # fill every empty value; set WEB_PORT=5480
docker compose -p titration-hfs-upgrade build
docker compose -p titration-hfs-upgrade up -d --wait
```

Open: http://localhost:5480. Ready when: `up -d --wait` ends with exit code 0. Stop with `docker compose -p titration-hfs-upgrade down -v`.

## Scenarios

### S1 · Aspire runs HFS 0.2.10

- Given: the Aspire stack of slot 3 is up
- When: the person opens http://localhost:5462/health
- Then: the answer has `"status":"ok"` and, under `services`, `"hfs":{"status":"ready","version":"0.2.10"}`

### S2 · Compose comes up healthy with HFS 0.2.10

- Given: the Compose stack of this feature was started with `up -d --wait`
- When: the person runs `docker compose -p titration-hfs-upgrade ps` and opens http://localhost:5480/api/titration/health
- Then: every listed service says `healthy`, and the health answer has `"hfs":{"status":"ready","version":"0.2.10"}`

### S3 · Compose notices HFS going away

- Given: the Compose stack of this feature is up and healthy
- When: the person runs `docker compose -p titration-hfs-upgrade stop hfs`, waits one minute and opens http://localhost:5480/api/titration/health
- Then: the answer no longer says `hfs` is ready; after `docker compose -p titration-hfs-upgrade start hfs` and one more minute it says ready again

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-move-the-pin` | S | none | HFS 0.2.10 in the apphost, the S3 fixture, the two integration tests and the documents that state the version |
| `02-compose-health-without-a-shell` | M | `01-hfs-0-2-10-in-both-stacks/01-move-the-pin` | Compose runs HFS 0.2.10 and checks its health without a shell in the image |
