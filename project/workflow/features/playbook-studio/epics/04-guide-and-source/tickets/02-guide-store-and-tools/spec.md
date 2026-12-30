# Ticket 02 · The Guide in the draft and its tools

Feature: `playbook-studio` · Epic: `04-guide-and-source` · Size: L · Depends on: `03-pieces/02-analysis-as-piece`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` ("Behaviour": the Guide holds judgement only) and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decision 4; Givens: the Guide is not edited by hand, "Changed" marks what the last turn changed, how the Assistant words its messages is its judgement)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` ("Walkthrough and why" points 4 to 7, "Patterns fixed here": what the Assistant writes for itself stays under Source; a question for the expert is marked in place)
- Artboards in `docs/design/mockups/conversation-first/project/`: `Studio-Guide.dc.html`, `Studio-Guide-Answered.dc.html`, `Studio-Source.dc.html` (what belongs in the working notes and not in the Guide)
- The draft store, its routes and JSON: `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/epics/02-studio-and-draft/tickets/01-draft-store/spec.md`; the studio tools, the studio skill and the turn context: `.../02-assistant-tools-and-context/spec.md`; the pieces: `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/epics/03-pieces/tickets/02-analysis-as-piece/spec.md`
- `services/titration/Titration.Application/Playbooks/` and its `Drafts/` folder (the use cases of the draft; `GetPlaybookGuide/` reads the Guide of an installed playbook and is not this one), `services/titration/Titration.Api/Playbooks/PlaybooksEndpoints.cs`, `services/titration/README.md` ("Playbooks"), a native Guide for its tone: `services/titration/playbooks/tests-pending-at-discharge/guide.md`, and `.agents/skills/playbook-authoring/SKILL.md` (what `guide.md` is)
- How a write knows its turn: `X-Turn-Id` on `POST /analyses/pages` and `PUT /reports/pages/{id}/text` (`services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`, `Reports/PageReportsEndpoints.cs`) and how the MCP server forwards it (`services/mcp/README.md`)
- `services/mcp/Titration/PlaybookTools.cs`, `PageAnalysisTools.cs` (`titration_run_calculation`), `services/mcp/Results/ToolResult.cs`, `services/mcp/Titration.Mcp.Tests/PlaybookToolTests.cs`
- `services/assistant/README.md`, `services/assistant/.agent/agents/assistant.md` (the allow-list), `services/assistant/.agent/skills/TEMPLATE.md`, the studio skill `services/assistant/.agent/skills/product/playbook-studio/SKILL.md` (ticket `02-studio-and-draft/02`), `services/assistant/src/conversation/infrastructure/system-prompt.ts`, `skill-library.spec.ts`, `agent-knowledge-files.spec.ts`

## Requirement

The Guide is part of the draft. The Assistant writes it with two tools; the service keeps its sections, their status, the questions for the expert and what the last turn changed; the web and the Assistant read it from one route.

**What the Guide is.** Five sections, always in this order, each with a fixed `key` and `title`: `when-to-use` "When to use it", `definitions` "Definitions", `how-to-read` "How to read the result", `not-covered` "What it does not cover", `examples` "Examples". A section holds entries, in order: `{ id, term, text, changed, question }`. `id` is lower kebab-case, chosen by the writer, unique in the Guide; `term` is optional (a definition has one, a line of "When to use it" does not); `question` is the question for the expert that entry carries while it is open, or null. A question is `{ id, text, state }` with `state` `open`, `answered` or `dropped`; its id is given by the service.

**Reading**, use case `GetPlaybookDraftGuide`: `GET /playbook-drafts/{id}/guide` answers

```
{ drafted, openQuestions,
  sections: [ { key, title, status, openQuestions, entries: [ { id, term, text, changed, question: { id, text, state } | null } ] } ],
  questions: [ { id, sectionKey, entryId, text, state } ] }
```

1. Before the Guide is first written: `drafted` false, `sections` and `questions` empty, `openQuestions` 0.
2. Once written: the five sections, in order, even when one has no entry. An entry's `question` is present only while it is `open`; `questions` lists every question the Guide ever had, with its state.
3. `status` of a section: `waits_for_expert` while it has an open question; else `answered_by_expert` when one of its questions was answered; else `from_pieces`.
4. The draft's `openQuestions` (in the draft's JSON, everywhere it is answered) is the number of questions whose state is `open`; it equals the Guide's `openQuestions` and the sum of the sections'.

**Writing**, use case `WritePlaybookGuide`: `PUT /playbook-drafts/{id}/guide` with `{ sections: [ { key, entries: [ { id, term, text, question } ] } ] }`, `question` being the question's text or absent, answers 200 with the Guide as `GET` gives it.

5. A section named in the request is replaced by what the request gives; a section not named stays as it is. The first write may name any of the five; the others start empty.
6. An entry with a `question` text opens a question on it. An entry written again with the same `id` and the same question text keeps the same question (same id, same state `open`).
7. A question is closed only by answering it. A write that would lose an open question (its entry is left out of a section being replaced, or is written without its question, or with another question text) is refused with 409 `open_question_lost` naming the question, and nothing is written.
8. Refusals: 404 `draft_not_found`; 409 `draft_published`; 400 for an unknown `key`, an empty `text`, an `id` used twice or not kebab-case.

**Answering**, use case `AnswerGuideQuestion`: `POST /playbook-drafts/{id}/guide/questions/{questionId}/answer` with `{ outcome, term, text }` answers 200 with the Guide.

9. `outcome` `answered` needs `text`: the entry's new text, which holds the expert's judgement (`term` optional, to rename the entry, as "Cancelled orders" became "Left out"). The question's state becomes `answered` and it leaves the entry.
10. `outcome` `dropped` (the expert said it does not apply, or asked to drop it): the question's state becomes `dropped` and it leaves the entry; `text` and `term` are optional and, when given, replace the entry's.
11. Refusals: 404 `question_not_found`; 409 `question_not_open` for a question already answered or dropped; 409 `draft_published`; 400 for `answered` without `text`.

**Changed.** Both writes accept `X-Turn-Id`.

12. The first write of a Guide marks nothing: a first draft has no `changed` entry.
13. After that, an entry whose `text` or `term` a write or an answer changed, and an entry that is new, has `changed` true.
14. The marks belong to one turn: when a write or an answer arrives with a turn id different from the one of the last write, every earlier mark is cleared first. Calls with the same turn id add up. A call with no `X-Turn-Id` counts as a turn of its own.
15. `updatedAt` of the draft moves on every write and answer.

**`guide.md`.** The draft's Guide as one Markdown file, the one the playbook ships with: a first heading with the playbook's name, the five sections as second-level headings in order, each entry as its term in bold followed by its text (or a list item when it has no term). A question still open is written under its entry as a line starting `Question for the expert:` (derived copy; a published playbook never has one); answered and dropped questions are not written. A section with no entry keeps its heading. This ticket exposes it through the use case that renders it (`RenderPlaybookGuide`), which ticket `04-working-notes-source-download` serves among the draft's files. A Guide that was never drafted has no `guide.md`: the use case answers that there is none, the file is absent from the draft's files and from Download until the first write, and `drafted` (in `GET …/guide` and in what `titration_get_playbook_draft` returns) is what Publish reads to refuse with `no_guide` (ticket `05-about-and-publish/03`).

**Tools** (`services/mcp`, class `PlaybookDraftTools`; the MCP server forwards `X-Turn-Id` as it does for the analysis tools):

16. `titration_write_playbook_guide` (`draftId`, `sections`): writes one or more sections. Line `Wrote the Guide of <draft name>`; data `{ written: true, openQuestions, sections: [ { key, status, openQuestions } ], questions: [ { id, entryId, text, state } ] }` so the Assistant has the ids of the questions it opened. `open_question_lost` is a result, not a tool error: `{ written: false, reason: "open_question_lost", question: { id, text } }`.
17. `titration_answer_guide_question` (`draftId`, `questionId`, `outcome`, `text`, `term`): line `Answered a question of the Guide of <draft name>` or `Dropped a question of the Guide of <draft name>`; data `{ done: true, openQuestions }`. `question_not_open` and `question_not_found` are results `{ done: false, reason }`.
18. `titration_get_playbook_draft` (ticket `02-studio-and-draft/02`) also returns the Guide as the route gives it, so the Assistant reads the entries, the open questions and their ids before changing anything.
19. Each tool has a `[Description]` that says what it does and its limits, a title "Titration: ..." and `readOnlyHint` false. The description of `titration_write_playbook_guide` says what belongs in the Guide (judgement: when the playbook fits, what its words mean, how to read the result, what it does not cover, examples) and what does not (how the pieces work: calculations, views, columns, what happens when data is missing; those are the working notes). `services/mcp/README.md` lists both tools.

**The Assistant** (`services/assistant`; tools, data and context only):

20. Both tools are on the allow-list and in the skill `skills/product/playbook-studio`. The studio context of the turn says whether the Guide is drafted, how many questions are open and their texts and ids.
21. The skill `playbook-studio` learns, as facts and limits in the form of `TEMPLATE.md`: the Guide is drafted when the expert asks for it, from the pieces and the Conversation; what belongs in it and what belongs in the working notes; a question is asked only for what needs the expert's judgement and is marked on the entry it concerns; an answer given in the Conversation is recorded with `titration_answer_guide_question`, and "does not apply" is `dropped`; when an answer changes how something is counted, the analysis changes and is run again with the existing tools (`titration_write_calculation`, `titration_run_calculation`). It scripts no wording and no fixed sequence of calls.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A new draft answers `GET …/guide` with `drafted` false and empty lists, and `openQuestions` 0 in the draft.
2. After a first `PUT …/guide` naming two sections with three entries, two of them with a question: `drafted` true; five sections in the fixed order with their titles; no entry `changed`; the two entries carry `question` with state `open`; the sections' `status` are `waits_for_expert` where a question is open and `from_pieces` elsewhere; `openQuestions` is 2 in the Guide and in `GET /playbook-drafts/{id}`.
3. A `PUT` that leaves out an entry with an open question answers 409 `open_question_lost`, and the Guide is unchanged.
4. Answering one question with `answered` and a new text (another `X-Turn-Id`): that entry has the new text, `changed` true and no `question`; the question is `answered` in `questions`; `openQuestions` is 1; the section is `answered_by_expert` once it has no open question.
5. Dropping the other in the same turn: its entry has no `question`, the question is `dropped`, `openQuestions` is 0, and the entry answered before is still `changed`.
6. Answering a closed question answers 409 `question_not_open`.
7. A `PUT` with a third turn id that changes one other entry: only that entry is `changed`.
8. The MCP server lists `titration_write_playbook_guide` and `titration_answer_guide_question` with a description, a title and `readOnlyHint` false.
9. In a studio Conversation, sending `Now write the guide` leads to `drafted` true with the five sections, at least one entry in `when-to-use`, and the draft's `openQuestions` equal to the number of open questions.
10. Answering an open question in the Conversation leads to that question's state no longer being `open`.

## Constraints

- Every query and command is scoped by `X-Organization-Id`; a draft of another Organization is not found.
- Shared error codes: 404 `draft_not_found` for a draft the Organization does not have, 409 `draft_published` for any write on a published draft.
- Use cases live under `services/titration/Titration.Application/Playbooks/Drafts/`, the studio tools in the MCP class `PlaybookDraftTools`, and what the Assistant knows about them in `services/assistant/.agent/skills/product/playbook-studio/SKILL.md`; a tool this ticket adds is added to that skill and to the allow-list in this ticket.
- The shared contract is fixed: `GET /playbook-drafts/{id}/guide`, the draft's `openQuestions`, the tool names. This ticket adds `PUT …/guide` and `POST …/guide/questions/{questionId}/answer`.
- The rules of the Guide (the five sections, statuses, question states, the Changed marks) live in Titration; a tool only maps its input to the route and the answer to a result.
- The service does not judge the Guide's prose: that the Guide holds judgement only is what the tool description and the skill say, not a check.
- The expert never edits the Guide: no route of this ticket is called by the web except `GET`.
- No protected health information in the Guide's logs: log ids and counts, never the text of an entry or a question.
- Vocabulary of AGENTS.md rule 9 in every description, line and skill text: Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping".
- The skill and the descriptions give facts and limits; they never tell the Assistant what to say, and no scenario is scripted.
- Everything stored is wiped on deploy: no migration of older content beyond the schema change itself.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Drawing the Guide in the web (ticket `03-guide-view`); the working notes, the files and Download (ticket `04-working-notes-source-download`).
- Publish being off while a question is open (`05-about-and-publish/03` reads `openQuestions`).
- The Guide of an installed playbook (`GET /playbooks/{id}/guide`, unchanged).
- Versions of the Guide, a history of answers, undoing an answer.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handler, persistence and endpoint tests in `services/titration/Titration.Tests/Playbooks/` for every acceptance statement 1 to 7 and the rendering of `guide.md`; tool tests in `services/mcp/Titration.Mcp.Tests/`; the Assistant's knowledge-file and skill specs.
- `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp check` and `test`, `pnpm --filter @titration/assistant check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids (draft, question, turn, Organization), no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
