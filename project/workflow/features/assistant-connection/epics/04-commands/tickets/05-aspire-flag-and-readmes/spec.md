# Ticket 05 · Aspire flag and READMEs

Feature: `assistant-connection` · Epic: `04-commands` · Size: S · Depends on: `04-commands/04-starters-and-policy-rendering`

## Read first

- `.agents/skills/aspire-apphost/SKILL.md`
- `apphost/apphost.cs`, `apphost/README.md`
- `AGENTS.md` (rules 13, 14, 15)
- `.agents/skills/pre-push/SKILL.md`
- `services/assistant/README.md`, `apps/web/README.md`, `packages/ui/README.md` (if present), `docs/decisions/0015-assistant-contract.md`

## Requirement

Development runs the whole flow with one command, and every README says what is true after this feature.

- `apphost/apphost.cs`: the `assistant` resource gets the environment variable `ASSISTANT_SAMPLE_COMMANDS` set to `true` (plain value, not a secret; a comment says it exists for development and the sample commands never ship enabled). Ports, references and health checks unchanged.
- `apphost/README.md` lists the variable in its environment table.
- `services/assistant/README.md`: the summary line names turns, Stop, the catalog and commands; the Configuration table has the flag; the Database section lists `turns` and `commands`; no mention of `/messages`.
- `apps/web/README.md`: the assistant store and service functions, the streaming call in the HTTP client, the dock states, the slash menu, the browser storage keys (dock state only).
- `packages/ui`: the story list or README names the new parts (`WorkingLine`, `Thought`, `TurnStatus`, `ComposerStop`, `NoticeBar`).
- `docs/decisions/0015-assistant-contract.md`: status stays Proposed; it mentions the `proposal` field and the `invalid_query` code added by tickets 02 and 01 of this epic if they were not already recorded.
- The pre-push gate (`pnpm install --frozen-lockfile && pnpm check && pnpm test && pnpm build`) is green, and `aspire run` starts `postgres`, `mcp`, `assistant` and `web` as Running with `/health` of the assistant reporting the database available (run when ports 3000 and 5174 are free; the report says whether it was run).

## Acceptance

1. `grep -n "ASSISTANT_SAMPLE_COMMANDS" apphost/apphost.cs apphost/README.md` finds both.
2. `grep -c "/messages" services/assistant/README.md` is 0; `grep -c "commands" services/assistant/README.md` ≥ 1; `grep -c "stream" apps/web/README.md` ≥ 1.
3. `pnpm check`, `pnpm test`, `pnpm build` at the root exit 0.

## Constraints

- No secrets as literals (aspire skill); fixed ports unchanged (rule 14).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any behaviour change; infra/ and deployment.

## Definition of done

- The READMEs and the AppHost say what is true; the root gate is green.
- No TODOs.
- Nothing committed; the report lists the files touched and whether `aspire run` was exercised.
