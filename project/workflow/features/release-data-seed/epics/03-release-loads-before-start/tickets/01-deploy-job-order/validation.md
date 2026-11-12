# Validation 01 · The deploy job seeds before the app starts

Feature: `release-data-seed` · Epic: `03-release-loads-before-start` · Ticket: `01-deploy-job-order`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in Git Bash from the worktree `/home/andres/Helios/titration/.claude/worktrees/release-data-seed`. No server needed.

```sh
node -e "const y=require('yaml');const w=y.parse(require('node:fs').readFileSync('.github/workflows/release.yml','utf8'));const s=w.jobs.deploy.steps.find(s=>s.name==='Deploy the Compose stack');require('node:fs').writeFileSync('/tmp/deploy-step.sh',s.run);console.log(w.jobs.deploy['timeout-minutes'])"
```

Ready when: the command prints `180` and `/tmp/deploy-step.sh` exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `bash -n /tmp/deploy-step.sh; echo "rc=$?"` | Prints `rc=0` |
| 2 | `grep -n "down -v --remove-orphans\|up -d --wait postgres hfs\|run --rm seed\|--profile assistant up -d --wait --remove-orphans\|curl -sf http://127.0.0.1:\$WEB_PORT/health" /tmp/deploy-step.sh` | Exactly five lines, whose line numbers increase, in this order of content: `down -v`, `up -d --wait postgres hfs`, `run --rm seed`, `--profile assistant up -d --wait`, `curl -sf` |
| 3 | `grep -n "down -v" /tmp/deploy-step.sh` | One line containing `--profile seed --profile assistant down -v --remove-orphans` |
| 4 | `grep -n -B3 "run --rm seed" /tmp/deploy-step.sh \| grep -c 'FRESH_DEPLOY'` | At least `1` |
| 5 | `grep -n -i "skipp\|kept" /tmp/deploy-step.sh \| wc -l` | At least `1` |
| 6 | `awk '/run --rm seed/{f=1} f&&/logs --tail 40 hfs/{print "logs"} f&&/exit 1/{print "exit"; exit}' /tmp/deploy-step.sh` | Prints `logs` then `exit` |
| 7 | `grep -n -i "sample\|SEED_SAMPLES" .github/workflows/release.yml; echo "rc=$?"` | No matching lines; prints `rc=1` |
| 8 | `grep -n "TPAD" .github/workflows/release.yml \| wc -l` | At least `1` |
| 9 | `rm -rf /tmp/bundle-check && mkdir -p /tmp/bundle-check && tar -czf /tmp/bundle-check/titration-compose-test.tar.gz -C infra compose && tar -tzvf /tmp/bundle-check/titration-compose-test.tar.gz \| grep "compose/seed/"` | Two or more lines, including `compose/seed/load.sh` with `x` in its mode and `compose/seed/views.json` |
| 10 | `for f in .github/workflows/*.yml; do node -e "require('yaml').parse(require('node:fs').readFileSync(process.argv[1],'utf8'))" "$f" \|\| echo "BAD $f"; done; echo done` | Prints only `done` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -f /tmp/deploy-step.sh; rm -rf /tmp/bundle-check
```
