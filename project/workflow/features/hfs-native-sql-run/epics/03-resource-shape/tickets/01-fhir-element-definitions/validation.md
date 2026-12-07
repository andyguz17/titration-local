# Validation 01 · Titration knows the type FHIR R4 declares for an element

Feature: `hfs-native-sql-run` · Epic: `03-resource-shape` · Ticket: `01-fhir-element-definitions`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/hfs-native-sql-run.
```

`W=/home/andres/Helios/titration/.claude/worktrees/hfs-native-sql-run`. Commands that need the toolchain start with `cd $W && source /home/andres/Helios/titration/.claude/toolchain/env.sh &&`.

## Preconditions

- Outbound internet (the generator downloads the official FHIR package).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In `$W/services/titration/README.md`, find the section that documents the FHIR R4 element definitions | It names the bundled file's path, the source package `hl7.fhir.r4.core` with version `4.0.1`, and one command that regenerates the file |
| 2 | `ls -l <the bundled file's path>` | The file exists and is smaller than 1,048,576 bytes |
| 3 | `grep -c -i "description\|\"short\"\|\"definition\"" <the bundled file's path>` | `0` |
| 4 | Run the regenerating command of step 1, then `cd $W && git status --porcelain -- <the bundled file's path>` | The command ends without error and `git status` prints nothing for that file |
| 5 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~FhirElement" --logger "console;verbosity=normal" 2>&1 \| grep -c -E "^\s*Passed "` | 6 or more |
| 6 | `cd $W/services/titration && source /home/andres/Helios/titration/.claude/toolchain/env.sh && dotnet test Titration.Tests --filter "FullyQualifiedName~FhirElement" 2>&1 \| tail -3` | The run ends with 0 failed |
| 7 | In the output of step 5 with `grep -E "^\s*Passed "`, read the test names | Names cover: a `code` element, a text element, a number, a date, a reference with its targets, an extension value, and an unknown path or type |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
cd /home/andres/Helios/titration/.claude/worktrees/hfs-native-sql-run && git status --porcelain | grep -v "^ M\|^M " | head
```

Remove any untracked file the regenerating command left outside the bundled file (a downloaded package, a temporary folder), and nothing else.
