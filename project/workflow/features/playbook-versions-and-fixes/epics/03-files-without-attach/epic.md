# Epic 03 · Files without Attach

Feature: `playbook-versions-and-fixes` · Status: see `state.json`

## Goal

A person adds a file to a message without the Attach button: they drop it anywhere on the conversation, or on Start, and they paste a screenshot with Ctrl+V. What is dropped or pasted becomes the same chip, with the same limits and the same refusal lines, as a file chosen with Attach.

## Why this is one testable unit

It is seen in the browser with a file and a screenshot: the message that appears while a file is dragged over, the chip after the drop or the paste, the line that says why a file was not attached. Nothing else of the product is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-versions-and-fixes up
```

Open: `http://localhost:5774`.

## Scenarios

### S1 · Dropping a file on a conversation

- Given: a conversation open, and a PDF or a text file in the file manager
- When: the person drags the file over the conversation, anywhere on its column, and lets go
- Then: while it is over, the column shows "Drop files here" and "to add them to this conversation"; after the drop the file is a chip in the composer, as with Attach, and the browser stays on the page

### S2 · Dropping on Start

- Given: Start, with nothing typed
- When: the person drops a file on the page and sends a question
- Then: the chip shows in the composer of Start and the conversation begins with the document in its first message

### S3 · A file that is not accepted

- Given: a conversation open and a `.zip` file
- When: the person drops it
- Then: no chip; the line "<name> was not attached. Attach takes a PDF, an image or text." shows above the box, as with Attach

### S4 · Pasting a screenshot

- Given: a conversation open and a screenshot copied (Print Screen, or the snipping tool)
- When: the person clicks the composer and presses Ctrl+V
- Then: a chip named `Pasted image HH.mm.png`, with the time of the paste, shows in the composer; the text of the box does not change

### S5 · Pasting text

- Given: a sentence copied
- When: the person presses Ctrl+V in the composer
- Then: the sentence is pasted as before and no chip appears

### S6 · In the studio

- Given: a conversation making a playbook
- When: the person drops a file or pastes a screenshot
- Then: the same as S1 and S4

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-paste-and-drop` | M | none | Drop anywhere on the conversation column and on Start, paste an image, through the Attach path; the dragged-over message |
