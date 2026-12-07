# Ticket 03 · ui skill: consumer setup and composition

Feature: `shell-frame` · Epic: `06-decisions-and-rules` · Size: S · Depends on: `06-decisions-and-rules/01-adr-web-architecture`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: "The `ui` skill gains the consumer setup ..., the composition rule ... and a check against hand-rolled markup")
- `.agents/skills/ui/SKILL.md` as it is (sections: Where the design lives, Rules fixed by the design, Procedure for a UI change, Component library, Checks)
- `docs/decisions/0002-agents-md-and-skills.md` (skills are team procedures, provider-neutral), `docs/decisions/0012-helios-ui-component-library.md`, `docs/decisions/0013-web-app-architecture.md`
- `packages/ui/README.md` (consumer setup as the library documents it), `packages/ui/src/screens/shell-shell-dark-rail.screen.tsx`
- `apps/web/src/index.css`, `apps/web/src/theme.css`, `apps/web/index.html`, `apps/web/src/shell/Shell.tsx` (what the consumer setup and composition look like when done)
- `AGENTS.md` (rules 8, 10, 13)

## Requirement

`.agents/skills/ui/SKILL.md` gains two sections and one check, in the skill's existing voice and length discipline. "Consumer setup" (after "Component library"): the workspace dependency `@helios/ui: workspace:*`; the stylesheet order Tailwind, `@helios/ui/styles.css`, the app's own `theme.css` copied from `@helios/ui/themes/helios.css` (never imported); fonts Figtree and IBM Plex Mono loaded by the app; dark mode as the `dark` class on `html`; `checkTheme()` in development; the library builds before the app. "Composition" (next): the app composes, the library draws: a page in `apps/web` is library parts plus store reads, no custom CSS beyond layout utilities, no hand-written interactive element; the reference composition is `packages/ui/src/screens/shell-shell-dark-rail.screen.tsx`; a missing or wrong part is fixed in `packages/ui` and its fidelity test, never restyled in the app; the shell owns the router and the key handling (ADR 0013). Under "Checks", next to the hex grep, a grep that fails on hand-rolled markup in `apps/web/src`: raw `<button`, `<input`, `<select`, `<textarea`, `<table`, `<nav`, `<aside`, `<dialog`, `<kbd` elements outside test files, with the sentence that an exception is stated in the pull request. The skill links ADR 0013 and the app README instead of repeating them.

## Acceptance

1. Given the skill, when read, then it has headings "Consumer setup" and "Composition" and the existing headings are unchanged.
2. Given "Consumer setup", when read, then it names `workspace:*`, `@helios/ui/styles.css`, `theme.css`, `helios.css`, "copied", Figtree, IBM Plex Mono, the `dark` class and `checkTheme`.
3. Given "Composition", when read, then it names `shell-shell-dark-rail.screen.tsx`, says a gap is fixed in `packages/ui`, and links `docs/decisions/0013-web-app-architecture.md`.
4. Given "Checks", when read, then it has a grep command over `apps/web/src` matching the listed raw elements, and running that command on the built app returns nothing.
5. Given the skill, when read, then no provider name (Claude, Cursor, Copilot) appears (provider-neutral, ADR 0002).

## Constraints

- English; keep the skill under roughly twice its current length; one place for each thing (link, do not duplicate the ADR or the README).
- The check must be a copy-pasteable shell command that works in Git Bash on Windows.
- Follow the existing structure of the skill; do not add sections beyond the two named.

## Out of scope

- Other skills; `packages/ui` docs; `AGENTS.md`.

## Definition of done

- The new check command, run at the repository root, returns nothing on `apps/web/src`.
- No TODOs, no placeholders.
- Nothing committed; the report lists the files touched.
