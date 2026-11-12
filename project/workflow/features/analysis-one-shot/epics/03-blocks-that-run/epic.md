# Epic 03 · Blocks that run

Feature: `analysis-one-shot` · Status: see `state.json`

## Goal

Whatever the Assistant writes into an analysis works before it says so. Asked for a new block or a change in an existing analysis, it writes the code, runs the block, looks at the result and reports one line with what landed and how many rows; the block stays unsaved. The block author never invents a view, column, output or value: it checks what exists and tests the code against the real data first, and sizes results for reading. When a block fails, the Assistant fixes it on its own, up to two fixes, the second on a stronger model; only then does it ask the person one plain question with a recommendation and options. When the data source itself is down it does not retry; it stops and says so. Templates are no longer mentioned by the Assistant.

## Why this is one testable unit

The person opens any analysis with data (the Northgate sample), asks the Assistant for a block, and watches the Conversation and the Editor: the block appears with a result, the line in the Conversation states it, the block row shows its rows. They can provoke a failure by asking for something impossible and see the question instead of a stuck Plan. The service log and the turn's stored steps show the attempts.

## Start

```sh
cd apphost && aspire run -- --Assistant:Enabled=true --Titration:SeedSamples=true
```

Open: http://localhost:5174/analyses, then the sample analysis "Tests Pending at Discharge", Editor. Ready when: the Editor lists its blocks and the Assistant dock opens. HFS must hold the Northgate data (`packages/fhir-load/README.md`).

## Scenarios

### S1 · A block that works, delivered

- Given: the Editor of the sample analysis, Assistant dock open
- When: the person writes "Add a chart of pending tests per week" and approves the Plan
- Then: a new chart block appears in the block list with a row count or "chart" on its data line, its detail shows the drawn chart, the Conversation shows a line like "Wrote and ran block 9 · 13 rows" (never "Wrote block · unsaved" alone), and the analysis head still shows unsaved changes with Save version offered.

### S2 · Nothing invented

- Given: the same Editor
- When: the person asks "Show pending tests by attending surgeon name"
- Then: the Assistant does not write a column that does not exist; it either uses the providers the data has and says which (ordering or entering provider), or asks one question with the two options. The block delivered runs with a result.

### S3 · A fix chain that ends in a plain question

- Given: the same Editor
- When: the person asks for a block whose data does not exist in any view (for example "the cost in dollars of each pending test")
- Then: the Conversation shows at most three runs of the block, then one question in plain words with a recommendation and two to four options (such as "Continue without the cost", "Stop here", "Rank by volume instead"); nothing loops; choosing "Stop here" ends the Plan as stopped.

### S4 · Data source down

- Given: the stack running and HFS stopped (`docker stop` on the hfs container)
- When: the person asks for any new query block
- Then: after the first run fails, the Conversation says "The data source is not answering right now" and the Plan stops with Continue; no second attempt is made. Starting HFS again and pressing Continue finishes the block.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-grounded-block-author` | M | `01-knowledge-library/03` | Block author and block skills: verify names against the data, never invent, size results, chart on an existing output, state the expected shape |
| `02-orchestrator-runs-what-it-writes` | M | `01-knowledge-library/03` | Orchestrator: write, run, read the result, report with rows; closing checklist line read from the data; no template talk |
| `03-bounded-fix-chain` | L | `02` | Three runs per block and step, second fix on the stronger model, then a plain question; infrastructure failures stop with Continue; attempts enforced by the service |
