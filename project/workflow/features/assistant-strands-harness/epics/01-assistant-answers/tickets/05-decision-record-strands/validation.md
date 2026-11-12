# Validation 05 · Decision record: Strands harness

Feature: `assistant-strands-harness` · Epic: `01-assistant-answers` · Ticket: `05-decision-record-strands`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

No server. Work from the repository root.

Ready when: `docs/decisions/` is listed.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | List `docs/decisions/` | A file named `0010-strands-harness-for-the-assistant.md` exists |
| 2 | Open it and read the first three non-empty lines | Line 1 starts with `# 0010 · `; then `**Status:** Proposed`; then `**Date:** 2026-10-19` |
| 3 | Search the file for the headings | `## Context`, `## Decision`, `## Alternatives considered`, `## Consequences` all present, in that order |
| 4 | Search the file for the words `Strands`, `Anthropic`, `MCP`, `built-in`, `memory` | All present |
| 5 | Search the file for `chat`, `tenant`, `agent-harness` (case-insensitive) | None found |
| 6 | Count the lines of the file | 70 or fewer |
| 7 | Open `docs/decisions/README.md` and find the index table | A row begins with `| [0010](0010-strands-harness-for-the-assistant.md) |` and contains `Proposed` and `2026-10-19` |
| 8 | Open `services/assistant/README.md` | Contains a link to `docs/decisions/0010-strands-harness-for-the-assistant.md` |
| 9 | Search `docs/decisions/0010-strands-harness-for-the-assistant.md` for `<` | No template placeholders such as `<title>` remain |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
Nothing to tear down.
```
