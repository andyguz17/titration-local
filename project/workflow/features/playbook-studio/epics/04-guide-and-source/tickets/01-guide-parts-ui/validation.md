# Validation 01 · The parts of the Guide

Feature: `playbook-studio` · Epic: `04-guide-and-source` · Ticket: `01-guide-parts-ui`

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
| 4 | `ls packages/ui/src/components/guide-section/` | Lists `guide-section.tsx`, `guide-section.stories.tsx` and `guide-section.test.tsx` |
| 5 | `grep -c "guide-section" packages/ui/src/index.ts` | `1` or more |
| 6 | `for n in GuideSection GuideEntry GuideQuestion ChangedMark; do grep -c "$n" packages/ui/src/components/guide-section/guide-section.tsx; done` | Four numbers, each `1` or more |
| 7 | `grep -c "Question for you:" packages/ui/src/components/guide-section/guide-section.tsx` and `grep -c "Changed" packages/ui/src/components/guide-section/guide-section.tsx` | Each `1` or more |
| 8 | `grep -c "export const" packages/ui/src/components/guide-section/guide-section.stories.tsx` | `4` or more |
| 9 | `grep -c "Question for you\|Changed\|questions for you\|Answered by you" packages/ui/src/components/guide-section/guide-section.test.tsx` | `3` or more |
| 10 | `grep -c "<button\|<input\|<textarea\|<a " packages/ui/src/components/guide-section/guide-section.tsx` | `0` |
| 11 | `grep -c "GuideSection" .agents/skills/ui/SKILL.md`, `grep -c "GuideQuestion" .agents/skills/ui/SKILL.md`, `grep -c "ChangedMark" .agents/skills/ui/SKILL.md` | Each `1` or more |
| 12 | `grep -c "#[0-9a-fA-F]\{6\}" packages/ui/src/components/guide-section/guide-section.tsx` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
# nothing
```
