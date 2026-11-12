# Ticket 02 · The MCP tools format the code they carry

Feature: `code-editor-assist` · Epic: `03-assistant-deliveries-formatted` · Size: M · Depends on: `02-code-service-format/02-format-endpoint`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/backend/SKILL.md` ("Before changing anything", "Shape of a service", ".NET")
- `docs/decisions/` the ADR "Code service" written by ticket `01-design-fold/01-code-service-adr`
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `services/mcp/Titration/BlockTools.cs` (`titration_add_block`), `VersionTools.cs` (`titration_save_version`), `RunTools.cs`, `LibraryTools.cs`
- `services/mcp/Titration.Mcp.csproj` (the NSwag-generated titration client) and `services/mcp/README.md`
- `services/mcp` tests
- `services/assistant/.agent/skills/pages/page-analysis-data/SKILL.md`

## Requirement

The two MCP tools that store code the Assistant wrote format it first: `titration_add_block` when its optional `code` is given, and `titration_save_version` for each entry of `blocks[]` that carries `code`. Each calls the titration service's `FormatCode` operation through the generated client with the block's language (for a new block, the language its type implies; for an existing block, the block's own language read from the analysis) and stores the answer. On `syntax_error` or when the service cannot format, the code is stored as delivered and the tool's result text gains one sentence: "The code of block <title or position> was not formatted: <message>". `unsupported_language` stores as delivered silently. The tools that run code without storing it (`titration_run_block`, `titration_try_block`) and the tools whose first block the service generates are unchanged. Tool descriptions gain "the code is formatted before it is stored". Update `services/mcp/README.md`.

## Acceptance

1. Calling `titration_add_block` with a Chart type and a one-line spec stores a block whose code has one property per line (read back through `GET /analyses/{id}`).
2. Calling `titration_save_version` with a one-line Python `code` for a Compute block stores the formatted text.
3. Calling `titration_add_block` with a spec that is not valid JSON stores it as delivered and the tool result contains "was not formatted".
4. The titration endpoints `POST /analyses/{id}/blocks` and `POST /analyses/{id}/versions`, called directly, store code exactly as sent.

## Constraints

- Formatting belongs to the Assistant's door (the MCP tool), not to the titration storage use cases: the web's own Save version must keep saving code as written.
- No permission decision is made in the MCP (existing rule of `services/mcp`).
- Vocabulary (AGENTS.md rule 9): the Assistant, a Conversation, Save version, transform, Organization; never "chat", "commit", "mapping", "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Changing `AddBlockHandler`, `SaveAnalysisVersionHandler` or any titration storage code.
- The page tool (ticket 01).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/titration test`, or the workspace's own test script as its `package.json` names it).
- The service builds and its OpenAPI document regenerates; `pnpm --filter @titration/web check` is green when the contract changed.
- Structured logs with ids, no protected health information, no secrets; the code text is never logged.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
