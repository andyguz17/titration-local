# The preview of a playbook uses the width of the detail

Slug: `playbook-preview-width` · Created: 2026-12-22 · Branch: `feat/playbook-preview-width` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/playbook-preview-width` · Closes [#771](https://github.com/HeliosSoftware/titration/issues/771)

## Request

GitHub issue 771: "The preview of a playbook stops at half the screen: it is capped at 700 px wide". Expected: the preview uses the width the detail area gives it, the same way the analysis is shown after the playbook is installed, so nothing reads as cut. Only the Preview view; the text sections of the detail keep their reading width.

## Understanding

Before installing a playbook a person opens Preview and sees its analyses with example data. Today that sheet stops at 700 px and leaves empty space at its right. After this change it reaches the right edge of the detail in every state, so the analysis has nearly the room it has once installed.

## Scope

In:
- The preview fills the width of the detail while it opens, when it cannot be shown and when it is drawn
- The feature brief, the Playbooks decision log and the styles of the board say the same

Out:
- The text sections of the detail (About): a reading width suits text
- The install strip above the control, and the height of the preview: not part of the issue
- The analysis page's own maximum of 880 px: it is the same wherever an analysis is drawn

## Decisions from the briefing

The person approved the structure and these decisions on 2026-12-22. All were settled by logic; no question was needed.

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | How wide is the preview? | All the width of the detail, with no other maximum | The analysis page has its own maximum of 880 px, centred, as once installed; on very wide windows the sheet grows and the analysis stays centred |
| 2 | Do the states differ in width? | No: opening, not shown and drawn have the same width | The box must not jump |
| 3 | What happens to the note "Example data" and the Install foot? | They follow the edges of the sheet; the height does not change | Neither has a width of its own |
| 4 | The 700 px is in the board's styles and in an acceptance line of the brief. Which wins? | Both are corrected in this pull request, with a Decision log row | On the board the detail measures about 672 px, so the preview already fills it and the maximum never showed; the board looks the same after the change |
| 5 | Is a test added? | No. The width is measured in the browser at 1420 and 1920 px | The looks of a screen are not tested |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apps/web/src/pages/playbooks/PlaybookPreview.tsx` | Holds the maximum, twice | `.agents/skills/ui/SKILL.md` |
| `docs/modules/12-playbooks/playbook-preview/brief.md` | Acceptance line with 700 px | the same file, "Acceptance" |
| `docs/design/modules/12-playbooks/brief.md` | Decision log | the same file, "Decision log" |
| `docs/design/mockups/conversation-first/` | Styles of the board P2 | `.agents/skills/mockup-artboards/SKILL.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-preview-width` | The preview of a playbook reaches the right edge of the detail in every state | 1 |

## Design gaps recorded

None.

## Open questions

None. The briefing does not end with open questions.
