# Validation 02 · The playbook format, the template and the authoring skill

Feature: `playbook-install-and-use` · Epic: `01-decision-and-authoring` · Ticket: `02-format-template-and-skill`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

No server is needed. Run in `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use`.

Ready when: `ls .agents/skills/README.md` prints the path.

Shell preamble for every command below (typed once per shell, from the worktree):

```sh
S=.agents/skills/playbook-authoring; TPL=$S/template; R=services/titration/playbooks/README.md
```

The files read under `services/` are `services/titration/playbooks/README.md` and the listing of its folder only: both are documents, not source code.

## Preconditions

- None. Every step only reads files.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `find services/titration/playbooks -mindepth 1 \| sort` | Exactly one line: `services/titration/playbooks/README.md` |
| 2 | `grep -c 'playbooks-samples' $R; grep -c 'Playbooks:SamplesPath' $R; grep -c 'playbook-authoring' $R; grep -ci 'version' $R; grep -c 'docs/decisions/' $R` | Five numbers, each `1` or more |
| 3 | Read `$R` | It says the folder holds native playbooks, one folder each, shipped with every release; that none ships yet; that samples are loaded only on the local stack and in tests and are in no release; and that a change to any file of a playbook needs a higher version |
| 4 | `head -5 $S/SKILL.md; wc -l < $S/SKILL.md` | Line 1 is `---`; a line `name: playbook-authoring`; a line starting `description: `; the count is `155` or less |
| 5 | `grep -c '^[0-9][0-9]*\. ' $S/SKILL.md` | `5` or more (a numbered procedure) |
| 6 | `for w in playbook.json guide.md working-notes.md requirements.json page.jsx calculations.json 'calculations/' 'views/' whenToUse madeBy guide.summary; do printf '%s %s\n' "$w" "$(grep -c -- "$w" $S/SKILL.md)"; done` | Eleven lines; every number is `1` or more |
| 7 | `for w in DataRequirement searchParam mustSupport codeFilter dateFilter neededFor label snake_case kebab; do printf '%s %s\n' "$w" "$(grep -c -- "$w" $S/SKILL.md)"; done` | Nine lines; every number is `1` or more |
| 8 | Read `$S/SKILL.md` | It says, each plainly: copy the template to `services/titration/playbooks/<id>/`; the folder name equals `id`; a playbook is never shipped without requirements; a view's name starts with the playbook id in snake_case; a change to a shipped playbook bumps `version`; `dateFilter` never blocks an install; what CI checks, naming `pnpm --filter @titration/titration test`; the product words to use (Assistant, Conversation, Organization) |
| 9 | `(cd $TPL && find . -type f \| sort)` | Exactly these eight lines: `./analyses/example-analysis/calculations.json`, `./analyses/example-analysis/calculations/example_count.sql`, `./analyses/example-analysis/page.jsx`, `./guide.md`, `./playbook.json`, `./requirements.json`, `./views/your_playbook_id_example.json`, `./working-notes.md` |
| 10 | `for f in playbook.json requirements.json analyses/example-analysis/calculations.json views/your_playbook_id_example.json; do python3 -I -m json.tool $TPL/$f > /dev/null && echo "ok $f"; done` | Four lines, each starting `ok ` |
| 11 | `python3 -I -c "import json,sys; p=json.load(open(sys.argv[1])); print(sorted(p)); print(p['id'], p['version'], [a['name'] for a in p['analyses']], sorted(p['analyses'][0]), sorted(p['guide']), type(p['questions']).__name__, len(p['questions'])>0)" $TPL/playbook.json` | Line 1: `['analyses', 'guide', 'id', 'madeBy', 'name', 'questions', 'summary', 'topic', 'version', 'whenToUse']`. Line 2: `your-playbook-id 1.0.0 ['example-analysis'] ['name', 'summary', 'title'] ['summary'] list True` |
| 12 | `python3 -I -c "import json,sys; r=json.load(open(sys.argv[1])); d=r[0]['dataRequirement']; print(len(r), sorted(r[0]), 'type' in d, len(d['mustSupport'])>0, sorted(d['codeFilter'][0]))" $TPL/requirements.json` | `1 ['dataRequirement', 'label', 'neededFor'] True True ['code', 'searchParam']` |
| 13 | `python3 -I -c "import json,sys; v=json.load(open(sys.argv[1])); print(v['resourceType'], v['name'], 'resource' in v, 'select' in v)" $TPL/views/your_playbook_id_example.json` | `ViewDefinition your_playbook_id_example True True` |
| 14 | `python3 -I -c "import json,sys; c=json.load(open(sys.argv[1])); print(len(c), sorted(c[0]), c[0]['name'], c[0]['language'])" $TPL/analyses/example-analysis/calculations.json` | `1 ['language', 'name', 'parameters', 'reads'] example_count sql` |
| 15 | `grep -c 'export default function Page' $TPL/analyses/example-analysis/page.jsx; grep -c 'example_count' $TPL/analyses/example-analysis/page.jsx; grep -c 'useCalculation' $TPL/analyses/example-analysis/page.jsx; grep 'from "' $TPL/analyses/example-analysis/page.jsx` | `1`, then two numbers of `1` or more; every `from` line names `"@helios/ui/page"` or `"react"` |
| 16 | `grep -cE -e 'while *\(' -e 'for *\(' -e 'async ' -e 'await ' -e 'Promise' -e 'setInterval' $TPL/analyses/example-analysis/page.jsx` | `0` |
| 17 | `grep -ci '^ *select' $TPL/analyses/example-analysis/calculations/example_count.sql; grep -c 'your_playbook_id_example' $TPL/analyses/example-analysis/calculations/example_count.sql` | Two numbers, each `1` or more |
| 18 | Read `$TPL/guide.md` and `$TPL/working-notes.md` | Each has one heading or more and placeholder sentences; the Guide says it is what the Assistant reads to answer with the playbook; the working notes say they are the author's record |
| 19 | `grep -c 'playbook-authoring/' .agents/skills/README.md; grep -c 'playbook-authoring' AGENTS.md` | Two numbers, each `1` or more |
| 20 | `grep -rciw -e chat -e chats -e tenant -e tenants -e mapping -e sync $TPL $R \| grep -vc ':0$'` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
