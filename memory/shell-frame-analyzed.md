---
name: shell-frame-analyzed
description: "shell-frame executed 2026-11-22 — PR #369 open, 9/9 tickets validated, slot 1 pristine; next /manual-validation shell-frame; run pitfalls kept"
metadata:
  node_type: memory
  type: project
  originSessionId: d2bdd5de-c201-4833-8c51-2a2e18b16bd4
  modified: 2026-11-22T15:46:32.294Z
---

`shell-frame` (Shell, conversation-first frame): analyzed 2026-11-20 (slot 1, 3 epics / 9 tickets), executed 2026-11-20 to 2026-11-22. PR https://github.com/HeliosSoftware/titration/pull/369 open, gate green, stack down and slot 1 pristine, worktree and volumes kept. Next: `/manual-validation shell-frame` in a new session, then Andy merges ([[pr-merge-is-andys]]) and `/close-issue shell-frame`.

Still owed from the analysis: the Shell canvas republish (v43).

Left for Andy to look at:
- The icons of New conversation, Search, Library and Playbooks are stand-ins from the existing set (MessageSquare, Search, FileText, Play).
- The gate detected only the web area although packages/ui changed (the stale packages filter of gate.js, known leftover); its turbo filter did include @helios/ui.

Pitfalls of this run (how to apply: next /execute):
- `stack.py` and `gate.js` pinned Node `v26.13.0`; nvm moved to 26.13.1, so `up` waited 30 min with every pnpm resource FailedToStart and the gate died at `pnpm install`. Both now resolve the newest `v26.*`. Symptom to recognise: web/assistant/ingest never answer while titration and hfs do; check `aspire describe` for FailedToStart installers before waiting.
- Browser validators ran in parallel, each with its own headless Chromium (scripts under `<worktree>/.playwright-mcp/`, `executablePath` of the cached chromium_headless_shell-1148 because the bundled 1248 build is not installed). The /execute skill now says so. See [[playwright-driver-script]].
- A validator that ran its script in the background never reported (lost two days of wall clock): prompts now demand foreground scripts with a timeout.
- Storybook applies `data-theme` a moment after the story renders; a first read finds nothing.
- An implementer's edit script ran twice and doubled token lines; the committer caught it. A geometric threshold I invented for an extra validation step (20 px gap) was wrong: only assert what the artboard fixes.
- Implementing the next ticket while the committer commits the previous one worked when the files were disjoint and each prompt named the other's files ([[execute-parallel-tracks]]).
