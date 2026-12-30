# Epic 05 · Places for text and typing

Feature: `report-studio-page` · Status: see `state.json`

## Goal

A person with a report open types their own text in the page. The two dashed places for text ("Opening" and "For decision") take typing where they are; what was typed shows inside a thin accent border with the tag "Typed by you"; the person can open it again, and can open a text the Assistant wrote and change it by hand. Leaving the place with something changed is exactly one version of the report, and the version button says "Edited · <title>".

## Why this is one testable unit

It is one walk on the report page, with a report made through the product: click a dashed line, type, click elsewhere, read the page and the version button. Nothing but the browser is needed; the report's address in the service confirms the count of versions.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-studio-page up
```

Open: `http://localhost:5974`. Ready when: the home page shows its composer.

## Scenarios

### S1 · The two places

- Given: a report just created from a saved analysis, open on the right
- When: the person reads the page
- Then: under the "Prepared by" line there is one full-width dashed line with a pen icon reading `Write an opening here, or ask the Assistant to write it`, and before Source another reading `Write what you want the committee to decide`; the pointer over each is the text cursor

### S2 · Type

- Given: the dashed line of the opening
- When: the person clicks it, types two sentences, and then clicks elsewhere on the screen
- Then: while they type the version button does not change; after they leave, the two sentences are on the page where the dashed line was, inside a 1 px accent border with the tag `Typed by you` on the border at the top right; the rest of the page keeps its order; the version button shows the next version and `Edited · Opening`; the list of versions has exactly one more row; the conversation gains no line

### S3 · Leave without a change

- Given: the dashed line "Write what you want the committee to decide", and a text already typed
- When: the person clicks the dashed line and leaves without typing, then clicks the typed text and leaves without changing it
- Then: the dashed line is still there, the typed text is as it was, and the report has no new version; the same when they type something and press Escape: what was typed since the field opened is discarded

### S4 · Type again, and empty it

- Given: the text typed in S2
- When: the person clicks it, adds a sentence and leaves; then clicks it again, deletes everything and leaves
- Then: the first leaves one more version (`Edited · Opening`) with the three sentences under `Typed by you`; the second leaves one more version (`Edited · Opening`) and the dashed line `Write an opening here, or ask the Assistant to write it` is back

### S5 · The Assistant's text by hand

- Given: a text the Assistant wrote at the place "For decision" (plain text of the page, no border, no tag)
- When: the person clicks it, changes a word and leaves
- Then: the text shows inside the accent border with the tag `Typed by you`, and the version button shows the next version and `Edited · <the title the Assistant gave that text>`

### S6 · A change that cannot be kept

- Given: the service does not answer the write
- When: the person types in a place for text and leaves
- Then: the page is as it was before they typed (the dashed line, or the earlier text), the report has no new version, and one error line shows in the report panel, the one the panel shows when a version of an analysis cannot be kept

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-place-and-typed-components` | M | none | In `packages/ui`: the place for text and the typed text with its tag, both able to become an editing field in place; stories and tests |
| `02-typing-in-the-page` | M | `05-places-and-typing/01-place-and-typed-components`, `03-report-content-blocks/03-endpoints`, `03-report-content-blocks/04-places-in-new-report` | Typing on the report page: open a place, a typed text or an Assistant's text; one version on leaving changed; "Edited · <title>"; the failure form |
