# Ticket 01 · The reader's citations

Feature: `conversation-documents` · Epic: `05-cited-passage` · Size: L · Depends on: `02-conversation-owns-documents/04-turn-document-details`

## Read first

- `docs/modules/01-conversation/conversation-documents/brief.md` (feature brief: "Behaviour", "Contracts and data", scenarios S2 and S4)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/brief.md`, "Contracts fixed by this analysis" (Assistant service: `sources.citations`, the link form) and the givens under "Decisions from the briefing" (logs; a document the Assistant cannot read)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-documents/epics/05-cited-passage/epic.md`, scenarios S1 to S4 and "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md` (the paragraph on `POST /conversations/{id}/turns` and its `sources` event, "Turn", "Agents" with the paragraph "Document reader")
- `docs/decisions/0018-assistant-contract.md` (the stored turn, `sources`, the form of its dated "## Amendment" sections, the amendment written by `02-conversation-owns-documents/04-turn-document-details`) and `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (agent files, subagents on the harness, when a step down to the SDK is allowed)
- `docs/design/modules/01-conversation/brief.md`, "Walkthrough and why" point 6 and "Patterns fixed here" (The Assistant links what it names)
- The Claude API reference for citations (document blocks with citations enabled, the page-location and character-location citations of an answer) and the types in `services/assistant/node_modules/@anthropic-ai/sdk` and `services/assistant/node_modules/@strands-agents/sdk` (`dist/src/models/anthropic.js` and its type files: how a document block is formatted for the request and how `citations_delta` is mapped back). Read them before designing; do not rely on memory for field names
- `services/assistant/src/conversation/infrastructure/document-reader-tool.ts` and `document-reader-tool.spec.ts` (the reader tool as `02-conversation-owns-documents/04-turn-document-details` leaves it), `infrastructure/delegate-tool.ts` (`streamAgent`, `Subagent`, the step events of a subagent), `infrastructure/harness-agent-factory.ts` and `harness-agent-factory.spec.ts` (where the model of an agent is built)
- `services/assistant/src/conversation/infrastructure/strands-event-mapper.ts` and `strands-event-mapper.spec.ts` (`toolSources`, `turnSourcesOf`: how what a tool returned becomes the `sources` event)
- `services/assistant/src/conversation/turn.ts` (`TurnSources`, `withItemSources`, `withEarlierSources`), `turn-sources.spec.ts`, `assistant-event.ts`, `send-turn/turn-event.ts`, `send-turn/turn-recorder.ts` and `turn-recorder.spec.ts`
- `services/assistant/src/conversation/infrastructure/postgres-conversation-store.ts` and `postgres-conversation-store.spec.ts`, `services/assistant/migrations/0004_turns.sql` (`sources` is `jsonb`)
- `services/assistant/src/conversation/assistant-telemetry.ts`, `infrastructure/logger-assistant-telemetry.ts` (what a log line of a turn carries)
- `services/assistant/.agent/agents/assistant.md` (the bullet "**Link what you name.**" and the bullet on `delegate_document_reader`), `services/assistant/.agent/agents/document-reader.md`, `infrastructure/agent-knowledge-files.spec.ts` and `prompt-flag-files.spec.ts` (the tests that pin the agent files)

## Requirement

When the Assistant answers from a document, the turn keeps, for each place the reader cited, the document, the page and the exact text, and the Assistant knows how to write a link to that place.

**Citations from the model.** The model's citations are turned on for the document the reader reads: a PDF and a text document (plain, Markdown, CSV) are sent so the model answers with citations: for a PDF the page and the cited text, for text the character range and the cited text. An image has none.

**How they are obtained.** Known state, to verify against the installed packages: the Strands `AnthropicModel` drops the `citations` setting of a document block when it formats the request, while its response side maps citations; `AgentResult.toString()` keeps only text.

- Preferred: the reader stays a subagent of the harness, and citations are enabled at the model provider's request-formatting seam with the smallest extension.
- Fallback, only if the SDK offers no seam without copying its internals: the reader tool calls the Messages API with `@anthropic-ai/sdk`, keeping the prompt file and the model of `.agent/agents/document-reader.md` and the same step events the turn shows today.
- The report and the decision record say which of the two was built and why.

**What the reader returns to the orchestrator.** Its answer and a list of citations, each `{id, documentId, page, quote}`:

- `id` is short and unique inside the turn across several reads: `c1`, `c2`, … A second read in the same turn goes on from the last id of the first, also when the turn was paused and resumed in between.
- `documentId` is the document that was read.
- `page` is the 1-based page of a PDF, `null` for a text document.
- `quote` is the cited text.

The orchestrator's context for that tool result names each citation with its id, so it can link it.

**The turn.** The citations are stored with the turn in `sources.citations: [{id, documentId, page, quote}]`, the `sources` event carries them, and `GET /conversations/{id}` returns them. Merging the sources of a turn keeps every citation, in the order they were made: the existing dedupe of `items` by kind and id does not apply to them. A turn that read no document has no `citations` key (and `sources` stays `null` when nothing else set it).

**What the Assistant is told.** `services/assistant/.agent/agents/assistant.md`, where it says to link what it names, gains the form of a link to a document: `/documents/<documentId>?page=<n>&cite=<citationId>`, with `page` and `cite` left out when there is none, and that with several documents in the conversation the link's text names the document. `services/assistant/.agent/agents/document-reader.md` keeps asking for the page or section in words. Neither file gains anything else.

**A quote is the person's content.** It is stored with the turn and never logged. Logs keep ids, counts and sizes.

**Records.** ADR 0018 gains a dated "## Amendment" for `sources.citations` and the link form. A short new decision record with the next free number in `docs/decisions/`, or a dated section of ADR 0020, states how citations are obtained (the preferred or the fallback way, and why). `services/assistant/README.md` follows: the `sources` event, "Turn", and the paragraph "Document reader".

**Tests of the service.** Each of these exists and its title contains the phrase quoted, so it can be run by name:

| Where | The title contains |
|---|---|
| The reader spec, with a faked model answer carrying page citations | `citations of a PDF with the page and the quote` |
| The reader spec, with a faked model answer carrying character citations | `citations of a text document with the quote and no page` |
| The reader spec | `names each citation with its id in the result` |
| The reader or the harness spec, two reads in one turn | `citation ids unique across two reads` |
| The mapper spec | `citations in the sources event` |
| The sources or the recorder spec | `keeps every citation` |
| The sources or the recorder spec | `no citations key` |
| The reader spec and, if a turn log line changes, the telemetry spec | `never logs a quote` |
| The agent files spec | `link form of a document` |

The store spec (`postgres-conversation-store.spec.ts`) also covers `sources.citations` read back as stored; it runs only with `ASSISTANT_TEST_DATABASE_URL`, as today.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A turn sent with `discharge-policy-2026.pdf` and a question that asks for the target of tests pending at discharge and its page ends with `done`; `GET /conversations/<id>` shows that turn with `sources.citations` holding at least one entry whose `documentId` is the uploaded document, whose `page` is `4`, whose `quote` is a non-empty string and whose `id` is a non-empty string.
2. The stream of that turn carries a `sources` event whose `citations` equal the ones of the stored turn.
3. The `answer` of that turn holds at least one Markdown link whose address starts with `/documents/<that document id>`.
4. A turn sent with `discharge-policy-2026.pdf` and `discharge-policy-2025.pdf` that asks to compare them stores citations of both documents (page 4 of the first, page 3 of the second); every `id` of `sources.citations` is different and has the form `c<number>`.
5. A turn sent with `action-list.txt` stores at least one citation whose `documentId` is that document, whose `page` is `null` and whose `quote` is not empty.
6. A turn that reads no document has no `citations` key: its `sources` is `null` or an object without `citations`.
7. The reader's result names each citation with its id; ids stay unique across two reads of a turn; merging sources keeps every citation (tests of the service show the three).
8. No log line carries a quote or any part of one: the `Document read` line and the lines of a turn carry ids, counts and sizes (a test of the service shows it).
9. `assistant.md` names the form `/documents/<documentId>?page=<n>&cite=<citationId>`, that `page` and `cite` are left out when there is none, and that the link's text names the document when the conversation has several; `document-reader.md` still asks for the page or section in words (the tests of the agent files show it).
10. `docs/decisions/0018-assistant-contract.md` and `services/assistant/README.md` name `citations`.

## Constraints

- The owner's rule on the Assistant: this ticket decides its tools, data and context, and never scripts what it says per scenario. The agent files gain the link form and nothing scenario-specific: no wording for a PDF, a scan, a text file, several documents or a document that cannot be read; no example answer; no rule on when to cite. A document the Assistant cannot read is said in its answer, in its own words.
- The contract is the feature brief's: `sources.citations: [{id, documentId, page, quote}]`, ids unique inside the turn, the link form above. No other field, event or endpoint is added. The contract change and its consumers go in the same change: the service, its unit and e2e tests, ADR 0018 (in place, dated) and the README. The web reads the field in `05-cited-passage/02-page-links`; here the web is not changed and must keep building (`pnpm --filter @titration/web check`).
- `AGENTS.md` rule 12: a quote, the question and the document's name or content never reach a log; a log may carry the number of citations.
- `AGENTS.md` rule 11: the reader tool and the mapper carry the citations; no business rule lives in the tool. Whichever way citations are obtained, the orchestrator still never holds the file.
- `AGENTS.md` rule 9: Assistant, Conversation, Organization; never "chat".
- `AGENTS.md` rule 20: tests that pinned the reader's result or the shape of `sources` are changed to the new one, not kept beside it.
- No migration unless the stored shape needs one (`sources` is `jsonb`); if one is needed it is a new file with the next free number in `services/assistant/migrations/`. Nothing is migrated or backfilled: everything stored is wiped on deploy.
- `MAX_DOCUMENT_BYTES` and `MAX_PDF_PAGES` stay as the reader's own guards; the step line "Read <name>" and the step events stay as they are.
- No new dependency: `@anthropic-ai/sdk` and `@strands-agents/sdk` are already the service's. Do not copy SDK internals into the service; if the preferred way would need that, take the fallback and say so.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Opening a link to a document on the right and highlighting the passage: `05-cited-passage/02-page-links`.
- Word and Excel (pending row 256, issue #411).
- Highlights on images: an image has no citations.
- Tabs for several things on the right (pending row 257), zoom and search inside a document (pending row 258).
- Attaching a turn's documents, the stored `documents` of a turn and the conversation's documents in the turn context: `02-conversation-owns-documents/04-turn-document-details`.
- How the Assistant words an answer from a document, for any case.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/assistant test:e2e` are green; `pnpm --filter @titration/web check` stays green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets; no quote in any log.
- The report says which way citations are obtained (the provider's seam, or the Messages API from the reader tool) and why.
- Nothing committed; the report lists the files touched.
