# Validation 04 · Take it out

Feature: `analysis-preview-in-conversation` · Epic: `03-add-and-take-out` · Ticket: `04-take-it-out`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 9 is up (the orchestrator starts it with stack.py). Web http://localhost:6074, titration http://localhost:6062, assistant http://localhost:3900.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:6074` prints `200`. The browser is 1440 px wide.

## Preconditions

- **Make an analysis**: open the web, start a new conversation, send "How are we doing on tests pending at discharge?" and wait until the turn ends and the page is drawn on the right (up to 10 minutes). If the Assistant asks something, take its first suggestion. Use your own new conversation; other validators work at the same time.
- **Get a preview**: in that conversation send "Which tests are pending most often? Just tell me here." and wait for the end of the turn. If the answer has no box with "not in the analysis yet", send once "Show me that as a table I could add later." No box after the second message is a fail.
- The id of the conversation is the last part of the address of the page; `CONV` stands for `curl -s -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' http://localhost:3900/conversations/<id>`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Make an analysis, get a preview, note its name, press "Add to analysis" and wait for "Version 2" | the row with "Take it out" |
| 2 | Send "Change the title of the page to Pending tests review" and wait for "Version 3" | the row still has "Take it out" |
| 3 | Press "Take it out" | the version button reads "Version 4"; the page has the new title and not the part; no "new in this version" |
| 4 | Look at the end of the conversation | on the right "You chose Take it out"; under it "Took out the" kind, the name in bold and "· Version 4" |
| 5 | Look at the row that added the part | its words are there, with no "Take it out" |
| 6 | Open the list of versions and open version 2 | four versions; version 2 has the part at its end |
| 7 | Reload the page | the tags and the lists read the same |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
