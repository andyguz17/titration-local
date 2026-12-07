# Epic 01 · The parts of the frame in `@helios/ui`

Feature: `shell-frame` · Status: see `state.json`

## Goal

The component library has the four parts the new frame needs and did not have: a title in the top bar, a bell with a count, the Recent section of the menu, and the split of a conversation column and an artifact panel. Each one is seen in the catalog in light and dark.

## Why this is one testable unit

The catalog (Storybook) is a page anyone can open: each part has its own stories, and what is checked is what is seen there. Nothing of the application is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py shell-frame up
```

Open: http://localhost:6106. Ready when: the catalog lists "Patterns/Topbar", "Components/Sidebar" and "Patterns/Split".

## Scenarios

### S1 · The title in the top bar

- Given: the catalog, story Patterns/Topbar › With title
- When: the person looks at the top bar
- Then: the title "Pending tests at discharge" is at the left on one line, and the theme toggle and the avatar are at the right

### S2 · The bell

- Given: stories Patterns/Topbar › Bell and Bell no count
- When: the person looks at each
- Then: the first shows a bell with the number 2 before the theme toggle; the second shows the bell with no number

### S3 · The Recent section

- Given: story Components/Sidebar › Recent
- When: the person looks at the menu
- Then: under the label "Recent", with "See all" beside it, there are five one-line rows; the long name is cut with an ellipsis; one row is marked as current

### S4 · The split

- Given: story Patterns/Split › Default in a 1440 px wide window
- When: the person scrolls the artifact panel, then opens story Artifact closed
- Then: the conversation column is 440 px wide and does not move while the panel scrolls; its foot stays docked; in Artifact closed the column takes the full width

### S5 · Dark

- Given: any of the stories above
- When: the person switches the catalog to the dark theme
- Then: the part keeps its layout and uses the dark colours

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-topbar-title` | S | none | A title slot in the top bar |
| `02-bell` | S | none | A bell with a count for the top bar |
| `03-sidebar-recent` | S | none | The Recent section of the menu |
| `04-split` | M | none | The conversation column and artifact panel container |
