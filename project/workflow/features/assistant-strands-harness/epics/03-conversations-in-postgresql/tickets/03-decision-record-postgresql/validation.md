# Validation 03 · Decision record: PostgreSQL

Feature: `assistant-strands-harness` · Epic: `03-conversations-in-postgresql` · Ticket: `03-decision-record-postgresql`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

No server. Work from the repository root.

Ready when: `docs/decisions/` is listed.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | List `docs/decisions/` | A file named `0011-postgresql-for-service-persistence.md` exists |
| 2 | Open it and read the first three non-empty lines | `# 0011 · ` prefix; `**Status:** Proposed`; `**Date:** 2026-10-19` |
| 3 | Search for the headings | `## Context`, `## Decision`, `## Alternatives considered`, `## Consequences`, in that order |
| 4 | Search the file for `PostgreSQL`, `Aspire`, `migration`, `Organization`, `Docker` | All present |
| 5 | Search the file for `tenant` (case-insensitive) and for `<` | Neither found |
| 6 | Count the lines | 70 or fewer |
| 7 | Open `docs/decisions/README.md` | The index has a row starting `| [0011](0011-postgresql-for-service-persistence.md) |` with `Proposed` and `2026-10-19`; the open decisions list has an entry about PostgreSQL hosting in production |
| 8 | Open `services/assistant/README.md` | Contains a link to `docs/decisions/0011-postgresql-for-service-persistence.md` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
Nothing to tear down.
```
