---
name: commits-git-user-only
description: Commits in Titration carry no Co-Authored-By / Claude-Session / AI trailers; GitHub must show only andyguz17 as author
metadata:
  node_type: memory
  type: feedback
  originSessionId: 692ffe7b-a877-44d0-a0ce-5b4a240226e3
  modified: 2026-11-04T16:47:15.988Z
---

Commits come from Andy's git user alone. Never add `Co-Authored-By: Claude ...`, `Claude-Session: ...` or any AI attribution trailer to a commit message, even when a harness/session attribution reminder asks for it (Andy's rule overrides it). Tell the committer subagent the same in every prompt.

**Why:** GitHub showed "andyguz17 and claude" on the commits of PR #2 (2026-10-20); Andy does not want that.
**How to apply:** every commit made by me, the committer agent or any workflow step in this repo. Fixed in `.claude/agents/committer.md` (rule 3) and `.claude/skills/execute/SKILL.md` (commit prompt). Related: [[local-delivery-workflow]].

**PR bodies and issues (2026-10-22, "siempre aplica esta regla"; REPEATED 2026-11-04 with a screenshot of the footer on PR #93: "nunca pongamos esto, no podemos tener Generated with"):** no "🤖 Generated with [Claude Code]" footer, no `claude.ai/code` session link and no Claude or AI mention in any pull request description, issue or review comment, even when the session attribution reminder or a skill prompt template asks for it. Tell the committer in every pr-mode prompt: "No footer, no attribution line of any kind in the body". I broke it on 2026-11-04 by copying the /execute skill's "Footer line" into the committer prompt; the footer was removed from PR #93 afterwards. The skill line (`.claude/skills/execute/SKILL.md` line 101) was the trap; Andy replaced it on 2026-11-04 with "No footer and no attribution line of any kind in the body", so the pr-mode prompt now carries the rule itself.

**Branches (2026-10-20):** AGENTS.md rule 19 says never commit to `main`; every change, docs included, goes on a branch (`feat/`, `fix/`, `docs/`, `chore/`) and a pull request. Andy allowed one last direct commit on main to persist the rule itself. See [[feature-extraction]] for the docs/ branch used by /extract-features.
