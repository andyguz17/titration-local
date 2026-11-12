# Validation 04 · Compose README and the config check

Feature: `ci-release-compose` · Epic: `02-compose-stack` · Ticket: `04-compose-readme-and-config-check`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. Docker with Compose v2 available (`docker compose version` prints a version).

```sh
docker compose version
```

Ready when: a version line is printed.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `wc -l < infra/compose/README.md` | a number under `120` |
| 2 | `for w in "docker load" TITRATION_VERSION DOCKER_GID "--profile sample" "--profile assistant" "down -v" 0023 0006; do grep -q -F -- "$w" infra/compose/README.md && echo "found $w" \|\| echo "MISSING $w"; done` | eight `found` lines, no `MISSING` |
| 3 | `grep -c "compose/" infra/README.md; grep -c -E "ci.yml\|ADR 0023\|0023" infra/README.md` | both numbers `1` or more |
| 4 | `grep -n "infra/" AGENTS.md \| grep -c -i compose` | `1` or more |
| 5 | `cd infra/compose && cp .env.example /tmp/unfilled.env && docker compose --env-file /tmp/unfilled.env config -q 2>&1 \| tee /tmp/cfg.err; echo "exit ${PIPESTATUS[0]}"` | a message naming a variable (for example one ending in `_PASSWORD`) and a non-zero exit |
| 6 | `v=$(grep -o -E '[A-Z_]+' /tmp/cfg.err \| grep -E '^[A-Z][A-Z_]{3,}$' \| head -1); echo "$v"; grep -c -F "$v" infra/compose/README.md` | the variable name, then `1` or more |
| 7 | `for v in $(grep -o -E '^[A-Z_]+=' infra/compose/.env.example \| tr -d =); do grep -q -F "$v" infra/compose/README.md && echo "found $v" \|\| echo "MISSING $v"; done` | every line `found`, none `MISSING` |
| 8 | `git status --short \| grep -E "^\?\? [^/]+$"; echo "exit $?"` | prints only `exit 1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -f /tmp/unfilled.env /tmp/cfg.err
```
