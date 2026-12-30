---
name: feature-board
description: "GitHub Projects board \"Titration MVP\" holds one issue card per feature; /close-issue closes the issue and moves the card to Done"
metadata:
  node_type: memory
  type: reference
  originSessionId: 592a70d5-c26e-4231-a38e-b6fa296bd8f8
  modified: 2026-11-23T16:23:11.478Z
---

Features live on the project board "Titration MVP": https://github.com/orgs/HeliosSoftware/projects/1 (project number 1, owner HeliosSoftware). Each feature is an issue whose title ends with the slug in backticks, e.g. "Tasks: The Tasks page (`tasks-page`)" = #375. Status options: Backlog, Blocked, Available, In progress, In review, Done. The board's rules are in its readme and `docs/working-on-a-feature.md`.

Andy asked on 2026-11-23 that `/close-issue` handle the board: after the merge, close the feature's issue and move its card to Done when the feature has a card. Step 5 of `.claude/skills/close-issue/SKILL.md` does it (lookup by slug in the title). The gh token has the `project` scope.

Skills under `.claude/skills/` cannot be edited from inside an EnterWorktree session: exit with keep first. See [[local-delivery-workflow]].

**In progress without a pull request is fine (Andy, 2026-12-18):** a card In progress with no PR or branch, or several cards on one person, is the plan of who will work on it; do not flag it. **Why:** what bothers him is finished work still shown In progress. **How to apply:** when bringing the board up to date, look for cards whose PR is merged (move to Done) and for the cards they opened (Available, "Blocked by" emptied).
