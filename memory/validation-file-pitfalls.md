---
name: validation-file-pitfalls
description: "Recurring reasons a validation.md fails for reasons other than the code (learned running /execute assistant-connection, 2026-10-21); fix the file, do not count a failure"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 51cfdcc5-4f27-4888-934d-61bda0aafe80
  modified: 2026-10-23T13:58:29.041Z
---

When `/execute` validators fail, these causes were the file or the machine, not the code, and I fixed the validation file under rule 3c instead of counting an attempt:

- **Watch mode leaves orphans.** `pnpm --filter @titration/assistant dev` is `nest start --watch`; killing the listener on the port leaves the watcher alive and it restarts a server on the next code change. Validations start the service with `pnpm --filter @titration/assistant start` (no watch). Two services from the same workspace must start one after the other (shared `dist`).
- **Browser timing races.** "Press Enter then take a snapshot" or "wait for text then click Stop" as separate tool calls lose against a fast model. Put the action and the read in ONE `browser_evaluate` function (poll with `setTimeout`, click via DOM, return a small object). In a markdown table, escape `||` as `\|\|` and tell the validator so above the table.
- **Padded prompts get refused.** "Write forty paragraphs of eighty words" is refused as padding by Haiku; ask a genuine long task (a discharge guide with forty sections) when a long stream is needed.
- **Times render in the browser's local zone** (America/La_Paz here); expected text must not assume UTC. Check the `<time datetime>` attribute instead.
- **Ports.** Check `docker ps` and `netstat` before choosing a throwaway PostgreSQL port; other Titration sessions use 5484. See [[ovigen-ports-off-limits]].
- **Environment.** `ANTHROPIC_API_KEY` must be exported in the shell that launches Claude Code; subagents inherit it. Validators must not re-export or pass it (one lost it and `/health` said `configured:false`). To run a service without the key use `env -u ANTHROPIC_API_KEY ...`.
- **Scope ahead of the code.** A step that checks behaviour owned by a later ticket (history after reload before 03/01) is replaced by a service-side curl check.
- **Validators cannot kill processes broadly** (auto mode denies it); ask them to stop only the listener on the port, and ask Andy for `taskkill /PID ... /T /F` when orphans remain. I cannot kill processes either.

Added 2026-10-23 (analysis-runs):
- **`pnpm --filter x test -- --filter "..."` does not reach `dotnet test`**: pnpm forwards the `--` and dotnet treats what follows as RunSettings. Write `dotnet test -nologo --filter "..."` inside `services/titration`. Windows-only Transforms failures (`ContainerExecutionTests`, `WorkbenchIntegrationTests`, `ExecutionFailureTests`: cgroup v2, SetUnixFileMode) are excluded with `FullyQualifiedName!~Transforms`; Andy authorised this exclusion locally.
- **"Open `x.cs`" steps are refused** by the black-box validator; write them as `grep -n` of the expected strings.
- **Hex-colour grep** over `apps/web/src` must `--exclude=theme.css`; hand-rolled markup grep must exclude pre-existing `shell/UserMenu.tsx`.
- **Rows 2 to 9** style ranges must exclude commentary rows (they never read "Parameters changed" or "Not run yet"); segmented-control labels are the outputs' titles, not their names; the dev Organization guard answers 400 `invalid_organization` for a foreign Organization, never 404.
- **One active run per analysis** is a DB constraint: steps that insert several queued runs of one analysis must do it one at a time.
- **Typing ` -- edited`** in the browser is denied by the classifier; edit code with a harmless SQL line such as `limit 2000`.
- **Reload with the service down shows nothing** (no cache, nothing simulated); expect the Shell notice + Retry, then Retry brings rows back.
- **The service dll needs its content root**: start from `Titration.Api` with `ASPNETCORE_ENVIRONMENT=Development`, else every call is 400 `invalid_organization`.

**Why:** every one of these cost a validator run (5 to 15 min) during assistant-connection, and two cost a wrong implementer retry.

**How to apply:** `/analyze` should write validations with these rules; `/execute` should scan the browser steps of pending validations while an implementer runs and fix them before the validator starts. Related: [[local-delivery-workflow]].

Added 2026-10-25 (analysis-assistant, "all tickets first, validate in parallel" run):
- **Shared stack for parallel validation.** Start the whole stack once myself on the fixed ports the files name (pg 5487/5488, HFS 5172 + fhir-load, titration `dotnet run --no-build` from Titration.Api, mcp `dotnet run`, assistant `node dist/main` from services/assistant, web vite 5184), logs to scratchpad files, then tell every validator: skip Setup/Teardown, never stop or rebuild, suffix conversation ids with the ticket, logs are files. One "suite validator" runs the node check/test suites once; dotnet suites wait for the pre-push gate because running services lock the DLLs. Browser validators run one at a time (one Playwright); everything else in parallel. A service restart with another env goes to a separate instance on 30xx.
- **API key**: not in this session's environment; Andy pasted one in the chat (to be rotated). Store it in `<scratchpad>/validate.env`, load it in PowerShell with `Get-Content` + `-replace`, never `source` in Bash (the worktree guard blocks `.`).
- **Recurring file errors**: `type=sql` (block types are commentary, query, compute, chart, measure); seeded title is "Pending by Weekday" (capital W); the seed has no stored runs or outputs (migration 008 dropped them), so anything that needs results must run a block first (POST .../blocks/{id}/runs needs an Idempotency-Key); a from-template analysis fails its run on the chart block ("Chart spec is not valid") and publish checks read the saved version, so delete the chart, save a version, run, then publish; typed yes/no resumes the waiting turn (no new turn); per-page starters replaced `explain` on analysis pages (04/01); `pnpm --filter @titration/apphost check` does not exist, use `dotnet build apphost/apphost.cs`; the inspector CLI sends `number=0.1` as a JSON number.
- **Real bugs the parallel run found**: search_tools result had no `line`; dock tab saved with an unsent draft id survives navigation while the draft does not (empty panel); restore_version choked on a JSON number.
- **Grep for a tool name in the assistant log must be `"tool":"<name>"`**: the `assistant.model` event lists every tool name, so a bare `grep confirm_plan | tail -1` returns that event instead of the `assistant.tool` line (04/07).
- **Version numbers reach the MCP as JSON numbers**: the JavaScript client sends `1.0` as `1`; the mcp now reads integers as "N.0" and asks for text in the parameter description (fix 94dc4f8). Also: found tools must live in the agent state so a pause/resume keeps them (fix 1fb7810).

2026-12-21 (/execute assistant-options-carousel, my own lessons): (1) closing or reloading the page while the Assistant works stops its turn ("Stopped", "Not finished"); a validator script that polls for "Worked for" matches an earlier turn's line and closes too early. Tell every live validator to keep the page open in the same script until the last turn's own work line ends. (2) Never write a literal "Version 1" in a step: the Assistant may write in the turn that offers, and writes of one turn share one version; judge against the version read before the action.
