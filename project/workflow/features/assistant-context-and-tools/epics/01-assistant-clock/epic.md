# Epic 01 · Assistant clock

Feature: `assistant-context-and-tools` · Status: see `state.json`

## Goal

The Assistant knows the current date, the time and the Organization's time zone on every turn. A person can ask it to create an analysis "for the last twelve months" or simply ask what day it is, and it answers from the Organization's clock without asking the person for a date (issue #38).

## Why this is one testable unit

The entry points are one Titration address that returns the Organization clock and the Assistant dock of the web. A person compares the Assistant's answer with the clock of the Organization's zone; no code knowledge is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-context-and-tools up
```

Open: http://localhost:5374. Ready when: the Home page shows the Northgate Health sidebar and `curl http://localhost:3200/health` answers 200.

## Scenarios

### S1 · Titration gives the Organization clock

- Given: the stack of slot 2 is up
- When: the person runs `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5362/organization/clock`
- Then: the answer is JSON with exactly `timeZone` ("America/Chicago"), `observedAt` and `dayEndsAt`; `observedAt` is within one minute of now

### S2 · The Assistant says what day it is

- Given: the web is open on http://localhost:5374 with the Assistant dock open on a new Conversation
- When: the person sends "What is today's date, what time is it and which time zone are you using?"
- Then: the answer gives the date that `TZ=America/Chicago date +%F` prints, a time within a few minutes of `TZ=America/Chicago date +%H:%M`, and names America/Chicago; it asks nothing back

### S3 · An analysis from the template is created without asking the date

- Given: the web is open on http://localhost:5374/analyses/new
- When: the person sends "Create an analysis called Weekly pending rate in Discharge from the TPAD template and open it" and accepts the Plan
- Then: the analysis is created and opened in the Editor; at no point does the Assistant ask for today's date or a yyyy-MM-dd value

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-organization-clock-read` | M | none | `GET /organization/clock` in Titration: zone, observed time, end of day |
| `02-clock-in-turn-context` | M | `01-assistant-clock/01-organization-clock-read` | The Assistant reads the clock once per turn and writes it in the context block; UTC fallback with a logged warning |
| `03-clock-instructions-and-docs` | S | `01-assistant-clock/02-clock-in-turn-context` | Instructions use the context's "today" and never ask for the date; ADR 0018 amendment and README |
