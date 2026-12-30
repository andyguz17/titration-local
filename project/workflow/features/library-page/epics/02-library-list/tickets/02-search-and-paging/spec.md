# Ticket 02 · Search and paging

Feature: `library-page` · Epic: `02-library-list` · Size: M · Depends on: `02-library-list/01-list-library`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/brief.md` (decision 10)
- The `ListLibrary` use case of ticket 01
- How the Conversations list pages by cursor: `services/assistant/README.md` (list conversations: `q`, `cursor`, `limit`), ADR 0033

## Requirement

`GET /library` takes `q`, `cursor` and `limit`.

- `q`: case-insensitive, matches when the text is contained in the analysis's title, in the name of the playbook it came from, or in the owner's name. Blank `q` is no search. Longer than 200 characters: 400 with a code.
- `counts` follow `q` (they count the matches of each kind).
- `limit`: 1 to 100, default 50; outside the range: 400 with a code.
- `cursor`: opaque, from `nextCursor` of the previous answer; the next stretch continues the same order with no row repeated or skipped when nothing changed in between. A malformed cursor: 400 with a code. `nextCursor` is null on the last stretch.
- The log line adds whether a search was given and the limit; never the search text.

## Acceptance

1. `q` with part of a title returns exactly the saved analyses whose title contains it, whatever the letter case.
2. `q` with part of the owner's name returns the analyses of that owner; `q` with a playbook's name returns the analyses that came from it (test with a playbook origin).
3. `counts.all` equals the number of matches, also when `limit` is smaller.
4. With two matches and `limit=1`: the first answer has one item and a `nextCursor`; the request with that cursor has the other item and `nextCursor` null.
5. `limit=0`, `limit=101` and `cursor=garbage` answer 400 with a code.

## Constraints

- The search runs in the database, not over a full list in memory.
- No visible cap: every match is reachable through cursors.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Other orders. Searching inside the page's text.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- The workspace's check and test commands are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets, no search text.
- Nothing committed; the report lists the files touched.
