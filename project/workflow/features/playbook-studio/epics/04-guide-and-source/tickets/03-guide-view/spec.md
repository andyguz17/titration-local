# Ticket 03 · The Guide in the studio

Feature: `playbook-studio` · Epic: `04-guide-and-source` · Size: M · Depends on: `04-guide-and-source/01-guide-parts-ui`, `04-guide-and-source/02-guide-store-and-tools`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decision 4; Givens: the Guide is not edited by hand, it changes by asking)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` ("Walkthrough and why" points 4 to 7, "Patterns fixed here")
- Artboards in `docs/design/mockups/conversation-first/project/`: `Studio-Guide.dc.html`, `Studio-Guide-Answered.dc.html`
- The Guide's route and JSON: `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/epics/04-guide-and-source/tickets/02-guide-store-and-tools/spec.md`; the parts: `.../01-guide-parts-ui/spec.md`; the strip, `piece=` and following the Conversation: `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/epics/03-pieces/tickets/02-analysis-as-piece/spec.md`; the studio panel and its tabs: `.../02-studio-and-draft/tickets/03-studio-mode-in-conversation/spec.md`
- `apps/web/README.md` ("Rules": pages never call HTTP, stores do; only `shell/` imports the router; "Stores"; "Conversation pages"), `apps/web/src/shell/boundary.test.ts`
- `apps/web/src/pages/conversation/` (the studio panel files of tickets 02/03 and 03/02, `ArtifactPanelParts.tsx`, `AnalysisSource.tsx`), `apps/web/src/stores/page-analysis.ts` (the shape of a store that holds one read), `apps/web/src/services/titration/openapi.gen.ts` (generated, ADR 0015)

## Requirement

With `Guide for the Assistant` selected in the strip (`piece=guide`), the studio panel shows the Guide of the draft as the two artboards draw it, read from `GET /playbook-drafts/{id}/guide` through a store. It is read-only.

1. **Before the Guide is drafted** (`drafted` false) the body is the one line `Ask for the Guide once the pieces are there.` and nothing else. (Derived copy: no board draws this state; artboard copy is guidance.)
2. **The note.** Once drafted, the line `Read by the Assistant every time this playbook is used. People who use the playbook do not see it.` shows in the place where an analysis shows `Preview with <Organization name> data`.
3. **The sections.** The five sections in the order the service gives them, each a `GuideSection` with its `title` and a status text:
   - `from_pieces`: `Written from the pieces`, settled tone (derived copy: the boards read "Written from the analysis" and "2 written"; a playbook may hold several pieces, so the words are the feature brief's);
   - `waits_for_expert`: `1 question for you` or `<n> questions for you`, from the section's `openQuestions`, waiting tone;
   - `answered_by_expert`: `Answered by you`, settled tone;
   - a section with no entry, whatever its status: `Not written yet` (derived copy: no board draws an empty section), settled tone, and no body.
4. **The entries.** Each entry as a `GuideEntry`: its `term` when it has one, its `text` as plain text. An entry whose `question` is open shows it in place as a `GuideQuestion` (`Question for you: <text>`). An entry with `changed` true carries the `ChangedMark` (`Changed`). Answered and dropped questions are not drawn.
5. **The foot line.** Under the last section: `How the pieces work (which calculations run and which views they read) is not written here. The Assistant keeps that in its own working notes as it builds.` followed by the link `See them in Source`. The link opens the Source view of the studio on the working notes: the address gets `view=source` and `file=working-notes.md` (`view` and `file` are the parameters ticket `02-studio-and-draft/03` defines and reserves; ticket `04-working-notes-source-download` draws that view and reads `file`).
6. **Read-only.** Nothing in the Guide takes typing; no control edits, answers or drops anything. Questions are answered in the Conversation.
7. **Following the Conversation.** When a turn of the Conversation ends the Guide is read again, so a first draft, an answer and the `Changed` marks show without a reload. Opening the Guide piece reads it once; a reload shows the same.
8. **States.** While the Guide is being read: the loading form the studio panel already uses. When the read fails: the panel's failed form with its retry, as the analysis panel does. No new state is designed here (pending row 297).
9. `apps/web/README.md` describes the Guide piece in its "Conversation pages" section, in the same style as the other panels.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a draft with no Guide, when `piece=guide` is open, then the panel reads `Ask for the Guide once the pieces are there.` and shows no section.
2. Given a Guide with entries and two open questions in Definitions, then the note line shows; the five titles show in order; `Definitions` reads `2 questions for you`; each question shows as `Question for you: <its text>` under its entry; a section written without questions reads `Written from the pieces`; a section with no entry reads `Not written yet`.
3. Given one question answered and the other dropped in a later turn, then the answered entry shows its new term and text with `Changed`; neither question shows; `Definitions` reads `Answered by you`.
4. Given a section still with one open question, then it reads `1 question for you`.
5. The foot line shows with the link `See them in Source`; pressing it puts `view=source` and `file=working-notes.md` in the address.
6. Clicking an entry and typing inserts nothing; the Guide holds no field and no button other than the link of point 5.
7. Given the Guide changes while the Conversation takes a turn, then the panel shows the change when the turn ends, without a reload.

## Constraints

- The web only reads the Guide (`GET /playbook-drafts/{id}/guide`); it never calls the routes that write or answer. Pages never call HTTP: a store and `services/` do; types come from `openapi.gen.ts` (generated).
- Only `@helios/ui` parts (`GuideSection`, `GuideEntry`, `GuideQuestion`, `ChangedMark` and existing ones); a look the library lacks is fixed in `packages/ui`, never restyled in the app. Tokens, not hex.
- No modal, no card; the same panel in every state; the header, the tabs and the strip of tickets 02/03 and 03/02 do not change.
- The texts of entries and questions are shown as the service gives them: the web rewrites, trims and reorders nothing.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Drafting, answering or dropping from the screen; editing the Guide by hand.
- The Source view itself and the working notes (ticket `04-working-notes-source-download`).
- The note in About that Publish is off while questions are open, and `Go to the Guide` (`05-about-and-publish/02`).
- A history of the Guide or of the answers.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (a test beside the studio panel's for each acceptance statement, with a faked Guide).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (the boundary test included).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
