# Epic 01 · Rules and design sources

Feature: `plan-feedback` · Status: see `state.json`

## Goal

The repository says how a product decision taken during delivery is recorded (a proposal canvas, the original canvas as the current version with a changelog entry, the brief's Decision log) instead of sending it to the pending list, and the official canvases show the Plan card and the trace line as decided on 2026-11-03: the Analysis canvas v25 and the Shell canvas v15, with their sources, briefs and registry in the repo. Pending rows 115, 123 and 124 close.

## Why this is one testable unit

Everything is readable without code: the rule text in `AGENTS.md`, the artboards on the two canvases and the matching `.dc.html` sources, the Decision log rows and the registry versions. The analyst does this epic in the planning session because publishing to a canvas needs the Artifact tool, which implementers do not have; its tickets are marked done with their commits.

## Start

```sh
git -C /home/andres/Helios/titration/.claude/worktrees/plan-feedback log --oneline origin/main..HEAD
python -I docs/design/mockups/check_dc.py <scratch root of the Analysis generator>
```

Open: https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6 (Analysis) and https://claude.ai/artifact/EdkVcxc2YNkMpsRNzzQBdQ (Shell). Ready when: the Analysis canvas shows the row "The Plan while it runs" and the Shell canvas the artboard "Assistant-Trace".

## Scenarios

### S1 · The rules

- Given: `AGENTS.md` on `feat/plan-feedback`
- When: the person reads rules 4 and 10 and the `ui` and `refine-canvas` skills
- Then: rule 10 says an undesigned state is decided with the product owner on a proposal canvas, folded into the original canvas and the brief, and only then built, with a pending row only when the decision is deferred; rule 4 says a canvas shows its current version and `03-artifacts.md` records what each version changed; the `ui` skill's procedure step 1 and the `refine-canvas` skill say the same

### S2 · The Analysis canvas

- Given: https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6
- When: the person opens it
- Then: `Create-Blank` shows the Plan card with "Name: Send-out results after discharge", five steps with their kind, "Nothing changes until you approve." and Reject / Approve plan, no Edit plan; `Workbook-Task` shows the approved card with step 1 done (check and result line), step 2 with a spinner, "Plan approved 13:02 · 1 of 5 done", one italic line under the card and Stop in the composer; a row "The Plan while it runs" holds `Plan-Trace-Open` (the trace opened, grouped by step), `Plan-Asking` (triangle, inline question, "waiting for your answer", no spinner), `Plan-Done` (five checks, "Worked for 2 min 40 s · 5 steps", the closing answer) and `Plan-Stopped` ("Stopped after step 2 of 5 · stopped", Continue); nowhere reads "chat", "Pause" or "Edit plan"

### S3 · The Shell canvas

- Given: https://claude.ai/artifact/EdkVcxc2YNkMpsRNzzQBdQ
- When: the person opens the row "The Assistant while it works"
- Then: `Assistant-Trace` shows an ordinary turn that used tools: on the left the turn running with the spinner and the last tool line under the question; on the right the same turn answered with "Worked for 4 s · 2 steps" opened in place, the tool lines with their durations and an Open link

### S4 · Repo and registry agree

- Given: the worktree
- When: the person runs `python -I docs/design/mockups/analysis/build_analysis.py <scratch>` and `python -I docs/design/mockups/check_dc.py <scratch>`, then `diff -r <scratch>/project docs/design/mockups/analysis --exclude=build_analysis.py`
- Then: the check prints no problem and the diff is empty; `docs/design/03-artifacts.md` says Analysis "Published v25" and Shell "Published v15" with a 2026-11-03 line on what changed; both briefs' Decision logs have a 2026-11-03 row; rows 115, 123 and 124 of `05-pending.md` read "done 2026-11-03"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-rules-amended` | S | none | Rules 4 and 10, the `ui` and `refine-canvas` skills: how a delivery decision lands; canvas versions |
| `02-analysis-canvas-v25` | M | none | The Plan card and the trace in `build_analysis.py`: `Create-Blank` and `Workbook-Task` redrawn, four artboards added, sources regenerated, canvas published |
| `03-shell-canvas-v15` | S | none | `Assistant-Trace` in `build_shell.py`, sources regenerated, canvas published |
| `04-briefs-and-registry` | S | 02, 03 | Decision logs, artboard tables, Design lines, `03-artifacts.md`, pending rows 115, 123, 124 closed |
