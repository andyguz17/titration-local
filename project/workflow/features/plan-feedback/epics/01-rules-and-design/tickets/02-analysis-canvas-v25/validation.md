# Validation 02 · Analysis canvas v25

Feature: `plan-feedback` · Epic: `01-rules-and-design` · Ticket: `02-analysis-canvas-v25`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd /home/andres/Helios/titration/.claude/worktrees/plan-feedback
python -I docs/design/mockups/analysis/build_analysis.py "$TEMP/plan-feedback-analysis"
```

Ready when: the generator prints `written [...]`.

## Preconditions

- Python 3 available as `python`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python -I docs/design/mockups/check_dc.py "$TEMP/plan-feedback-analysis"` | Every line ends with `OK`; 28 artboards listed; exit 0 |
| 2 | `diff -r "$TEMP/plan-feedback-analysis/project" docs/design/mockups/analysis -x build_analysis.py -x __pycache__` | No output |
| 3 | `grep -l "Approve plan" docs/design/mockups/analysis/Create-Blank.dc.html docs/design/mockups/analysis/Plan-Asking.dc.html` | Only `Create-Blank.dc.html` is listed |
| 4 | `grep -c "Edit plan\|>Pause<\|Answer in the chat\|Question in the chat\|Delegated task" docs/design/mockups/analysis/Create-Blank.dc.html docs/design/mockups/analysis/Workbook-Task.dc.html docs/design/mockups/analysis/Plan-*.dc.html` | `0` for every file |
| 5 | `grep -c 'class="spinner"' docs/design/mockups/analysis/Workbook-Task.dc.html docs/design/mockups/analysis/Plan-Asking.dc.html docs/design/mockups/analysis/Plan-Done.dc.html` | `Workbook-Task` ≥ 2 (step and page), `Plan-Asking` 0, `Plan-Done` 0 |
| 6 | `grep -o "Worked for [^<]*" docs/design/mockups/analysis/Plan-Done.dc.html docs/design/mockups/analysis/Plan-Stopped.dc.html` | `Worked for 2 min 40 s · 5 steps` and `Worked for 58 s · 2 steps` |
| 7 | `python -c "import json;c=json.load(open('docs/design/mockups/analysis/canvas.json',encoding='utf-8'));print(len(c['boards']),c['pages'],[n['text'] for n in c['notes'].values() if 'Plan' in n['text']])"` | `28 [] ['The Plan while it runs', 'The Plan at its end']` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -rf "$TEMP/plan-feedback-analysis"
```
