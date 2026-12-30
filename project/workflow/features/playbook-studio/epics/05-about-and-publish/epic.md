# Epic 05 · About and Publish

Feature: `playbook-studio` · Status: see `state.json`

## Goal

The expert reviews the playbook as the next laboratory will read it and publishes it. About shows the name, what it is for, what is inside, the questions it answers, the choices people get, what it needs from the data (worked out from the pieces and checked against this Organization) and who can install it (this Organization). Publish is off, with its reason, while there is no analysis, the Guide is not written yet, a question is open or a piece does not run. When nothing holds it, one press publishes the playbook for the Organization as version 1.0.0 and installs it in the same step; the conversation leaves the studio.

## Why this is one testable unit

It is one walk in the web on a draft: open About, change the name and a question, read the list of what it needs, press Publish, then find the playbook in Playbooks as installed. Every part also answers through the service's routes (`/playbook-drafts/{id}/requirements`, `/about`, `/publish`, `/playbooks`), so someone with a browser and `curl` can check it without reading code.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-studio up
```

Open: `http://localhost:5774`. Ready when: the home page shows its composer.

## Scenarios

### S1 · What it needs, worked out

- Given: a draft whose analysis reads laboratory reports of the Organization
- When: they open About
- Then: under "What it needs from the data" the hint reads "Worked out from the page. Anyone installing it sees this list checked against their own data." and each line reads in plain words with "Northgate Health has it"; nobody typed the list, and `GET /playbook-drafts/{id}/requirements` answers the same entries with `met` true

### S2 · About, edited in place

- Given: the draft open on About
- When: they press the name, type another and press Enter; press "Add a question", type one and press Enter
- Then: the name and the question stay after a reload; a name another playbook of the Organization already has is refused in place and the earlier name is kept; "Who can install it" reads "Northgate Health" with the hint "A playbook made here is for this Organization." and offers no choice

### S3 · Publish is off, with its reason

- Given: a draft with one question for the expert still open in the Guide
- When: they open About
- Then: the note reads "Publish is off: 1 question for you is still open in the Guide" / "Answer it in the conversation, or tell the Assistant it does not apply." with "Go to the Guide", the Publish button is disabled and its title says why, and `POST /playbook-drafts/{id}/publish` answers 409 `open_questions`

### S4 · Publish

- Given: a draft with an analysis, no open question and every piece running
- When: they press Publish
- Then: the conversation says "Published for Northgate Health and installed · version 1.0.0" with "See it in Playbooks", the line under the composer is gone, the panel reads "Playbook · version 1.0.0 · published for Northgate Health" with "Installed" in place of Publish and no bin; the Playbooks page lists it as Installed and no longer as Draft; another Organization does not see it

### S5 · Publish does not work

- Given: a draft ready to publish and the service not answering the publish
- When: they press Publish
- Then: the note "Could not publish" / "Nothing was published. The draft is as you left it." shows with "Try again"; the draft is still a draft

### S6 · A piece no longer runs

- Given: a draft whose analysis fails on the Organization's data
- When: they open the piece
- Then: the note "This analysis no longer runs" / "The data it reads has changed since the draft was made. Ask the Assistant to fix it. Publish stays off until every piece runs." shows on the piece and Publish is disabled

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-derived-requirements` | M | `03-pieces/03-report-as-piece` | The requirements of a draft worked out from what its pieces read, as FHIR `DataRequirement`, checked against the Organization; `GET /playbook-drafts/{id}/requirements`; the draft's `requirements.json` |
| `02-about-view` | M | `05-about-and-publish/01-derived-requirements` | `AboutField` in `@helios/ui`; the About view with name, purpose and questions edited in place; `GET` and `PATCH /playbook-drafts/{id}/about`; the MCP tool `titration_write_playbook_about`; the note when Publish is off |
| `03-publish-and-install` | L | `04-guide-and-source/02-guide-store-and-tools`, `05-about-and-publish/01-derived-requirements` | `POST /playbook-drafts/{id}/publish` and `GET …/publish-checks` with the gates `no_analysis`, `no_guide`, `open_questions`, `piece_does_not_run`, `name_taken`; the playbook in the Organization's catalog, installed in the same step; the conversation leaves the studio; Publish off, failed and a piece that no longer runs |

## Derived copy to raise as pending rows

Texts no board draws, worded by these tickets in the boards' own words. Each is marked "derived" in its spec.

About (ticket 02):

- "Not written yet" (What it is for, empty)
- "No choices yet" (Choices people get, empty)
- "Nothing yet. It is worked out when the playbook has an analysis." (What it needs from the data, empty)
- "Not checked" on a requirement when the data could not be asked (the Playbooks page's own word, new in About)
- "A playbook with this name already exists. Choose another name." (name refused)
- "It could not be saved. Try again." (a save in place that failed)
- "Publish is off: the playbook has no analysis yet" / "Ask for an analysis in the conversation. It shows here as the first piece."
- "Publish is off: the Guide is not written yet" / "Ask the Assistant for the Guide."
- The plural of the board's note: "Publish is off: N questions for you are still open in the Guide" / "Answer them in the conversation, or tell the Assistant they do not apply."

Publish (ticket 03):

- "Publish is off: an analysis no longer runs" / "Ask the Assistant to fix it. Publish stays off until every piece runs." / "Go to the analysis" (About)
- The Publish button's titles while it is off: "The playbook has no analysis yet", "The Guide is not written yet", "1 question for you is still open in the Guide" / "N questions for you are still open in the Guide", "An analysis no longer runs", "Another playbook already has this name"
- "Publishing…" (the button while the publish runs)
- "Not installed" (where Publish was, when the data misses something)
- "Published for <Organization> · version 1.0.0 · not installed: your data is missing 1 thing" ("N things")
- "See it in Playbooks" is drawn on `Published.dc.html` under the Assistant's message; here the product writes it under the published line, because Publish starts no turn of the Assistant
- After Publish, About is read-only and has no "Add a question"; `Published.dc.html` still draws it and is to be corrected by `01-design-to-repo/01-boards-brief-pending`
