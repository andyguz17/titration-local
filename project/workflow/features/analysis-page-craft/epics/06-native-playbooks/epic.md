# Epic 06 · The native playbooks at the level of TPAD

Feature: `analysis-page-craft` · Status: see `state.json`

## Goal

The five plain native playbooks have composed pages of their own drawing, and the chart parts are gone from the page kit.

## Why this is one testable unit

A person installs each playbook, asks its question and looks at the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-page-craft up
```

Open: http://localhost:5774. Ready when: the Start page of Titration shows and a new Conversation can be opened.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · Each playbook's page

- Given: the stack is up
- When: you install "Lab reports by status" from Playbooks and ask one of its questions; repeat for the other four
- Then: each analysis shows a composed page with drawing of its own, hover on its drawings and an entry animation; every number it showed before is there

### S2 · The kit has no charts

- Given: the worktree
- When: you run `grep -c -E 'LineChart|chartKinds' packages/ui/schemas/page-scope.v1.json`
- Then: `0`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-lab-reports-by-status` | L | `05-free-pages/01-frame-allows-page-styles` | The page of "Lab reports by status" drawn freely |
| `02-laboratory-turnaround-time` | L | `05-free-pages/01-frame-allows-page-styles` | The page of "Laboratory turnaround time" drawn freely |
| `03-repeat-testing-during-a-stay` | L | `05-free-pages/01-frame-allows-page-styles` | The page of "Repeat testing during a stay" drawn freely |
| `04-send-out-testing` | L | `05-free-pages/01-frame-allows-page-styles` | The page of "Send-out testing" drawn freely |
| `05-specimen-rejection` | L | `05-free-pages/01-frame-allows-page-styles` | The page of "Specimen rejection" drawn freely |
| `06-kit-without-charts` | M | `06-native-playbooks/01-lab-reports-by-status`, `06-native-playbooks/02-laboratory-turnaround-time`, `06-native-playbooks/03-repeat-testing-during-a-stay`, `06-native-playbooks/04-send-out-testing`, `06-native-playbooks/05-specimen-rejection`, `05-free-pages/03-page-guidance` | The chart parts leave the page kit |
