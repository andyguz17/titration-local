# Ticket 03 · The Assistant checks its page; a page that cannot be shown

Feature: `analysis-artifact` · Epic: `05-panel` · Size: M · Depends on: `05-panel/02-live-fill`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/README.md` ("Conversation pages", "Client tools", "Stores", "Titration types")
- `docs/decisions/0018-assistant-contract.md`, `0020-assistant-skills-agents-and-client-tools.md` (client tools)
- `apps/web/src/shell/clientTools.ts`, `shellClientTools.ts`, `useShellClientTools.ts`; `services/assistant/src/conversation/client-tool.ts` and `infrastructure/client-tools.ts`
- `services/assistant/.agent/skills/` (the skill `analysis-page` of `04-assistant-authoring/02-authoring-skill`)
- `apps/web/src/artifact-frame/` (the states of the host: `rendered`, `failed` with kind and line, `hung`)

## Requirement

Use cases: **CheckAnalysisPage** (a client tool), **AskAssistantToFixPage**.

- **The check.** The conversation page offers the Assistant a read-only client tool, `check_analysis_page`, with the id of an analysis. The page makes sure that analysis is open at its newest revision in the Visual view, waits until the frame reports and the page's first requests have ended (at most 60 seconds), and answers: `rendered` true or false; when false, `kind` (`compile`, `import`, `render`, `hung`) and `line`; and for each calculation the page asked for, its `name`, `status` and `reason`. Never a row or a value.
- **The rule.** The skill `analysis-page` gains: after writing or changing a page, check it when the page offers the check, fix what it reports, and only then answer; if after its tries the page still fails, say so plainly.
- **The fallback.** When the frame's state is `failed` or `hung` outside a running turn, the body of the panel shows `ArtifactFallback`: "This page could not be shown", then "Its code stopped with an error at line N." (or "It did not answer in time." when hung), then "The calculations and their results are kept.", and the button "Ask the Assistant to fix it". The header stays, so Source is reachable.
- **The button** sends in the conversation the message "The page of this analysis could not be shown. Fix it.", with the analysis as the item of the page and what the frame reported, as any message of the person would be sent.
- While a turn that writes the analysis is running, a failed revision shows the kit's loading state of the body instead of the fallback: the Assistant is still at it.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given an analysis whose page throws while rendering, opened with no turn running, then the body shows "This page could not be shown", a sentence with the line, "The calculations and their results are kept." and "Ask the Assistant to fix it"; the header still shows Visual and Source.
2. Given that button is pressed, then the conversation gains the person's message "The page of this analysis could not be shown. Fix it." and the Assistant starts working.
3. Given the Assistant rewrites the page so it renders, then the fallback is replaced by the page without a reload.
4. Given the person asks for an analysis from the conversation page, then the turn pauses for `check_analysis_page`, the page answers it, and the turn goes on to its answer.
5. Given a page that never finishes rendering, then after its time the fallback says "It did not answer in time." and after a reload the same revision is not run again.
6. The check's answer and the fix message carry no row and no value from the data.

## Constraints

- The client tool is read-only and declared the way `describe_page` and `navigate` are.
- The Assistant decides how many times it tries; nothing in code counts its tries (owner: its judgement).
- Copy exactly as written.
- No automatic fix without the person asking: outside a turn nothing calls the Assistant (ADR 0035 point 7).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The frame's own detection of failed and hung (`01-page-frame/01-artifact-frame`).
- The states of a single part (the kit's, `01-page-frame/02-page-kit`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
