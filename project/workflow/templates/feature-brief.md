# <Feature title>

Module: `<NN-module>` · Feature: `<slug>` · Roadmap: <SH-n or none> · Phase: <1.1> · Status: identified · Depends on: <none | `<feature>`, `<feature>`>

## Outcome

<Two to five sentences. What a person can do or see once this is merged that they could not before. No file names.>

## Design sources

- `docs/design/modules/<NN-module>/brief.md`: sections <"Summary", "Walkthrough and why" points N–M, "States", "Agent interactions">
- Artboards: `docs/design/mockups/<module>/<Name>.dc.html` (<what each shows>)
- Pending rows that change the brief: <row numbers with one line each, or "none">
- Decisions: <ADR numbers, or "none">

## Scope

In:
- <observable outcome>

Out:
- <excluded, with the feature that owns it or the reason>

## Behaviour

<Plain words, one short paragraph or list per surface. What the person sees and does. Vocabulary from AGENTS.md rule 9.>

## States

| State | What the person sees |
|---|---|
| Empty | |
| Loading | |
| Error | |
| Permission-limited | |
| Unavailable | |

## Components from `@helios/ui`

<Export names that draw this feature, grouped by surface. Name a library gap explicitly: "gap: <what> — fix in packages/ui".>

## Contracts and data

<Services, stores, persistence, endpoints, environment variables; what crosses a workspace boundary. "None, pure composition" when so.>

## Scenarios

### S1 · <title>

- Given: <starting state the person can set up>
- When: <action>
- Then: <what they see, exactly>

## Design gaps

<Undrawn states or undecided copy this feature will meet. Each becomes a row in `docs/design/05-pending.md` when `/analyze` plans it; "none" otherwise.>

## Planning notes

<For `/analyze`: suggested epics in order, rough sizes, and the questions the briefing must still settle. Not decisions.>
