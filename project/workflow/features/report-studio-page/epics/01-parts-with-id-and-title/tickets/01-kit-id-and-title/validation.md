# Validation 01 · The kit requires an id and a title

Feature: `report-studio-page` · Epic: `01-parts-with-id-and-title` · Ticket: `01-kit-id-and-title`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/report-studio-page.
```

Ready when: `ls packages/ui/schemas/page-scope.v1.json` prints the path.

## Preconditions

- Every command runs in `/home/andres/Helios/titration/.claude/worktrees/report-studio-page` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.
- Save this as `/tmp/valrsp11-pages.py`. For each page source given, it reads the opening tag of every `Sentence`, `StatRow`, `DataTable` and `Part` and prints one line per page: the number of those tags, how many lack `id=`, how many lack `title=`, how many ids are repeated.

```python
import re, sys
for path in sys.argv[1:]:
    text = open(path, encoding="utf-8").read()
    tags, ids = [], []
    for match in re.finditer(r"<(Sentence|StatRow|DataTable|Part)\b", text):
        depth, end = 0, match.end()
        while end < len(text) and not (depth == 0 and text[end] == ">"):
            depth += {"{": 1, "}": -1}.get(text[end], 0)
            end += 1
        tag = text[match.start():end]
        tags.append(tag)
        ids += re.findall(r"\bid=\"([^\"]+)\"", tag)
    no_id = sum(1 for tag in tags if not re.search(r"\bid=", tag))
    no_title = sum(1 for tag in tags if not re.search(r"\btitle=", tag))
    print(path, "parts", len(tags), "no-id", no_id, "no-title", no_title, "repeated", len(ids) - len(set(ids)))
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I -c "import json; d=json.load(open('packages/ui/schemas/page-scope.v1.json')); e={x['name']:{p['name']:p['required'] for p in x['props']} for m in d['modules'] for x in m['exports']}; print([(n, e[n].get('id'), e[n].get('title')) for n in ('Sentence','StatRow','DataTable','Part')])"` | `[('Sentence', True, True), ('StatRow', True, True), ('DataTable', True, True), ('Part', True, True)]` |
| 2 | `python3 -I /tmp/valrsp11-pages.py services/titration/playbooks/*/analyses/*/page.jsx .agents/skills/playbook-authoring/template/analyses/example-analysis/page.jsx` | Seven lines, one per page (six playbooks and the template); every line ends `no-id 0 no-title 0 repeated 0`; each of the six playbook lines has `parts` 1 or more |
| 3 | `pnpm --filter @helios/ui check; echo "exit $?"` | The last line is `exit 0` |
| 4 | `pnpm --filter @helios/ui test; echo "exit $?"` | The last line is `exit 0` and the summary reports no failed test |
| 5 | `pnpm --filter @titration/web test; echo "exit $?"` | The last line is `exit 0` and the summary reports no failed test |
| 6 | `pnpm --filter @titration/assistant test; echo "exit $?"` | The last line is `exit 0` and the summary reports no failed test |
| 7 | `grep -c 'only when the page needs one' services/assistant/.agent/skills/product/analysis-page/SKILL.md` | `0` |
| 8 | `grep -n -e 'page. . .Sentence. ' -e 'page. . .StatRow. ' -e 'page. . .DataTable. ' -e 'page. . .Part. ' services/assistant/.agent/skills/product/analysis-page/SKILL.md` | Four table rows, one per component (`Sentence`, `StatRow`, `DataTable`, `Part`); each row lists `id` and `title` marked as required (with the `*` the table uses for a required prop) |
| 9 | `grep -ci 'one `Part`' services/assistant/.agent/skills/product/analysis-page/SKILL.md` | 1 or more (the skill says a chart is one `Part`) |
| 10 | `grep -ni -e 'no longer' -e 'used to' -e 'previously' -e 'formerly' -e 'anymore' -e 'now requires' services/assistant/.agent/skills/product/analysis-page/SKILL.md services/assistant/.agent/skills/product/page-craft/SKILL.md` | No printed line speaks of an `id`, a `title`, a `Part`, a `Sentence`, a `StatRow` or a `DataTable` (a line about something else, such as a calculation that is no longer used, is fine) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (nothing is running).

```sh
rm -f /tmp/valrsp11-pages.py
```
