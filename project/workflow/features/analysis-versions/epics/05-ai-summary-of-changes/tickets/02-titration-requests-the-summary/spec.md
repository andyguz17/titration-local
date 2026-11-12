# Ticket 02 · Titration requests and stores the summary

Feature: `analysis-versions` · Epic: `05-ai-summary-of-changes` · Size: M · Depends on: `05-ai-summary-of-changes/01-prompts-store-and-run-endpoint`, `01-versions-in-the-service/03-restore-version`, `02-history-segment/02-history-list-and-detail`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` (the feature folder's `brief.md` decisions 8 to 10 and 12)
- `AGENTS.md` (rules 1, 2, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md`
- `docs/decisions/0017-transform-python-execution.md` (adapter behind an Application seam), `0019-analysis-execution-engine.md` (the worker pattern with `FOR UPDATE SKIP LOCKED`)
- `services/titration/Titration.Infrastructure/Analyses/Runs/AnalysisRunWorker.cs`, `NpgsqlRunQueue.cs` (the hosted worker to mirror), `Titration.Infrastructure/Hfs/` (an HTTP adapter with typed options to mirror)
- `services/titration/Titration.Application/Analyses/Versions/` (epic 01)
- `apphost/apphost.cs`, `apphost/README.md` (the Assistant starts only with `--Assistant:Enabled=true`)

## Requirement

After a version is created by Save version or Restore with at least one changed block, Titration asks the Assistant for the summary in the background and stores it with the version.

- Options `Summaries` (`Enabled`, default `true`; `PromptId`, default `version-change-summary`; `TimeoutSeconds`, default 60) and the Assistant base URL from `services__assistant__http__0` (Aspire's injected reference) or `Assistant__BaseUrl`. Missing URL means "not configured".
- An Application seam `IChangeSummarizer` with one Infrastructure adapter that calls `POST {assistant}/prompts/{PromptId}/run` with the headers `X-Organization-Id` (the version's Organization) and `X-User-Id` (the saver's id as the context carries it) and the input `{ analysis: title, blocks: [ changed blocks only: blockId, type, title, change, facts, diff ] }`, parses the output JSON into one sentence per `blockId` (trimmed, cut at 140 characters) and returns them with the model and the token counts.
- A hosted worker (same pattern as the run worker) claims versions whose `summary.status` is `pending` with `FOR UPDATE SKIP LOCKED`, calls the summarizer and writes, in one transaction, each block's `summary` and the version's `summary` fields: `status` `ready`, `model`, `inputTokens`, `outputTokens`, `updatedAt`. On any failure (not configured, disabled, HTTP error, timeout, unparseable output, a block id missing from the answer) it retries once after 5 seconds and then writes `status` `skipped` with `updatedAt`; blocks that did receive a sentence keep it. The worker polls every 2 seconds and logs `Version {AnalysisId}/{Version} summary {Outcome} with {InputTokens} input and {OutputTokens} output tokens` (ids and numbers, never text).
- When `Summaries:Enabled` is false, Save version and Restore store `status` `skipped` directly and the worker has nothing to do.
- Saving never waits for or fails because of the summary; `GET /versions/{number}` keeps showing `pending` until the worker writes.
- `apphost/apphost.cs`: when the Assistant is enabled, `titration` gets `.WithReference(assistant)`; when it is not, Titration runs without the URL and summaries are skipped. `apphost/README.md` and `services/titration/README.md` document the options and the behaviour.

## Acceptance

1. Given the Assistant up with a key and `Summaries:Enabled` true (default), after `POST /versions` with one changed block, `GET /versions/{n}` first shows `summary.status` `pending`, and within 30 seconds `ready` with `model`, positive token counts and the changed block's `summary` a non-empty sentence; unchanged blocks keep `summary` null.
2. Given the Assistant down, within 70 seconds the status is `skipped`, `updatedAt` set, every block `summary` null; the version itself was created at once (201 within 2 seconds).
3. Given `Summaries__Enabled=false`, a new version has `skipped` immediately.
4. A restore with changes gets a summary the same way; a version with no changes is `skipped` at once.
5. The log line appears once per attempt with the outcome; no sentence text in logs.
6. Running `aspire run` with `--Assistant:Enabled=true` shows `titration` with a reference to `assistant` in the dashboard (`services__assistant__http__0` in its environment).

## Constraints

- One seam, one adapter, one worker; no inline HTTP call in a handler.
- The stored sentence is never recomputed for an existing version; the only writes to a version after creation are these summary fields (and `published`).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web (epic 02 ticket 02 already renders `pending`, `ready` and `skipped`).
- The Admin switch per Organization and the consumption page (pending rows).

## Definition of done

- Tests for the adapter (request shape, parsing, cut at 140, missing block id), the worker (ready, retry then skipped, disabled, not configured) and the Save/Restore status pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `cd apphost && dotnet build` (or the apphost check the skill names) is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
