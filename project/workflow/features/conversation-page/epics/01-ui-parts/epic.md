# Epic 01 · Parts in `@helios/ui`

Feature: `conversation-page` · Status: see `state.json`

## Goal

The parts the conversation page needs and the library does not have exist in `@helios/ui`, each with its story, in light and dark: the orb that breathes, the Start composer with its starter tiles, the suggestions of what to ask next, a link in an answer that opens inside the product, the status line of a thread, and a message that waits.

## Why this is one testable unit

Someone without code knowledge opens Storybook and sees each part on its own, compares it with the artboard, and switches the theme. No page of the product is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-page up
```

Open: Storybook at http://localhost:6306. Ready when: the sidebar of Storybook lists the stories.

## Scenarios

### S1 · The orb

- Given: Storybook open on the orb story
- When: the person looks at it, then turns on "reduce motion" in the operating system or the browser's rendering tools
- Then: the orb shows the brand mark with a halo that breathes slowly; with reduced motion it is still

### S2 · The Start composer and the starters

- Given: Storybook open on the Start composer story and the starters story
- When: the person looks at them in light and dark
- Then: the composer shows the placeholder "Ask about your lab, or say what you want to make", Attach (disabled), a playbooks button reading "No playbooks" (disabled), the quiet note "Data as of 2026-10-06 04:12" and Send; under "Ways to start" there are four tiles, each showing an icon and a title: "Analyse something", "Write a report", "Follow up on a finding", "See our data" (the subtitle of each is its accessible description, not shown, as the artboard renders)

### S3 · Suggestions

- Given: Storybook open on the suggestions story
- When: the person looks at it and presses one
- Then: a group named "You could ask next" shows up to three pill buttons ("How many of them left with a test still pending?", "Split it by hospital", "Compare with Q2"); pressing one reports the pick in the Actions panel

### S4 · A link in an answer, a status line and a waiting message

- Given: Storybook open on the rich text story with an in-product link, the thread status line story and the waiting message story
- When: the person looks at each
- Then: the link is drawn as a link and reports a navigation instead of opening a new tab, while a link to another site still opens a new tab; the status line reads "Saved to the Library as version 1" in small muted text with a check, visibly different from an answer; the waiting message shows the person's text, the word "Waiting", "Send now" and a control to remove it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-orb` | S | none | The orb as a component: the brand mark with a halo, a breathing motion, still under `prefers-reduced-motion`; sizes for Start (large), "Worked for N s" (icon) and the live line |
| `02-start-composer-and-starters` | M | none | The roomy composer of Start (placeholder, Attach, playbooks button, quiet note, Send, all through the existing `Composer` parts) and the starter tiles ("Ways to start": icon in a series colour and title; the subtitle as accessible description) |
| `03-suggestions` | S | none | The group "You could ask next": up to three pill buttons with an icon; a pick calls back with its text |
| `04-in-product-link` | S | none | `RichText` takes a way to open links: an address inside the product goes to the caller's navigation, any other address keeps opening a new tab |
| `05-thread-status-line` | S | none | The status line of a thread (`cv-sys` on the artboards): small muted text with a check, not an answer |
| `06-queued-message` | S | none | A message that waits: the person's bubble marked "Waiting", with "Send now" and remove |

## Notes for the tickets

- Every ticket follows the library conventions: folder per component under `packages/ui/src/components/<name>/` with `<name>.tsx`, `<name>.stories.tsx`, `<name>.test.tsx`; export from `packages/ui/src/index.ts` (or `code.ts` for `RichText`); the "Assistant parts" section of `packages/ui/README.md` and the component table of `.agents/skills/ui/SKILL.md` list the new part. States the artboards do not draw are tagged `inferred` in Storybook (ADR 0012). Colours only from the theme contract.
- The artboards style these parts with `cv-*` classes in `docs/design/mockups/conversation-first/`; that stylesheet is the visual reference (pending row 232 folds it into the Design System later). There is no design-system `preview.html` for these parts, so no fidelity fixture is required; say so in the report.
- Validation of these tickets is offline: `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @helios/ui build`, and greps that the export and the story exist. Storybook is for the person in `/manual-validation`.
- Tests follow AGENTS.md rule 20: behaviour that is a rule (reduced motion, an in-product link never opens a new tab, at most three suggestions), not markup.
