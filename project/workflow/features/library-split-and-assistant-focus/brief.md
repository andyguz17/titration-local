# Reports and Analyses pages, what a conversation saved, auto-scroll and scoped changes

Slug: `library-split-and-assistant-focus` · Created: 2026-12-21 · Branch: `feat/library-split-and-assistant-focus` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` · Pull request: #754 (draft) · Slot 1

## Request

"Review issues 728, 727, 726, 725, 724; we must fix them in this session; some have design parts, for those we use canvas." Then: "Everything goes in one pull request." #725 is left out (handled by #752).

- #726 Remove the Library: Reports and Analysis get their own pages and menu items.
- #727 Conversations: the "What it saved" column is always empty.
- #728 Automatic scrolling: start of the answer in the conversation, affected part in the analysis.
- #724 A change request acts only on the artifact in view, and the composer shows that context.

## Understanding

The Library page disappears: the menu leads straight to a Reports page and an Analyses page, each with what its Library tab had. The Conversations page shows what each conversation saved and filters by it. A new answer is read from its first line, and the analysis panel goes by itself to the part the Assistant touched. A small bubble over the composer says what the next message is about, and a change request touches only that.

## Scope

In:
- Menu: New conversation · Search (disabled, as today) · Playbooks · Reports · Analyses · Tasks; the foot (Data, Admin) unchanged.
- Analyses page at `/analyses` and Reports page at `/reports`, replacing the Library and the landings of the earlier design on those addresses.
- The word Library gone from every screen, message and text the Assistant reads.
- "What it saved" column and the filters Saved something / Nothing saved.
- Question-to-top scrolling as the only conversation behaviour; the analysis panel goes to the part added, changed or pointed to.
- The context bubble over the composer; a change request acts only on what is open.
- The boards and the design documents of all of the above.

Out:
- #725 (report parts in full, PR #752).
- #563 (one kind instead of analysis and report): this keeps two kinds; #563 stays open.
- #486 (retire the block analyses): their pages under `/analyses/<id>/…` stay reachable for a block analysis.
- #412 (several things open on the right).
- Renaming internal identifiers no person or Assistant reads (titration HTTP routes such as `GET /library`, C# and TypeScript type names, database tables).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What "Save to Library" is called | **Save** | Short; the saved analysis then shows on Analyses |
| 2 | Where an existing conversation opens | **At its end, as today** (Claude, ChatGPT, Gemini and Grok reopen at the end) | Follow working assistants; the question-to-top rule is for an answer arriving now |
| 3 | Menu, Search and Tasks, label | **A**: New conversation · Search (disabled) · Playbooks · Reports · Analyses · Tasks; label **Analyses** | Nothing that exists is lost; plural like Playbooks and Reports |
| 4 | Context bubble | **No ×; sent messages show nothing under them**; the bubble only signals where you are | Less complexity; the bubble is a sign, not a control |
| 5 | Bubble look | **Look A**: accent-soft background, accent text, semibold, the kind icon; never grey | Grey read as disabled |

Settled by logic (13):
1. #725 out; #752 covers it.
2. "Library" leaves product copy, the Assistant's system prompt, skills and MCP tool descriptions; internal routes and type names stay.
3. Lists on `/analyses` and `/reports`; items on `/analyses/<id>` and `/reports/<id>`; a block analysis or an earlier-design report keeps its earlier page until #486; `/library…` addresses are removed with no redirect (AGENTS.md rule 20).
4. Each page keeps its tab's content: By playbook / By date, search, empty, no result, loading, error.
5. "N reports" on an analysis row opens Reports searched by that analysis (board M4); "Made from the analysis" on a report row opens that analysis.
6. "Save to Library" → "Save"; "See it in the Library" → "See it in Analyses"; every other Library sentence rewritten to name Analyses or Reports.
7. #563 stays open; the briefs record that two kinds are kept.
8. "What it saved": each saved analysis and report by name with its kind icon, each opens it; "Nothing saved" in the quiet style (board `Conversations-Later`, S15 in the Shell brief); both filters work over the whole list; one read for the rows in view, never one per row.
9. Question scroll becomes the only behaviour: flag `question_scroll` and `useFollowEnd` removed with their tests; reopening shows the end; a hand scroll stops every automatic move; reduced motion respected.
10. Analysis panel: a new version written by the Assistant goes to its first changed part; a removed part leaves the panel where it was; the options block stops moving on a hand scroll and respects reduced motion.
11. The Assistant gets a client tool to bring one part of the open analysis into view when it answers about it.
12. The bubble names any open item ("On <name>": analysis, report, playbook, document) and "On the conversation" when nothing is open; a queued message keeps the context it was sent with (already true).
13. #724 is reproduced first with five analyses sharing a "Name" column; fixed with context and tools, not per-phrase rules; with nothing open and several candidates, the Assistant asks.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/conversation-first/` | Boards: menu, Analyses-*, Reports-*, composer bubble | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, proposal `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/proposal/` |
| `docs/design/`, `docs/decisions/0013-web-app-architecture.md`, `docs/modules/` | Product map, briefs 00-shell, 11-library, 01-conversation, 02-analysis, 03-report, 12-playbooks, pending rows | `.agents/skills/design-brief/SKILL.md` |
| `apps/web` | Menu, routes, pages, copy, Conversations, scrolling, composer | `.agents/skills/ui/SKILL.md`, `apps/web/README.md` |
| `services/titration` | Saved items by conversation, in one read | `.agents/skills/backend/SKILL.md` |
| `services/assistant` | Conversation list filter, system prompt, skills, client tool, scope | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md` |
| `services/mcp` | Tool descriptions without Library | `services/mcp/README.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design` | Boards and design documents carry every decision | 2 |
| `02-reports-and-analyses-pages` | Menu and two pages, no Library | 5 |
| `03-what-it-saved` | Column and filters on Conversations | 3 |
| `04-auto-scroll` | Answers read from the start, the panel shows the part | 3 |
| `05-scoped-change` | Bubble, and a change touches only what is open | 2 |

## Design gaps recorded

None deferred. Every gap was decided on the proposal canvas "Library split and message context · proposal 2026-12-21" (https://claude.ai/artifact/2fJFQiM3wqTrDJxZYppjgq, slug `0d720819-aa2e-42ce-953b-419d3009e916`, sources in `proposal/`); epic 01 folds it into the repo, the orchestrator publishes "Titration · conversation first" and deletes the proposal. Pending rows closed or updated by ticket 01-design/02-docs: 117, 245, 263, 336, 354, 369 and every row naming the Library or "Save to Library".

## Open questions

None. The briefing does not end with open questions.
