# Validation 03 · Assistant document reader

Feature: `analysis-plans` · Epic: `01-documents` · Ticket: `03-assistant-document-reader`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (load it in that terminal from the file `C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt`, e.g. PowerShell `$env:ANTHROPIC_API_KEY = (Get-Content "C:/Users/andyg/AppData/Local/Temp/claude/F--Helios-Titration/4363e02c-a2eb-4426-840c-513e7ffa3611/scratchpad/anthropic-key.txt" -Raw).Trim()`; never print it).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5487:5432 -d postgres:17
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
docker run -d --name titration-hfs-validate -p 5172:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5487;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5172 ProductDatabase__SeedSamples=true Documents__Path=C:/Users/andyg/AppData/Local/Temp/titration-documents-validate pnpm --filter @titration/titration dev
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant ASSISTANT_TITRATION_URL=http://localhost:5162 pnpm --filter @titration/assistant dev
```

Containers: if `docker ps` already shows a container with one of these names on its port, reuse it and skip its `docker run` line; never remove a container you did not start. Last two in the background. Ready when: `curl -s http://localhost:5162/health` has `"documents":"ready"`; `curl -s http://localhost:3010/health` has `"database":"available"`.

## Preconditions

- Ports 5487, 5488, 5172, 5162 and 3010 free.
- In the scratchpad: `policy.md` containing `Potassium is retested after 12 hours.`; `red.png`, a 64×64 image filled with red (PowerShell: `Add-Type -AssemblyName System.Drawing; $b = New-Object System.Drawing.Bitmap 64,64; $g = [System.Drawing.Graphics]::FromImage($b); $g.Clear([System.Drawing.Color]::Red); $b.Save("red.png")`).
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor"`; `J` means `-H "Content-Type: application/json"`; `C` means `{"page":{"path":"/","label":"Home","kind":"home"}}`; `U` means `http://localhost:3010/conversations/val-reader`.
- Upload both: `curl -s -X POST http://localhost:5162/documents $H -F "file=@policy.md;type=text/markdown"` (note `id` as `MD`), `curl -s -X POST http://localhost:5162/documents $H -F "file=@red.png;type=image/png"` (note `id` as `PNG`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests whose titles contain `document` |
| 2 | `curl -s http://localhost:3010/capabilities $H` | An agent entry `document-reader` with `"model":"claude-haiku-5-5"` and an empty fixed tools list; `assistant` lists `delegate_document_reader` |
| 3 | `curl -s -N -X POST $U/turns $H $J -d '{"text":"Using delegate_document_reader on the attached document, what is the retest interval for potassium? Answer in one sentence.","documents":["'"$MD"'"],"context":'"$C"'}'` | `tool.started` with `"name":"delegate_document_reader"`; ends with `done` and `"status":"answered"`; the answer contains `12` |
| 4 | `curl -s $U $H` | The latest turn has `"documents":["<MD>"]` |
| 5 | `curl -s -N -X POST $U/turns $H $J -d '{"text":"Using delegate_document_reader on the attached document, what colour is the image mostly? One word.","documents":["'"$PNG"'"],"context":'"$C"'}'` | Ends with `done`; the answer contains `red` (any case) |
| 6 | `curl -s -i -X POST $U/turns $H $J -d '{"text":"hello","documents":["does-not-exist"],"context":'"$C"'}'` | 404 with `"code":"document-not-found"`; `curl -s $U $H` shows no turn with text `hello` |
| 7 | Read the assistant terminal output since step 3 | Lines with `MD` and `PNG` exist; no line contains `Potassium` or `retest interval` |
| 8 | Stop the assistant; start it again without `ASSISTANT_TITRATION_URL`; repeat step 3 | The stream has `tool.failed` or a `tool.finished` whose line contains `Documents are not available`; the answer says the document could not be read |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both servers
docker rm -f titration-pg-validate assistant-pg-validate titration-hfs-validate
rm -rf C:/Users/andyg/AppData/Local/Temp/titration-documents-validate
```
