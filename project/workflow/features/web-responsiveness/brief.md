# Web stays responsive while the Assistant streams and while code is edited

Slug: `web-responsiveness` · Created: 2026-11-09 · Branch: `feat/web-responsiveness` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/web-responsiveness`

## Request

gh issues: 124, 31

- #124 "Assistant: a long streamed answer blocks the page for a minute or more".
- #31 "Analysis code editor slows the whole machine down".

## Understanding

While the Assistant writes a long answer the person can keep scrolling, clicking and stopping, on Home and on an analysis page; before, the browser froze for a minute or more. Typing in the code editor of a block costs the editor's own work and no longer redraws the block list and the result next to it. Nothing visible changes: same text, same formatting, same follow of the newest text, same marks.

## Scope

In:
- A streamed answer of 300 and of 1,000 lines leaves scroll, clicks and Stop working (issue #124).
- The block list of an analysis does not redraw on a text delta.
- A keystroke in the code editor redraws neither the block list nor the block's output (what the measurement left of issue #31).

Out:
- Virtualising a long Conversation or a long answer: not needed once the work per delta stops growing with the length.
- The editor's per-block state cache, the one-second run poll, Vite's file watching: suspected in #31, the measurement shows no build-up.
- #116 (rows in windows), #115 and #106 (editor help and highlighting): own issues.
- Any new visible state or copy: none is needed, so no canvas work.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | #31 has no identified cause: fix suspects, measure first, or drop it? | Measure first, then decide whether it still applies (the person suspected the number of rows drawn, not the editor) | A fix without a measurement could close the issue without touching its cause |
| 2 | What did the measurement say? | Recorded on #31 (2026-11-09): no leak, one editor instance, idle under 2 % with a 2,792-row result (19 rows drawn since #133). What remains: 29 ms per key, 52 ms next to the result table | The build-up is gone with row virtualisation; the per-key cost is real and becomes epic 03 |
| 3 | What counts as fixed for #124 in the live check? | By behaviour, two sizes: 300 and 1,000 numbered lines; scroll holds, a click answers, Stop within a second | A technical figure depends on the machine and on Vite dev mode |
| 4 | How is a long answer produced? | The real model with "Write the numbers from 1 to N, one per line, nothing else." | Repeatable enough; no fake model is built |
| 5 | How do automated tests prove it? | They count work (parses, renders, store updates, browser-store writes), never elapsed time | Tests are deterministic (issue #65) |
| 6 | Does anything visible change? | No. Follow of the newest text (Shell v17), Stop within a second and progressive formatting stay | AGENTS.md rule 10: no undesigned state |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` (`rich-text`, `code-block`) | Incremental processing of a growing answer | `.agents/skills/ui/SKILL.md`, `docs/decisions/0012-helios-ui-component-library.md`, `docs/modules/00-shell/assistant-panel/brief.md` |
| `apps/web/src/stores/assistant*.ts`, `services/http` | Batching of stream events, persist on change | `docs/decisions/0018-assistant-contract.md`, `docs/decisions/0013-web-app-architecture.md` |
| `apps/web/src/shell` (`AssistantConversation`, `AssistantAnswerView`, `AssistantDock`, `useFollowEnd`) | Only the streaming turn renders | `docs/design/modules/00-shell/brief.md` Decision log v14, v15, v17 |
| `apps/web/src/pages/analyses` (`BlockList`, `BlockDetail`), `stores/analyses.ts` | Block list and output isolated from deltas and keystrokes | `docs/design/modules/02-analysis/brief.md` line 35, v2, v6 |
| `ROADMAP.md` | The #124 line moves to shipped | `.agents/skills/commit-and-pr/SKILL.md` |

Peer work: `health-version-and-fixes` (slot 1) adds an "Add block" footer to `BlockList.tsx`; expect a small conflict for whichever merges second. `assistant-context-and-tools` (slot 2) does not overlap.

Pull request: `Closes #124` and `Closes #31`.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-conversation-stays-responsive` | Scroll and Stop work while 300 and 1,000 lines stream | 4 |
| `02-analysis-page-stays-responsive` | Selecting a block answers at once while the Assistant streams | 1 |
| `03-typing-renders-only-the-editor` | A keystroke redraws the editor only | 1 |

## Environment notes

- A new worktree needs `pnpm --filter @helios/ui build` before the web loads (done on 2026-11-09; `dist` is git-ignored).
- The slot 3 HFS volume has the Northgate sample loaded (2026-11-09). On this stack compute blocks answered "Python is not available"; only the query block has a result, which is all epic 03 needs.

## Design gaps recorded

None.

## Open questions

None. The briefing does not end with open questions.
