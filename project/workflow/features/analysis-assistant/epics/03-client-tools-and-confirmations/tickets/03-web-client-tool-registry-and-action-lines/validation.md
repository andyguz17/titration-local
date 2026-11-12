# Validation 03 · Web: client-tool registry, resume, confirmation card and action lines

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Ticket: `03-web-client-tool-registry-and-action-lines`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`. `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Last two in the background. Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"`; `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5488, 3010 and 5184 free. Browser 1440 × 900.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `registerClientTool`, `Working in the page`, `Accepted`, `Rejected`, `Open` and `re-reads` |
| 2 | Open http://localhost:5184; press Control+j; click "New conversation"; type `Ask me for confirmation of this plan with confirm_plan: say hello. Then do what I decide.`; press Enter; wait up to 60 s until a box with the buttons `Reject` and `Accept` is shown; take a snapshot | The box contains a sentence with `hello`, the buttons `Reject` and `Accept`; the composer placeholder reads `Waiting for your answer` |
| 3 | Click `Accept`; wait until `Send` is back (up to 60 s); take a snapshot | The box reads `Accepted` and has no buttons; an answer with `hello` (any case) follows in the same turn |
| 4 | Type the same request as step 2; press Enter; wait for the box; type `no`; press Enter; wait until `Send` is back; take a snapshot | The box reads `Rejected`; the answer says nothing changed |
| 5 | Type the same request; press Enter; wait for the box; reload the page; press Control+j; open the same conversation; take a snapshot | The box with `Reject` and `Accept` is shown again; click `Accept`; the turn completes with an answer |
| 6 | `curl -s http://localhost:3010/conversations $H`; take the id of the newest conversation `X`; `curl -s http://localhost:3010/conversations/$X $H` | Three turns with a step `confirm_plan`, decisions `accept`, `reject`, `accept` in that order |
| 7 | `grep -n "resumes with The page cannot do that here for a tool no page registered" apps/web/src/stores/assistant.pause.test.ts` then `pnpm --filter @titration/web test -- --run src/stores/assistant.pause.test.ts` | The grep finds the test; the file passes (the model is only offered the tools the page declared, so a call to an unregistered tool cannot be provoked from the Conversation; the web answers such a call with the error `The page cannot do that here`, which this test covers) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both dev servers
docker rm -f assistant-pg-validate
```
