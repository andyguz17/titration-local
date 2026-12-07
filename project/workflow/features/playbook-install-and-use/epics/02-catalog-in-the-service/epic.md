# Epic 02 · The catalog in the service

Feature: `playbook-install-and-use` · Status: see `state.json`

## Goal

titration knows which playbooks the installation carries and answers, for the Organization of the request, each one with what it holds and whether the Organization's data has what it needs: `ready`, `missing` (with how many things), `unchecked` when the data could not be checked, or `installed`. A release carries no playbook; the local stack carries the two samples (`example-lab-reports-by-status`, `example-missing-data`).

## Why this is one testable unit

A person asks titration two addresses with `curl` and reads the answer: which playbooks there are, in which order, in which state, and for one playbook what it needs from the data item by item. No page and no Assistant are needed, and nothing is changed by asking.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-install-and-use up
```

Open: http://localhost:5462/health. Ready when: it answers 200.

The slot's HFS must hold the Northgate sample. `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5470/DiagnosticReport?_summary=count'` shows `"total"` above 0 when it does. When it shows 0, load it from `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use` (safe to repeat; a second run prints `already loaded`):

```sh
source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @titration/fhir-load load --hie http://localhost:5471
```

## Scenarios

### S1 · The catalog, with what the data allows

- Given: the stack is up, the sample is loaded and nothing is installed
- When: `curl -s -H 'X-Organization-Id: northgate-health' 'http://localhost:5462/playbooks?fresh=true'`
- Then: `items` holds exactly two playbooks in this order: `example-lab-reports-by-status` (name `Example: lab reports by status`, `state` `ready`, `missingCount` 0) and `example-missing-data` (name `Example: missing data`, `state` `missing`, `missingCount` 1). Each has `topic`, `version`, `madeBy` and `analyses` (a number)

### S2 · What one playbook needs from the data

- Given: the same
- When: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5462/playbooks/example-missing-data`
- Then: 200 with `summary`, `questions`, `pieces` (its analysis and a last piece of kind `guide`), `installedAt` null, and `requirements` with exactly one item whose `state` is `missing`, with its `label` and `neededFor` sentence

### S3 · A playbook that does not exist

- Given: the same
- When: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5462/playbooks/no-such-playbook`
- Then: `404`

### S4 · A release carries no playbook

- Given: the worktree `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use`
- When: `ls services/titration/playbooks` and `grep -rniE 'SamplesPath|playbooks-samples' infra/compose .github/workflows/release.yml`
- Then: the folder holds only `README.md`, and the grep prints nothing

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-format-reader-and-sources` | L | `01-decision-and-authoring/02-format-template-and-skill` | titration reads playbooks in the authoring format from the embedded native folder and, only when configured, from the samples folder; a broken playbook is logged and left out |
| `02-sample-playbooks-and-ci-check` | M | `01-format-reader-and-sources` | The two sample playbooks, and a test that passes every playbook through the format and the write door's checks |
| `03-requirements-checker` | M | `01-format-reader-and-sources` | One interface answers each requirement as available, missing or unchecked for an Organization |
| `04-catalog-endpoints` | M | `02-sample-playbooks-and-ci-check`, `03-requirements-checker` | `GET /playbooks` and `GET /playbooks/{id}`, in the OpenAPI document |
