# Validation 01 · Declared build dependencies

Feature: `ci-cleanup` · Epic: `02-ingest-green` · Ticket: `01-declared-build-dependencies`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-cleanup`. The ticket is committed on `feat/ci-cleanup`.

```sh
git branch --show-current
git status --short
pnpm install --frozen-lockfile
```

Ready when: the branch is `feat/ci-cleanup`, the tree is clean and the install exited 0.

## Preconditions

- .NET 10 SDK installed (`dotnet --version` prints `10.`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `rm -rf services/titration/openapi services/ingest/Ingest.IdentityHarness/bin; ls services/titration/openapi 2>&1 \| head -1` | an error line (the folder is gone) |
| 2 | `pnpm turbo run build --filter=@titration/ingest; echo "exit $?"` (allow up to 15 minutes) | `exit 0` |
| 3 | `ls services/titration/openapi/` | contains `titration_internal.json` |
| 4 | `dotnet build services/ingest/Ingest.Tests -nologo -v q; echo "exit $?"` | `exit 0` |
| 5 | `find services/ingest/Ingest.IdentityHarness/bin -name Ingest.IdentityHarness.dll \| grep -c .` | `1` or more |
| 6 | `DOTNET_CLI_UI_LANGUAGE=en dotnet test services/ingest/Ingest.Tests -nologo --no-build --filter "FullyQualifiedName~TitrationAuthorityContractTests" 2>&1 \| grep -E "^(Passed!|Failed!|Correctas!|Con error!)"` | one line starting with `Passed!` and containing `Failed:     0` (or, if dotnet still prints in Spanish, starting with `Correctas!` and containing `Con error:     0`) |
| 7 | `git status --short` | nothing printed (the deleted folders were git-ignored, the build wrote nothing tracked) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Nothing. The rebuilt folders are git-ignored.

Note (orchestrator, 2026-10-29): the identity harness smoke test runs `python3`, which this Windows machine may not provide under that name; it is checked in CI by ticket 02/02's validation (the `ingest` job green), not here.
