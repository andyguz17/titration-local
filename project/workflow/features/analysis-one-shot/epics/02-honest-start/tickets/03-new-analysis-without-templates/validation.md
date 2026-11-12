# Validation 03 · New analysis without templates

Feature: `analysis-one-shot` · Epic: `02-honest-start` · Ticket: `03-new-analysis-without-templates`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`. Needs Docker and the .NET 10 SDK.

```sh
pnpm --filter @titration/web check
pnpm --filter @titration/web test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Ready when: `GET http://localhost:5174` answers 200 and `GET http://localhost:5162/health` answers 200. The Assistant must be enabled: as on main, New analysis hides Describe it when it is off. In the web test run, exactly one failing file is accepted: src/services/titration/proxy-middleware.test.ts (Vite server setup hook timeout, file identical to main).

## Preconditions

- `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5162/analyses/templates` answers `{"items":[]}`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5174/analyses/new in the browser and take a snapshot | Heading "New analysis"; the left list has the items "Describe it to the Assistant" and "Start from the data" in that order and nothing else |
| 2 | Search the page text for "Templates", "Later release", "used by", "maintained by Titration" | None found |
| 3 | Read the selected item and the detail heading | "Describe it to the Assistant" is selected; the detail shows the question field and the button "Draft the analysis" |
| 4 | Click "Start from the data" | The detail shows the views list and the "Set it up" form (main wording; Start from the data is out of scope) |
| 5 | Open http://localhost:5174/analyses/new?start=describe | Describe it is selected |
| 6 | Only when the Organization has no analyses: open http://localhost:5174/ and click the Start here link that describes it to the Assistant. With the Northgate sample present the Start here panel is hidden by design (main, StartHere.tsx) and its link target /analyses/new?start=describe is already covered by step 5: skip | Lands on New analysis with Describe it selected, or skipped |
| 7 | `pnpm --filter @titration/web test` | Exit 0, or only src/services/titration/proxy-middleware.test.ts failing (environmental, identical to main) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Close the browser. Stop `aspire run`.
