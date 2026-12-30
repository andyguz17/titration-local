# Epic 03 · Pieces

Feature: `playbook-studio` · Status: see `state.json`

## Goal

A playbook draft shows what it is made of. The strip at the top of the studio lists the Guide, each analysis and each report; the expert picks a piece and sees its page previewed with the Organization's data. An analysis or a report made in a studio Conversation is a piece from the moment it exists, the expert adds and removes pieces by asking the Assistant, and a report shows which analysis fills each section and which parts its author writes. The playbook format learns to hold reports, so a playbook with a report can be installed and the Assistant can make that report.

## Why this is one testable unit

It is one walk in the web with one Conversation in the studio: look at the strip, pick a piece, ask for a choice, ask for a report, ask to remove a piece. Each result is seen in the strip and in the panel, and read back from `GET /playbook-drafts/{id}` (the `pieces` list).

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-studio up
```

Open: `http://localhost:5774`. Ready when: the home page shows its composer.

## Scenarios

### S1 · The strip

- Given: a Conversation in the studio whose draft was started from an analysis
- When: they look at the panel on the right
- Then: the strip shows `Guide for the Assistant` with `Always`, the analysis with `Analysis`, and `Add an analysis or a report`; the analysis is the selected piece and its page shows under the line `Preview with Northgate Health data`; pressing `Add an analysis or a report` puts the cursor in the composer

### S2 · Add a choice by asking

- Given: the studio with an analysis
- When: they ask the Assistant to let people choose one more thing at the top of the page
- Then: the new choice shows on the page with the Assistant's small orb beside it (pointing at it says `New in version …` with `Seen`); no tag reading `New` is drawn anywhere

### S3 · A second analysis and removing it

- Given: the studio with an analysis
- When: they ask for another analysis, then ask the Assistant to remove it from the playbook
- Then: the new analysis shows in the strip as soon as it exists, and leaves the strip after the removal; the analysis itself is still in the Conversation

### S4 · A report as a piece

- Given: the studio with an analysis
- When: they ask for a report people can make from it and pick the report in the strip
- Then: the strip shows the report with `Report`; the panel shows the line `Each section says where its content comes from. Numbers always come from an analysis.`, the report's sections, the analysis that fills each, and the parts left for the author as marked slots with `Left empty for the author.`

### S5 · Removing an analysis a report uses

- Given: a draft with an analysis and a report made from it
- When: they ask the Assistant to remove the analysis
- Then: the strip does not change; the Assistant explains that the report uses it (its wording is its own)

### S6 · No pieces left

- Given: a draft with one analysis and no report
- When: the analysis is removed by asking
- Then: the strip shows only the Guide and `Add an analysis or a report`, and the panel reads `No pieces yet` and `Ask for an analysis in the conversation. It shows here as the first piece.`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-piece-strip-ui` | M | none | `PieceStrip` in `@helios/ui`: the Guide, analyses, reports, the selected piece, a piece that does not run, `Add an analysis or a report`; story and tests |
| `02-analysis-as-piece` | M | `02-studio-and-draft/02-assistant-tools-and-context`, `03-pieces/01-piece-strip-ui` | An analysis is a piece from birth; `titration_add_playbook_piece` and `titration_remove_playbook_piece`; the strip and the previewed page in the web; the empty state |
| `03-report-as-piece` | L | `03-pieces/02-analysis-as-piece` | A report as a piece with its sections and slots; the playbook format gains reports; the removal refusal `used_by_report`; an installed playbook's report readable by the Assistant |

## Derived copy to raise as pending rows

Texts no board draws, or that differ from a board; each is marked "derived" in its ticket.

- `Analysis · does not run` and `Report · does not run`, the second text of a piece that does not run in the strip (`01-piece-strip-ui`); the group's accessible name `Pieces of the playbook`.
- `Ask for the Guide once the pieces are there.`, the Guide piece before a Guide is drafted (`02-analysis-as-piece`; the same line in `04-guide-and-source/03-guide-view`).
- `The figure from the analysis <analysis name>, with its data date.`, where the board reads "The table from the analysis" (`03-report-as-piece`).
- `Written by the Assistant`, the source line of a section of prose with no number (`03-report-as-piece`).
- The stale `New` tag of `Studio.dc.html` is not drawn: the mark is the Assistant's orb of `analysis-versions`.
