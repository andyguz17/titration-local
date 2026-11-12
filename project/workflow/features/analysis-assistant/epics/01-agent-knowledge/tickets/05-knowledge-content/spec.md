# Ticket 05 · Knowledge content

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Size: M · Depends on: `01-agent-knowledge/04-agents-declared-in-files`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 4, 5, 6, 7, 8 and the "Given, not asked" line)
- `docs/modules/02-analysis/analysis-assistant/brief.md`
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `docs/design/modules/02-analysis/brief.md` (Walkthrough, States, Agent interactions, Action catalog), `docs/design/modules/00-shell/brief.md` ("Agent interactions": sources on every answer, policies Answers · Proposes · Does)
- `docs/design/00-product-map.md` (what Titration is, the menu groups Work · Data · Explore · Manage)
- `docs/modules/02-analysis/analysis-workbook/brief.md`, `analysis-runs/brief.md`, `analysis-versions/brief.md` ("Behaviour" and "States" of each)
- `apps/web/src/pages/analyses/` (every page file: the labels of heads, segments, rows, buttons and hints are the words the guides use), `apps/web/src/pages/home/`
- `services/assistant/.agent/` as left by tickets 02 and 04; `services/assistant/README.md`

## Requirement

The knowledge the Assistant needs to be useful on Analysis, as files under `services/assistant/.agent`, in plain English, each under 150 lines.

Skills (`skills/<id>/SKILL.md`, frontmatter `name`, `description`):
- `titration-overview`: completed. What Titration is for a hospital, Organizations, the menu groups and what each holds, what an analysis is, the block types (sql, compute, chart, commentary, measure) and what each produces, the Document, runs and what "stale" means, versions, Publish and Deprecate, clinical drafts and their review, the de-identified data the Assistant sees (pseudonyms).
- `tool-choice`: the rule of thumb. If an HTTP tool (`titration_*`, `hfs_*`) exists, use it: it works from any page. Use a client tool for what only the browser knows (what is on screen, which block is selected, unsaved code) or when the person should see it happen (navigate, select a block, write code in the Editor, run from the Editor so unsaved code runs). Never do with ten clicks what one API call does. After writing code in the Editor it stays unsaved until the person saves a version. Which tools change data and therefore need the plan confirmed first; which only read.
- `page-home`, `page-analyses`, `page-analysis-editor`, `page-analysis-data`, `page-analysis-document`, `page-analysis-runs`, `page-analysis-history`, `page-analysis-publish`: one guide per page kind, same structure: `## What this page is for`, `## What you see` (zones top to bottom, left to right, with the exact labels the page uses), `## Controls` (a table: label, what it does, how the Assistant does the same: the client tool, the `titration_` tool, or "the person does it" for Save version's message box, Approve, Request changes), `## States` (empty, loading, error, read-only, unavailable, with the texts the page shows), `## Typical asks` (five examples with the tool path for each).

Agents:
- `assistant.md` body rewritten: who it is (the Assistant inside Titration, speaking as a peer); vocabulary (Assistant, Conversation, never chat; Save version, never commit); the plan rule: for any request that changes something, state the whole plan in one sentence and call `confirm_plan` once, then do every step and report each in one line; stop at the first failure and say what did not happen; never change anything without a confirmed plan; reading, explaining and navigating need none; the delegate rule: explanations of a page or a concept go to `delegate_page-explainer`; writing or changing a block goes to `delegate_block-author` (exists from epic 04 ticket 03; mention it as "when available"); answers short, sources only from tools; after an answer that read data, the sources line comes from the tool, never written by hand; load `tool-choice` before the first tool call of a Conversation.
- `page-explainer.md` frontmatter `skills` lists `titration-overview` and the eight page guides.

## Acceptance

1. Given `GET /capabilities`, when it is read, then `skills` lists the ten ids above and `agents` shows `page-explainer` with the nine skills.
2. Given a turn on `analysis-editor` asking "What does the Run button do, and what does Save version do?", when the answer arrives, then it says Run executes the analysis and Save version stores a numbered version with a message, in any words, and the page guide `page-analysis-editor` is in the prompt (the `assistant.model` log line has `pageGuide`).
3. Given a turn on Home asking "What is a clinical draft?", when the answer arrives, then it mentions review or a reviewer, and the `skill` step `titration-overview` or the `delegate_page-explainer` step appears in the turn.
4. Given every guide, when `grep -L "## Controls"` runs over them, then it prints nothing; when `wc -l` runs, then no file exceeds 150 lines.
5. Given the orchestrator body, when it is read, then it names `confirm_plan`, `delegate_page-explainer`, `delegate_block-author` and `tool-choice`, and contains no word "chat".

## Constraints

- Labels in the guides are copied from the page components, not from the design artboards when the two differ.
- No tool names invented: the `titration_` and `hfs_` names are the ones listed in epic 02 tickets 02 to 04; the client tool names are the ones in epic 03 ticket 04 and epic 04 ticket 02. Name them even though they land later.
- English only; no PHI, no real patient names in examples.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The block authoring skills and `block-author.md` (epic 04 ticket 03).
- Guides for pages outside Home and Analysis.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (a test loads every file under `.agent` and checks frontmatter and the 150-line limit).
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
