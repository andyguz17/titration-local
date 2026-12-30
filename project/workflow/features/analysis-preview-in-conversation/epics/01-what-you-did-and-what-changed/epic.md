# Epic 01 · What you did and what changed

Feature: `analysis-preview-in-conversation` · Status: see `state.json`

## Goal

Every turn that changes something ends with one short list of what changed, with a check per line. Every button that changes something leaves a small tag on the person's side. The grey lines between the paragraphs are gone, and everything is there when the conversation is opened again.

## Why this is one testable unit

A person sees it in any conversation: ask, press a button, reload. It needs no preview.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-preview-in-conversation up
```

Open: `http://localhost:6074`. Ready when: the Home page shows the box to ask something. If the first analysis says there is no data, the sample has not been loaded.

## Scenarios

### S1 · A turn that makes something

- Given: a new conversation
- When: the person asks "How are we doing on tests pending at discharge?" and the analysis is made
- Then: the turn ends with a thin line and, under it, "Analysis made · Version 1" with a green check; no grey line sits between the paragraphs

### S2 · A change

- Given: the analysis of S1
- When: the person asks "Add a sentence at the end that says which service is highest"
- Then: the turn ends with one list that names the change and "Version 2"

### S3 · Save to Library

- Given: the analysis of S1
- When: the person presses Save to Library
- Then: on the right, a small tag "You chose Save to Library"; under it "Saved to the Library" with a check

### S4 · Nothing changed

- Given: the same conversation
- When: the person asks "What does pending mean here?"
- Then: the answer has no thin line and no list

### S5 · Publish

- Given: a playbook in the studio that can be published
- When: the person presses Publish and it ends
- Then: "You chose Publish" on the right and, under it, "Published for <Organization> and installed · version <N>"

### S6 · Opened again

- Given: the conversation of S3
- When: the person reloads the page
- Then: the tags and the lists are where they were, with the same words

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-tag-and-list` | S | none | Two components in the library: what the person did, and what changed |
| `02-kept-with-the-conversation` | L | none | The Assistant service keeps each press and what it changed, in order |
| `03-analysis-and-report-lines` | M | `01-what-you-did-and-what-changed/01-tag-and-list`, `01-what-you-did-and-what-changed/02-kept-with-the-conversation` | Versions, reports and the Library read as lines at the end of the turn |
| `04-playbook-lines` | M | `01-what-you-did-and-what-changed/01-tag-and-list`, `01-what-you-did-and-what-changed/02-kept-with-the-conversation` | Making and publishing a playbook read as lines of the list |
| `05-buttons-leave-a-tag` | M | `01-what-you-did-and-what-changed/03-analysis-and-report-lines`, `01-what-you-did-and-what-changed/04-playbook-lines` | Save to Library, Save as playbook, Publish and Create report leave "You chose ..." |
