## What changes

- **titration**: the page rules of Biome are six files instead of one; a calculation request wakes the worker, and `GET /analyses/{id}/calculation-results` takes `wait=<seconds>` (at most 20), held until a request ends; packaged view names are cut to 63 characters with a hash; `views-not-made` says and logs its reason; five native playbooks fall back to the name of the code and bump their patch version; percent axes end at 100%.
- **assistant**: with Anthropic, tools yet to be found are sent with `defer_loading`; the start carries four short skills and 21 tools, and the rest is loaded or found when the work needs it; the prompt cache lasts an hour; `suggest_next` is removed and suggestions are written in the answer (`[[next ...]]`); `offer_options` takes `common`, `calculations`, `correction` and `leaveOut` for the whole offer, falls back to the end of the page, and a chosen option is placed by its mark; `offer_preview` returns its rows; a playbook's analysis comes with the results of its calculations; a preview already checked at the same revision is not drawn again.
- **mcp**: `titration_get_page_analysis` answers a long page as an index, with its pieces by name in `read`; `titration_list_views` takes `about`; a query refused for a name that does not exist answers the names that do; the SQL tools say how to count in local time.
- **page check**: a bar drawn shorter than its value fails it.
- **web and ui**: Add to analysis moves with the press; results are read with the held request; option drawings have one height; a short table keeps its first row; one time zone; bare headings styled; a page for unknown addresses; Attach in a Library page; smaller fixes of section 10.
- **options**: each drawing takes the largest size at which all of it fits its box, with no scroll; the check sends back an option whose smallest text is seen under 6 px.
- **mcp**: `titration_write_calculation` answers the result of a calculation without parameters, which saves a round in every new analysis.
- **assistant**: the agent file names the tool that loads a skill (`skills`, `skill_name`). Before, the model called `load_skill`, which does not exist, and wrote pages without their skill.
- **web**: a narrow Loads table leaves out the columns the selected load already shows.
- No migration and no new dependency.

## In plain words

Chart options appear in about half the time, the page of a playbook shows in about 5 seconds instead of 14, and Add to analysis moves as soon as it is pressed. Previews are offered without being asked for when the answer holds something worth keeping. A playbook with a long name publishes. Simple questions did not get measurably faster.

Seconds on the Northgate sample with Claude Sonnet 5.5. "Before" is `main` when the work began, the median of three runs; "now" is the median of two or three runs of this branch, without its last merges of `main`:

| | Before | Now |
|---|---|---|
| First set of options | 82.6 s | 45.0 s (14.3 to 47.2) |
| More options | 46.4 s | 23.1 s |
| Add the chosen option | 12.4 s | 10.1 s |
| Playbook question, answer | 21.2 s | 11.1 s |
| New bar chart | 22.4 s | 17.0 s |
| Follow-up question | 6.8 s | 4.5 s |
| One simple figure | 10.1 s | 4.8 s |
| Open question that needs a new view | not measured | 26.6 s |

The simple question of "now" names the month, so it is not worded as the one of "before". The start is 27,700 tokens, measured. Every figure checked was right, against counts made straight from the FHIR resources or the playbook's own figures.

Claude Opus 5.5 was tried on the same questions: as right, slower (159 to 281 s for the eight steps, against 106 to 132 s) and two to three times the cost. Sonnet stays, with its effort as it was.

## Architecture decisions

- ADR 0045 amended: what the options share is written once, and only what changes is written again. Parallel requests per option were tried three times: 52 to 59 s against 49 to 51 s, with 65 to 85% more tokens written.
- ADR 0020 amended twice: deferred tools, a list that does not change and a cache of one hour; then a light start with the rest by parts. The start is 27,700 tokens, measured, from 53,200 earlier on this branch and 31,600 on `main`.
- ADR 0018 amended: suggestions are written in the answer. Text beside a tool call came back as reasoning and the answer was lost.
- ADR 0046 amended: a preview answers with its rows.
- ADR 0035 point 6 amended: results are read with a held request.

## Side effects checked

- Every caller of the page door, of the calculation results (web, page check, options, MCP) and of `offer_options`. The six native pages give the same diagnostics with the split rules.
- Other model providers keep finding tools as before.
- Reads are held only within an instance; every second the store is read again, which covers several instances.
- Deleted: the spec of `suggest_next` (the tool is gone) and the assertions on the old anchor refusal, on the fixed four columns of a source and on lines of the skills that changed.
- The notice on Monitoring is not a defect: the engine had kept failures for less than 24 hours, so its window was incomplete.
- Page after answer (point 5): on the built web with 0, 60 and 150 ms of latency the page showed 4 to 6 s before the answer ended, so nothing was changed.

## How to verify

- Assistant: 1592 tests. MCP: 356. `@helios/ui`: 856. Web: the suites of the changed areas. Titration: the playbook and calculation suites here, the whole suite in CI.

**Tested by hand**

On an isolated stack with the Northgate sample, by script and in a headless browser at 1440 x 900 and 1024 x 800: the questions above; options, more options and choosing; a preview offered and added; five varied questions, where a preview was offered on one and not on the others; publishing "Lab Orders and Pending Results" with an analysis of a native playbook; unknown address, Admin, Playbooks and a source at 1024 px.

An independent black-box pass found two faults that are fixed here: bars of different values drawn alike, and a month counted in UTC in one answer and in local time in another. Their repeat was cut short.

**This last round** was run with a model on an isolated stack: the questions above, a conversation of seven turns, and a set of four options looked at in the browser at 1440 px. Frame tests ran here in Chromium only; CI runs the three browsers.

Not done: TPAD v9 (2.87 million resources) was not loaded, so neither its times nor its look against v0.2.6 were checked. The legend the Assistant wrote in one option named a colour it did not use. My own test by hand is pending.

Pending rows 359 and 360 hold the wording that is not drawn and the option of showing each option as it is ready.

## Links

- Issue #671 (stays open for the comparison on TPAD v9 and for showing each option as it is ready, pending row 360)
- Issue #597 (context: the cause of the answers that were lost is removed here)
- [x] `ROADMAP.md`: N/A

