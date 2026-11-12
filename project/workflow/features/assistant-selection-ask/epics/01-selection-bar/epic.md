# Epic 01 · Selection bar

Feature: `assistant-selection-ask` · Status: see `state.json`

## Goal

A person reading an analysis selects a sentence in a commentary block, on the Document or in the Editor's block detail, and a small bar appears right under the selection: "✦ Ask" with the shortcut (⌘I on macOS, Ctrl+I elsewhere). Clicking it, or pressing the shortcut, opens the Assistant on a new Conversation whose composer reads "On [Selected text ×]" and whose tab is titled "Selected text". Removing the chip turns the Conversation back into one about the page. Nothing of this exists while the Assistant is disabled. Underneath, a selection registry any page can write to holds the current selection and, per kind, the slots the bar may show.

## Why this is one testable unit

Everything is visible in the browser on `/analyses/tests-pending-at-discharge/document` and `/editor`: the bar appears and disappears with the selection, the dock opens with the chip, the chip can be removed. No service change is needed yet: the selection stays in the browser until epic 02 sends it with the turns.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name titration-pg-selask -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5491:5432 -d postgres:17
docker run --name assistant-pg-selask -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5492:5432 -d postgres:17
docker run -d --name titration-hfs-selask -p 5176:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5492/assistant pnpm --filter @titration/assistant dev
ConnectionStrings__titration="Host=localhost;Port=5491;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5176 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184/analyses/tests-pending-at-discharge/document. Ready when: `curl -s http://localhost:3010/health` answers 200, `curl -s http://localhost:5162/health` answers 200, and the Document shows the section "Interpretation and recommended interventions".

## Scenarios

### S1 · Text selection shows the bar and opens the Assistant

- Given: the Document of "Tests Pending at Discharge" with the Assistant closed
- When: the person selects the sentence "Add a Friday review of tests still pending from discharges since Monday." in the section "Interpretation and recommended interventions"
- Then: a bar with "Ask" and the shortcut keys appears just under the selected text; nothing else appears
- When: the person clicks "Ask" (or presses Ctrl+I / ⌘I)
- Then: the Assistant opens on a new Conversation; the tab reads "Selected text"; the composer reads "On" and a chip "Selected text" with a remove button; the composer has focus

### S2 · Removing the chip

- Given: S1 done
- When: the person clicks the × of the chip "Selected text"
- Then: the chip reads the page, "On Tests Pending at Discharge · Document", and the bar is gone from the page

### S3 · The bar follows the selection

- Given: the Document open
- When: the person selects a sentence, then clicks elsewhere on the page
- Then: the bar disappears with the selection; selecting a section title, text inside the Assistant or text that spans two sections shows no bar

### S4 · Same in the Editor

- Given: `/analyses/tests-pending-at-discharge/editor` with the block "Interpretation and recommended interventions" open in the detail
- When: the person selects a sentence of the commentary and presses Ctrl+I
- Then: the Assistant opens with the chip "Selected text"

### S5 · Assistant disabled

- Given: the web started without `VITE_ASSISTANT_ENABLED`
- When: the person selects text on the Document
- Then: no bar appears and Ctrl+I does nothing

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-selection-registry` | S | none | Web store: current selection, kinds with slot flags, set and clear |
| `02-text-selection-registered` | M | `01` | Document and Editor commentary register text selections with the block id and the excerpt |
| `03-conversation-about-selection` | M | `01` | A Conversation can be opened about a selection: chip with ×, tab title, selection kept until removed |
| `04-selection-bar-and-shortcut` | M | `02`, `03` | The bar under the selection and ⌘I, hidden when the Assistant is disabled |
