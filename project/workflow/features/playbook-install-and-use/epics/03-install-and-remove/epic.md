# Epic 03 · Install and remove

Feature: `playbook-install-and-use` · Status: see `state.json`

## Goal

A playbook whose needs are all met can be installed for the Organization: titration checks the data again, makes the playbook's views in HFS through the view door (reusing an identical one), records the install and from then on lists the playbook as `installed` with the time. A playbook with an unmet need, or one already installed, is refused with a named reason and leaves nothing behind. Remove takes the install back and leaves the views where they are.

## Why this is one testable unit

Everything is observable with `curl` against two addresses: titration's playbook endpoints (the answer codes and the `state` of the playbook) and HFS's ViewDefinition search (whether a view exists). No page and no Assistant is needed. The two sample playbooks of the local stack give both cases: `example-lab-reports-by-status` (every need met) and `example-missing-data` (one need unmet).

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-install-and-use up
```

Open: titration `http://localhost:5462`, HFS `http://localhost:5470`. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/health` prints `200`.

Every request to titration carries `-H "X-Organization-Id: northgate-health"`; every request to HFS carries `-H "X-Tenant-ID: northgate-health"` (the same Organization, as HFS names it). The view names of a sample are the file names, without `.json`, in `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/playbooks-samples/<id>/views/`.

## Scenarios

### S1 · Install a playbook whose needs are met

- Given: `curl -s -o /dev/null -w '%{http_code}' -X DELETE http://localhost:5462/playbooks/example-lab-reports-by-status/install -H "X-Organization-Id: northgate-health"` prints `204` (it is not installed)
- When: `curl -s -w ' %{http_code}' -X POST http://localhost:5462/playbooks/example-lab-reports-by-status/install -H "X-Organization-Id: northgate-health"`
- Then: the code is `200`, the body has `"state":"installed"` and an `installedAt` instant; and for each view name V of the sample, `curl -s -H "X-Tenant-ID: northgate-health" "http://localhost:5470/ViewDefinition?_id=V&_summary=count"` shows `"total":1`

### S2 · A second install and an unmet need are refused

- Given: S1 was done
- When: the same POST is sent again; then `curl -s -w ' %{http_code}' -X POST http://localhost:5462/playbooks/example-missing-data/install -H "X-Organization-Id: northgate-health"`
- Then: the first answers `409` with `"code":"already-installed"`; the second answers `409` with `"code":"requirements-not-met"`, `GET http://localhost:5462/playbooks/example-missing-data` still shows `"state":"missing"`, and no view named in the views folder of `example-missing-data` exists in HFS (`"total":0` for each)

### S3 · Remove leaves the views

- Given: S1 was done
- When: `curl -s -o /dev/null -w '%{http_code}' -X DELETE http://localhost:5462/playbooks/example-lab-reports-by-status/install -H "X-Organization-Id: northgate-health"`, twice
- Then: both print `204`; `GET http://localhost:5462/playbooks/example-lab-reports-by-status` shows `"state":"ready"` and `"installedAt":null`; each view of S1 still shows `"total":1` in HFS

### S4 · A playbook that does not exist

- Given: the stack is up
- When: `POST` and then `DELETE` on `http://localhost:5462/playbooks/no-such-playbook/install` with the Organization header
- Then: both answer `404`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-view-door-reuses-identical` | S | none | The view door gains a way, for playbook installs only, to reuse an identical existing view and to tag a new one as coming from a playbook; the Assistant's path is unchanged |
| `02-install-and-remove` | L | `02-catalog-in-the-service/04-catalog-endpoints`, `03-install-and-remove/01-view-door-reuses-identical` | `POST` and `DELETE /playbooks/{id}/install`, the `installed_playbooks` table, the `installed` state and `installedAt` in the catalog endpoints |
