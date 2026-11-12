# Assistant clock, tool failure reasons and run result sample

Slug: `assistant-context-and-tools` · Created: 2026-11-09 · Branch: `feat/assistant-context-and-tools` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools` · Slot: 2

## Request

gh issues: 38, 40, 43

- #38 Assistant has no clock: it asks for today's date before creating an analysis.
- #40 A tool found in an earlier turn fails with "The tool reported an error" on its first call of the next turn; the Block author shows the same line several times.
- #43 Run block gives the Assistant only the row count, not the values.

## Understanding

The Assistant knows the current date, time and the Organization's time zone on every turn, so it never asks the person what day it is. When a tool step fails, the Conversation says why in plain words instead of one generic line, and the Block author is told to stay inside its own tool list. When the Assistant runs a block or the analysis it receives the columns, the real row total and a small sample of rows, enough to check that a query works and to describe a small result; it is not a way to analyse data.

State found on `main` (01b3aaab): the first symptom of #40 (a tool found in an earlier turn fails on its next call) was already fixed by commit e174fc99 and has a test; what remains of #40 is the generic wording. #38 and #43 are untouched.

## Scope

In:
- A read in Titration that returns only the Organization clock; the Assistant reads it once per turn and puts date, time and zone in the turn's context block.
- A UTC fallback, marked as such, when that read fails, with a warning in the log.
- Failed tool steps carry their reason: unavailable tool, refusals with their own text, service messages; the generic line only when there is no text.
- The model is told an unavailable tool is not in its list; the Block author's instructions repeat it; the log names tool, agent and reason.
- `run_block` and `run_analysis` return columns, a row sample, the total and a truncation mark for table results.
- Instructions and skills that say what the sample is for; README and ADR amendments (0018, 0020); the #43 line of `ROADMAP.md`.

Out:
- Reading a result already on the page without running the block (`read_analysis` with samples): follow-up, it enlarges every read.
- More tools for the Block author: decided later from what the new log shows.
- Admin's persisted time zone setting: ADR 0014 keeps the configuration source until Admin exists.
- Any change to the table the person sees, or to block execution limits (ADR 0029).
- Issue #42: owned by `health-version-and-fixes`.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Where does the Assistant get the date, time and Organization zone? | The Assistant service asks Titration at the start of each turn | Works on every page and is the same "today" Home and Sources show; costs one new read between services |
| 2 | What if Titration does not answer that read? | The turn goes on with the server's date and time marked UTC and a note that the Organization's zone is not known; a warning is logged | The Assistant still has a clock and can say the day may differ near midnight |
| 3 | What does the person read on a failed step? | The reason in plain words: a phrase per known case, the tool's own text for refusals and service errors, the generic line only when there is no text | The issue asks that the line says what happened; raw SDK text is jargon |
| 4 | What about the Block author repeating a call to a tool it does not have? | Tell the model the tool is not available and to use its list, repeat it in its instructions, and log the tool name | No evidence yet of which tools it asks for; the log gives it without widening the agent blindly |
| 5 | How are result rows limited for the Assistant? | Columns, real total and a small sample; a small result goes whole, a large one is cut with "read N of M". Internal named constants: 30 rows or 6,000 characters, whichever comes first, text cells cut to 200 characters | The Assistant helps the process work; it checks that queries run and are shaped right, it does not analyse data. The person never sees the cap; their table does not change |
| 6 | Where does the Assistant see the sample? | `run_block` and `run_analysis` (same code); reading results already on the page is out | Coherent without extra work; `read_analysis` would grow on every read |
| 7 | Does failed-step wording need a canvas? | No. The failed line is a drawn state; the analysis-assistant brief already says "a tool that fails answers with what could not be done" | Rule 10 is met by the existing brief; the phrases are recorded in ADR 0018 |

Givens taken from the repo, not asked:
- "Today" is the Organization's zone (ADR 0014, shared clock, pending row 84). The zone comes from `IOrganizationSettings`.
- The Assistant already calls Titration directly over HTTP for Documents (`titration-document-library.ts`, `config.titrationUrl`); the clock read follows that path.
- Prompt caching puts its breakpoint after the context block, so the time is written to the minute and computed once per turn.
- Resume bodies are limited to about 100 KB by the default JSON parser; `run_analysis` therefore has a total sample budget (40,000 characters).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | New clock-only read | `docs/decisions/0014-titration-service.md`, `.agents/skills/backend/SKILL.md`, `services/titration/README.md` |
| `services/assistant` | Clock in the context block; failure reasons; unavailable-tool guidance; agent instructions and skills | `docs/decisions/0018-assistant-contract.md`, `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`, `services/assistant/README.md`, `.agents/skills/backend/SKILL.md` |
| `apps/web` | `run_block` and `run_analysis` outcome | `apps/web/README.md` (Client tools), `.agents/skills/ui/SKILL.md` |
| `docs/decisions`, `ROADMAP.md` | Amendments to ADR 0018 and 0020; the #43 roadmap line | the files themselves |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-assistant-clock` | The Assistant knows today's date, the time and the Organization's zone on every turn (#38) | 3 |
| `02-tool-failure-reasons` | A failed step says why, for the Assistant and the Block author; the log names tool, agent and reason (#40) | 2 |
| `03-run-result-sample` | Running a block or the analysis gives the Assistant columns, a sample and the total (#43) | 2 |

The epics are independent of each other. The pull request closes #38, #40 and #43, one `Closes #N` each.

## Design gaps recorded

None.

## Open questions

None. The briefing does not end with open questions.
