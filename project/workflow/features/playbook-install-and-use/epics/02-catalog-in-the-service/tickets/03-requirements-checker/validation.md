# Validation 03 · Check a playbook's requirements against the Organization's data

Feature: `playbook-install-and-use` · Epic: `02-catalog-in-the-service` · Ticket: `03-requirements-checker`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use.
```

Ready when: `ls /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/Titration.Tests` lists a folder `Playbooks`.

## Preconditions

- None. The tests of these steps need neither Docker nor a running service. A test run of another validator may be building the same projects: if step 1 or 7 ends with a file-lock build error (`MSB3026`, `MSB3027` or `CS2012`), run it once more.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test Titration.Tests -nologo --filter "FullyQualifiedName~Titration.Tests.Playbooks.RequirementsCheckerTests" --logger "console;verbosity=normal" 2>&1 \| grep -E "^\s*(Passed\|Failed) \|error [A-Z]+[0-9]+\|Failed:"` (one run; steps 2 to 6 read its output) | No line starts with `Failed ` and none has `error`; the summary shows `Failed: 0` (any spacing) |
| 2 | In the output of step 1, look for passed tests named `A_requirement_with_a_matching_resource_and_every_element_populated_is_available`, `No_matching_resource_is_missing`, `An_element_that_is_not_populated_is_missing`, `A_must_support_path_is_populated_when_it_or_anything_below_it_is` | The four are there |
| 3 | In the output of step 1, look for passed tests named `The_code_filters_go_to_the_count_as_search_parameters`, `A_date_filter_never_changes_the_answer`, `Several_requirements_are_answered_in_the_order_given` | The three are there |
| 4 | In the output of step 1, count the passed cases of `A_data_source_that_fails_or_refuses_gives_unchecked_never_missing` | Eight or more (four kinds of failure, at the count and at the shape) |
| 5 | In the output of step 1, look for passed tests named `An_answer_is_kept_for_the_configured_minutes_and_an_unchecked_one_is_not`, `Data_received_after_the_answer_was_kept_checks_again`, `Fresh_checks_again` | The three are there |
| 6 | In the output of step 1, look for passed tests named `One_Organization_never_gets_the_answer_kept_for_another` and `Each_check_logs_the_Organization_the_type_and_the_outcome_and_nothing_of_the_data` | Both are there |
| 7 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test Titration.Tests -nologo --filter "FullyQualifiedName~Titration.Tests.Hfs.HfsAnalysisDataSourceTests" --logger "console;verbosity=normal" 2>&1 \| grep -E "^\s*(Passed\|Failed) \|error [A-Z]+[0-9]+\|Failed:"` | A passed test named `A_count_with_search_parameters_asks_HFS_with_them_escaped_and_a_refusal_is_a_failure`; no line starts with `Failed `; the summary shows `Failed: 0` |
| 8 | `grep -c -i -e 'unchecked' /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
