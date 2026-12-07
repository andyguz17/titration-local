# Validation 02 · The two sample playbooks and the check every playbook passes

Feature: `playbook-install-and-use` · Epic: `02-catalog-in-the-service` · Ticket: `02-sample-playbooks-and-ci-check`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The files under `services/titration/playbooks-samples/` are data files it is told to read.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use.
```

Ready when: `docker info --format '{{.ServerVersion}}'` prints a version (the test of step 7 starts its own disposable container and removes it).

## Preconditions

- The code tools environment of the tests exists: `ls /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/.code-tools-venv/bin/biome` prints the path. When it does not, create it (safe to repeat): `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin python3 prepare_runtime_tests.py`.
- A test run of another validator may be building the same projects: if step 4 or 7 ends with a file-lock build error (`MSB3026`, `MSB3027` or `CS2012`), run it once more.

## Steps

`S` stands for `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/playbooks-samples`; type the full path.

| # | Do | Expect |
|---|---|---|
| 1 | `ls -A S` | Exactly two entries: `example-lab-reports-by-status` and `example-missing-data` |
| 2 | `cat S/example-lab-reports-by-status/playbook.json` | `id` `example-lab-reports-by-status`, `name` `Example: lab reports by status`, `version` `1.0.0`, `topic` `Examples`, `madeBy` `An example for local development`, a `summary` that starts with `Example playbook.`, a non-empty `whenToUse`, two or three `questions`, one entry in `analyses` named `reports-by-status`, and `guide` with a `summary` |
| 3 | `cat S/example-missing-data/playbook.json S/example-missing-data/requirements.json` | `id` `example-missing-data`, `name` `Example: missing data`, `version` `1.0.0`, a `summary` that starts with `Example playbook.`; the requirements list has exactly one item with `label`, `neededFor` and a `dataRequirement` whose `type` is a FHIR resource type other than `DiagnosticReport` |
| 4 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test Titration.Tests -nologo --filter "FullyQualifiedName~Titration.Tests.Playbooks.PlaybookContentTests" --logger "console;verbosity=normal" 2>&1 \| grep -E "^\s*(Passed\|Failed) \|error [A-Z]+[0-9]+\|Failed:"` | No line starts with `Failed ` and none has `error`; the summary shows `Failed: 0` (any spacing) |
| 5 | In the output of step 4, look for passed tests named `Every_native_and_sample_playbook_follows_the_format`, `Every_page_of_every_playbook_passes_the_page_door`, `Every_calculation_of_every_playbook_passes_the_calculation_door`, `Every_view_of_every_playbook_is_a_definition_the_view_door_accepts`, `A_page_or_calculation_the_door_refuses_fails_the_check_naming_the_playbook_and_the_file`, `The_samples_say_they_are_examples` | The six are there |
| 6 | `cat S/example-lab-reports-by-status/requirements.json; ls S/example-lab-reports-by-status/views S/example-missing-data/views` | The first file lists one requirement with `label` `Laboratory reports with their status`, `neededFor`, and a `dataRequirement` of `type` `DiagnosticReport` with `mustSupport` and one `codeFilter` that has `searchParam` and `code`. Every view file name starts with `example_lab_reports_by_status_` in the first folder and `example_missing_data_` in the second, and ends in `.json` |
| 7 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test Titration.Tests -nologo --filter "FullyQualifiedName~Titration.Tests.Playbooks.SamplePlaybooksDataTests" --logger "console;verbosity=normal" 2>&1 \| grep -E "^\s*(Passed\|Failed) \|error [A-Z]+[0-9]+\|Failed:"` | A passed test named `The_sample_data_holds_what_the_reference_example_needs_and_not_what_the_missing_data_example_needs`; no line starts with `Failed `; the summary shows `Failed: 0` |
| 8 | `grep -rliE 'tenant\|\bchat\b\|mapping\|\bsync' S --include=*.md --include=playbook.json --include=requirements.json \| wc -l` | `0` |
| 9 | `grep -c -e 'playbooks-samples' /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
