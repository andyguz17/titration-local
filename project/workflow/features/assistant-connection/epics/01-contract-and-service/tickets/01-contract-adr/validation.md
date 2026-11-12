# Validation 01 · Contract ADR

Feature: `assistant-connection` · Epic: `01-contract-and-service` · Ticket: `01-contract-adr`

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
| 1 | `test -f docs/decisions/0015-assistant-contract.md && echo ok` | `ok` |
| 2 | `grep -c "Proposed" docs/decisions/0015-assistant-contract.md` | 1 or more |
| 3 | `grep -o -E "POST /conversations/\{id\}/turns/\{turnId\}/stop\|GET /catalog\|GET /conversations/\{id\}\|POST /conversations/\{id\}/turns\|GET /conversations\b\|POST /conversations\b" docs/decisions/0015-assistant-contract.md \| sort -u \| wc -l` | 6 |
| 4 | `grep -o -E "X-Organization-Id\|X-User-Id\|X-User-Role\|X-Correlation-Id" docs/decisions/0015-assistant-contract.md \| sort -u \| wc -l` | 4 |
| 5 | `grep -o -E "\btool\.started\|tool\.finished\|tool\.failed\|thinking\|sources\|proposal\|done\|error\|command\b" docs/decisions/0015-assistant-contract.md \| sort -u \| wc -l` | 9 |
| 6 | `grep -o -E "turn_not_found\|turn_not_running\|command_not_found\|command_not_allowed\|conversation_store_unavailable" docs/decisions/0015-assistant-contract.md \| sort -u \| wc -l` | 5 |
| 7 | `grep -c -E "ASSISTANT_SAMPLE_COMMANDS" docs/decisions/0015-assistant-contract.md` | 1 or more |
| 8 | `grep -c "0015" docs/decisions/README.md` | 1 or more |
| 9 | `grep -ci "TODO" docs/decisions/0015-assistant-contract.md` | 0 |
| 10 | `pnpm check` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to stop
```
