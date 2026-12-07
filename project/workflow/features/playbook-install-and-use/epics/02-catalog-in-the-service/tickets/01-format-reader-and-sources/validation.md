# Validation 01 · titration reads playbooks from the native folder and the samples folder

Feature: `playbook-install-and-use` · Epic: `02-catalog-in-the-service` · Ticket: `01-format-reader-and-sources`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/Titration.Tests` lists a folder `Playbooks`.

## Preconditions

- None. The tests of step 1 need neither Docker nor a running service. A test run of another validator may be building the same projects: if step 1 ends with a file-lock build error (`MSB3026`, `MSB3027` or `CS2012`), run it once more.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test Titration.Tests -nologo --filter "FullyQualifiedName~Titration.Tests.Playbooks.PlaybookFormatTests\|FullyQualifiedName~Titration.Tests.Playbooks.PlaybookSourcesTests\|FullyQualifiedName~Titration.Tests.Playbooks.PlaybookShippingTests" --logger "console;verbosity=normal" 2>&1 \| grep -E "^\s*(Passed\|Failed) \|error [A-Z]+[0-9]+\|Failed:"` (one run; steps 2 to 6 read its output) | Lines starting with `Passed` are printed |
| 2 | In the output of step 1, look for a line starting with `Failed ` and for a line with `error` | Neither exists, and the summary line shows `Failed: 0` (any spacing) |
| 3 | In the output of step 1, look for passed tests named `The_template_of_the_authoring_skill_is_read_as_a_playbook` and `A_broken_playbook_never_stops_the_others_from_being_read` | Both are there |
| 4 | In the output of step 1, read the passed cases of `A_playbook_that_breaks_a_rule_is_left_out_and_logged_with_its_id_and_the_rule` and the rule code each shows between its brackets | Eleven cases, one for each of: `id-not-kebab-case`, `manifest-unreadable`, `manifest-field-missing`, `id-mismatch`, `version-not-semver`, `guide-missing`, `working-notes-missing`, `analysis-files-missing`, `requirements-invalid`, `view-invalid`, `view-name-prefix` |
| 5 | In the output of step 1, look for passed tests named `Without_SamplesPath_the_catalog_holds_no_playbook`, `With_SamplesPath_the_playbooks_of_that_folder_are_in_the_catalog`, `A_SamplesPath_that_does_not_exist_is_logged_and_the_service_starts`, `A_sample_with_the_id_of_a_native_playbook_is_left_out` | The four are there |
| 6 | In the output of step 1, look for passed tests named `No_Compose_file_and_no_release_workflow_sets_SamplesPath` and `The_samples_are_not_embedded_in_the_build` | Both are there |
| 7 | `grep -rniE 'SamplesPath\|playbooks-samples' /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/infra/compose /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/.github/workflows/release.yml \| wc -l` | `0` |
| 8 | `grep -c 'Playbooks__SamplesPath' /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/apphost/apphost.cs` | 1 or more |
| 9 | `ls -A /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/playbooks` | Exactly one entry: `README.md` |
| 10 | `grep -c -e 'Playbooks__SamplesPath' -e 'Playbooks:SamplesPath' /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/README.md` | 1 or more |
| 11 | `grep -c -i 'SamplesPath' /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/apphost/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
