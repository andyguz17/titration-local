# Epic 01 · Parts with an id and a title

Feature: `report-studio-page` · Status: see `state.json`

## Goal

Every part of an analysis page carries an id, unique in the page, and a title a person can read, given by whoever writes the page. A chart is always one part. A page written without them is refused with problems that name the part and say what to do. A report recognises a part of its analysis by that id and knows its title, so the later epics can move a part, take it out and label the change ("Removed · Share by service") without guessing what a block is. This is GitHub issue #603; its sentence "a table goes in only when asked for" is void (a report starts with every part of its analysis since pull request #613).

## Why this is one testable unit

It is checked from the outside with requests to the Titration service on its port: a page is written with `PUT /analyses/{id}/page`, the answer is either stored or `page_rejected` with its problems, the analysis read lists what a version changed by part id and title, and a report created from that analysis lists its parts by id and title. No knowledge of the code is needed: the person sends a page and reads ids, titles, counts and status codes. The kit ticket is checked with the workspace's own commands and a read of the kit's schema file.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-studio-page up
```

Open: `http://localhost:5974` (the requests of the scenarios go to the Titration service, `http://localhost:5962`). Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5962/library` prints `200`.

## Scenarios

### S1 · A page whose parts are named is stored

- Given: a new page analysis, and a page with a `Sentence`, a `StatRow` of two `Stat`, a `Part` that holds a heading, two bars and a line of labels, and a `DataTable`, each with an `id` and a `title`
- When: the person writes the page with `PUT /analyses/{id}/page`
- Then: the answer is 200 and the page is stored

### S2 · A chart cannot split

- Given: the same analysis
- When: the person writes a page whose heading, bars and labels sit directly under `AnalysisPage`, outside a `Part`
- Then: the answer is 422 with `code` `page_rejected` and a list `problems`, each with a line and a message; the page stored before is unchanged and no version is made. The same heading, bars and labels inside one `Part` are stored, and a report made from that analysis holds one block for them, not three

### S3 · A part without an id or a title, or an id used twice, is refused

- Given: the same analysis
- When: the person writes three pages in turn: one with a `Part` that has an id and no title, one with a `Sentence` that has a title and no id, one with the id `by-week` on two parts
- Then: each answer is 422 `page_rejected`; the first problem names `by-week` and the title, the second points at the line of the sentence and names the id, the third names `by-week`

### S4 · A changed part keeps its id

- Given: an analysis whose stored page has the part `by-week` titled "Results by week"
- When: the person writes the page again with other text inside that part and nothing else changed, then reads the analysis
- Then: `differs` of the newest version has exactly one entry, with `id` `by-week` and `title` "Results by week"; the parts that did not change are not listed

### S5 · A report knows its parts by id and title

- Given: that analysis saved to the Library
- When: the person creates a report from it and reads the report
- Then: the report's parts of the analysis are, in page order, `opening`, `totals`, `by-week`, `week-table`, each with the title the page gives it; no 64-character fingerprint stands in for a part

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-kit-id-and-title` | M | none | The kit and its schema require `id` and `title`; the skill teaches it; every shipped page follows it |
| `02-page-check-named-parts` | M | `01-parts-with-id-and-title/01-kit-id-and-title` | The server refuses a page with a first-level block that is not a kit component, a part without id or title, or a repeated id; the MCP tool carries the problems |
| `03-blocks-by-id` | L | `01-parts-with-id-and-title/02-page-check-named-parts` | A block is `{ id, title, kind, fingerprint, line, order }`; kind from the component; the API, the web and the "New in version N" mark identify a part by id |
| `04-report-references-by-id` | M | `01-parts-with-id-and-title/03-blocks-by-id` | A report references a part by id and carries its title; MCP `offers` lists id, title and kind; the report skill speaks of parts by id and title |
