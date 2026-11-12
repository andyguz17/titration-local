# Validation 01 · The nine roles and the new palette in both highlighters

Feature: `code-editor-assist` · Epic: `05-palette-and-editing-help` · Ticket: `01-palette-nine-roles`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints 200 and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200

## Preconditions

- An analysis with a Query block, a Compute block and a Chart block exists: `curl -s http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` lists the seeded samples; use the first one whose blocks include the three types and note its id as A (open `http://localhost:5574`, Analyses, that analysis, Editor).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui test -- code-editor` | exit code 0 |
| 2 | Open `http://localhost:5574`, analysis A, Editor, a Query block, Code. With the browser's evaluate, read `getComputedStyle(document.querySelector(".cm-code-keyword")).color` and the same for `.cm-code-string` | `rgb(11, 92, 173)` and `rgb(168, 72, 10)` |
| 3 | Read `getComputedStyle(document.querySelector(".cm-code-keyword")).fontWeight` and the `fontWeight` of `.cm-content` | the two values are equal |
| 4 | Switch to the dark theme with the theme toggle in the top bar and read the two colours again | `rgb(124, 201, 255)` and `rgb(255, 171, 133)` |
| 5 | Switch back to light. Select a Chart block, Code; read the colour of the first element whose text is a quoted key followed by `:` and of a quoted value | the key is `rgb(0, 117, 122)`; the value is `rgb(168, 72, 10)` |
| 6 | `grep -c "0b5cad\|a8480a" apps/web/src/theme.css` | 2 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
