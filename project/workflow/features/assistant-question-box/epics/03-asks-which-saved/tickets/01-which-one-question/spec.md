# Ticket 01 · The question "Which one do you want to work on?"

Feature: `assistant-question-box` · Epic: `03-asks-which-saved` · Size: M · Depends on: `01-question-box/04-box-in-the-conversation`, `02-saved-analysis-opens/04-saved-work-first-guideline`

## Read first

- `docs/modules/02-analysis/assistant-asks-which-saved/brief.md` (Behaviour, Contracts and data, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md` (decisions 2, 3, 4; L1, L8, L9)
- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 20, 21)
- `.agents/skills/ui/SKILL.md`, `.agents/skills/backend/SKILL.md`, `services/assistant/.agent/README.md`
- `docs/modules/01-conversation/assistant-question-box/brief.md`, the table "What each consumer passes", row `assistant-asks-which-saved`
- The specs of `01-question-box/03-ask-tool-carries-the-box` (what one ask carries, the consumer kinds) and `02-saved-analysis-opens/02-open-saved-in-this-conversation` (the client tool that opens a saved analysis), and what they built
- `services/assistant/src/conversation/tools/ask-person.ts`, `services/assistant/.agent/agents/assistant.md` ("Asking the person"), `.agent/skills/product/analysis-page/SKILL.md`, `.agent/skills/product/tool-choice/SKILL.md`
- `services/mcp/Titration/PageAnalysisVersionTools.cs` (`titration_list_library`, with the facts added by `02-saved-analysis-opens/01`)
- Board `docs/design/mockups/conversation-first/project/Saved-Which.dc.html` (A25); its sentence under the composer is a caption, not product text

## Requirement

Ask which saved analysis: when more than one saved analysis fits a question and the Assistant cannot tell which is meant, it asks through the question box of epic 01, with the consumer kind for this question as `01-question-box/03` defines consumer kinds. No second box and no change to the box.

Drawn by the product for this kind, never written by the Assistant: the title "Which one do you want to work on?"; the label at the right of the head, "N saved", N being the count of saved analyses offered; the row set apart, "New from the playbook", with the playbook's name and version as its second line; no foot; no own-answer field; the composer placeholder "Or say which one in your own words". The line under the composer is the box's own: "The Assistant is waiting for your answer above".

Given by the Assistant in the call: the question line and the line of why (its words); one answer per saved analysis that fits, each carrying the id of that analysis and a few words of what sets it apart (its words, L8); the playbook a new analysis would start from. The name of each analysis, whose it is ("Yours" for the person asking, otherwise the name of who saved it), its latest version and that version's date are filled by the product from the stored facts of that id, so a row can never show a name, an owner or a version the Assistant made up. The second line reads "<Yours or name> · version N · <date> · <what sets it apart>".

Each answer comes back as an id that says which analysis to open, or that a new analysis starts from the playbook. After the answer the Assistant opens the picked analysis with the client tool of `02-saved-analysis-opens/02` (latest version, today's data, no version made), or makes a new analysis from the playbook as using a playbook does today. An answer typed in the composer comes back as the person's words and the Assistant resolves it by its own judgement.

The guideline in the Assistant's files, as a guideline with its outcomes and no script: ask only when it cannot tell which saved analysis is meant; one that fits, or a question that says which, opens without asking; never ask or offer a version, every row is the latest of its analysis.

## Acceptance

1. Given three saved analyses from one playbook and a question that names none, when the turn pauses, then the box shows the title "Which one do you want to work on?", the tag "Needs your answer", "3 saved", three rows and "New from the playbook" set apart with the playbook's name and version; no foot and no "Something else…".
2. Each row's second line has four parts separated by " · "; the first is "Yours" or the saver's name, the second "version N" with the latest version of that analysis, the third that version's date; a teammate's analysis shows the teammate's name.
3. While the box waits, the composer placeholder is "Or say which one in your own words", the line under it is "The Assistant is waiting for your answer above" without a count, nothing is open on the right and no analysis was made.
4. Picking a saved row opens that analysis on its latest version with today's data and makes no version; the answered box is the person's bubble with the title in small type and the name picked.
5. Picking "New from the playbook" opens a new analysis from the playbook and leaves the saved analyses as they were.
6. An answer written in the composer that describes one row opens that analysis.
7. A question that names one of the saved analyses, or a question only one saved analysis fits, opens it with no box.
8. The ask for this kind cannot carry a version as a choice: an answer holds an analysis id or "new from the playbook", nothing else. A test of structure guards it (the shape of the call and of the answer), and none depends on the Assistant's words.

## Constraints

- Vocabulary of AGENTS.md rule 9. Product texts exactly as written above; "The Assistant asks only when it cannot tell which analysis you mean." appears nowhere in the product.
- The Assistant's words, format and length are its own (rule 21): no test, fixture or instruction fixes its question line, its line of why or the words that set a row apart.
- Instructions live in Markdown under `services/assistant/.agent/` (no prompt text in TypeScript); they say what the Assistant can do and with what, never what it cannot do or what used to exist.
- Relations by id, never by title: an answer identifies its analysis and its playbook by id.
- Organization scope on every read; no protected health information in logs.
- Follow the existing structure of each workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The box itself, its looks and its behaviour: `01-question-box`
- Opening an analysis and the line "Opened …": `02-saved-analysis-opens`
- "Open a different one": ticket 02 of this epic
- A search field, an order or a limit for many saved analyses; the orb in the top bar and the tag in the list of conversations (`assistant-question-waiting-mark`)
- Saved analyses with no playbook, or from two playbooks: no board draws them; the Assistant's judgement applies and nothing is built for them

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `test`, `pnpm --filter @titration/web check` and `test`, and `pnpm --filter @helios/ui check` and `test` (if touched) are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
