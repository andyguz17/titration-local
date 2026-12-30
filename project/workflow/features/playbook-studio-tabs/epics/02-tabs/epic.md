# Epic 02 · Tabs

Feature: `playbook-studio-tabs` · Status: see `state.json`

## Goal

The studio shows one folder tab per analysis and the open one fills a fixed panel. Past four, the rest are under "N more". The views are Analyses, Details and Source, and the top bar says "Playbook studio".

## Why this is one testable unit

Everything is seen on one page, the studio of a playbook, with test playbooks of one, three and seven analyses.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-studio-tabs up
```

Open: http://localhost:6074. Ready when: the Start page shows. Test playbooks are made with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py <run> new` (it prints the address of the studio) and removed with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/pb.py <run> clean`.

## Scenarios

### S1 · Switch

- Given: a playbook with three analyses
- When: the person picks the second tab
- Then: the panel shows the second analysis; the header and the version line do not change

### S2 · Many analyses

- Given: a playbook with seven analyses
- When: the person opens "3 more" and picks one
- Then: it becomes the fourth tab and is open; the one that was there is in the list; the tabs still say "3 more"

### S3 · Another analysis

- Given: the studio
- When: the person presses +
- Then: the cursor is in the composer, ready to describe the analysis; nothing is sent

### S4 · A long analysis

- Given: an analysis longer than the panel
- When: the person scrolls it
- Then: only the analysis moves; header, version line and tabs stay

### S5 · The views

- Given: the studio
- When: the person opens Details, then Source
- Then: Details shows the name, what it is for and the questions; Source shows the files; there is no Try it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-folder-tabs` | M | none | The folder tabs in packages/ui |
| `02-studio-label` | S | none | "Playbook studio" in the top bar |
| `03-three-views` | M | none | Analyses, Details, Source |
| `04-tabs-and-panel` | M | `02-tabs/01-folder-tabs`, `02-tabs/03-three-views` | The studio with tabs in a fixed panel; the strip is retired |
| `05-composer-words` | S | none | The line under the composer |
