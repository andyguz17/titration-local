# Epic 01 · The data shape follows what HIE delivers

Feature: `loads-through-hie` · Status: see `state.json`

## Goal

After the engine delivers data, the next question about the Organization's data sees it: the list of resource types with counts, the shape of a type and, a moment later, the views profile. The resources that describe the FHIR server are no longer counted as the Organization's data.

## Why this is one testable unit

Three endpoints of titration answer it (`/analyses/data/shape`, `/analyses/data/shape/{type}`, `/analyses/views/profile`), and a delivery is made from the outside with a small HIE folder source. No page or code is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py loads-through-hie up
```

Open: http://localhost:5374 (titration http://localhost:5362, HIE http://localhost:5371, HFS http://localhost:5370). Ready when: the command ends with `healthy`.

## Scenarios

### S1 · A new HFS reads as empty

- Given: a stack with no data loaded.
- When: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape`
- Then: `{"items":[]}` (no SearchParameter, no CompartmentDefinition).

### S2 · Data shows the moment HIE has delivered it

- Given: S1 was asked (so an answer could have been kept), then `pnpm --filter @titration/fhir-load load --hie http://localhost:5371` ran to its `Loaded` line in the worktree.
- When: the same request as S1, once, right after.
- Then: Patient 1711, Encounter 2000, ServiceRequest 8883, Specimen 8472, Observation 8472, DiagnosticReport 2671, Organization 3, Practitioner 120, PractitionerRole 120.

### S3 · The Assistant answers at the first question

- Given: S2.
- When: at http://localhost:5374 ask "How many laboratory orders were still pending when the patient was discharged, by month?"
- Then: an answer with numbers and an analysis on the right; it does not say the Organization has no data.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-conformance-types-hidden` | S | none | The ten conformance types are never listed, described or viewed |
| `02-stale-on-delivery` | M | none | A kept shape is read again once the engine received data after it |
| `03-profile-restarts` | S | `01-fresh-shape/02-stale-on-delivery` | The same signal starts a background pass of the views profile |
