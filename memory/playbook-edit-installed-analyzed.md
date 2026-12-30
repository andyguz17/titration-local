---
name: playbook-edit-installed-analyzed
description: "playbook-edit-installed closed — PR #657 merged 2026-12-16; relations by id, never by title; validation data pitfalls"
metadata:
  type: project
---

`/analyze playbook-edit-installed` done 2026-12-16. Worktree `.claude/worktrees/playbook-edit-installed`, branch `feat/playbook-edit-installed`, slot 8 (web 5974). Executed the same day: PR #657, 7/7 tickets, manual 4/4 epics pass, merged and closed the same day, board card Done, worktree and slot 8 released.

Andy's decisions:
- Edit always opens the studio, with a new empty conversation when the original was deleted. A playbook's history of conversations is only an idea: issue #652.
- An analysis is tied to its playbook by id, never by title; the name shown is always the playbook's current one. He called tying by title "una referencia rota".

**Why:** a title is a label a person can change; a published playbook must always be editable.

**How to apply:** for any new relation, store the id and read the name live. The maker of a playbook is no longer shown (#651), so no person is stored. `pb.py` in the feature folder makes the validation data; it works against a stack. Pitfalls found: its pages have no `<Part>`, so a report from them answers 409 `analysis-has-no-parts`; `--pick` has no `json`; `POST /reports/pages` answers `{ report, created }`; By date in the Library names no playbook by design. A fresh worktree needs packages/ui dist and the titration build (openapi) before the web check. `gh pr edit` fails on the Projects classic error: PATCH through `gh api`. Never `cd` into a worktree during /analyze: the file-guard then blocks writes to the feature folder. Related: [[playbook-studio-tabs-analyzed]], [[library-analyses-by-playbook-analyzed]], [[no-legacy-data-wiped-on-deploy]].
