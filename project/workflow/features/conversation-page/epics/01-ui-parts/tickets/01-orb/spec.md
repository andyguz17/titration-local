# Ticket 01 · The orb

Feature: `conversation-page` · Epic: `01-ui-parts` · Size: S · Depends on: none

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Behaviour", Start and Asking; "Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Settled by logic", The orb) and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/01-ui-parts/epic.md` (S1, "Notes for the tickets")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Procedure for a UI change", "Component library", "Checks")
- `docs/decisions/0012-helios-ui-component-library.md` (inferred states)
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" points 1 and 2, "Patterns fixed here"
- Artboards in `docs/design/mockups/conversation-first/project/`: `Main-Empty.dc.html` (`.cv-orb` with `.cv-halo` on Start), `Quick-Fact.dc.html` (the mark inside "Worked for 4 s", `.cv-work img`), `Artifact-Making.dc.html` (the live line, `.cv-work--live img`), and `conversation-first.css` (the last `.cv-orb`, `.cv-halo`, `cv-breath`, `cv-breath-halo`, `cv-breathe` rules and their `prefers-reduced-motion` blocks; "Orb, take 3" is the one that counts)
- `packages/ui/src/components/sidebar/brand.tsx` (`BrandLogo`: the mark is the app's asset, the library ships no raster mark) and `packages/ui/src/components/sidebar/sidebar.stories.tsx` (the placeholder disc the stories draw for it)
- `packages/ui/src/components/spinner/spinner.tsx` (how a part stops its motion under reduced motion), `packages/ui/src/index.ts`, `packages/ui/README.md` ("Assistant parts")

## Requirement

`@helios/ui` gains the orb as a component, `Orb`, in `packages/ui/src/components/orb/`. It draws the brand mark the consumer gives it, in the three places the artboards draw it:

- On Start (`Main-Empty.dc.html`): large, the mark in front of a halo in the brand blue. The mark and the halo breathe slowly; hovering the orb quickens the breath and widens the halo, as "Orb, take 3" of the stylesheet draws it.
- Inside "Worked for N s" (`Quick-Fact.dc.html`): the mark at icon size, with no halo and no motion.
- In the live line while the Assistant works (`Artifact-Making.dc.html`): the mark at icon size, breathing.

When the person asks the system for reduced motion (`prefers-reduced-motion: reduce`) the orb is still in all three places. The orb is decoration: it has no accessible name and assistive technology skips it; the text beside it carries the meaning.

## Acceptance

1. `Orb` is exported from `@helios/ui`.
2. Storybook has the stories "Assistant/Orb › Start" (`Start`), "Assistant/Orb › Worked" (`Worked`, the icon-size orb beside the text "Worked for 4 s") and "Assistant/Orb › Live" (`Live`, the icon-size orb beside the text "Counting pending tests by service"). They render in light and dark with the theme's colours.
3. In `Start` the mark and its halo breathe; in `Live` the mark breathes; in `Worked` nothing moves. A unit test named `Orb > breathes on Start and in the live line and stays still beside Worked` covers it.
4. With reduced motion nothing moves in any of the three. A unit test named `Orb > is still under reduced motion in every use` covers it.
5. No file under `packages/ui/src/components/orb/` contains a hex colour.
6. `packages/ui/README.md` ("Assistant parts") and the component table of `.agents/skills/ui/SKILL.md` name `Orb`.
7. `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` exit 0.

## Constraints

- Library conventions: `orb.tsx`, `orb.stories.tsx`, `orb.test.tsx` in the folder; a `data-slot` on the root as the other parts have; export from `packages/ui/src/index.ts`.
- The mark is the consumer's asset, given the way `BrandLogo` takes it. The library ships no raster mark; the stories draw the placeholder disc the sidebar stories use.
- Colours only from the theme contract: the halo is the brand blue of the theme in light and dark. No hex, no new colour token.
- The motion is the breath of the stylesheet's last orb rules. The aurora, the ripples and the orbiting dots of the earlier takes in the same stylesheet are not built.
- The `cv-*` stylesheet is the visual reference (pending row 232). There is no design-system `preview.html` for the orb, so no fidelity fixture is required; say so in the report.
- Rule 20: the tests guard the two rules above (where it breathes, still under reduced motion), not markup.
- Rule 9: in any text of the stories it is the Assistant, never "chat".
- Rule 10: build only what the artboards draw; a state they do not draw is tagged `inferred` in Storybook (ADR 0012).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Using the orb on Start (`03-start-and-conversation-page/03-start-page`) or in the thread (`03-start-and-conversation-page/04-conversation-page`). Any change in `apps/web`.
- The drifting light behind the orb on Start (`.cv-main--air` on the artboard): it belongs to the page, not to this part.
- The line of `docs/design/01-design-system.md` that says the glyph never animates (`05-retire-dock-ask-palette-home/05-roadmap-and-design-system`).
- The words "Worked for N s" and the live line themselves: they stay with `Trace`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched and says that no fidelity fixture applies.
