# Validation 01 · The repo texts describe the new CI and the release flow

Feature: `ci-minutes` · Epic: `02-docs-tell-the-truth` · Ticket: `01-repo-texts`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/ci-minutes` in Git Bash. No server is needed.

```sh
git status --short
```

Ready when: the command prints changed files without error.

## Preconditions

- `.github/workflows/ci.yml` exists: `test -f .github/workflows/ci.yml && echo ok` prints `ok`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -rn "images.yml\|services.yml\|web.yml\|packages.yml" --include=*.md --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.claude . \| grep -v "^./docs/decisions/"; echo "exit $?"` | prints only `exit 1` |
| 2 | `grep -n "Infra" RELEASING.md .agents/skills/release/SKILL.md; echo "exit $?"` | prints only `exit 1` |
| 3 | `grep -c "^## Amendment (2026-11-03)" docs/decisions/0023-ci-release-and-compose-stack.md; grep -c "amended 2026-10-29, 2026-11-03" docs/decisions/0023-ci-release-and-compose-stack.md` | prints `1` then `1` |
| 4 | `for w in verify mcp-assistant paths skipped; do grep -q "$w" docs/decisions/0023-ci-release-and-compose-stack.md && echo "found $w" \|\| echo "MISSING $w"; done` | four lines starting with `found` |
| 5 | `grep -E "^\| \[0023\]" docs/decisions/README.md \| grep -c "2026-11-03"; tail -1 docs/decisions/README.md` | prints `1`, then a line starting with `2026-11-03: ADR 0023 amended` |
| 6 | `grep -E '^\| `\.github/`' AGENTS.md \| grep -o "[a-z-]*\.yml" \| sort -u` | exactly two lines: `ci.yml` and `release.yml` |
| 7 | `for w in "gh workflow run ci.yml --ref main" "-f images=true" "verify" "mcp-assistant" "image (mcp)" "skipped"; do grep -q -F "$w" RELEASING.md && echo "found $w" \|\| echo "MISSING $w"; done` | six lines starting with `found` |
| 8 | `grep -c "gh run list --branch main" RELEASING.md; grep -c "^2026-11-03: CI is one workflow" RELEASING.md` | prints `0` then `1` |
| 9 | `grep -c "ci.yml" .agents/skills/pre-push/SKILL.md; grep -c "ci.yml" .agents/skills/repo-hygiene/SKILL.md; grep -c "ci.yml" infra/README.md` | prints `2` or more, `2` or more, `1` or more |
| 10 | `grep -n "Stop on red" .agents/skills/release/SKILL.md \| grep -c "verify"` | prints `1` |
| 11 | `git status --short \| grep -E "^\?\? "; echo "exit $?"` | prints only `exit 1` (no new file anywhere) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
