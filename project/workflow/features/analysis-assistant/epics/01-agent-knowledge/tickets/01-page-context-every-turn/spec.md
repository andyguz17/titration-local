# Ticket 01 · Page context on every turn

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 1, 3, 5)
- `docs/modules/02-analysis/analysis-assistant/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/ui/SKILL.md`, `.agents/skills/backend/SKILL.md`
- `docs/design/modules/00-shell/brief.md`, "Agent interactions" (the context line "On [Weekly pending rate ×] in Tests Pending at Discharge")
- `docs/decisions/0018-assistant-contract.md` (the `context {page, item?}` of a turn)
- `apps/web/src/shell/currentPage.ts`, `apps/web/src/shell/pageKind.ts`, `apps/web/src/shell/entries.ts`, `apps/web/src/shell/router.tsx`
- `apps/web/src/shell/AssistantComposer.tsx` (the `ContextChip`), `apps/web/src/stores/assistant.ts` (`PageRef`, `PageKind`), `apps/web/src/stores/assistant.turns.ts`, `apps/web/src/services/assistant/assistant.contract.ts`
- `apps/web/src/stores/analyses.ts` (where the open analysis and its name live)
- `services/assistant/src/conversation/assistant-harness.ts` (`AssistantTurn`), `src/conversation/commands/explain.ts` (the only place the page reaches the model today), `src/conversation/commands/page-kind.ts`, `src/conversation/infrastructure/harness-agent-factory.ts`, `src/conversation/send-turn/`, `src/conversation/get-catalog/`
- `services/assistant/README.md`, "Send a turn" and "Catalog"

## Requirement

Every turn tells the Assistant where the person is, and the composer says it in the person's words.

Web:
- `PageKind` gains `analysis-editor`, `analysis-data`, `analysis-document`, `analysis-runs`, `analysis-history`, `analysis-publish`. `pageKindOf` maps `/analyses/:id` and `/analyses/:id/editor` to `analysis-editor`, `/analyses/:id/data` to `analysis-data`, and so on; `/analyses` and `/analyses/new` stay `analyses`.
- `useCurrentPage()` returns `{ path, label, kind, item? }`. On an analysis page, `label` is `"<analysis name> · <Segment>"` with the segment one of Editor, Data, Document, Runs, History, Publish, and `item` is `{ id: <analysis id>, kind: "analysis", label: <analysis name> }`. Until the analysis has loaded, the label is the segment alone and `item.label` is null; the chip updates when the name arrives. Sidebar entries keep their label (`Home`, `Analyses`); any other route keeps the label "This page" and no item.
- The composer chip reads `On <label>`; the turn request sends `context: { page: { path, label, kind }, item? }`.

Service:
- `AssistantTurn` carries `context`; the turn request validates `page.kind` against the service's page kinds (the list in `page-kind.ts`, extended with the six analysis kinds) and answers 400 with the existing JSON error shape when it is unknown.
- On every turn, with or without a command, the system prompt ends with a context block: `The person is on the page "<label>" (kind <kind>).` and, when `item` is present, `It shows the <item.kind> "<item.label>" (id <item.id>).` The page line that `explain` adds today is removed from `explain`; its instruction stays.
- `GET /conversations/:id` returns each turn's `context` as received.
- `GET /catalog?page=<kind>` accepts the six analysis kinds; commands whose `pages` is null apply to them.

## Acceptance

1. Given `/analyses/pending-by-weekday/editor` open, when the dock opens, then the chip reads `On Pending by weekday · Editor`; on `/analyses/pending-by-weekday/runs` it reads `On Pending by weekday · Runs`; on `/analyses` it reads `On Analyses`; on `/` it reads `On Home`.
2. Given a turn sent from the Editor, when `GET /conversations/:id` is read, then the turn has `context.page.kind` `analysis-editor`, `context.page.label` `Pending by weekday · Editor` and `context.item` `{ id: "pending-by-weekday", kind: "analysis", label: "Pending by weekday" }`.
3. Given a turn with `context.page.kind` `nowhere`, when it is sent, then the service answers 400 with the contract's error shape and a message naming the kind.
4. Given a turn from the Editor asking "Which analysis am I looking at? Answer with its name only.", when the answer arrives, then it contains `Pending by weekday`.
5. Given `GET /catalog?page=analysis-editor` with the editor role, when it is read, then `explain` is listed.
6. Given a turn with command `explain`, when the service logs the model call, then the prompt contains exactly one context block (the `explain` duplicate is gone; verified by the unit test of the prompt builder).

## Constraints

- Vocabulary: Assistant, Conversation; the chip text is `On <label>`, never "Context:" or "chat".
- The contract change (`page.kind`, `item.label`) is documented in `services/assistant/README.md` "Send a turn" and in `apps/web/src/services/assistant/assistant.contract.ts`; ADR 0018 is amended by ticket `03-client-tools-and-confirmations/05-decision-records`, not here.
- No analysis name reaches the log lines of the service (ids only).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Client tools, skills, agents (later tickets of this feature).
- Ask in the head (epic 04 ticket 01).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
