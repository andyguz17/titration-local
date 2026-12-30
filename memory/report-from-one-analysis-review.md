---
name: report-from-one-analysis-review
description: "PR 594 (Gordex2014) reviewed 2026-12-15, changes requested; Andy's design decisions for reports from one analysis; issue 595"
metadata:
  node_type: memory
  type: project
  originSessionId: e6d1ea93-cf6f-5f00-8ef0-cd1ee9239374
  modified: 2026-12-15T17:28:39.315Z
---

PR #594 `feat/report-from-one-analysis` (author Gordex2014): review "Request changes" posted 2026-12-15 from Andy's account, 30 inline comments (review 6342100049). Local skill `/review-pr <pr> <feature>` came out of it.

Andy's decisions that day, which reverse decision 21 and S8 of the feature brief and point 1 of ADR 0043:
- An unsaved analysis gets no report: the Create report icon is not shown, and the Assistant cannot make one or save the analysis for it. No "saved together" (R18 out, R17 without the offer).
- Create report always makes a new report (like starting an analysis from a playbook) and has its hover; it never reopens. An existing report opens from its own link on its latest version. Nothing picks a report by date (R20 out).
- A separate control that shows an analysis's reports is to be refined: issue #595. Until then "Used in N reports".
- Kept: a repeated request (same turn) makes one report. Approved boards: R16, R19, R9, R13, R23.

Second pass, 2026-12-15 (head `05a16070`): most of the 30 comments fixed; canvas still not published. Decision: when the person asks to save and create, the Assistant may save first and then create with the two existing tools; the skill must not forbid it. What is wrong is one tool that does both.

Second review posted 2026-12-15 (6352954605, changes requested, 19 inline comments). Other decisions: `included` and the kind "chart" go (the Assistant describes a report by reading it); studio keeps "no report from an unsaved analysis"; `ArtifactHeaderButton` goes, header uses `Button` until `ui-standard-buttons`. Issues: #603 (parts of an analysis carry id and title), #604 (design points he has not reviewed: rename, Source view, stripped heading, tables, R15/R21/R22, icon on earlier versions). Next: a third pass is validation only ([[review-first-pass-thorough-then-validate]]). The private picture page https://claude.ai/artifact/7CUcV1eqwiKxSTUTManjbx holds one link and can be deleted.

Third pass, 2026-12-15 (head `1d1729c6`): APPROVED, three non-blocking notes. 18 of the 19 comments fixed; the canvas one withdrawn ([[canvas-publish-is-ours]]). Andy's decision: no rule decides which parts of an analysis go in a report (no `includeTables`, no table-only refusal); the person chooses, the Assistant follows; "tables only when asked" had come from our own second-review comment. Issue #612 (assigned to Andy, he fixes it as a briefing matter, before `report-studio-page`) holds the three leftovers: first-content rules, `inLibrary` of a report with one value since #582, the owed canvas publication; #611 folded into it. Open in #612: whether page controls go in a report. Next: Andy merges 594, then `/close-issue`.

Rules behind the review: [[no-legacy-data-wiped-on-deploy]], [[no-mocks-no-magic-strings]], [[assistant-judgement-not-scripted]].

Next: Gordex's fixes, then review again with `/review-pr 594 report-from-one-analysis`. Review page with the boards (private, temporary): https://claude.ai/artifact/AniSn4MCA2RBZYmGaoTg5V
