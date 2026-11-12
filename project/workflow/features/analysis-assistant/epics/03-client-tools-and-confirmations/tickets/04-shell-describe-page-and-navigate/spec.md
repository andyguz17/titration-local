# Ticket 04 · Shell client tools: describe the page and navigate

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Size: M · Depends on: `03-client-tools-and-confirmations/03-web-client-tool-registry-and-action-lines`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decision 3 and the answer about pages not yet open: Shell tools are always there, page tools appear on arrival within the same turn)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/shell/clientTools.ts` (ticket 03), `currentPage.ts`, `pageKind.ts`, `entries.ts`, `router.tsx`, `AssistantDock.tsx`, `src/stores/analyses.ts` (the analysis names known to the library)
- `services/assistant/.agent/skills/tool-choice/SKILL.md` and `page-*` guides (what the guides promise these tools do)

## Requirement

Two client tools registered by the Shell on every page, so the Assistant can always say where the person is and take them somewhere.

`describe_page` (readOnly): input `{}`; result `{ kind, label, path, item?, segments?: [{ label, path, current }], unsaved?: boolean }` plus, when the page registered a describer through `registerPageDescriber(fn)` (a second export of `clientTools.ts`), its `state` object. The Shell describer alone covers Home and the library; the Analysis describer arrives with epic 04. `line`: "Read the page <label>".

`navigate`: input `{ path: string }` or `{ analysis: string, segment?: string }` (analysis by id or by exact name among the analyses the store knows; a name that is not loaded is looked up by `listFolders` and `listAnalysesInFolder` of the analyses service, then matched exactly, case-insensitive). The tool navigates with the router (no reload), waits until the route rendered (the page's `useCurrentPage()` label settled or 5 s), and returns `{ path, label, kind }` as the new page; the result also carries `clientTools` of the new page, and the resume request's `context` is the new page's, so the turn continues with the new tools. Unknown paths (not in the sidebar entries nor an analysis route) fail with "There is no page at <path>"; an unknown analysis name fails with "No analysis named <name>". `line`: "Opened <label>".

Both tools are declared in every turn; their descriptions list the known routes: `/`, `/analyses`, `/analyses/new`, `/analyses/<id>/editor|data|document|runs|history|publish`, plus the sidebar entries.

## Acceptance

1. Given Home, when the Assistant calls `describe_page`, then the result has `kind` `home`, `label` `Home`, and the step line reads "Read the page Home".
2. Given Home, when the person sends "Open the analysis Pending by weekday", then the browser is on `/analyses/pending-by-weekday/editor` without a reload, the chip reads "On Pending by weekday · Editor", the step line reads "Opened Pending by weekday · Editor", and the Assistant's answer confirms it.
3. Given the Editor, when the person sends "Go to its runs", then the browser is on `/analyses/pending-by-weekday/runs`.
4. Given "Open the analysis Nope nope", when it runs, then the step shows the failure "No analysis named Nope nope" and the Assistant says it could not find it.
5. Given a navigation from Home to an analysis in a turn that declared no Analysis tools, when the turn resumes, then the resume request's `context.clientTools` includes the Analysis page's tools once epic 04 registers them (verified now by the unit test with a fake page registering a tool on mount).
6. Given a turn on the library, when `describe_page` runs, then `item` is absent and `kind` is `analyses`.

## Constraints

- Navigation uses the router; never `window.location`.
- Vocabulary in lines: Opened, Read the page; segment labels as the page shows them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Analysis page tools and the Analysis describer (epic 04 ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
