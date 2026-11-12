# Validation 03 · Shell canvas v15

Feature: `plan-feedback` · Epic: `01-rules-and-design` · Ticket: `03-shell-canvas-v15`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd /home/andres/Helios/titration/.claude/worktrees/plan-feedback
python -I docs/design/mockups/shell/build_shell.py "$TEMP/plan-feedback-shell"
```

Ready when: the generator prints `written [...]`.

## Preconditions

- Python 3 available as `python`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python -I docs/design/mockups/check_dc.py "$TEMP/plan-feedback-shell"` | Every line ends with `OK`; exit 0 |
| 2 | `diff -r "$TEMP/plan-feedback-shell/project" docs/design/mockups/shell -x build_shell.py -x __pycache__ -x Notifications.dc.html` | No output |
| 3 | `grep -c 'class="spinner"' docs/design/mockups/shell/Assistant-Trace.dc.html` | `1` |
| 4 | `grep -o "Worked for [^<]*" docs/design/mockups/shell/Assistant-Trace.dc.html` | `Worked for 4 s · 2 steps` |
| 5 | `grep -c 'aria-expanded="true"' docs/design/mockups/shell/Assistant-Trace.dc.html; grep -c ">Open<" docs/design/mockups/shell/Assistant-Trace.dc.html` | `1` and ≥ `1` |
| 6 | `python -c "import json;c=json.load(open('docs/design/mockups/shell/canvas.json',encoding='utf-8'));print('Assistant-Trace.dc.html' in c['boards'], c['pages'])"` | `True []` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -rf "$TEMP/plan-feedback-shell"
```
