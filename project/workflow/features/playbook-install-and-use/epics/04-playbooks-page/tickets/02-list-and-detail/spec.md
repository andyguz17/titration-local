# Ticket 02 · The Playbooks page: list and detail

Feature: `playbook-install-and-use` · Epic: `04-playbooks-page` · Size: M · Depends on: `02-catalog-in-the-service/04-catalog-endpoints`, `04-playbooks-page/01-ui-requirement-and-piece-lines`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md` (Scope, Behaviour, States, scenarios S1 and S2)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` (decisions 7, 10, 11, 12; "Contracts fixed here": the two `GET` endpoints and "Copy")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` and `apps/web/README.md` (sections "Layers", "Rules", "Titration types", "Stores")
- `docs/design/modules/12-playbooks/brief.md`, "Walkthrough and why" point 1 and "Deliberately hidden"
- Artboards in `docs/design/mockups/conversation-first/project/`: `Playbooks.dc.html` (P1), `Playbooks-Empty.dc.html` (P11), `Conversations-Loading.dc.html`, `Conversations-Error.dc.html`, `Conversations-No-Result.dc.html`
- `apps/web/src/pages/tasks/TasksLanding.tsx`, `TasksStates.tsx`, `routes.tsx`, `apps/web/src/stores/tasks.ts`, `apps/web/src/services/tasks/index.ts` (the list and detail, its store and its service to imitate)
- `apps/web/src/pages/conversations/ConversationsStates.tsx` (the loading pattern and the failed list with its retry)
- `apps/web/src/shell/entries.ts` (the `entries` table: every route is built from it), `apps/web/src/shell/router.tsx`, `apps/web/src/shell/router.test.ts` (line 85 asserts `/playbooks` opens no page)
- `apps/web/src/services/titration/index.ts` and the generated `openapi.gen.ts` (the types of `GET /playbooks` and `GET /playbooks/{id}`)
- `packages/ui/src/components/requirement-line/` and `piece-line/` (ticket 01), `packages/ui/README.md` section "List and detail"

## Requirement

The page **Playbooks** exists at `/playbooks` and `/playbooks/<id>`. It reads `GET /playbooks` for the list and `GET /playbooks/{id}` for the detail through the generated client, for the Organization of the session, and shows them as P1 draws. It changes nothing: Install is drawn in the state the data gives it and does nothing yet (ticket 03 makes it work).

**Head.** Title `Playbooks`. Lede, exactly: `Ready-made analyses and reports on one topic, built with clinical experts. The Assistant uses the ones you install whenever a question fits.` The button `New playbook`, disabled.

**List** (left). A filter with three items in this order, each with its count: `All`, `Installed`, `Available`. All counts every playbook; Installed counts the ones whose `state` is `installed`; Available counts every other one. `All` is chosen on entry. A search with the placeholder `Search playbooks`. One row per playbook, in the order the service gives (by name): the name, one line `<topic> · 1 analysis` or `<topic> · N analyses`, and a tag from `state`:

| `state` | Tag |
|---|---|
| `installed` | `Installed` |
| `ready` | `Ready to install` |
| `missing` | `1 thing missing` when `missingCount` is 1, `N things missing` otherwise |
| `unchecked` | `Not checked` |

**Detail** (right), from top to bottom as P1:

1. The name; under it one line `<madeBy> · v<version> · <topic>`; at the right, the action: `Install` (enabled when `state` is `ready`; disabled when `missing`, with the text `Your data is missing 1 thing` or `Your data is missing N things` next to it as P1 draws; disabled when `unchecked`) or, when `state` is `installed`, `Remove` drawn disabled until ticket 03.
2. The summary.
3. `Questions it answers`: each question as plain text.
4. `What is inside`: one piece line per entry of `pieces`, in the order given, with the piece's name and its one line. For an analysis the line reads `Analysis · <line>`; for the Guide the line is shown as given.
5. `What it needs from your data`, with `N of M available` beside the title (N = requirements whose state is `available`, M = all of them), then one requirement line per requirement with its `label` and a note: `Available` for `available`; `Not in your data yet. <neededFor>` for `missing`; `Not checked` for `unchecked`.

**Address.** `/playbooks` selects the first row of the list and replaces the address with `/playbooks/<id>`. Clicking a row opens `/playbooks/<id>`; that address opened directly shows the same playbook selected. The filter and the search are not in the address and do not change the selection: the detail stays on the selected playbook even when its row is filtered out.

**States.**

| State | What shows |
|---|---|
| The list is being read | The head, and placeholder bars in place of the rows and of the detail, with `aria-busy`, as the Conversations loading pattern (no spinner, no text). The filter shows no counts and the search is disabled |
| No playbooks at all | The head stays, and as P11 draws: `No playbooks yet` and `Playbooks made with clinical experts are listed here as they are released. Until then the Assistant answers from your data.` No row, no detail |
| The list could not be read | In place of the list and detail: `Playbooks could not be loaded`, `Something went wrong while reading the list.` and the button `Try again`, which reads the list again |
| The search matches no row | In place of the rows: `No playbook matches this search`. The filter, the search and the detail stay |
| The chosen filter has no row and the search is empty | In place of the rows: `No playbooks installed` under Installed, `Every playbook is installed` under Available |
| The detail is being read | Placeholder bars in the detail, `aria-busy` |
| The detail could not be read | In the detail: `Could not load this playbook.` and `Retry`, which reads it again |
| The id is unknown (404) | In the detail: `This playbook does not exist.` and the link `All playbooks` to `/playbooks`. No row is selected |

## Acceptance

1. `http://localhost:5474/playbooks` shows the heading `Playbooks`, the lede above word for word and a disabled `New playbook`.
2. With the two samples the filter reads `All 2`; `Installed` and `Available` add up to 2; the list has two rows in the order `GET /playbooks` gives, each with its name, `<topic> · <n> analysis|analyses` and its tag.
3. The row of `example-missing-data` is tagged `1 thing missing`.
4. Opening `/playbooks` ends at `/playbooks/<id of the first row>` with that row marked selected; opening `/playbooks/example-missing-data` directly shows that playbook's detail and its row selected.
5. The detail shows name, `<madeBy> · v<version> · <topic>`, summary, every question, every piece and every requirement that `GET /playbooks/{id}` returns.
6. For `example-missing-data`: `Install` is disabled, `Your data is missing 1 thing` shows, `What it needs from your data` shows `N of M available` with N = M − 1, and exactly one requirement line has a note starting with `Not in your data yet.`
7. Choosing `Installed` or `Available` narrows the rows to that group; typing in the search narrows the rows to those whose name or topic contains the text, ignoring case; a text that matches nothing shows `No playbook matches this search`.
8. Component tests in `apps/web/src/shell/PlaybooksPage.test.tsx` with these exact names pass: `shows No playbooks yet when the catalog is empty`, `shows placeholder rows while the list loads`, `shows that the list could not be loaded and reads it again on Try again`, `selects the first playbook on entry and puts its id in the address`, `says a playbook does not exist at an unknown id`, `tags a playbook that was not checked as Not checked with Install disabled`.
9. Every request of the page carries the Organization of the session: the test `reads the list and the detail for the Organization of the session` in the same file asserts the `X-Organization-Id` of the two reads and passes.
10. `apps/web/src/shell/router.test.ts` no longer lists `/playbooks` among the paths that open no page, and asserts that `/playbooks` and `/playbooks/x` open the Playbooks page.

## Constraints

- Copy of the brief's "Copy" list is binding and used word for word. Artboard copy is guidance: where they differ, the brief wins.
- Report pieces drawn in P1 are not built: no "report" in a row's line, no report piece line. The playbooks drawn in P1 (Tests Pending at Discharge and the rest) do not exist; nothing is seeded or hard-coded. Tests use fixtures; the page shows only what the service returns.
- "Available", never "Available · receiving" (decision 11).
- An entry `playbooks` (`/playbooks`, label and head `Playbooks`, the icon the menu item already uses) is added to the `entries` table so the route, the page title and the page's name for the Assistant come from one place; `/playbooks/:id` is a second route to the same page. The menu item stays without `leads` in this ticket (ticket 04 enables it); tests that count entries or read the Assistant's page names are updated to the new truth (AGENTS rule 20).
- A store `playbooks` (`apps/web/src/stores/playbooks.ts`, not persisted) and a service module `apps/web/src/services/playbooks/` hold the reads, as Tasks does; pages never call the service directly. Types come from the generated client through named aliases in `src/services/titration/index.ts`, never written by hand. If a field this spec names is called differently in the generated types, the generated name is used and the report says so.
- The list is read without `fresh`.
- List and detail from `@helios/ui` (`PageHead`, `Segmented`, `SegmentedItem`, `SegmentedCount`, `ListSearch`, `ListDetail`, `Badge`, `Skeleton`, `Empty`, the two components of ticket 01). No modal, no card, no boxed banner, no hand-rolled markup (the grep of the `ui` skill stays empty), tokens only. A missing part is fixed in `packages/ui`, never restyled in the app.
- Decisions the brief leaves open, taken here (analyst):
  - Available = every playbook that is not installed (P1 counts the one with a missing thing under Available).
  - `Your data is missing N things` and the row line without analyses (`<topic>` alone when `analyses` is 0) follow the singular forms of the brief.
  - A missing requirement's note is `Not in your data yet. ` followed by `neededFor` (P1's sentence shape); an available one says `Available`; an unchecked one says `Not checked`.
  - `N of M available` is hidden when any requirement is `unchecked`.
  - The search looks at name and topic. Filter and search are page state, not address.
  - The texts of the failed list mirror Conversations (`ConversationsFailed`); the failed and unknown detail mirror Tasks (`TasksNotice`, `TaskMissing`); `No playbook matches this search`, `No playbooks installed` and `Every playbook is installed` are new.
  - If `Playbooks-Empty.dc.html` is not in the folder: the two texts are drawn with `Empty` under the head, in place of the list and detail.
  - An installed playbook's detail shows `Remove` (disabled in this ticket) and `Questions it answers`; ticket 03 turns that into its final form.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization; never "chat", "tenant", "mapping", "import", "sync".
- No protected health information in a console message or an error text; a failure shows the fixed texts above, never the service's message.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Install, Remove, Try it now, `Installing`, the failure line, `Check again` (ticket 03).
- The menu entry and "Browse playbooks" (ticket 04).
- New playbook doing anything (`playbook-studio`), versions (`playbook-update`), topics as a filter, any order other than the service's.
- Any change to `services/titration` or its OpenAPI document.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `apps/web/README.md`: a row for the `playbooks` store in "Stores" and a short "Playbooks page" section (addresses, what it reads, the states).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched. Note for the orchestrator: the web serves `packages/ui/dist`, so `pnpm --filter @helios/ui build` runs before the stack validation.
