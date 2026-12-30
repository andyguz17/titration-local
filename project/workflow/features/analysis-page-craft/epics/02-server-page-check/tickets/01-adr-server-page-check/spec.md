# Ticket 01 · Decision records for the server page check and free pages

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/council/2026-12-07-page-picture-renderer.md` (the debate and its verdict; the ADR states the verdict, not the debate)
- `docs/decisions/0000-template.md`, `docs/decisions/README.md` (index and dated lines)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (points 3, 4, 5, 7, 8), `0014-titration-service.md` (point 7), `0018-assistant-contract.md`, `0020-assistant-skills-agents-and-client-tools.md`, `0030-echarts-behind-a-chart-adapter.md`, `0041-assistant-model-providers.md`
- `docs/design/00-product-map.md` (principle 8), `docs/design/mockups/design-system/README.md` ("Data visualization"), `docs/design/modules/02-analysis/brief.md` (Decision log, A1, A15-A18, Patterns), `docs/design/05-pending.md` rows 280 and 281

## Requirement

Write `docs/decisions/0042-page-check-on-the-server-and-pages-drawn-freely.md` (Status: Proposed, Date: 2026-12-07) and its row and dated line in `docs/decisions/README.md`. It records, as decisions:

1. Each revision of an analysis page is rendered and checked by a headless Chromium on the server, in a container of its own driven by the assistant service; the check in the person's tab is removed.
2. The gate is value-free: the renderer measures what is unambiguously broken (nothing drawn, invalid geometry, zero size, a script error) as errors that hold the answer; overlap and cut content are warnings.
3. The write's result carries tiles of the rendered page as image blocks only when the model provider declares image input; a picture is data and crosses like rows: never logged, traced, streamed to the web or stored; image bytes are replaced by one text line when the session is saved.
4. The container holds no secret and no identity, sits on an internal network with the assistant only; the assistant answers the frame's assets and the calculation result endpoints with the turn's identity and aborts every other request.
5. The Assistant fixes only what is broken, inside the existing budget of 3 fixes; it never rewrites a page that passed for looks.
6. A page is drawn freely: the chart catalog leaves the page kit; the kit is a reference of the product's common parts (form controls above all) that the Assistant weighs, never a preference; nothing is predefined for showing data.
7. Design references are data, not prompt: what the person gives in the Conversation comes first, then the Organization's own analyses and playbooks, then Helios's native playbooks, readable whether installed or not.
8. What differs from the previous version is marked by the product from a fingerprint of each block's source; the Assistant declares nothing.

Add dated amendment lines to ADR 0035 (points 4, 5, 7, 8), 0014 (point 7), 0018 (the check step names the analysis, the revision and whether it passed), 0020 (the check is no longer a client tool), 0030 (the catalog is no longer offered to a page) and 0041 (`ModelProvider` declares image input). In `docs/design/modules/02-analysis/brief.md` add Decision log rows: pages the Assistant writes are exempt from product-map principle 8 and from the design system's data visualization limits, still honour reduced motion and use theme tokens unless the person gives their own; the mark covers every block that differs from the previous version. Close pending row 280 with the date and this feature.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `docs/decisions/0042-page-check-on-the-server-and-pages-drawn-freely.md` exists with the template's four headings and the eight decisions.
2. `docs/decisions/README.md` lists 0042 and carries a dated line for it.
3. ADR 0035, 0014, 0018, 0020, 0030 and 0041 each carry a line dated 2026-12-07 that names ADR 0042.
4. The Decision log of `docs/design/modules/02-analysis/brief.md` has the two rows; pending row 280 is closed.
5. The alternatives name the check in the person's tab with in-frame rasterization, a new workspace, `network_mode: none`, and drawing helpers in the kit, each with why it lost.

## Constraints

- English, plain sentences, no debate transcript.
- Docs only: no code changes.
- Vocabulary of AGENTS.md rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Editing module briefs beyond the Decision log rows named.
- Pending rows 284 and 285: already committed on the branch.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
