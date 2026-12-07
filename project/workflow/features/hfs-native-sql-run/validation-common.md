# Shared setup of the validations of `hfs-native-sql-run`

Every `validation.md` of this feature that runs against the stack uses what follows. The validator never starts, stops or kills anything.

## Addresses (slot 2)

Web `http://localhost:5374` · titration `http://localhost:5362` · mcp `http://localhost:5360` · HFS `http://localhost:5370` · assistant `http://localhost:3200` · PostgreSQL `localhost:5632`.

The stack runs the HFS image the orchestrator chose (a build of HFS `main` that contains hfs#2958, or the release once pinned), on PostgreSQL.

Worktree: `W=/home/andres/Helios/titration/.claude/worktrees/hfs-native-sql-run`. Commands that need the toolchain start with `cd $W && source /home/andres/Helios/titration/.claude/toolchain/env.sh &&`.

## Shell variables

```sh
T=http://localhost:5362; F=http://localhost:5370
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
FH=(-H 'X-Tenant-ID: northgate-health')
```

## The sample data

The slot's HFS holds the Northgate sample **without views**. Load it when `curl -s "${FH[@]}" "$F/Patient?_summary=count"` shows `"total":0` (safe to repeat; ids are fixed):

```sh
cd $W && source /home/andres/Helios/titration/.claude/toolchain/env.sh && rm -rf /tmp/hnsr-data && pnpm --filter @titration/fhir-load generate --out /tmp/hnsr-data && rm /tmp/hnsr-data/01-views.json && pnpm --filter @titration/fhir-load load /tmp/hnsr-data --url http://localhost:5370 --organization northgate-health
```

Ready when the same count is above 0. Several validators run at once: every view, analysis and calculation a validator creates is named with its own prefix (`val_<ticket letters>_...`) and it ignores what it did not create.

## Recipes

- **V, make a view** named `<n>` on resource `<r>` with columns `<c>` (a JSON array of `{"name","path","description"}`):
  `curl -s -w '\n%{http_code}' -X POST "${H[@]}" -H "Idempotency-Key: $(uuidgen)" $T/analyses/views -d '{"definition":{"resourceType":"ViewDefinition","name":"<n>","resource":"<r>","status":"active","select":[{"column":<c>}]}}'`
- **A, make a page analysis**: `curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VAL <ticket>","conversationId":"val-<ticket>","origin":{"kind":"assistant"}}'`; note its `id` as `A1`.
- **W, write a calculation** `<n>` with body `<b>`: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A1/calculations/<n> "${H[@]}" -d '<b>'`. A SQL body is `{"language":"sql","code":"<sql>","parameters":[],"reads":[]}`.
- **R, ask for** `<n>`: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/A1/calculations/<n>/results "${H[@]}" -d '{"parameters":{}}'`; note the result id.
- **G, read results** `<ids>`: `curl -s "$T/analyses/A1/calculation-results?ids=<ids>" "${H[@]}"`; repeat every second, at most 60 times unless the step says otherwise, until no status is `queued` or `running`.
- **M, an MCP request**: `curl -s -X POST http://localhost:5360/mcp -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -H 'X-Organization-Id: northgate-health' -d '<json>'`. Send first `{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"validator","version":"1"}}}`; if its answer carries an `Mcp-Session-Id` header, send it back on the next requests. A tool call is `{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"<tool>","arguments":<args>}}`; argument names are the ones `tools/list` shows.

## Teardown of views

```sh
for id in $(curl -s "${FH[@]}" "$F/ViewDefinition?name:contains=<prefix>&_elements=id" | grep -o '"id":"[^"]*"' | cut -d'"' -f4); do curl -s -X DELETE "${FH[@]}" $F/ViewDefinition/$id; done
```
