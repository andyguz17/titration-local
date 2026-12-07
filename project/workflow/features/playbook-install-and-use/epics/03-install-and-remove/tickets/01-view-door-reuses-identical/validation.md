# Validation 01 · The view door reuses an identical view for a playbook

Feature: `playbook-install-and-use` · Epic: `03-install-and-remove` · Ticket: `01-view-door-reuses-identical`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/Titration.slnx` prints the path.

## Preconditions

- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- `W` stands for `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use`; write the full path in its place.
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- Docker is running (`docker info` exits 0): step 3 starts a throwaway HFS container by itself and removes it.
- This validation runs `dotnet test`; the orchestrator runs it alone, not beside another validation that builds the .NET solution.
- A command may take up to ten minutes (it builds and runs tests); it has timed out only after that.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd W/services/titration && PRE dotnet test --filter "FullyQualifiedName~CreateViewForPlaybookTests" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | One `Passed!` line whose `Total:` is 8 or more, no `Failed!`, no `No test matches` (statements 1 to 7, 9 and 11 of the spec and the other-Organization test: created with the tag `from-playbook`, reused when identical, `name-taken` when different or a column, the door's refusals, usable at once, turns, the log line) |
| 2 | `cd W/services/titration && PRE dotnet test --filter "FullyQualifiedName~Titration.Tests.Analyses.CreateViewTests" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | One `Passed!` line whose `Total:` is 20 or more, no `Failed!`, no `No test matches` (statement 8: the Assistant's way is unchanged, it still refuses a taken name and still tags `made-by-assistant`) |
| 3 | `cd W/services/titration && PRE dotnet test --filter "FullyQualifiedName~PlaybookViewReuseIntegrationTests" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | At least one `Passed!` line, no `Failed!`, no `No test matches` (statement 10: reuse holds against a real HFS) |
| 4 | `grep -c -F 'from-playbook' W/services/titration/README.md` | A number, 1 or more |
| 5 | `grep -c -F 'made-by-assistant' W/services/titration/README.md` | A number, 1 or more (the Assistant's tag is still documented) |
| 6 | `cd W/services/titration && PRE dotnet build -nologo -v q > /dev/null 2>&1; echo build=$?; grep -o '"/analyses/views[^"]*"' W/services/titration/openapi/titration.json \| sort -u` | First line `build=0`; then exactly these four lines and no other: `"/analyses/views"`, `"/analyses/views/profile"`, `"/analyses/views/{id}/facts"`, `"/analyses/views/{id}/sample"` (no route was added for the playbook way) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
