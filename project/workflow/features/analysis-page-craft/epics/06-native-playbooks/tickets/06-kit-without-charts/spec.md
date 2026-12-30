# Ticket 06 · The chart parts leave the page kit

Feature: `analysis-page-craft` · Epic: `06-native-playbooks` · Size: M · Depends on: `06-native-playbooks/01-lab-reports-by-status`, `06-native-playbooks/02-laboratory-turnaround-time`, `06-native-playbooks/03-repeat-testing-during-a-stay`, `06-native-playbooks/04-send-out-testing`, `06-native-playbooks/05-specimen-rejection`, `05-free-pages/03-page-guidance`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `packages/ui/src/page.ts`, `packages/ui/src/page/chart.tsx`, `page/page-scope.ts`, `packages/ui/scripts/chart-schema.mjs`, `packages/ui/schemas/page-scope.v1.json`
- `apps/web/src/artifact-frame/frame/page-jsx.ts`, `messages.ts` (`partKinds`, `chart-refused`, `isChartRefusalRule`), `apps/web/src/pages/conversation/` uses of `chart-refused`
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (the kit table and the list of chart kinds), `agent-knowledge-files.spec.ts`, `page-check.spec.ts` (`chart-refused`)
- `.agents/skills/playbook-authoring/` (its template page) and `.agents/skills/ui/SKILL.md` (lines on page charts)

## Requirement

`Chart`, `LineChart` and `BarList` are removed from `@helios/ui/page`, from the generated page scope and from what the frame provides; `chartKinds` leaves `page-scope.v1.json`; the problem `chart-refused` and its rules leave the frame's messages and the check. The skill `analysis-page` loses their rows and the list of chart kinds. The playbook authoring template draws its example with markup of its own. A page that imports one of them is refused at the write door as an import that does not resolve.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `packages/ui/schemas/page-scope.v1.json` names no `Chart`, `LineChart`, `BarList` or `chartKinds`, and `node scripts/chart-schema.mjs --check` passes.
2. No file under `services/titration/playbooks/` or `.agents/skills/playbook-authoring/template/` imports them.
3. Writing a page that imports `Chart` from `@helios/ui/page` is refused with the import named.
4. The skill's kit table equals the schema; no skill names a chart kind.
5. `pnpm check` and `pnpm test` pass in `packages/ui`, `apps/web`, `services/assistant` and `services/titration`.

## Constraints

- Only the page kit changes: `ChartFromSpec`, the chart spec and the catalog stay for the pages that still use them (Sources until epic 08, the frozen block pages, reports).
- `Stat`, `StatRow`, `DataTable`, `Sentence`, `Part`, `Select`, `PeriodPicker`, `Button` stay.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting the ECharts adapter, the chart spec or its C# mirror (epic `09-chart-catalog-removal`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
