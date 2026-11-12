# Validation 02 · Shell canvas v16: the Question in a simple turn

Feature: `conversation-order-and-scroll` · Epic: `01-design-folded` · Ticket: `02-shell-canvas-v16`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd /home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll
mkdir -p /tmp/coas-shell/project && cp docs/design/mockups/shell/canvas.json docs/design/mockups/shell/Notifications.dc.html /tmp/coas-shell/project/
mkdir -p /tmp/coas-analysis2/project && cp docs/design/mockups/analysis/canvas.json /tmp/coas-analysis2/project/
python3 -I docs/design/mockups/shell/build_shell.py /tmp/coas-shell
python3 -I docs/design/mockups/analysis/build_analysis.py /tmp/coas-analysis2
```

Ready when: both generators print `written [...]`.

## Preconditions

- Python 3 available as `python3`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py /tmp/coas-shell` | Every artboard line ends with `OK`; 20 artboards listed (`Notifications.dc.html` is the hand-written board seeded in Setup); exit 0 |
| 2 | `diff -r /tmp/coas-shell/project docs/design/mockups/shell -x build_shell.py -x __pycache__` | No output |
| 3 | `diff -r /tmp/coas-analysis2/project docs/design/mockups/analysis -x build_analysis.py -x __pycache__` | No output |
| 4 | `grep -o "Count them as one\|Stopped · not answered\|Worked for 9 s · 3 steps\|Worked for 4 s · 1 step" docs/design/mockups/shell/Assistant-Question.dc.html \| sort -u` | The four texts, one line each |
| 5 | `grep -c "tn-proposal" docs/design/mockups/shell/Assistant-Question.dc.html` | `0` |
| 6 | `python3 -I -c "import json;c=json.load(open('docs/design/mockups/shell/canvas.json',encoding='utf-8'));print(len(c['boards']),c['pages'],'Assistant-Question.dc.html' in c['boards'])"` | `20 [] True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -rf /tmp/coas-shell /tmp/coas-analysis2
```
