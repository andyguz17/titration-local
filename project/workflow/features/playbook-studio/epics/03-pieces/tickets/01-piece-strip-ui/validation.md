# Validation 01 · The strip of pieces

Feature: `playbook-studio` · Epic: `03-pieces` · Ticket: `01-piece-strip-ui`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-studio.
```

Ready when: `ls packages/ui/package.json` prints the path.

Every command runs with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

## Preconditions

- None. No test data is made.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` | Exit 0 |
| 2 | `pnpm --filter @helios/ui test` | Exit 0 |
| 3 | `pnpm --filter @helios/ui build` | Exit 0 |
| 4 | `ls packages/ui/src/components/piece-strip/` | Lists `piece-strip.tsx`, `piece-strip.stories.tsx` and `piece-strip.test.tsx` |
| 5 | `grep -c "piece-strip" packages/ui/src/index.ts` | `1` or more |
| 6 | `grep -c "export const" packages/ui/src/components/piece-strip/piece-strip.stories.tsx` | `5` or more |
| 7 | `grep -c "PieceStripItem\|PieceStripAdd" packages/ui/src/components/piece-strip/piece-strip.tsx` | `2` or more |
| 8 | `grep -c "Always\|does not run\|aria-current" packages/ui/src/components/piece-strip/piece-strip.tsx` | `3` or more |
| 9 | `grep -c "Add an analysis or a report" packages/ui/src/components/piece-strip/piece-strip.stories.tsx` | `1` or more |
| 10 | `grep -c "aria-current\|does not run" packages/ui/src/components/piece-strip/piece-strip.test.tsx` | `2` or more |
| 11 | `grep -c "PieceStrip" .agents/skills/ui/SKILL.md` | `1` or more |
| 12 | `grep -c "#[0-9a-fA-F]\{6\}" packages/ui/src/components/piece-strip/piece-strip.tsx` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
# nothing
```
