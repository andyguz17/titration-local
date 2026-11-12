# Validation 01 · Describe it page

Feature: `analysis-plans` · Epic: `03-describe-it` · Ticket: `01-describe-it-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (load it in that terminal from the file `C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt`, e.g. PowerShell `$env:ANTHROPIC_API_KEY = (Get-Content "C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt" -Raw).Trim()`; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true Documents__Path=C:/Users/andyg/AppData/Local/Temp/titration-documents-validate pnpm --filter @titration/titration dev
Titration__BaseUrl=http://localhost:5162 Hfs__BaseUrl=http://localhost:5172 pnpm --filter @titration/mcp dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_MCP_URL=http://localhost:5160/mcp ASSISTANT_TITRATION_URL=http://localhost:5162 pnpm --filter @titration/assistant dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Containers: if `docker ps` already shows a container with one of these names on its port, reuse it and skip its `docker run` line; never remove a container you did not start. Last four in the background. Ready when: `curl -s http://localhost:5162/health` has `"documents":"ready"`, `curl -s http://localhost:3010/health` has `"mcp":"available"`, `GET http://localhost:5184` answers 200.

## Preconditions

- Ports 5487, 5488, 5172, 5162, 5160, 3010 and 5184 free. Browser 1440 × 900.
- `policy.md` in the scratchpad containing `Potassium is retested after 12 hours.`
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`.
- `N0` is the number of `items` in `curl -s "http://localhost:5162/analyses?folder=unsorted" $H` before step 3.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test` | Both exit 0; passing tests whose names contain `Describe it` |
| 2 | Open http://localhost:5184/analyses/new | Under `Without a template`, the row `Describe it to the Assistant` with `It picks the data and drafts the blocks from your question` appears above `Start from the data` |
| 3 | Open http://localhost:5184/analyses/new?start=describe | The right column shows the heading `Describe it to the Assistant`, the sentence starting `Write the question the way you would ask a colleague`, the label `Your question`, a textarea, the row `Attach a document (a policy, a protocol, a paper)`, `Examples` with three buttons, and a disabled button `Draft the analysis` with the hint `Creates a draft and opens it with the plan in the Assistant` |
| 4 | Click the example `How long do ED troponin results take, by hour of the day?` | The textarea holds that text; `Draft the analysis` is enabled |
| 5 | Clear the textarea and type `Which send-out tests come back after the patient is discharged, and from which reference labs?`; click the attach row and choose `policy.md` | An item `policy.md` with a size and `Remove` appears under the row; `Draft the analysis` stays enabled |
| 6 | Click `Draft the analysis` | The dock opens; its Conversation shows the question as the person's message with `policy.md` under it; the detail shows the question read-only, `policy.md`, the line `The Assistant is drafting the plan in the Conversation.` and a `Start over` button |
| 7 | Wait up to 180 s | A box in the Conversation with a `Reject` button and an approve button (`Accept` or `Approve plan`) |
| 8 | `curl -s "http://localhost:5162/analyses?folder=unsorted" $H` | `items` count equals `N0` |
| 9 | Click `Start over` | The textarea is empty, no items under the attach row, `Draft the analysis` disabled; the dock still shows the Conversation |
| 10 | Stop the web; start it again with the same command but without `VITE_ASSISTANT_ENABLED=true`; open http://localhost:5184/analyses/new?start=describe | `Describe it to the Assistant` is absent from the list and the right column shows the template detail |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the four servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
rm -rf C:/Users/andyg/AppData/Local/Temp/titration-documents-validate
```
