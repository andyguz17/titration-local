---
name: assistant-direction
description: Andy's direction for the Assistant (2026-10-24): resume after ADR 0016, person's-experience policy, one plan one confirmation, files as storage, pause/resume client tools, MCP over OpenAPI, deferred tools
metadata:
  type: project
---

Decided in the `/analyze analysis-assistant` briefing on 2026-10-24 (recorded in the feature brief's Decision log on `feat/analysis-assistant` and, once built, ADR 0020):

- ADR 0016 ("product first") was misread as "no Assistant"; the intent was product first, then the agent little by little. Delivery resumed with `analysis-assistant` (part 1 = everything Analysis has today; `analysis-assistant-part-2` = what the app lacks).
- The Assistant has the person's experience: reads, explains and navigates freely; any change = one plan sentence per request + one confirmation (Accept/Reject or typed yes/no); code changes land as unsaved changes in the Editor; approving a clinical draft is never its.
- Knowledge lives in Markdown under `services/assistant/.agent` (`agents/<id>.md` with frontmatter model/skills/tools/discover, `skills/<id>/SKILL.md`); repo is the storage; per-Organization/user overrides later over stable ids. No prompt text in TypeScript.
- Client tools: pause and resume over the turn (Vercel/Strands pattern), web registry per page, Shell tools everywhere.
- MCP = thin typed wrapper over OpenAPI of Titration and HFS, segregated `titration_*` / `hfs_*`, HFS read only, identity headers forwarded, no auth until post-MVP issue. Never three generic search/describe/invoke tools: real tools + deferred loading with `search_tools` + fixed set per agent + prompt caching (Andy's OData case with 2,500 ops = generated tools, same mechanism).
- Models per agent file: Sonnet 5.5 orchestrator and block author, Haiku 5.5 page explainer.

**Why:** Andy wants the agent core robust, clean, maintainable by people, token-frugal, and a fluid experience; he explicitly rejected complicating rules.
**How to apply:** keep later Assistant features (Explore, Monitoring, Report) on the same mechanisms; raise a pending row rather than reintroducing proposal cards per block. See [[local-delivery-workflow]], [[titration-product-principles]].

Extended in `/analyze analysis-plans` on 2026-10-25 (brief decisions 1-11 in `.claude/workflow/features/analysis-plans/brief.md`, pending rows 119-123): a Plan carries a name and at most 8 steps (one block per step; small batches the person can follow); no Pause and no Stop buttons on a Plan, the composer's Stop is the only control; a stopped Plan (person, lost connection, failed step, restart) shows "Stopped after step N of M" with what it did and a Continue button, nothing is undone (undo = delete blocks or ask the Assistant), nothing keeps running after the page closes; Describe it creates nothing until Approve plan (the analysis is created at approval with the Plan's name); documents are a generic store in services/titration read by a `document-reader` subagent that gets the file natively (PDF/images/text), orchestrator never holds the file; "extend what exists, never add a title-only endpoint" (Andy: be optimal, clean additions); Home Start here is template-agnostic.

Confirmed 2026-11-12 in `/analyze report-assistant` (Andy, firmly): the Assistant's way of changing things is ONE standard for every module. Report takes the Analysis path: the Plan is the confirmation, then the Assistant writes directly; no Accept/Reject per section or per piece, even where an older artboard (Report `Editor-Proposal`) draws it. Fixes happen by asking the Assistant again or editing by hand; it asks only when it really has a doubt. **Why:** per-piece confirmation makes work slow; the Analysis workflow is well accepted. **How to apply:** in any later module (Explore, Monitoring, CDS Hooks) do not offer per-piece proposals as an option, state the standard as a given and treat boards that draw them as stale (my reading: this was already implied above and I should not have recommended otherwise).
