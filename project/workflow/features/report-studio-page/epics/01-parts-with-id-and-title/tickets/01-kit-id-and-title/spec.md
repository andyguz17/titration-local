# Ticket 01 · The kit requires an id and a title

Feature: `report-studio-page` · Epic: `01-parts-with-id-and-title` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-studio-page/brief.md` (decision 4; "Settled by logic" 13, 14 and 14a) and `docs/modules/03-report/report-studio-page/brief.md`
- `docs/decisions/0012-*.md` and `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md`
- GitHub issue #603 (`gh issue view 603`); its sentence about tables going in only when asked for is void
- The kit: `packages/ui/schemas/page-scope.v1.json`, `packages/ui/src/page/page.tsx` (`Sentence`, `Part`), `packages/ui/src/page/stat.tsx` (`StatRow`, `Stat`), `packages/ui/src/page/data-table.tsx`, `packages/ui/src/page/page-scope.ts`, `packages/ui/src/page/page-scope.test.ts`, `packages/ui/src/page/page-samples.ts`, the stories in `packages/ui/src/page/*.stories.tsx`, `packages/ui/README.md`
- What reads the schema outside the kit: `services/titration/Titration.Application/Analyses/WritePage/PageScope.cs`, `services/titration/Titration.Tests/Analyses/PageBlockKindsTests.cs`
- Every page source shipped in the repo: `services/titration/playbooks/*/analyses/*/page.jsx` (six playbooks), `.agents/skills/playbook-authoring/template/analyses/example-analysis/page.jsx` and `.agents/skills/playbook-authoring/SKILL.md`, the page sources inside `apps/web/frame-test/*.spec.ts`, `apps/web/src/artifact-frame/frame/*.test.tsx`, `services/titration/Titration.Tests/Analyses/Page*Tests.cs`, `services/titration/Titration.Tests/Reports/FirstReportTextTests.cs`, `services/titration/Titration.Tests/Playbooks/PlaybookPackageStudio.cs`
- The Assistant's knowledge: `services/assistant/.agent/skills/product/analysis-page/SKILL.md`, `services/assistant/.agent/skills/product/page-craft/SKILL.md`, `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`

## Requirement

The page kit states, in its schema and in its components, that every part of a page has a name and a title.

1. `packages/ui/schemas/page-scope.v1.json`: `id` is required on `Sentence`, `StatRow`, `DataTable` and `Part` (`StatRow` gains the prop); `title` is required on `Sentence`, `StatRow` and `Part` (`DataTable` already requires its `title`). The description of `id` stays what it is today ("the same in every version of the page and unique in it: 1 to 40 lowercase letters, digits and hyphens, starting with a letter"). The description of the new `title` says it is the name a person reads for the part.
2. The components of `packages/ui/src/page/` take the same props with the same requiredness. The `title` of a `Sentence`, a `StatRow` and a `Part` is a name: it is not drawn on the analysis page. `DataTable` keeps drawing its title as today.
3. The skill `product/analysis-page` teaches it as the way a page is written: every part has an id and a title a person reads; a chart is one `Part` (its heading, its drawing and its labels inside the same `Part`). Its component table and examples carry the props. It is written as if it had always been so.
4. Every page source shipped in the repo follows it: each `Sentence`, `StatRow`, `DataTable` and `Part` has an `id`, unique in its page, and a `title`; every chart is one `Part`; nothing of the page's own (plain markup, a component the page defines) stands at the first level under `AnalysisPage` outside a `Part`; a `Stat` alone at the first level and a control at the first level have an `id`; a `style` element at the first level stays where it is; an expression at the first level yields only kit components with their ids. This covers the six playbook pages, the playbook-authoring template, and the sample pages, stories and fixtures of `packages/ui` and `apps/web`. What a shipped page shows to a person does not change.

Brief, settled by logic 14a, quoted: "A `style` element at the first level is allowed and is not a block. An expression at the first level is allowed when everything it can yield is a kit component with its id; markup of the page's own yielded outside a `Part` is refused. A `Stat` alone at the first level is a block of numbers: its `id` is required there and its `label` is its title. A control (`Select`, `PeriodPicker`, `Button`) at the first level needs its `id` and no title; it never goes into a report."

## Acceptance

1. In `packages/ui/schemas/page-scope.v1.json`, the exports `Sentence`, `StatRow`, `DataTable` and `Part` each have a prop `id` with `required` true, and a prop `title` with `required` true.
2. A page source that uses `Sentence`, `StatRow` or `Part` without `id` or without `title` does not pass the type check of `@helios/ui`.
3. A `Sentence`, a `StatRow` and a `Part` rendered with a `title` do not draw that title; a `DataTable` draws its title as before.
4. In every `page.jsx` under `services/titration/playbooks/` and in the playbook-authoring template, each `Sentence`, `StatRow`, `DataTable` and `Part` has an `id` and a `title`, and no `id` appears twice in one page.
5. `services/assistant/.agent/skills/product/analysis-page/SKILL.md` lists `id` and `title` as required for `Sentence`, `StatRow`, `DataTable` and `Part`, says a chart is one `Part`, and no longer holds the sentence that an `id` is given "only when the page needs one".
6. The skills hold no wording of history ("no longer", "used to", "previously", "formerly", "anymore", "now requires").
7. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web test` and `pnpm --filter @titration/assistant test` are green.

## Constraints

- AGENTS.md rule 9 vocabulary: Assistant, Conversation; never "chat", "commit", "mapping", "import", "sync" in copy, names or skills.
- AGENTS.md rule 10: no new UI. The titles of `Sentence`, `StatRow` and `Part` are names and draw nothing; no shipped page changes how it looks.
- AGENTS.md rule 20: tests describe the rule (every part has an id and a title), not the earlier shape; tests of the optional `id` are rewritten, not kept beside the new ones.
- Brief, settled by logic 13, quoted: "`DataTable` has `title`; `Sentence`, `StatRow` and `Part` gain a required `title`; `id` becomes required on `Sentence`, `StatRow`, `DataTable` and `Part`. The title of a `Sentence`, a `StatRow` and a `Part` is a name, not drawn on the analysis page."
- Skills and tool descriptions for the Assistant are written as capabilities, never as what it cannot do or what used to exist; never script how the Assistant answers.
- No mocked data, no example data and no compared magic strings in product code.
- No migration of stored content: everything stored is wiped on deploy; shipped playbook pages and fixtures are fixed instead.
- `Stat`, `Select`, `PeriodPicker` and `Button` keep their props as they are in the schema (their `id` stays optional there: it is needed only at the first level of a page, which the check of ticket 02 enforces). The skill says so: a `Stat` alone at the first level and a control at the first level carry an `id`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The server refusing a page (`page_rejected`) and the MCP tool result: ticket `02-page-check-named-parts`.
- A block as `{ id, title, kind, fingerprint, line, order }`, the analysis API and the "New in version N" mark: ticket `03-blocks-by-id`.
- The report and the skill `product/report-from-analysis`: ticket `04-report-references-by-id`.
- The kind a part declares for the picker of the +: `report-studio-add-part`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green; so are `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test`, and `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` for the page sources and the schema the service's tests read.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
