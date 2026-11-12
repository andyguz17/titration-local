# Validation 01 · Analysis canvas v26: the stand-alone Question

Feature: `conversation-order-and-scroll` · Epic: `01-design-folded` · Ticket: `01-analysis-canvas-v26`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd /home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll
mkdir -p /tmp/coas-analysis/project && cp docs/design/mockups/analysis/canvas.json /tmp/coas-analysis/project/
python3 -I docs/design/mockups/analysis/build_analysis.py /tmp/coas-analysis
```

Ready when: the generator prints `written [...]`.

## Preconditions

- Python 3 available as `python3`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py /tmp/coas-analysis` | Every artboard line ends with `OK`; 31 artboards listed; exit 0 |
| 2 | `diff -r /tmp/coas-analysis/project docs/design/mockups/analysis -x build_analysis.py -x __pycache__` | No output |
| 3 | `grep -c "Waiting for your answer" docs/design/mockups/analysis/Question-Waiting.dc.html` | `2` |
| 4 | `grep -o "<strong>Question</strong>\|Group by ordering unit\|Go ahead without service line" docs/design/mockups/analysis/Question-Waiting.dc.html \| sort -u \| wc -l` | `3` |
| 5 | `grep -c 'class="spinner"' docs/design/mockups/analysis/Question-Waiting.dc.html` | `0` |
| 6 | `grep -o "Worked for 21 s · 5 steps\|Approve plan" docs/design/mockups/analysis/Question-Answered.dc.html \| sort -u` | Both texts, one line each |
| 7 | `grep -c '<div class="tn-proposal\( [^"]*\)\?"' docs/design/mockups/analysis/Question-Answered.dc.html docs/design/mockups/analysis/Question-Answered-Running.dc.html` | `1` for each file (the frame itself; `__head`, `__preview`, `__foot` do not count) |
| 8 | `grep -c "<strong>Question</strong>" docs/design/mockups/analysis/Question-Answered.dc.html docs/design/mockups/analysis/Question-Answered-Running.dc.html` | `0` for each file |
| 9 | `grep -o "1 of 5 done\|Block author · matching" docs/design/mockups/analysis/Question-Answered-Running.dc.html \| sort -u` | Both texts |
| 10 | `python3 -I -c "s=open('docs/design/mockups/analysis/Question-Answered-Running.dc.html',encoding='utf-8').read(); t=s[s.index('Block author · matching'):s.index('</div>\n      </div>', s.index('Block author · matching'))]; print(any(c in t for c in ['class=\"as-a\"','class=\"as-q\"','class=\"ts','tn-proposal']))"` | `False` |
| 11 | `python3 -I -c "import json;c=json.load(open('docs/design/mockups/analysis/canvas.json',encoding='utf-8'));print(len(c['boards']),c['pages'],[n['text'] for n in c['notes'].values() if 'Question' in n['text']])"` | `31 [] ['A stand-alone Question before the Plan']` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -rf /tmp/coas-analysis
```
