# Epic 04 · Commands

Feature: `assistant-connection` · Status: see `state.json`

## Goal

Typing `/` in the composer opens the menu of what the Assistant can do here, grouped by policy (Answers here, Proposes in the page, Does now), filtered by page and role, from a catalog stored in the Assistant's PostgreSQL. `/explain` is the first real command; in development two sample commands fill the other two groups so the menu, the role filter and the three ways an answer renders (an answer, a proposal with a dashed border, an action with its steps and sources) can be verified. Starters in an empty conversation come from the same catalog. `aspire run` shows the whole flow.

## Why this is one testable unit

The catalog is visible with curl and the menu in the browser; a viewer and an editor see different menus; each policy renders differently on screen.

## Start

```sh
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_SAMPLE_COMMANDS=true ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

From the worktree root, `ANTHROPIC_API_KEY` exported. Open: http://localhost:5184. Ready when: the Shell shows and `http://localhost:3010/health` answers with `"database":"available"`.

For the manual check of Aspire (S6), ports 3000 and 5174 must be free: `cd apphost && aspire run`.

## Scenarios

### S1 · The menu, grouped

- Given: a new conversation on Home, role editor
- When: the person types `/`
- Then: a menu opens above the composer with the groups, in order, Answers here (`/explain`), Proposes in the page (`/propose-sample`), Does now (`/do-sample`), each entry with its description; typing `ex` leaves only `/explain`; Enter inserts `/explain ` in the composer

### S2 · Explain answers here

- Given: S1
- When: the person sends `/explain what the pending rate measures`
- Then: the working line, then an ordinary answer under "Thought for N s"; no dashed box; no sources line

### S3 · A proposal in the conversation

- Given: a new conversation
- When: the person sends `/propose-sample add a note`
- Then: the answer is a box with a dashed border titled "Proposed in the page" with the sample's title and summary; nothing changes in the page

### S4 · Does now, with its steps and sources

- Given: a new conversation
- When: the person sends `/do-sample list what needs attention`
- Then: the working line reads "Consulting the de-identified sample…", the answer lists three sample items, "Thought for N s" opens to a step "Consulted the de-identified sample" with its time, and the sources line reads "De-identified sample · data as of 2026-10-06 04:12"

### S5 · A viewer sees only answers

- Given: `app.config.ts` role set to `viewer` (restart the web server)
- When: the person types `/`
- Then: only Answers here with `/explain` is shown; sending `/do-sample x` by hand answers in one red line "Failed · this command is not available to you · Retry"

### S6 · Aspire runs the whole flow

- Given: ports 3000 and 5174 free, `cd apphost && aspire run`
- When: the person opens the web resource and sends `/do-sample list what needs attention`
- Then: S4's result; the assistant resource's environment in the dashboard shows `ASSISTANT_SAMPLE_COMMANDS=true`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-catalog-store-and-endpoint` | L | `01-contract-and-service/03-conversations-create-and-list` | `commands` table and migration with `explain` and the samples; `GET /catalog` by page kind, role and flag |
| `02-run-a-command` | M | `04-commands/01-catalog-store-and-endpoint`, `01-contract-and-service/06-stop-turn` | A turn with a command runs it under its policy: explain as an answer, the samples as a proposal and an action with steps and sources |
| `03-slash-menu` | M | `04-commands/02-run-a-command`, `03-history-from-the-service/01-conversations-from-the-service` | `getCatalog` and the menu in the composer: trigger, groups, filter, Enter, empty and unavailable states |
| `04-starters-and-policy-rendering` | M | `04-commands/03-slash-menu` | Starters from the catalog in an empty conversation; the proposal box; the command line in the turn |
| `05-aspire-flag-and-readmes` | S | `04-commands/04-starters-and-policy-rendering` | `ASSISTANT_SAMPLE_COMMANDS` in the AppHost; READMEs true |
