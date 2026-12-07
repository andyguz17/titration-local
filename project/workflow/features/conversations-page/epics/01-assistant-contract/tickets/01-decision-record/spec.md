# Ticket 01 · The decision record of the contract

Feature: `conversations-page` · Epic: `01-assistant-contract` · Size: S · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` ("The contract", "Decisions from the briefing" 3, 9, 10, 13 and 15, "Scope")
- `AGENTS.md` (rules 1, 2, 9, 12, 19)
- `docs/decisions/README.md` (the format, "Adding a record", the index)
- `docs/decisions/0000-template.md`
- `docs/decisions/0018-assistant-contract.md` (headers, errors, `GET /conversations`, the title rule, persistence, logs)
- `docs/decisions/0016-product-first-assistant-deferral.md` ("Alternatives considered": deleting stored Conversations was rejected)
- `docs/decisions/0011-postgresql-for-service-persistence.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md`
- `docs/decisions/0030-echarts-behind-a-chart-adapter.md` (a record that amends an earlier one: how it says so)

## Requirement

A new decision record, `docs/decisions/0033-conversations-list-rename-delete.md`, writes down the Assistant's contract for the list of conversations, so the three service tickets and the web client build the same thing.

The record has the six sections of the template, Status `Proposed` and Date 2026-11-23, and says:

- **Context:** the page Conversations (feature `conversations-page`) needs every conversation of the Organization with what was first asked, a search and a date filter done by the service because the list comes in stretches, a way to change a name and a way to delete. ADR 0018 lists at most 200 conversations and has neither rename nor delete.
- **Decision:** the section "The contract" of the feature brief, complete: the three endpoints with their parameters, bodies, status codes and error codes (`invalid_request`, `invalid_title`, `conversation_not_found`), identity headers and error shape as ADR 0018, everything scoped to the Organization of the request, and the answer without a database. It states that the cap of 200 is gone and that every consumer of `GET /conversations` changes in the same pull request.
- **The title rule:** a title set by hand is never replaced by the title rule of ADR 0018, and a rename does not change `updatedAt`.
- **Delete:** turns in progress in the conversations are stopped first; the conversations, their turns and their session state go in one transaction, all or nothing; a deleted conversation cannot be brought back.
- **Logs:** `conversation.renamed` and `conversation.deleted` carry the Organization id, the user id and the conversation ids; never a title or a question, because they can hold clinical text (AGENTS.md rule 12).
- **What it reopens:** ADR 0016 rejected deleting stored Conversations, to keep work and data while the Assistant was deferred. This record reopens that for one case only, a person deleting conversations of their Organization from the product, and says why: the owner decided that a person can remove conversations they no longer want, delivery of the Assistant has resumed (ADR 0020), and nothing is deleted by the product on its own.
- **Alternatives considered:** at least a browser-side search over a capped list (rejected: the owner rejects visible caps and the list comes in stretches), and deleting what can be deleted when one of several fails (rejected: all or nothing).
- **Consequences:** it amends ADR 0018 (`GET /conversations`, the new endpoints, the new error codes, the log events) and supersedes in part the rejected alternative of ADR 0016; `services/assistant/README.md` is updated by the service tickets; what a conversation saved in the Library is not removed by a delete.

The older records and the index follow the repository's convention (`docs/decisions/README.md`): only the Status line of an older record changes.

- `0018-assistant-contract.md`: the Status line gains that it is amended by 0033, with a link.
- `0016-product-first-assistant-deferral.md`: the Status line gains that it is superseded in part by 0033 for deleting stored Conversations, with a link.
- `docs/decisions/README.md`: a new index row for 0033, and the Status cells of rows 0018 and 0016 say the same as their records.

## Acceptance

1. `docs/decisions/0033-conversations-list-rename-delete.md` exists with the sections Status, Date, Context, Decision, Alternatives considered and Consequences, Status `Proposed`, Date 2026-11-23.
2. The record names the three endpoints, every parameter of the list (`q`, `updatedFrom`, `updatedTo`, `cursor`, `limit`), the fields `total`, `nextCursor` and `firstQuestion`, and the codes `invalid_request`, `invalid_title` and `conversation_not_found`, with the same values as the brief's contract (limit 1 to 200, default 50; title up to 120 characters; 1 to 200 ids).
3. The record names the two log events and says that no title and no question is logged.
4. The record links ADR 0018 and ADR 0016 and says that it reopens the deletion ADR 0016 rejected, and why.
5. The Status lines of ADR 0018 and ADR 0016 link 0033; the index has a row for 0033 and its rows 0018 and 0016 mention 0033.
6. Between the branch and `main`, the only files changed under `docs/decisions` are those four.

## Constraints

- Docs only: no file outside `docs/decisions` changes.
- The record decides nothing the brief does not decide; where the brief is silent the record is silent.
- The body of ADR 0018 and of ADR 0016 does not change, only their Status line.
- Vocabulary: Assistant, Conversation, Organization; never "chat". Plain English, no em dashes.
- Keep the record near one screen; link the brief of the feature (`docs/modules/00-shell/conversations-page/brief.md`) instead of copying design detail.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any code, test or README of a service or of the web.
- Changing the Status of the record to `Accepted` (it happens when the pull request is merged).
- Design decisions of the page (they live in the Shell brief's Decision log).

## Definition of done

- Every relative link in the four files resolves to an existing file.
- No dead text, no TODOs, no placeholder left from the template.
- Nothing committed; the report lists the files touched.
