# Validation 01 · Reports persistence, domain and the Executive briefing template

Feature: `report-workbook` · Epic: `01-reports-service` · Ticket: `01-persistence-and-template`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own data.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/report-workbook.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test --filter "FullyQualifiedName~Titration.Tests.Reports" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -3` | One `Passed!` line, no `Failed!`, no `No test matches` |
| 2 | `cd services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test --filter "FullyQualifiedName~Titration.Tests.Reports&DisplayName~seed" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -3` | `Passed!` (the test that the reports tables are empty after the migrations, with samples on and off) |
| 3 | `ls services/titration/Titration.Infrastructure/Database/Migrations/ \| grep -ci report` | `1` or more |
| 4 | `grep -il "insert into report" services/titration/Titration.Infrastructure/Database/Migrations/*.sql \| wc -l` | `0` |
| 5 | `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/titration check 2>&1 \| grep -c "error"` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Reports cannot be deleted in this feature; the ones you created stay.

```sh
nothing
```
