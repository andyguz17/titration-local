# Ticket 01 · Publish no longer refuses for what the Assistant can settle or ask

Feature: `assistant-question-box` · Epic: `05-publish-asks` · Size: M · Depends on: `04-playbook-name-and-details/01-name-origin-and-assumptions-stored`

## Read first

- `docs/modules/12-playbooks/playbook-publish-asks/brief.md` (Behaviour, Contracts and data), read with `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md`: decisions 4, 5, 6, L13 and L14 override the feature brief
- `AGENTS.md` (rules 1, 2, 3, 9, 13, 15, 20, 21)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Playbooks/Drafts/PublishGates.cs` and every use of its codes (grep `no_guide`, `no_purpose`, `no_questions`, `open_questions`, `piece_does_not_run` across `services/`, `apps/web`, docs and tests)
- `services/titration/Titration.Domain/Playbooks/Drafts/PlaybookGuide.cs` and the assumption flag added by `04-playbook-name-and-details/01-name-origin-and-assumptions-stored`
- `services/titration/Titration.Api/Playbooks/PlaybookDraftsEndpoints.cs` (publish at 266 and 294)
- `services/mcp/Titration/PlaybookDraftTools.cs` (`titration_publish_playbook`, reasons at 35-38 and 265-283)
- `services/assistant/.agent/skills/product/playbook-studio/SKILL.md` (the list of reasons only; the behaviour guideline is ticket 03)
- `docs/design/05-pending.md` rows 362, 364, 366

## Requirement

Publishing a playbook draft stops refusing for reasons the Assistant can settle or ask about.

- Publish playbook: from the person's side it refuses only with `no_analysis` (nothing to publish) and `name_taken`. The codes `no_guide`, `no_purpose`, `no_questions`, `open_questions` and `piece_does_not_run` no longer exist as refusals. The other existing refusals (`nothing_to_publish`, `version_already_published`, requirements and file validity) are unchanged.
- Read what is open: one read for a draft that lists every assumption of the Guide still stored as an assumption, every analysis that does not run, and whether the purpose, the questions it answers or the Guide are missing. The Assistant reads it through an MCP tool; the web reads the counts it needs.
- Turn an assumption into a rule: an assumption of the Guide becomes a rule given by the person, with the person's answer as its text. It is a version of the playbook with a short sentence of what it changed, supplied by the caller.
- Publish without an analysis that does not run: publish accepts leaving named analyses out; the published version does not hold them; the draft keeps them.
- Publish keeping assumptions: publish succeeds with assumptions still open; they stay stored as assumptions and are listed as open again afterwards (L13).
- A publish that waits: the draft records that a publish is waiting for answers and for how many, set and cleared through the MCP tools, readable with the draft so the header can show it after a reload. Publishing, or any change that ends the wait, clears it.
- `titration_publish_playbook`: its reasons, its description and the lists in the service README and in the playbook-studio skill match the new refusals. New or extended MCP tools expose the three writes above and the read.

## Acceptance

1. Given a draft with an analysis, no purpose, no questions and no Guide, when publish is requested, then it is not refused for those reasons.
2. Given a draft with no analysis, when publish is requested, then it answers 409 with `no_analysis`. Given a name another playbook of the Organization has, then 409 with `name_taken`.
3. Given a draft whose Guide holds two assumptions, when what is open is read, then it lists both, each with an id and its text; after one is turned into a rule it lists one, and the draft has one more version carrying the sentence supplied.
4. Given a draft with one analysis that does not run and one that does, when publish is requested leaving the first out, then the published version holds only the second and the draft still holds both.
5. Given a draft with assumptions open, when publish is requested keeping them, then it is published and the assumptions are still listed as open.
6. Given a publish marked as waiting for 2 answers, when the draft is read, then it says so with the count; after publishing the mark is gone.
7. `titration_publish_playbook` never answers `no_guide`, `no_purpose`, `no_questions`, `open_questions` or `piece_does_not_run`; none of those strings is left in `services/titration`, `services/mcp` or `services/assistant`.

## Constraints

- One handler per use case, named after it; validation at the edge with stable codes; Organization scope on every read and write; no protected health information in logs.
- The contract and every backend consumer change in this ticket with no compatibility path (AGENTS.md rule 20). Stored drafts need no migration of old content: everything stored is wiped on deploy.
- Version snapshots (`playbook_versions`, `playbook_draft_changes`) carry whatever is added to the Guide or the draft.
- The web consumers of the gate codes (`GATES` in `apps/web/src/stores/playbook-publish.ts`, `blockReason` in `PlaybookPublish.tsx`, `publishOffCopy` in `PlaybookDetails.tsx`) are changed by ticket 02, not here. List them in the report so ticket 02 starts from the exact set; regenerate the OpenAPI client if the web build needs it to stay green.
- No instruction text for the Assistant beyond the list of reasons and tool descriptions; when and how it asks is ticket 03.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Publish button, the header and the conversation (ticket 02).
- The Assistant's guideline for the Publish turn (ticket 03).
- Storing who named the playbook and the assumption flag itself (epic 04 ticket 01).
- Publishing for every Organization; the next version of a published playbook beyond following the same refusals.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that asserted the retired refusals are changed in this ticket.
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp test`, `pnpm --filter @titration/assistant check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched and the web consumers left for ticket 02.
