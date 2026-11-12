# Ticket 07 · Retire the sample commands

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 5 and 7: no proposal cards per block change)
- `AGENTS.md` (rules 1, 2, 3, 11, 13, 14)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md`
- `services/assistant/src/conversation/commands/sample-commands.ts`, `command-run.ts`, `src/config/app-config.ts` (`ASSISTANT_SAMPLE_COMMANDS`), `migrations/0005*` (the `propose-sample` and `do-sample` rows), `test/catalog*`, `test/conversation*`
- `apps/web/src/shell/slashCommands.ts`, `AssistantSlashMenu.tsx`, `AssistantAnswerView.tsx` and their tests (the ones that name the samples)
- `apphost/apphost.cs`, `apphost/README.md` (`ASSISTANT_SAMPLE_COMMANDS=true`), `services/assistant/README.md` ("Commands", "Configuration")

## Requirement

The scripted sample commands leave. They existed to show a proposal and a "does now" action before real tools; real tools arrive in this feature and proposals per block change are replaced by the one-plan confirmation.

- `propose-sample` and `do-sample` are removed from the code, the catalog seed and the configuration; a new migration deletes their rows from existing databases.
- `ASSISTANT_SAMPLE_COMMANDS` disappears from the service, the AppHost and every README.
- The `proposal` event and its rendering stay (the catalog policy `proposes` still exists); only the samples go. Tests that used the samples to exercise the slash menu groups or the proposal rendering are rewritten over fixtures, not deleted.
- `/explain` remains the only command.

## Acceptance

1. Given a database migrated from the previous version, when `GET /catalog?page=home` is read, then only `explain` is listed.
2. Given `grep -rn "SAMPLE_COMMANDS\|propose-sample\|do-sample"` over `services/assistant`, `apps/web`, `apphost` and the READMEs, when it runs, then it prints nothing outside `services/assistant/migrations`.
3. Given the slash menu with an editor role, when `/` is typed, then only the group `Answers here` with `/explain` is shown, and the empty-group copy of pending row 90 is not shown for absent groups (groups without commands are omitted).
4. Given the web tests, when they run, then the tests of the proposal rendering and of the menu groups still pass over fixtures.

## Constraints

- No catalog row is added; `/explain` keeps its seed.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Real commands for Analysis (the catalog rows for them are not part of this feature; the Assistant acts from plain requests).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test`, `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test` and `pnpm --filter @titration/apphost check` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
