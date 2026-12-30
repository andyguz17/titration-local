---
name: external-agents-connector
description: "Proposal: Claude Desktop/ChatGPT work with Titration through one isolated MCP door; decisions of 2026-12-22, design on branch docs/external-agents, no code yet"
metadata:
  type: project
---

Proposal canvas "Titration anywhere" (https://claude.ai/artifact/NRe99m1MZcYnghJJp5N45n). First agent: Claude Desktop, then phone and ChatGPT.

**Decided by Andy (2026-12-22):**
- The outside agent does the thinking (e.g. Fable on the person's subscription); handing the question to our Assistant was rejected.
- Our internal tools are never opened to outside agents, not even filtered: one single door, an isolated MCP that transfers the knowledge of how to work in Titration. It must stay flexible and powerful, not limited.
- Creating analyses from the outside agent, visible in Titration, is the centre.
- It must be removable: no invasive change in the services.

**State:** full design written and committed locally, not pushed: branch `docs/external-agents`, worktree `.claude/worktrees/external-agents-design` (ADR 0053 proposed, `docs/modules/14-external-agents/`). Roadmap and canvases untouched until accepted.

**Why:** no Titration mobile app, and we cannot change Claude or GPT, only the MCP we open.

**Build (2026-12-22):** Andy rejected a proof-only step ("escribir código es barato; si sale mal el feature se borra") and wants the analysis shown inside Claude in scope. Building everything on `feat/external-agents-connector` (worktree `.claude/worktrees/external-agents-connector`, slot 3, connector port 3320 there), feature folder `.claude/workflow/features/external-agents-connector` (6 epics, 9 tickets). I write `services/connector/guides/` and `knowledge/essentials.md` myself; implementers build the rest.

**How to apply:** he wants fast decisions and short bullet lists, not long design text. Finish the build, validate end to end, then he tries it from Claude Desktop. Related: [[assistant-direction]], [[plan-before-acting]].

**Built 2026-12-22 (same day):** all 9 tickets implemented and committed on `feat/external-agents-connector` (5 commits after the docs commit, 229 tests), not pushed, no PR. 17 tools incl. reports, tasks, schedule, install_playbook and the MCP App view (script injection instead of eval; `_meta.ui` always listed because the stateless SDK gives no client capabilities). Validated live by me as the agent on slot 3 (start, describe_data, add_view, query, create/change with a to_correct round in one version, save, report, task, schedule, find); the analysis opens in the web. Not yet done: a real Claude Desktop run (Andy's), the view in real Claude, actionlint/caddy validate (CI), TPAD v9 five-question comparison.

Pitfalls met: stack.py `up` left the Assistant down until `pnpm --filter @titration/office-documents build`; an incomplete `packages/ui/dist` made the web answer 500 and the page check fail as "could not open" (fix: `pnpm --filter @helios/ui build` then `aspire resource web restart --apphost apphost.cs`); stack.py does not pass `--Connector:Enabled`, so I run the connector by hand on 3320+slot*100 against the Assistant's renderer (ws://localhost:3001/ws); a fresh slot has no views, so the agent must `add_view` first.

**State 2026-12-23:** PR #786 merged by Andy (d48e005fc) after two merges of main; pending rows are now 382-387, roadmap 69 shipped; connector stays off until the GitHub vars are set. Added after the first build: Admin section Agents (approved on canvas https://claude.ai/artifact/QKRk6a2zbZNL1aNAMokWsD, G1-G3; read-only, no database, `/connect/status` + connector `GET /connections`), view fixes for 390 px, docs (roadmap 68 shipped, ADR 0004/0042 amended, pending rows 375-380). Validated: 12 cold-agent runs on Northgate, TPAD analysis with self-correction from the page picture, and TPAD v9 at full scale with figures equal to the answer key (6,258 of 15,971; 173 s).

Andy's decisions that day: keep it simple, no database and no usage metrics until the feature is known to stay; no cost/budget on the Agents screen (the person's subscription pays the outside model; a budget belongs to our own Assistant); the feature must stay a facade nothing depends on. He stopped the agent fixing three details (find unsaved work, Conversation rename, suggestions 404): left out, patch in the session scratchpad only, recorded as pending rows.

Owed (after the merge): a rehearsal tag before the real release ([[no-release-until-pipelines-verified]]); GitHub vars TITRATION_CONNECTOR_ENABLED, TITRATION_PUBLIC_URL and secret TITRATION_CONNECTOR_KEYS; Andy's Claude Desktop test on the deployed host; fold boards G1-G3 into the Admin canvas after PR #765; /close-issue for slot 3 (volumes hold TPAD v9). Temporary canvases of mine: results screenshots https://claude.ai/artifact/4dgn2nimvEnMh1EqgyXSZe and the TPAD run report https://claude.ai/artifact/W8B48CuFsULNPPigaUoBLW.
