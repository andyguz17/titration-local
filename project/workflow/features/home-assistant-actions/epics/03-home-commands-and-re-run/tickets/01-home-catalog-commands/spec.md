# Ticket 01 · Home commands in the catalog

Feature: `home-assistant-actions` · Epic: `03-home-commands-and-re-run` · Size: S · Depends on: none

## Read first

- `docs/modules/01-home/home-assistant-actions/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/home-assistant-actions/brief.md` (decisions that replace its stale parts)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0018-*` (`GET /catalog?page=home`: commands, policy, starters)
- `services/assistant/src/conversation/catalog-command.ts`, `catalog-store.ts`, `get-catalog/`; `services/assistant/migrations/0005_commands.sql`, `0010_analysis_starters.sql` (how commands and starters are seeded)
- `apps/web/src/shell/slashCommands.ts` (`COMMAND_GROUPS`), `AssistantSlashMenu.tsx` (read only: they need no change)

## Requirement

The product catalog (Organization `*`) gains four commands for the page kind `home`:

| Name | Label | Description | Policy | Roles | Starter |
|---|---|---|---|---|---|
| `attention` | What needs you | List what needs you, in the order of the page | answers | viewer, editor | What needs me? |
| `fresh` | Data freshness | Say how fresh the data is and which source is late | answers | viewer, editor | Is the data fresh? |
| `re-run` | Re-run | Re-run a scheduled run that failed, after you approve | proposes | editor | none |
| `open` | Open | Open an analysis, a report, a run or a task | does | viewer, editor | none |

The existing `explain` stays as it is. So on Home the starters are "What needs me?", "Is the data fresh?", "Explain what this page shows", and the slash menu shows `/attention`, `/fresh`, `/explain` under Answers here, `/re-run` under Proposes in the page, `/open` under Does now.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET /catalog?page=home` lists `attention` and `fresh` with policy `answers`, `re-run` with `proposes`, `open` with `does`, and `explain`.
2. Its starters are "What needs me?", "Is the data fresh?" and "Explain what this page shows".
3. With the role `viewer`, `re-run` is absent.
4. `GET /catalog?page=analysis-editor` lists none of the four.
5. Typing `/` in a Conversation opened on Home shows the three groups with those commands.

## Constraints

- A new numbered migration; never edit an applied one; no backfill.
- Commands only: no tool is registered or renamed here.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Plan, source (never feed), Organization.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A per-role editor (Admin).
- Linking tools to policies.
- Copy for an empty slash menu (pending row 90).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter ./services/assistant check` and `pnpm --filter ./services/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
