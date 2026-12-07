# Epic 03 · The deploy's dataset comes in through HIE, with no views

Feature: `loads-through-hie` · Status: see `state.json`

## Goal

A deploy loads the TPAD dataset through an HIE S3 source that stays visible in Sources, publishes no views, and still proves the load by counts. The hosted site shows where its data came from, and the Assistant makes its views there as it does locally.

## Why this is one testable unit

The Compose stack is the deployment artifact: it runs on this machine against the real public bucket, and the seed's log, HIE's source and HFS's counts are read from the outside. The slot's Aspire stack must be down while it runs (memory and disk).

## Start

The orchestrator runs this once the three tickets are implemented, after `python3 /home/andres/Helios/titration/.claude/workflow/stack.py loads-through-hie down`. It takes 30 to 60 minutes.

```sh
cd /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose
cp .env.example .env    # fill every password with `openssl rand -hex 24`; WEB_PORT=8380; ASSISTANT_ENABLED=true; ANTHROPIC_API_KEY from /home/andres/Helios/titration/.claude/workflow/secrets/secrets.json, never printed
docker compose -p lth --profile assistant build
docker compose -p lth up -d --wait postgres hfs hie
( time docker compose -p lth run --rm seed ) 2>&1 | tee /home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/seed.log
docker compose -p lth --profile assistant up -d --wait
```

Open: http://localhost:8380. Ready when: the last command ends and `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/seed.log` ends with `seed: done · 3475 patients`.

Stop it when the epic's validators and scenarios are done: `docker compose -p lth --profile assistant --profile seed down -v`, then delete `/home/andres/Helios/titration/.claude/worktrees/loads-through-hie/infra/compose/.env`.

## Scenarios

### S1 · The seed loads through HIE

- Given: Start.
- When: read the end of `/home/andres/Helios/titration/.claude/workflow/features/loads-through-hie/seed.log`.
- Then: a line that the source `tpad-synthetic-data` was created, `resource counts match the manifest: 24 of 24`, `seed: done · 3475 patients`, and the time it took.

### S2 · The site shows the source and no views

- Given: Start.
- When: open http://localhost:8380/data/sources
- Then: "TPAD synthetic data" is listed and is not late; the Data segment of an analysis shows "No views yet."

### S3 · The Assistant works on the full dataset without prepared views

- Given: Start.
- When: at http://localhost:8380 ask "How many encounters were there per month?" and note the seconds until the answer.
- Then: an answer with numbers and an analysis; the views it made are listed by `/analyses/views`. The orchestrator reports the seconds, and how long `GET /analyses/data/shape` takes on this dataset (above 2 s goes back to the person: brief, decision 6).

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-seed-through-hie` | L | none | The seed creates the HIE S3 source, waits and checks counts; the deploy starts HIE first |
| `02-views-leave-the-seed` | M | `03-deploy-seed/01-seed-through-hie`, `02-local-loads/03-tests-and-docs` | No views Bundle, index, checks or `views` command; the definitions stay as test material |
| `03-docs` | S | `03-deploy-seed/02-views-leave-the-seed` | ADRs 0025, 0027, 0032, 0037, RELEASING.md, the Compose README, pending rows and the TPAD pages |
