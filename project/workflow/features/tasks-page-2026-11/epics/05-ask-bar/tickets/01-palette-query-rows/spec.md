# Ticket 01 · The palette accepts rows that depend on what is typed

Feature: `tasks-page` · Epic: `05-ask-bar` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0013-web-app-architecture.md` (the shell owns routing and keys; the shell never imports a page)
- The artboard `Ask-Bar-Task` in `docs/design/mockups/tasks/`
- `apps/web/src/shell/Palette.tsx` and its test, `apps/web/src/stores/palette.ts` and its test (`registerItems`, `unregisterItems`), `apps/web/src/shell/currentPage.ts`, `apps/web/src/shell/boundary.test.ts`, `apps/web/src/shell/shortcuts.ts`, `apps/web/src/shell/platform.ts`
- How the app wires things at start-up without the shell importing pages: `apps/web/src/shell/entries.ts`, `apps/web/src/shell/router.tsx`

## Requirement

The palette store gains a second kind of contribution beside the static items: a source registers a function that receives the typed text and the current page and answers nothing, or a group to show: a heading, its rows (title, a second line that may mark one part in bold, an icon, a key hint, enabled or disabled) and what each row does. The palette:

- asks every registered source on each change of the text; a source that answers nothing costs nothing visible;
- when a source answers a group, shows that group first and hides the palette's own Commands, Items and Ask rows for that text (the text belongs to the source); the first enabled row is active, Enter runs it, the arrow keys move between enabled rows, and a row may also declare that Tab runs it;
- shows in its footer the key hints the group declares, disabled ones greyed, beside "Esc close";
- closes after a row runs.

Registration and removal follow `registerItems` and `unregisterItems`. A source is registered once at application start by its module, through the same seam the modules already use to give the shell their routes, so the row is available on every page and the shell imports no page.

With no source answering, the palette is exactly as before.

## Acceptance

1. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green, with tests for: a source that answers a group (the group shows first, the own groups are hidden, Enter runs the active row, Tab runs the row that declares it, a disabled row is skipped and not run); a source that answers nothing (the palette as before); unregistering.
2. The boundary test still passes.
3. In the running app, the Ask bar opened with Ctrl K and the text "ana" shows what it showed before: its commands, items and the Ask row.

## Constraints

- The shell owns the keys: a source declares what Enter and Tab do, it never listens to the keyboard itself.
- No new dependency. The static items keep working unchanged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Tasks row itself (ticket 02).
- ⌘Enter behaviour: it is only a disabled hint a group may declare.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
