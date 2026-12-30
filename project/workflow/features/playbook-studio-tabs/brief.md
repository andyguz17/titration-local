# The studio: one tab per analysis

Slug: `playbook-studio-tabs` · Created: 2026-12-15 · Branch: `feat/playbook-studio-tabs` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/playbook-studio-tabs` · Slot: 9

## Request

`/analyze playbook-studio-tabs`: the feature brief `docs/modules/12-playbooks/playbook-studio-tabs/brief.md` (boards P5 and P6), plus issue #602 (what happens when the Assistant is asked to save to the Library or create a report inside the studio).

## Understanding

In the studio a playbook shows as a set of analyses: one folder tab per analysis, and the open one takes the whole panel. There is one version number, the one people install; the changes of a draft are listed under it with what each did and when, without a number, and the person can look at one and continue from it. The playbook starts from a copy, so a saved analysis never changes because a playbook was made from it, and nothing inside a playbook can be saved to the Library or become a report.

## Scope

In:
- Folder tabs: four, then "N more" with its list, then "+"; a fixed panel that scrolls inside
- The label "Playbook studio" in the top bar; the views Analyses, Details, Source; Try it and the strip of pieces are gone
- One version number; the list of the draft's changes; continuing from an earlier change
- The playbook starts from a copy of the analysis
- Save to Library and Create report refused by the service for an analysis inside a playbook (closes #602)
- The boards and briefs corrected to these decisions

Out:
- The Details fields written by the Assistant, and the name: `playbook-auto-name-and-details`
- Publish asking instead of refusing: `playbook-publish-asks`
- The Assistant opening a tab or asking where an answer goes: `playbook-studio-topic-tabs`
- Editing an installed playbook from Playbooks, and copying a Helios one: `playbook-edit-installed`, `playbook-copy-native`. A copy is a new playbook that starts at its own 1.0.0 (owner, 2026-12-15)
- The mark of what a version added (`analysis-new-mark`), the loader (`loader-always-centred`), the conversation beside it (`conversation-look`, `conversation-turn-summary`)
- What a person made from an installed playbook: it keeps the version it was made with, as today

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Does the studio count its own versions ("Version 3") beside the published one (1.0.0)? | No. One number, the one people install: "Version 1.0.0 · draft", "Version 1.0.0" once published, "Version 1.1.0 · draft" when it is changed again. The draft's changes are listed under it with what they did and when, without a number; any can be opened, and asking for a change from there continues from it | Owner, 2026-12-15: what is published is what people install, and a private counter beside it confuses. The list exists only so that a change can be undone |
| 2 | Picking an analysis under "3 more" | It takes the fourth tab; the one that was there goes into the list; "3 more" stays. Only the view changes, never the order of the playbook. A new analysis that is the fifth or later opens the same way | Owner, 2026-12-15: no squeezing of many tabs |
| 3 | A saved analysis from which a playbook is made | It stays as it was. The playbook starts from a copy | Derived from the owner's rule of 2026-12-15 that saved work has its own versions and is not affected; said to the owner, who approved the plan that carries it |

### Settled by logic

1. "+" takes the person to the composer to ask for another analysis, as the Add of the strip does today (Playbooks brief, point 32); it sends nothing by itself. Tooltip "Ask for another analysis".
2. Details shows what About shows today until `playbook-auto-name-and-details`.
3. One request is one change of the draft, even when it touches two analyses.
4. Saving to the Library and creating a report are refused by the service for an analysis inside a playbook, whoever asks; never by a sentence in a skill (issue #602).
5. A playbook with no analysis shows today's introduction, without the strip; the "+" tab is there.
6. An analysis that no longer runs carries a warning icon on its tab and keeps today's notice in the panel. Publish stays off for it until `playbook-publish-asks`.
7. Removing an analysis is asked for, as today; when it was open, its neighbour opens.
8. The version line follows the board's order (version, what it did, when, then "Preview with <Organization> data"), not the feature brief's.
9. While an earlier change is open the panel is read-only, there is "Back to the draft" and no Publish. An earlier published version keeps "Publish this version" and "Back to version X", as built.
10. The choices of an analysis stay part of the page the Assistant writes (pending row 259); this feature adds no row of its own.
11. The line under the composer before the first publish: "You are changing a playbook. People get your changes when you publish. Nothing here is saved to your Library." A published playbook with changes keeps today's line.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design` | Boards P5 to P13 and the kept version boards say "Version 3"; briefs; pending rows | `.agents/skills/refine-canvas/SKILL.md`, `docs/design/mockups/conversation-first/gen/` |
| `packages/ui` | Folder tabs, the studio label, the version line of a draft; the strip is retired | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` |
| `apps/web` | The studio | `apps/web/src/pages/conversation/PlaybookPanel.tsx` and its neighbours |
| `services/titration` | Changes of a draft, continuing from one, the copy, the refusals | `.agents/skills/backend/SKILL.md`, `services/titration/README.md`, ADR 0038 |
| `services/mcp`, `services/assistant` | The tool that continues from a change; refusals as tool results; the turn's context | `services/mcp/README.md`, `services/assistant/README.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-boards-and-brief` | The design sources say what was decided | 2 |
| `02-tabs` | The studio with tabs | 5 |
| `03-one-version` | One number, and the draft's changes under it | 3 |
| `04-nothing-for-the-library` | A saved analysis is never touched, and nothing inside a playbook is saved or reported | 2 |

## Design gaps recorded

Rows 344 to 346 of `docs/design/05-pending.md` (340 to 343 are taken by two open branches), in the first commit of `feat/playbook-studio-tabs`.

## Notes for the run

- `pb.py` in this folder makes and removes the test data of every validation through the public routes. It was written with the feature and has not run against a stack: run `pb.py probe new`, `pb.py probe show` and `pb.py probe clean` once before launching validators, and fix it there if a route moved.
- `report-studio-page` (in progress) needs the same studio label in the top bar, and `library-analyses-by-playbook` the same folder tab. Whichever reaches `main` first owns the component; the other uses it.
- The canvas publish of the folded boards is done by the orchestrator after epic 01 is committed.

## Open questions

None. The briefing does not end with open questions.
