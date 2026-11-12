# Ticket 03 · Assistant document reader

Feature: `analysis-plans` · Epic: `01-documents` · Size: M · Depends on: `01-documents/01-titration-documents-store`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-plans/brief.md` (decision 3)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/README.md` (Agents, Turn shape, env), `services/assistant/.agent/agents/page-explainer.md` and `block-author.md` (agent file format), `services/assistant/src/conversation/infrastructure/delegate-tool.ts`, `harness-agent-factory.ts`, `agent-library.ts`, `services/assistant/src/config/app-config.ts`, `services/assistant/src/conversation/send-turn/` (turn request validation)
- `docs/decisions/0010-strands-harness-for-the-assistant.md` (step down to the SDK one piece at a time), `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `services/titration/README.md` (documents endpoints of ticket 01)

## Requirement

The Assistant reads a document through a subagent that receives the file natively; the orchestrator never holds the file.

- A turn can carry documents: `POST /conversations/:id/turns` accepts an optional `documents: string[]` (document ids, at most 10). They are stored on the turn and returned by `GET /conversations/:id`. The orchestrator's prompt for that turn lists them as "Documents attached: <name> (<id>, <mediaType>)" with the metadata fetched from titration; a document that titration does not know (404) makes the turn answer 404 `document-not-found` before any model call.
- New agent file `services/assistant/.agent/agents/document-reader.md`: model `claude-haiku-5-5`, no tools, instructions to answer the question from the document only, to quote the page or section when it can, and to say "The document does not say" when it cannot.
- New delegate tool `delegate_document_reader`, input `{ documentId, question }`, available to the orchestrator like the other `delegate_<id>` tools. It fetches `GET {ASSISTANT_TITRATION_URL}/documents/{id}/content` forwarding the four identity headers, and starts the subagent with the file as the first message: a `document` block for PDF, an `image` block for images, plain text for text, Markdown and CSV; the question follows the file. The tool result is the subagent's answer; `line` "Read <name>".
- New typed setting `ASSISTANT_TITRATION_URL` (Aspire supplies it from the `titration` resource like `ASSISTANT_MCP_URL`). Without it the tool answers the failure line "Documents are not available".
- If the harness cannot carry a `document` or `image` block in a subagent's first message, this one subagent runs on the Anthropic SDK directly (ADR 0010 allows stepping down one piece at a time); the report says which path was taken.
- Limits: a document above 32 MB or a PDF above 600 pages makes the tool fail with "The document is too large to read" without calling the model.
- `GET /capabilities` lists `document-reader` among the agents.
- Logging: one line per read with the Organization id, the conversation and turn ids, the document id, the media type and the size; never the question text, never content.

## Acceptance

1. Given a turn whose `documents` holds the id of a Markdown file with "Potassium is retested after 12 hours.", when the text asks "Using delegate_document_reader on the attached document, what is the retest interval for potassium?", then the stream has `tool.started` with `delegate_document_reader`, ends with `done`, and the answer contains "12".
2. Given `GET /conversations/:id` after that turn, then the turn carries `documents` with the id.
3. Given a turn whose `documents` holds an unknown id, then the response is 404 `document-not-found` and no turn is stored.
4. Given `GET /capabilities`, then `document-reader` is listed with model `claude-haiku-5-5` and no tools.
5. Given the assistant terminal, then the read logged the document id and size and no line holds the file content or the question.
6. Given a PNG image of a chart posted as a document and the question "what colour is the image mostly?", then the answer names a colour.

## Constraints

- The orchestrator keeps only the metadata line; the subagent gets the bytes.
- Vocabulary: "document" in every line; never "attachment", "file upload" or "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Search across documents, citations by page, caching of extracted text (part-2).
- The web upload (ticket 04) and the Describe it flow (epic 03).

## Definition of done

- Tests for the new behaviour pass (unit tests with a fake titration fetch and a fake harness; e2e for the 404) and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
