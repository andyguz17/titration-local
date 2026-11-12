# Epic 01 · Home tools

Feature: `home-assistant-actions` · Status: see `state.json`

## Goal

Asked what needs the person or whether the data is fresh, the Assistant reads the same answers the Home page shows (through two new tools) and its answer ends with the "data as of" line. When a source is late it can say which one.

## Why this is one testable unit

A person asks two questions in the Conversation and compares the answers with the Home page next to it. The service answer behind it is also visible with one `curl`.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py home-assistant-actions up
```

Open: http://localhost:5574. Ready when: Home shows the greeting and the data line.

## Scenarios

### S1 · What needs me

- Given: Home with at least one row in Needs you (a failed scheduled run of Pending Tests · Riverside is enough)
- When: the person opens the Conversation and sends "What needs me?"
- Then: the answer names every row title of Needs you, and a line reading "data as of …" closes the answer

### S2 · Nothing needs me

- Given: an Organization whose Needs you is empty
- When: the person sends "What needs me?"
- Then: the Assistant says nothing needs them; it invents no item

### S3 · Is the data fresh

- Given: a folder source created in Data › Sources with "expect every" 1 minute and no file dropped for 2 minutes
- When: the person sends "Is the data fresh?"
- Then: the answer names that source as late and gives the time of the last data; it shows no completeness percentage; the "data as of" line closes the answer

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-late-sources-in-describe-sources` | M | none | `GET /home/sources` names the sources that are late |
| `02-mcp-list-attention` | M | none | Tool `titration_list_attention` |
| `03-mcp-describe-sources` | S | `01-home-tools/01-late-sources-in-describe-sources` | Tool `titration_describe_sources` |
