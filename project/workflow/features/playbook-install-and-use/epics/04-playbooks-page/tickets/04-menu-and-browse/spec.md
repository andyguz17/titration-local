# Ticket 04 · The menu entry and Browse playbooks

Feature: `playbook-install-and-use` · Epic: `04-playbooks-page` · Size: S · Depends on: `04-playbooks-page/02-list-and-detail`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md` (Scope: "The Playbooks page from the menu"; Out: the questions on Start)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` (Scope: "the menu entry enabled; Browse playbooks on Start wired"; Out: `conversation-playbook-questions`)
- `AGENTS.md` (rules 1, 2, 9, 10, 20)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/shell/entries.ts` (the `menu` list at line 74: an item without `leads` is drawn disabled; `owns` marks it current), `apps/web/src/shell/AppSidebar.tsx`
- `apps/web/src/shell/AppSidebar.test.tsx` (lines 47 to 56 the disabled items, line 77 the paths that mark no item, line 142 "keeps the page when ... is pressed"), `apps/web/src/shell/router.test.ts` (line 93 the items without a destination)
- `apps/web/src/pages/conversation/NoPlaybooksYet.tsx`, `StartPage.tsx`, `StartAsk.tsx` (line 13 and 54 to 59: "No playbooks", which stays), `apps/web/src/shell/StartPage.test.tsx` (lines 91 to 96 and 141 to 150)
- `apps/web/src/shell/InAppLink.tsx` (how a library part becomes a link inside the product)

## Requirement

The item **Playbooks** of the menu leads to the Playbooks page and is marked current on it, and **Browse playbooks** on Start leads there too.

- Menu: `Playbooks` is enabled, opens `/playbooks` (which lands on `/playbooks/<id of the first playbook>`, ticket 02) and is the current item on `/playbooks` and on every `/playbooks/<id>`. `Search` and `Library` stay disabled.
- Start: `Browse playbooks` in the section "No playbooks yet" is enabled and opens `/playbooks`. Everything else on Start is unchanged: the section title `No playbooks yet`, its sentence, and the composer's `No playbooks` button, still disabled.

## Acceptance

1. Clicking `Playbooks` in the menu from any page opens the Playbooks page, and the item has `aria-current="page"` there and at `/playbooks/example-missing-data`.
2. `Search` and `Library` are still `aria-disabled` and pressing them keeps the page.
3. On `/`, `Browse playbooks` is a link that is not disabled; clicking it opens the Playbooks page.
4. On `/`, the composer still shows a disabled `No playbooks` button, and the heading `No playbooks yet` with its sentence is unchanged.
5. The tests that asserted the old truth say the new one: in `AppSidebar.test.tsx` the disabled items are `Search` and `Library`, `/playbooks` is no longer among the paths that mark no item, a test asserts Playbooks is current at `/playbooks` and `/playbooks/x`, and "keeps the page when ... is pressed" covers `Search` and `Library` only; in `router.test.ts` the items without a destination are `Search` and `Library`; in `StartPage.test.tsx` `Browse playbooks` is a link to `/playbooks` and the `No playbooks` assertions are untouched.

## Constraints

- The menu item gets its destination from the `entries` table (`leads: "playbooks"`, `owns: "/playbooks"`), like Tasks. No second list of routes.
- `Browse playbooks` stays the same library part (`SectionAction`), rendered as an in-product link; no hand-rolled anchor or button.
- The component and file keep the name `NoPlaybooksYet`; its comment is corrected to say Browse playbooks opens the Playbooks page (AGENTS rule 13).
- The sentence under "No playbooks yet" on Start is not edited, although it mentions making your own. (analyst: Start's playbooks section belongs to `conversation-playbook-questions`)
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization; never "chat", "tenant", "mapping", "import", "sync".
- Tokens and `@helios/ui` parts only; no modal, no card.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Questions of installed playbooks on Start, and the composer's playbooks button (`conversation-playbook-questions`).
- `Search` and `Library`.
- A keyboard shortcut for Playbooks.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `apps/web/README.md`: any sentence that says Playbooks has no destination or that Browse playbooks waits is corrected; the "Playbooks page" section says how the page is reached.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
