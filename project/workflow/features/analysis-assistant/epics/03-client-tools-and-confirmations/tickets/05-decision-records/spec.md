# Ticket 05 · Decision records

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Size: S · Depends on: `03-client-tools-and-confirmations/02-confirmation-as-a-pause`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (every decision; the risk notes on confirmation fatigue, tool count, page re-read, delegation visibility, future overrides, MCP without identity)
- `AGENTS.md` (rules 1, 9, 13, 19)
- `docs/decisions/README.md` (the index and the ADR format), `0000-template.md`, `0005-cqrs-and-clean-boundaries.md`, `0010-strands-harness-for-the-assistant.md`, `0016-product-first-assistant-deferral.md`, `0018-assistant-contract.md`
- `services/assistant/README.md` and `services/mcp/README.md` as left by the earlier tickets (the facts the ADRs record)

## Requirement

Three documents, English, in the repository's ADR format.

- `docs/decisions/0018-assistant-contract.md`: status `Accepted, amended 2026-10-24` (the format the README uses for amendments); a dated section "Amendment: page context, client tools, confirmation and resume" that records `context.page.kind`, `context.item`, `context.clientTools`, the events `tool.client`, `confirm`, `paused`, the statuses `waiting` and `abandoned`, the resume endpoint and its 409 rules, typed yes and no, and that proposals per block change are replaced by the one-plan confirmation (pending row 114). Nothing else in the file changes.
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`: status Accepted, date 2026-10-24. Context: ADR 0016 deferred the Assistant until the product existed; Analysis exists; the Assistant resumes. Decision, in sections: (1) the Assistant has the person's experience: it does what the page does, reads and navigates freely, states one plan per request and confirms once before any change; approving a clinical draft is never its; (2) knowledge in files: `.agent/agents/<id>.md` with frontmatter (model, effort, skills, tools, discover), `.agent/skills/<id>/SKILL.md`, the page guide of the current page loaded by itself, the rest on demand; no prompt text in code; the repository is the storage; stable ids so an Organization or person override can shadow a file later without renaming; (3) subagents are agents called as `delegate_<id>` tools, with their own model and tool set, visible in the Conversation; (4) tools are real and typed, generated from OpenAPI where a document exists, deferred by default and found with `search_tools`, fixed per agent, cached with prompt caching; no generic invoke tool; (5) the MCP is a thin gateway over the HTTP APIs of Titration and HFS, one group per service, identity headers forwarded as received, no permission logic until the identity ADR, never published outside the Aspire network; (6) client tools run in the browser through pause and resume; Shell tools everywhere, page tools on arrival. Consequences: what becomes easy, what is explicitly later (overrides, identity, `analysis-assistant-part-2`), and the risk notes as consequences (one plan per request; fixed sets small; page re-reads after writes).
- `docs/decisions/0016-product-first-assistant-deferral.md`: status `Accepted, superseded in part by ADR 0020 (2026-10-24)` with one sentence saying delivery resumed with `analysis-assistant`; the opt-in graph stays.
- `docs/decisions/README.md`: the index row for 0020 and the status change of 0016 and 0018.

## Acceptance

1. Given `docs/decisions/README.md`, when it is read, then it lists 0020 with its title and marks 0016 as superseded in part and 0018 as amended.
2. Given 0020, when it is read, then its six decision sections and a Consequences section exist, it names `confirm_plan`, `search_tools`, `delegate_`, `.agent/agents`, `.agent/skills`, `tool.client`, `paused`, `titration_`, `hfs_`, and it contains no word "chat".
3. Given 0018, when it is read, then the amendment section names `clientTools`, `tool.client`, `confirm`, `paused`, `waiting`, `abandoned`, `resume` and `409`.
4. Given `grep -rn "0020" docs/decisions/0016-product-first-assistant-deferral.md`, when it runs, then it prints the superseded line.

## Constraints

- Facts only, taken from the READMEs and the brief; no implementation detail that the code does not have.
- English, under 200 lines for 0020.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code change; the identity ADR (post-MVP issue).

## Definition of done

- The three files and the index are consistent; `pnpm check` at the root (or the docs lint the repo runs, if any) is green.
- No TODOs.
- Nothing committed; the report lists the files touched.
