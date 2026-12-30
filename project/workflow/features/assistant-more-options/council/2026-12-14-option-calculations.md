# Council · how an offered option's calculation runs (2026-12-14)

- Decision: how does a calculation that an offered option brings (not kept in the analysis) run on the person's data and reach the server page check and the frame?
- Binds: `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` (says `services/titration` and `services/mcp` are not touched), `docs/decisions/0018-assistant-contract.md`, AGENTS.md rules 11 and 12, the ticket spec `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/epics/03-new-calculations/tickets/01-options-bring-calculations/spec.md`, the feature brief beside it (`../../../../brief.md`, decision 1 and "The contract of a choice").
- Fixed: web to titration to HFS only; nothing of an offered option is kept in the analysis and no version is made; same Organization scoping and limits as an analysis calculation; an option is never drawn from numbers the Assistant wrote; only chosen options keep their calculations (next ticket).
- Today: Titration runs only calculations stored on the analysis (`POST /analyses/{id}/calculations/{name}/results`); the frame asks by name; the page check lets through that path and `/calculation-results?ids=`.
- Option A: a Titration endpoint that runs a calculation definition sent in the request without keeping it; the frame and the page check ask for an option's calculations with the definition.
- Option B: the Assistant service runs the option's calculations through Titration before the check (needs a Titration way to run a definition not kept), the results are stored as calculation results, the offer carries result ids per option calculation, and frame and page check read them through the existing `calculation-results?ids=` path.
- Lands in: `services/titration` (calculation requests), `services/assistant` (`src/conversation/tools/offer-options.ts`, `infrastructure/offer-check.ts`, page check requests), `apps/web` (`src/artifact-frame/`), maybe `services/mcp`.
- Read: the ADR 0045, the spec, `services/assistant/src/conversation/infrastructure/offer-check.ts`, the Titration `RequestCalculationHandler`, `services/assistant/.agent/skills/product/analysis-page/SKILL.md`.

## Positions (round one, condensed by the chair; full texts in the session)
- Simplicity: B, trimmed. Parameterless SQL; the offer check runs each calculation once through Titration's queue (limits apply only there), refuses an option whose run failed; the offer carries `{name, requestId}`; check and frame read by id. A needs the same Titration change (FK of `037_calculation_requests.sql`) plus dedup keyed on code. Proposed an MCP tool no agent gets.
- Robustness: B. Runs finish before a renderer slot is taken (4 slots, 60 s; a calculation may run 305 s). `page-check-requests.ts` stays closed (ADR 0042 point 4). Offered rows need a marker and a code hash in the key: `NpgsqlPlaybookDraftReader.SelectPieces` takes the newest request per name without checking it is kept (a failed option would block Publish); `Current` dedupes on name, revision, values.
- Coherence: B. ADR 0035 point 4: the page asks by name and never sends SQL. One new command beside `RequestCalculation` (same `CalculationReview`, same worker), called by the service with the turn's identity; web and check answer names from `calculation-results?ids=` as a saved version answers from `kept`. ADR 0045 and ADR 0035 points 4 and 6 amended.

## Rebuttals (round two, condensed)
- Simplicity: drops the MCP tool for the direct command; accepts the marker; rejects the code hash (skip `Current` with `and not offered`, reuse held ids); one name with one code shares one run, one name with two codes is refused (ticket 02 keeps a shared calculation once).
- Robustness: direct command, never an MCP tool: the orchestrator has `discover: ["*"]` and `ASSISTANT_WITHHELD_TOOLS` fails open. Marker plus code hash: values are always `{}` and neither an offer nor a Cancel makes a revision, so a later set or a new choice reusing a name would get earlier numbers.
- Coherence: switched to the withheld MCP tool (reuses the `Settled` wait); marker; code hash in place of the revision in the dedupe key; rows of options not chosen deleted by the request ids the offer holds.

## Verdict
Decision: Option B. The Assistant service runs each option calculation through Titration before the page check, with the turn's identity, through one new Titration command beside `RequestCalculation` (same review, same queue and limits); the offer carries `{name, requestId}` per option calculation and the page check and the frame read results through the existing `calculation-results?ids=` path. Option calculations are SQL without parameters; offered request rows carry a marker and a hash of the code in their key; no MCP tool.
Because:
- Unanimous on B in both rounds: the web never sends SQL (ADR 0035 point 4), the check router stays closed (ADR 0042 point 4), and A needs the same Titration storage change anyway.
- Direct command over an MCP tool: the withheld list fails open and the orchestrator discovers every tool (Robustness, unanswered); `services/mcp` stays untouched as ADR 0045 says.
- Marker plus code hash: two members; a revision never changes on an offer, so name-only dedupe would serve stale numbers.
Dissent: Coherence preferred the withheld MCP tool (reuses the existing wait instead of a second one in the service); Simplicity held that `and not offered` plus held ids makes the hash column unnecessary.
Reopen if: the owner wants an option's own calculation to follow the page's controls while it waits (then Titration reruns a stored request with new values; the web still never sends SQL).
