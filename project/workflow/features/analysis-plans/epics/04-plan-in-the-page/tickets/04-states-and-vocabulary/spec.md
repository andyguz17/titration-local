# Ticket 04 · States and vocabulary

Feature: `analysis-plans` · Epic: `04-plan-in-the-page` · Size: S · Depends on: `03-describe-it/01-describe-it-page`, `04-plan-in-the-page/01-plan-card`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decisions 6, 8; the fixed points on permission and availability)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/analysis-plans/brief.md` "States"; `docs/design/05-pending.md` row 42
- `apps/web/src/shell/AssistantNotConnected.tsx`, `apps/web/src/stores/assistant.ts` (health, unavailable), `apps/web/src/pages/analyses/NewAnalysisList.tsx`, `apps/web/src/pages/home/HomeLanding.tsx`, `apps/web/src/shell/AssistantConfirmation.tsx`
- `services/assistant/README.md`, `services/titration/README.md`, `services/mcp/README.md`, `apps/web/README.md`, `packages/ui/README.md`

## Requirement

Every state of the feature is the same page, and no copy breaks the vocabulary.

- Unavailable: when the Assistant becomes unavailable while a Plan runs, the stream ends and the card shows "Stopped after step N of M · connection lost" with Continue (ticket 01) while the Shell shows its reconnecting notice; Continue is disabled until the Assistant is back. On New analysis and Home, "Describe it to the Assistant" is absent while the Assistant is unavailable and comes back without a reload when it reconnects.
- Permission: a viewer sees no Describe it, no Start here buttons, no editable title (tickets of epic 03 and this epic already do this; this ticket adds the tests that pin all three together and fixes gaps).
- Vocabulary pass: no copy in `apps/web`, `packages/ui` or the Assistant's agent and skill files says "chat", "delegated task", "Pause", "Edit plan" or "Set it up" for Describe it; `TaskPlan` in `@helios/ui` is renamed `Plan` if it still exists as an alias; the Transforms page's disabled "Describe it to the assistant · Later" reads "Describe it to the Assistant · Later".
- READMEs tell the truth: `services/assistant` (plan with steps, `plan_step`, `ask_person`, `continue`, documents on a turn, `document-reader`, `ASSISTANT_TITRATION_URL`), `services/titration` (documents, `POST /analyses`, `PUT /analyses/{id}`), `services/mcp` (the tools table complete), `apps/web` (Describe it, Plan card), `packages/ui` (Attach, Plan parts), `apphost/README.md` (`Documents__Path`).

## Acceptance

1. Given a Plan running and the Assistant process killed, then within ten seconds the card reads "Stopped after step N of M · connection lost" with a disabled Continue and the Shell shows its reconnecting notice; after the Assistant restarts, Continue is enabled.
2. Given the Assistant stopped, when New analysis opens, then "Describe it to the Assistant" is absent; after the Assistant restarts it appears without a reload.
3. Given a grep of `apps/web/src`, `packages/ui/src` and `services/assistant/.agent` for `chat`, `delegated task`, `Pause`, `Edit plan` (case-insensitive, excluding tests that assert their absence), then nothing matches in copy (identifiers that are not shown to a person are allowed only if none exists; the report lists what was renamed).
4. Given the five READMEs, then each names the parts listed above.

## Constraints

- No new states; every state is the same page.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The design brief and artboards (pending rows 119–122 carry the design updates).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm check` and `pnpm test` at the root are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
