# Validation 01 · The committed views Bundle

Feature: `release-data-seed` · Epic: `02-hfs-seed-script` · Ticket: `01-views-bundle-file`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree `/home/andres/Helios/titration/.claude/worktrees/release-data-seed`. No server needed.

```sh
git status --short infra/compose/seed/views.json
```

Ready when: the command prints nothing (the file is clean) or the file is listed as new (`??` or `A`); either is fine.

## Preconditions

- `infra/compose/seed/views.json` exists.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/fhir-load test --reporter=verbose` | Exit code 0; the output lists a test whose name mentions the seed views file (words like `seed`, `views.json` or `committed`) |
| 2 | `node -e "const b=JSON.parse(require('node:fs').readFileSync('infra/compose/seed/views.json','utf8'));console.log(b.resourceType,b.type,b.entry.length,b.entry.filter(e=>e.resource.resourceType==='ViewDefinition').length,b.entry.filter(e=>e.resource.resourceType==='Library').length,b.entry.every(e=>e.request.method==='PUT'))"` | Prints `Bundle transaction 7 6 1 true` |
| 3 | `tail -c 1 infra/compose/seed/views.json \| od -c \| head -1` | Shows `\n` (the file ends with a newline) |
| 4 | `cp infra/compose/seed/views.json /tmp/views.backup.json && sed -i '0,/"name": "encounters"/s//"name": "encounterz"/' infra/compose/seed/views.json && grep -c encounterz infra/compose/seed/views.json` | Prints `1` |
| 5 | `pnpm --filter @titration/fhir-load test; echo "rc=$?"` | Prints `rc=1`; the failure message contains `infra/compose/seed/views.json` and `pnpm --filter @titration/fhir-load views` |
| 6 | `pnpm --filter @titration/fhir-load views ../../infra/compose/seed/views.json && cmp infra/compose/seed/views.json /tmp/views.backup.json && echo same` | Prints `same` |
| 7 | `pnpm --filter @titration/fhir-load test; echo "rc=$?"` | Prints `rc=0` |
| 8 | `rm -rf ./tmp-fhir-load-out && pnpm --filter @titration/fhir-load generate --out ./tmp-fhir-load-out && node -e "const a=JSON.stringify(JSON.parse(require('node:fs').readFileSync('./tmp-fhir-load-out/01-views.json','utf8')));const b=JSON.stringify(JSON.parse(require('node:fs').readFileSync('infra/compose/seed/views.json','utf8')));console.log(a===b)"` | Prints `true` |
| 9 | `pnpm --filter @titration/fhir-load check; echo "rc=$?"` | Prints `rc=0` |
| 10 | `grep -n "views" packages/fhir-load/README.md \| grep -c -i "seed\|infra/compose"` | At least `1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
cp /tmp/views.backup.json infra/compose/seed/views.json; rm -f /tmp/views.backup.json; rm -rf ./tmp-fhir-load-out
```
