# Epic 02 · Edit always opens

Feature: `playbook-edit-installed` · Status: see `state.json`

## Goal

A published playbook can be edited after the conversation it was made in was deleted: the studio opens with everything the playbook holds and a new conversation.

## Why this is one testable unit

The person deletes a conversation on the page Conversations and presses the pencil on Playbooks.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-edit-installed up
```

Open: http://localhost:5974. Ready when: the Start page shows. A test playbook is made and published with `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py <run> new` and then `python3 /home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/pb.py <run> publish`; run the script without arguments to see the rest.

## Scenarios

### S1 · The conversation was deleted

- Given: a published playbook with two analyses, whose conversation the person deleted on the page Conversations
- When: the person presses the pencil
- Then: the studio opens with the two analyses as tabs, beside an empty conversation

### S2 · It works from there

- Given: that studio
- When: the person asks for a change
- Then: the change is made and listed under the next version; pressing the pencil again later opens this same conversation

### S3 · Not published yet

- Given: a published playbook with a change not published, whose conversation was deleted
- When: the person presses the pencil
- Then: the change is still there

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-deleting-a-conversation-keeps-the-playbook` | M | none | A deleted conversation takes nothing of a published playbook |
| `02-move-to-a-new-conversation` | M | `02-edit-always-opens/01-deleting-a-conversation-keeps-the-playbook` | titration moves a published playbook to another conversation |
| `03-edit-opens-a-new-conversation` | S | `01-edit-and-remove/01-head-controls`, `02-edit-always-opens/02-move-to-a-new-conversation` | The pencil makes the conversation and moves the playbook |
