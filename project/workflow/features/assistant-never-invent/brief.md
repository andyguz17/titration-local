# The Assistant never invents

Slug: `assistant-never-invent` · Created: 2026-12-15 · Branch: `feat/assistant-never-invent` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-never-invent`

Feature brief (first "Read first" item of every ticket): `docs/modules/01-conversation/assistant-never-invent/brief.md`. Board C6: `docs/design/mockups/conversation-first/project/Not-In-Data.dc.html`.

## Request

`assistant-never-invent`: the Assistant looks first, says where it looked and what is missing, and is never a source of made-up numbers. Product owner's clarification in the briefing (verbatim in meaning): the Assistant must not state what it does not have, but it must stay useful. When the data lacks something it says so; it may give an approximation if it says plainly that it is one, what it rests on and that it is not verified; it may ask the person whether they want an estimate, or give one directly, whichever is pertinent; it may read an attached document such as an invoice. It must never answer "I cannot" over and over. The Assistant is not scripted: the files give guidelines, and no test or script checks how it answers, because it is not deterministic and cannot be tested that way.

## Understanding

When a question needs something the data does not hold, the person sees an answer that separates what is real data from what is an estimate, says what is missing, and, for a question the data cannot fully answer, shows a list "Where I looked" with the places it read and what each has and lacks. The rules are written once, as guidelines, in the Assistant's Markdown files. The product only draws the list when the Assistant gives it.

## Scope

In:
- One statement of the rule in the Assistant's files: look before saying the data lacks something; never present as data what is not in the data or an attached document; an approximation is allowed when said as one, with its basis and that it is not verified; ask or estimate as is pertinent; never say something was done that the product cannot do; never offer what the product cannot do (nothing that repeats, no report on a schedule, no email, no web search); name places in plain words
- The copies of that rule in other files removed or pointing to the one statement
- A tool `where_i_looked` the Assistant uses to give the list, stored with the turn, a component in `@helios/ui` and the list drawn under the answer (from the board's `.px-checked`)
- Tests of structure only (rule files loaded, sent and within size; the tool's typed fields; the component; the turn keeps the list)

Out:
- Any check of how an answer reads (no script, no judge, no test of wording)
- A tool to read the internet: issue #628, planned later
- An action that cannot be done: `assistant-way-forward`; conclusion first: `assistant-concludes`; "assumed" marks on playbooks: `playbook-auto-name-and-details`, `playbook-publish-asks`; where a number of an analysis comes from: `conversation-number-source`
- The sentence under the composer on C6: not shown (decision 1)

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Show the C6 sentence under the composer ("The Assistant looks first...")? | No | The rule lives in the Assistant's guidelines; a fixed line under every Conversation is product text nobody asked for. Pending row 322 stays answered |
| 2 | Estimates | Allowed when transparent: said as an approximation, with its basis and "not verified"; the Assistant decides whether to ask first or estimate directly. Never presented as data. Overrides the brief's "no estimate" and the board's "I will not estimate it" | Owner, 2026-12-15: trust comes from transparency, not from refusing |
| 3 | The internet | No tool today, so the Assistant never offers to search the web. Estimates rest on its own knowledge, the data and attached documents (an invoice, for example). Issue #628 plans the tool | The product does not do it |
| 4 | Is the Assistant scripted per scenario? | No | Owner, 2026-12-15: guidelines only; nothing reads or expects a given answer |
| 5 | When the list appears | When the data lacks all or part of what was asked; ordinary answers do not carry it | Settled by logic from C6 |
| 6 | What a row is | A place the Assistant read in that turn, in plain words, a document included; text, no link | C6 draws text |
| 7 | Row limit | None; every row the Assistant gives is shown. Suggestions stay at three | No visible caps |
| 8 | Flag | None | It is a written rule, not a change under review |
| 9 | How the list travels | A tool like `suggest_next`, stored on the turn (migration 0028) so a reopened Conversation shows it | Existing pattern |
| 10 | "Your integration engineer" | The Assistant words it; the product does not know who that is | Not designed |

Settled by logic: 6 (rows 5 to 10 above and the document row). Pending rows raised: see below.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/assistant/.agent` | The one rule; copies removed; tool listed | `.agent/README.md`, `agents/assistant.md`, `skills/product/tool-choice/SKILL.md` |
| `services/assistant/src/conversation` | Tool, event, turn, store, migration | `tools/suggest-next.ts`, `turn.ts`, `send-turn/turn-recorder.ts`, `infrastructure/strands-event-mapper.ts` |
| `apps/web` | Contract, store, answer view | `src/services/assistant/assistant.contract.ts`, `src/shell/AssistantAnswerView.tsx` |
| `packages/ui` | The list component | `.agents/skills/ui/SKILL.md`, `src/components/suggestions`, `source-line` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-where-i-looked` | The list "Where I looked" travels with an answer, is drawn under it and survives reopening | 3 |
| `02-one-rule` | The rule is stated once, as guidelines, in the Assistant's files | 3 |

Epic order differs from the briefing table: the tool exists before the rule names it.

## Design gaps recorded

Rows added to `docs/design/05-pending.md`: C6 copy ("I will not estimate it") no longer matches the rule; "your integration engineer" is the Assistant's wording; how the answer reads when the data has part of it, and the list for documents, are the Assistant's.

## Open questions

None. The briefing does not end with open questions.
