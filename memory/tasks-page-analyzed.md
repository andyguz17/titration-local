---
name: tasks-page-analyzed
description: "tasks-page CLOSED 2026-11-11 — PR #204 merged, worktree/branch/volumes removed, slot 2 free; leftover ROADMAP line; execution, validation and merge pitfalls kept"
metadata:
  node_type: memory
  type: project
  originSessionId: b0c77013-509a-4431-87c6-8182317ea4d9
  modified: 2026-11-12T01:52:58.444Z
---

`tasks-page` (slot 2, 6 epics, 16 tickets) is CLOSED: PR #204 merged 2026-11-12T01:40Z (evening of 2026-11-11 local), stack purged, worktree, branch and the four volumes removed, slot 2 free. Leftover: `ROADMAP.md` still has the Tasks row in Now as "Pull request #204 open" and "the Tasks page is being built" in Last updated; it needs a small docs PR to move it to Shipped.

Rules from the analysis: no Identity yet (one user, others greyed, ids stored for a later FK), loose coupling by generic link, growing lists are typeaheads; validators one at a time (one Organization, counts against a baseline). Next Tasks features per the brief: `tasks-in-report`, `tasks-assistant`, `tasks-notifications`.

Facts worth keeping:
- The About typeahead is an inline floated list, not the Base UI combobox popup (that one is modal: hides the page and eats outside clicks).
- services/mcp has a project-wide `Using … Alias="Task"` for System.Threading.Tasks.Task because the generated client has a type `Task`; MCP code that needs the generated task type must qualify it.
- The tasks migration is `030_tasks.sql` (reports took 029 while the PR was open).

Pitfalls for the next /execute and merge:
- The web's types come from the generated OpenAPI, so web tickets cannot start before the backend epic has every operation.
- Two implementers in one worktree: a committer swept the other's staged `git mv` into its commit. Tell committers to check the index first, or keep renames out of parallel tracks.
- `stack.py up` can end "not healthy after 30 min" when assistant, mcp and ingest never answer; web, titration and hfs were up and enough.
- Driver: [[playwright-driver-script]]; this run added inline JSON as argv (validators cannot write files or run multi-line commands), `hover`, `sh`, `requests`; role-name clicks match by substring, so short button names need `"exact":true`.
- Validation files written by /analyze were stale in the same ways across tickets (an unconfigured second Organization, `POST /analyses` without `serviceLine`, `/transforms` instead of `/data/transforms`) and the feature's `tasks.sh` was not executable; the feature folder is not writable from a worktree session, so corrections went into each validator's prompt. Check these when writing validation files in /analyze.
- A "service down then Retry without a reload" manual scenario cannot be shown by restarting the stack: the Vite dev server reloads the page when it returns.
- While a PR is open every merge to main conflicts on ROADMAP's "Last updated" line; after merging main, rebuild `@helios/ui` before the web check, and expect other features' new handlers to need registering in this feature's tests (and migration numbers to clash).

Open observations given to Andy: `/tasks` requests the list three times on load; Home "Coming up" task entries show "00:00"; About reports aria-expanded=true with no list after the prefilled form opens from the Ask bar; Tab in the Ask bar runs the first enabled Tab row whichever row is active.

**2026-11-23 — the slug was reused for the conversation-first rebuild.** The folder above is now `features/tasks-page-2026-11`. New `features/tasks-page`: slot 2, worktree `.claude/worktrees/tasks-page`, 4 epics / 9 tickets, first commit 0297cba1 (pending rows 239-241, row 238 corrected). Andy's decisions: creating and editing by hand stay, three states stay, no Mine/Team until identity (do not plan it), quote + section stored now. Next: `/execute tasks-page`. See [[mockup-is-guide-use-logic]].
