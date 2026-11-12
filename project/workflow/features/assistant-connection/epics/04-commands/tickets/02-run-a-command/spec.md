# Ticket 02 · Run a command

Feature: `assistant-connection` · Epic: `04-commands` · Size: M · Depends on: `04-commands/01-catalog-store-and-endpoint`, `01-contract-and-service/06-stop-turn`

## Read first

- `docs/decisions/0015-assistant-contract.md` (Events `command`, `proposal`, `sources`; Turn `command`; errors `command_not_found`, `command_not_allowed`)
- `docs/design/modules/00-shell/brief.md` (Action catalog: `explain` answers in the assistant; Patterns: dashed border means proposed)
- `docs/design/05-pending.md` rows 13 and 77
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-connection/brief.md` (decisions 1 and 3)
- `AGENTS.md` (rules 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/src/conversation/` (the `SendTurn` use case, the Strands adapter, `tools/README.md`), `services/assistant/src/conversation/instructions.md`

## Requirement

A turn that names a command runs it under its policy.

- `POST /conversations/{id}/turns` with `command: {name}`: `SendTurn` looks the command up through `lookupCommand` for the caller's Organization, role and the context page kind (derived from `context.page.path`: the first path segment mapped to the page kind, `/` → `home`; unknown → `other`, which matches only commands with `pages` null). Not found → 404 `command_not_found` before the stream; not allowed for the role or page → 403 `command_not_allowed`. The turn row stores `command {name, policy}`; the stream sends `event: command {name, policy}` right after `turn`.
- `explain` (`answers`): the model runs with the base instructions plus an explain instruction ("Explain, in plain words for someone who does not code, what the person asks about on this page; answer in the conversation; do not propose changes") and the text after the command name as the question; the answer streams as any other.
- `propose-sample` (`proposes`): no model call; the turn emits `thinking` with one fixed sentence ("A proposal is shown in the conversation; nothing changes in the page until it is accepted."), then `proposal {title: "Add a note below the chart", summary: "A commentary block with the text you asked for, below the selected chart."}`, then `text` with "Proposed in the page: Add a note below the chart." and `done`. Stored with `proposal` in the turn (`turns` gains a `proposal` jsonb column by migration `0006_turn_proposal.sql`; the Turn shape and the ADR gain `proposal: {title, summary} | null`).
- `do-sample` (`does`): no model call; a local step labelled "the de-identified sample" (`tool.started {name: "sample-attention", label: "the de-identified sample"}`, a 1-second wait, `tool.finished` with the measured `durationMs`), then `text` with the three sample items as a Markdown list (Report "Q3 2026 Executive Briefing" waits for your review; Source "Riverside" is 2 h behind; Hook "encounter-discharge" has been in Shadow for 14 days), then `sources {dataMode: "de-identified sample", dataAsOf: "2026-10-06T04:12:00Z"}`, then `done`. Stored with the step and the sources.
- Sample commands run only when the flag is on; otherwise 404 `command_not_found`.
- The `assistant.turn` log line carries `command` (the name).
- `GET /conversations/{id}` returns `command` and `proposal` on each turn. README updated: how a command runs, the three defaults.

## Acceptance

1. E2e: `explain` as editor streams `turn`, `command {name: "explain", policy: "answers"}`, then the stubbed model's text and `done`; the stored turn has `command.policy` `answers`.
2. E2e: `propose-sample` as editor streams `command`, `thinking`, `proposal` with the exact title, `text`, `done`; stored `proposal` matches; as viewer answers 403 `command_not_allowed`; with the flag off answers 404 `command_not_found`.
3. E2e: `do-sample` streams `command`, `tool.started` with the label, `tool.finished` with `durationMs` ≥ 900, `text` containing "Riverside", `sources` with the exact object, `done`; stored `steps` has one entry and `sources` the object.
4. An unknown command name answers 404 `command_not_found`.
5. `pnpm --filter @titration/assistant check`, `test` and `test:e2e` green.

## Constraints

- Nothing invented beyond the two samples, which are flagged and labelled "(sample)" in the catalog; no real data tool.
- Handler names: `SendTurn` keeps the use case; commands resolved in `src/conversation/commands/`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any other command; the web rendering (tickets 03 and 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test` and `test:e2e` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
