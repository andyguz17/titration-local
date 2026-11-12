# Validation 05 · Aspire flag and READMEs

Feature: `assistant-connection` · Epic: `04-commands` · Ticket: `05-aspire-flag-and-readmes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
```

Ready when: the command exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "ASSISTANT_SAMPLE_COMMANDS" apphost/apphost.cs` | 1 or more |
| 2 | `grep -c "ASSISTANT_SAMPLE_COMMANDS" apphost/README.md` | 1 or more |
| 3 | `grep -c "/messages" services/assistant/README.md` | 0 |
| 4 | `grep -c -i "commands" services/assistant/README.md` | 1 or more |
| 5 | `grep -c -i "stream" apps/web/README.md` | 1 or more |
| 6 | `grep -rc "NoticeBar" packages/ui/src/index.ts` | 1 or more |
| 7 | `pnpm check` | Exit code 0 |
| 8 | `pnpm test` | Exit code 0 |
| 9 | `pnpm build` | Exit code 0 |
| 10 | `grep -rn "TODO" apphost/README.md services/assistant/README.md apps/web/README.md` | No output |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
