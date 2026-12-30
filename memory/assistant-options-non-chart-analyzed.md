---
name: assistant-options-non-chart-analyzed
description: "assistant-options-non-chart executed 2026-12-15 (PR #599 green, 8/8 validated, canvas v76 published, proposal canvas deleted); next /manual-validation; validator pitfalls in the file"
metadata:
  node_type: memory
  type: project
  originSessionId: a3be55ee-6b9f-4901-861b-14cc9ac4e968
  modified: 2026-12-15T13:15:12.323Z
---

`assistant-options-non-chart` analyzed 2026-12-15: worktree `.claude/worktrees/assistant-options-non-chart` on `feat/assistant-options-non-chart` (first commit d2e635d9: pending rows 330-332, row 323 decided, brief `planned`), slot 6, 3 epics / 8 tickets. Card was already In progress for andyguz17. Next: `/execute assistant-options-non-chart`.

Andy's decisions in the briefing:
- Unticking something the page already has takes it off the page; the foot line says so.
- A22 redrawn inside the analysis with Cancel and one button "Use the N chosen" (approved from PNGs).
- Options are generative UI: the Assistant may propose any piece of the page, filters are only the board's example. The product must have no knowledge of what is generated, so no text or code says "filter"; neutral fixed texts. His idea, deferred (row 331): the Assistant gives the placeholder line, as with suggested questions; "not trivial", do not add complexity now.

Executed 2026-12-15: PR https://github.com/HeliosSoftware/titration/pull/599, CI green, 8/8 tickets validated, stack down and slot 6 pristine. Canvas "Titration · conversation first" published as version 76 (A22, A34, A35) and the proposal canvas deleted; nothing owed. Next: `/manual-validation assistant-options-non-chart` in a new session, then merge (Andy) and `/close-issue`.

Manual validation 2026-12-15 (I ran it, Andy judged from PNGs): epic 01 pass, epics 02 and 03 FAIL, stack down, slot 6 pristine. Andy reversed the briefing decision: "On the page today" is out. In his words, the feature shows options of new things that will enter the page; the Assistant must not bring what already exists, and feedback on what exists is unnecessary complexity. So: no ticked-on-arrival options, no count foot, no "leaves the page", no "Use the N chosen"; an option with nothing to draw is still wanted (epic 02's plain form, "Add the N chosen"). He also said removing something from an analysis is asked in words ("retira esto"), never by unticking. Re-analyzed the same day on the same slug, worktree, slot 6 and PR #599: 2 epics / 5 tickets (`01-design-only-new`, `02-only-new-things`), old epics moved to `superseded/` in the feature folder; zero questions, structure approved. Executed the same day: 5/5 tickets validated (commits aab7dfde, dad4e16d, b0cc46e2, 6f2abdd4, 85155adf, 5cd729d4), pushed to PR #599 with a rewritten title and body, canvas published as version 77, stack down and slot 6 pristine. Next: CI green, then `/manual-validation assistant-options-non-chart`. To write the feature folder I had to ExitWorktree keep and keep the cwd in the main checkout: a `cd` into the worktree makes file-guard block writes to `.claude/workflow/features/`. Also seen: a new option for a filter arrived with a drawing, and after choosing the new control sat mid-page and only its own table followed it. Run pitfalls: the option tick boxes are `role=checkbox` (the native input is hidden, `.check()` times out); a screenshot right after `setViewportSize` shows the frame clipped, wait 1-2 s.

Manual validation of the re-scope, 2026-12-15 (I ran it all): epics 01 and 02 pass, stack down, slot 6 pristine. Next: Andy merges PR #599, then `/close-issue`. Run pitfalls: the analysis page and its options block live in the iframe `artifact-frame.html` (page-level `getByText` never finds them, use `page.frames()`); Playwright MCP writes screenshots only under the worktree's `.playwright-mcp/`; a `run_code` over 120 s goes to the background, keep each step shorter. Seen, not a scenario: the turn that waited for the choice reads "Worked for 6 min 36 s" (the waiting counts as work).

Closed 2026-12-15: PR #599 squash-merged, worktree removed, slot 6 free, card Done. The card is a draft titled "slug · title", so the skill's "(`slug`)" filter does not find it: match on the slug alone. `git branch -d` refuses after a squash merge even when the tip equals the PR head and the diff to origin/main is empty; the skill says ask, never -D.

Validator pitfalls of this run (both looked like product failures and were not): (1) validators that call the shared `mcp__playwright` browser cut each other's turns: say "never call any mcp__playwright__* tool" as MANDATORY, a soft line is ignored; (2) a script that closes its browser as soon as "Version 2" shows stops the turn before the Assistant repairs its first write (page left broken, panel "Not finished"): the step must wait until the turn has ended (reply after "Answered: " shown, or the turn no longer pending in GET /conversations/<id>), up to about 6 min; (3) the default vitest reporter prints no test names: steps that look for a test name need `exec vitest run <file> --reporter=verbose`; (4) a grep for a banned word must exclude `.filter(`. Product observation, not fixed here: closing the page mid-turn after a choice leaves a new version with a half-made page.

Pitfall: the headless browser for PNG renders is `~/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell` (a glob on "headless*shell" matches the LICENSE file first).

Related: [[assistant-options-analyzed]], [[assistant-more-options-analyzed]], [[assistant-judgement-not-scripted]], [[no-mocks-no-magic-strings]].
