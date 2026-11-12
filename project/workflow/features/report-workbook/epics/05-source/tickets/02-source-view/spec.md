# Ticket 02 · The Source view of a section

Feature: `report-workbook` · Epic: `05-source` · Size: M · Depends on: `05-source/01-markdown-writing-surface`, `04-editor-visual/03-place-from-the-run`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/report-workbook/brief.md` (Decisions, API contract)
- `docs/modules/03-report/report-workbook/brief.md` (where it disagrees with the feature brief, the feature brief wins)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/` ADR 0012, 0013, 0015
- `docs/design/modules/03-report/brief.md` v3 (walkthrough, States, Decision log)
- `apps/web/README.md`
- `docs/design/mockups/report/`: `Editor-Source.dc.html`
- `docs/design/modules/03-report/brief.md` walkthrough point 6, pattern 3, "Deliberately hidden"
- `packages/ui/src/components/markdown-source/`
- `apps/web/src/pages/reports/` (the section components of epic 04), `apps/web/src/stores/reports.ts`

## Requirement

Choosing Source in the section head shows the section's Markdown in the `MarkdownSource` surface with the same toolbar; choosing Visual shows it as before. Both views edit the same text held in the store: a change in one is what the other shows, and it saves the same way (800 ms after the last change, on blur, "Saving…", "Saved", "Could not save" with Retry). In Source, typing `=` is plain text; Insert › Number, Table and Figure pick from the From the run list as in Visual and write `{{ref}}` at the cursor or a `::table <output>` / `::figure <output>` line on its own line. When the service rejects the text with `unknown_binding`, the section says "Could not save: <ref> is not in this run", the ref is marked in the text, and nothing is lost. The view the person chose is kept per report while they stay in it. Under the surface a muted line reads "Numbers sit in braces; each table or figure is one line. Delete a line to remove it, move it to move the element."

## Acceptance

Observable statements; the validator checks them from the outside, once the whole feature is implemented.

1. A section with a sentence, a placed number and a placed table shows, in Source, the sentence, a token `{{ref}}` and a `::table <output>` line.
2. Changing a word in Source and choosing Visual shows the changed word, with the number and the table intact; the reverse also holds.
3. Insert › Table in Source writes a `::table` line at the cursor and the table appears in Visual.
4. Deleting the `::table` line in Source removes the table in Visual and from the saved bindings.
5. Typing `{{nothing.here}}` shows "Could not save: nothing.here is not in this run", marks it, and keeps the text; removing it saves.
6. Source works in dark.

## Constraints

- The feature brief (Decisions, API contract) binds: nothing is seeded; no report, analysis or run is inserted by a migration, a fixture loaded at start or sample code.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Plan, Organization, data as of; never chat, tenant, import or sync.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- A control of a later feature is rendered in its place, disabled, with the word "Later" (a choice in a list reads "Later release"); it never opens anything.
- Build only what the artboards draw; an undrawn state is reported as BLOCKED, never decided in code. Artboard copy that would be untrue in the product is replaced by honest existing wording and named in the report.
- Reports actions go through `can()` in `apps/web/src/shell/permissions.ts` (add `reports.*` actions beside `analyses.*`).
- Tests: `apps/web/src/pages/reports/SourceView.test.tsx` (both directions, Insert in Source, the rejected save).
- Token and line syntax is the service's contract (ticket `01-reports-service/04`).

## Out of scope

- Showing Source for the Sources appendix (it is read-only and has no Source).
- Any other Markdown extension.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No hex colour, no hand-written interactive element where `@helios/ui` has one, no custom CSS in a page (ui skill checks).
- Nothing committed; the report lists the files touched.
