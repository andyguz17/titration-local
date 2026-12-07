# Validation 01 · The decision record for playbooks

Feature: `playbook-install-and-use` · Epic: `01-decision-and-authoring` · Ticket: `01-adr`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

No server is needed. Run in `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use`.

Ready when: `ls docs/decisions/0000-template.md` prints the path.

Shell preamble for every command below (typed once per shell, from the worktree):

```sh
ADR=$(ls docs/decisions/*-playbooks-as-files-in-titration.md); N=$(basename "$ADR" | cut -c1-4); echo "$ADR $N"
```

## Preconditions

- None. Every step only reads files under `docs/`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls docs/decisions/*-playbooks-as-files-in-titration.md \| wc -l` | `1` |
| 2 | `ls docs/decisions \| grep -c "^$N-"` | `1` (no other record carries the same number) |
| 3 | `head -4 "$ADR"` | Line 1 starts with `# ` followed by the same four digits as `$N` and ` · `; the lines `**Status:** Proposed` and `**Date:** 2026-11-26` are present |
| 4 | `grep -n '^## ' "$ADR"` | Includes, in this order, `## Context`, `## Decision`, `## Alternatives considered`, `## Consequences` |
| 5 | `grep -c 'services/titration/playbooks/' "$ADR"; grep -c 'playbooks-samples' "$ADR"; grep -c 'Playbooks:SamplesPath' "$ADR"` | Three numbers, each `1` or more |
| 6 | `grep -c 'DataRequirement' "$ADR"; grep -c 'mustSupport' "$ADR"; grep -c 'dateFilter' "$ADR"` | Three numbers, each `1` or more |
| 7 | `grep -c 'installed_playbooks' "$ADR"; grep -c 'origin_version' "$ADR"; grep -c 'titration_read_playbook' "$ADR"; grep -ci 'turn context' "$ADR"` | Four numbers, each `1` or more |
| 8 | Read the Decision section of `$ADR` | It says, in plain sentences: the released catalog holds no playbook; Install is refused until every requirement is met and also when the data cannot be checked; the views are made at Install and Remove leaves them; an identical existing view is reused and a different view under the same name fails the install; reports are not part of a playbook until `report-artifact`; the system prompt stays identical |
| 9 | `grep -n '^| *| *Native *| *Organization-made *|' "$ADR"` then read the table under that line | One header line; the table has exactly five rows whose first cells are `Where it lives`, `Who sees it`, `How it is made`, `How it changes`, `What a deploy does to it`, in this order, and no cell is empty |
| 10 | Read `$ADR` for the places where the owner overrode the council | Four are named with the council's position beside each: views at Install against at use; the strict requirement gate; requirements as `DataRequirement` checked by titration against the data shape; no playbook shipped |
| 11 | `grep -c '0020' "$ADR"; grep -c '0035' "$ADR"; grep -c '0037' "$ADR"; grep -c 'HeliosSoftware/titration/issues/463' "$ADR"; grep -c 'HeliosSoftware/hfs/issues/3014' "$ADR"; grep -ci 'tracking' "$ADR"` | Six numbers, each `1` or more |
| 12 | `grep -n "2026-11-26" docs/decisions/0020-assistant-skills-agents-and-client-tools.md docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md docs/decisions/0037-views-made-by-the-assistant.md \| grep -c "$N"` | `3` or more, with one line or more from each of the three files; the line in 0020 says the turn context names the installed playbooks |
| 13 | `grep -c "(\(\./\)\?$N-playbooks-as-files-in-titration.md)" docs/decisions/README.md; grep -c "^2026-11-26: ADR $N " docs/decisions/README.md` | Two numbers, each `1` or more |
| 14 | `grep -ci 'content hash' "$ADR"; grep -ci 'reopen' "$ADR"` | Two numbers, each `1` or more |
| 15 | `grep -ciw -e chat -e chats -e tenant -e tenants "$ADR"; grep -c '\.claude/' "$ADR"` | `0` and `0` |
| 16 | `python3 -I -c "import re,os,sys; p=sys.argv[1]; d=os.path.dirname(p); t=open(p,encoding='utf-8').read(); bad=[l for l in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', t) if not l.startswith('http') and not os.path.exists(os.path.join(d,l))]; print(bad)" "$ADR"` | `[]` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
