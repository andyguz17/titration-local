# The Assistant's question box, saved work first, and Publish that asks

Slug: `assistant-question-box` · Created: 2026-12-17 · Branch: `feat/assistant-question-box` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-question-box` · Slot: 9

## Request

"assistant opens saved (does this ticket still make sense? Check)". During the briefing the owner widened it: plan `assistant-asks-which-saved` here too, bring the planning of `assistant-question-box` and `playbook-publish-asks` from another session, and bring `playbook-auto-name-and-details` because Publish depends on it. Five features, one pull request, five board cards closed.

Feature briefs (the first "Read first" of every ticket of that feature):

- `docs/modules/01-conversation/assistant-question-box/brief.md`
- `docs/modules/02-analysis/assistant-opens-saved/brief.md`
- `docs/modules/02-analysis/assistant-asks-which-saved/brief.md`
- `docs/modules/12-playbooks/playbook-auto-name-and-details/brief.md`
- `docs/modules/12-playbooks/playbook-publish-asks/brief.md`

Where a decision below differs from a feature brief, the decision wins; ticket `04-playbook-name-and-details/05-boards-and-briefs-without-the-guide` corrects the briefs.

## Understanding

When the Assistant needs a decision only the person can make, it asks in one box inside the conversation, one question at a time, and the answers then read as the person's own message. A question the person already saved an analysis for opens that saved analysis with today's data and says which; when several fit equally, the Assistant asks which one in the box. In the playbook studio the Assistant names the playbook and writes what describes it without being asked, and Publish is never off on a playbook with an analysis: it brings the Assistant in, which asks what it assumed and then publishes.

## Scope

In:
- The question box, the tool the Assistant asks with, the answers as the person's bubble, the composer while a question waits
- A free question opens the saved analysis that fits, on its latest version, with today's data, with the line that says which
- The question "Which one do you want to work on?" and "Open a different one"
- The playbook's name and details written and kept by the Assistant; who gave the name; assumptions stored as assumptions
- Save as playbook and Publish start a turn of the Assistant; Publish asks through the box, then publishes
- Boards, briefs and ADR corrected where the owner changed a decision (the Guide is not shown in Details)

Out:
- `assistant-way-forward`, `report-asks-which-analysis`, `playbook-studio-topic-tabs`, `assistant-question-waiting-mark`: other features that use the box; nothing of theirs is built or stood in for
- A change to the Details view: it stays as built today (decision 5)
- Asking about assumptions while the person works: only at Publish (decision 6); asking earlier is a pending row
- `start-saved-per-question`, `analysis-earlier-version`, `loader-always-centred`
- The search field inside the box (R5): it belongs to `report-asks-which-analysis`
- A release: the feature ends at its pull request

## Decisions from the briefing

Decided by the owner (2026-12-17):

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Does `assistant-opens-saved` still make sense? | Yes. Nothing reuses a saved analysis today; the Assistant always starts a new one from the playbook | ADR 0043 point 7, board A24 unchanged |
| 2 | Four saved analyses fit equally: which opens? | Nothing is invented: the Assistant asks which, so `assistant-asks-which-saved` and the box are built in the same pull request | No stand-in for another feature |
| 3 | Where does "Something else…" show? | Only in a box with a foot (Next or a final button). In a box where picking a row is the answer, the person writes in the composer | It is what the boards draw (P9 only) |
| 4 | After the box is answered, is there also a Plan to approve? | No. The last button says what will be done and pressing it approves. When the Assistant can settle everything alone it works, or proposes a Plan, as today; the box appears only for what it cannot settle. When to ask is the Assistant's judgement | One confirmation, no script |
| 5 | Is the Guide shown in Details? | No. The Guide is instructions for the Assistant. Details stays as it is built today; the Assistant still writes the Guide and keeps it up to date; it is readable in Source as today. This replaces the decision of 2026-12-11 "it lives in Details" | The person needs name, purpose and questions |
| 6 | When does the Assistant ask about its assumptions? | Once, at Publish. Each question is about what the person sees ("Do cancelled orders count as pending?") and never mentions the Guide | The person planning an analysis knows nothing of the Guide |
| 7 | Save as playbook: when are name and details written? | At once: the button brings the Assistant in, which writes the name, purpose, questions and Guide from the analysis without asking the person | It already knows the analysis |
| 8 | How many pull requests? | One, with the five features | Owner's choice |

Settled by logic, reported to the owner with the structure (approved 2026-12-17):

| # | Point | Settled as |
|---|---|---|
| L1 | An answer typed in the composer while a box waits | It answers the question in view and the box goes to the next one; on the last (or only) question it sends all the answers |
| L2 | "Next" or the last button with nothing picked and nothing typed | Disabled |
| L3 | Stop, or a new turn, while a question waits | "Not answered", as today |
| L4 | A saved analysis opened from a second conversation | It is shown there and stays in the conversation that made it, as asking from the Library already does today; nothing moves `conversation_id` |
| L5 | A teammate's saved analysis fits | It opens too; the line says "saved by <name>" in the place of "your saved analysis" |
| L6 | A question in a conversation that already has an analysis open | As today: answered from the open analysis |
| L7 | The saved analysis cannot be run on today's data | It opens with its last data and the Assistant is told so; a failure is always told |
| L8 | The few words that set each saved analysis apart in the box | Written by the Assistant for the question |
| L9 | "Open a different one" | The same question, with every saved analysis that fits, the open one included |
| L10 | Fields the person typed in | Only a name given by the person is fixed; the Assistant keeps everything else up to date |
| L11 | "Named this playbook…", "Wrote what it is for…", "Renamed by you…" | Lines in the turn's list of what changed, not lines between paragraphs |
| L12 | Marks in Details | None: no "Written by the Assistant", no count of assumptions; Details is unchanged. "named by the Assistant · double click to rename" shows in the header only |
| L13 | "Publish as it is" | Publishes at once; the assumptions stay stored as assumptions and are asked again at the next Publish |
| L14 | The Publish gates `no_guide`, `no_purpose`, `no_questions`, `open_questions`, `piece_does_not_run` | They no longer refuse: the Assistant writes what is missing in the Publish turn, asks what is open, or publishes without the analysis that does not run. `no_analysis` and `name_taken` still refuse |

The Assistant is never scripted (AGENTS.md rule 21): tickets give it tools, data, context and a guideline with the two outcomes; no ticket fixes its words. Tests depend on structure (a tool call, a typed field), never on prose.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | The box, the answers bubble, the 18 px orb, the waiting note in the playbook header, the name mark | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `src/components/turn-summary/`, `src/components/composer/composer.tsx`, `src/components/plan/plan.tsx`, `src/components/options/option-choice.tsx` |
| `services/assistant` | `ask_person` carries the box; guidelines; control kinds; turn record | `services/assistant/README.md`, `.agent/README.md`, `src/conversation/tools/ask-person.ts`, `src/conversation/turn.ts`, `src/conversation/infrastructure/client-tools.ts`, `docs/decisions/0018-assistant-contract.md`, `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` |
| `apps/web` | The box in the conversation, the client tool that opens a saved analysis, lines of the turn, composer lines, Publish and Save as playbook as controls | `apps/web/README.md`, `src/shell/AssistantQuestionView.tsx`, `src/stores/assistant.question.ts`, `src/shell/showAnalysisVersion.ts`, `src/shell/turnControl.ts`, `src/pages/conversation/useCreateReport.ts`, `src/shell/savedVersionLines.ts`, `src/shell/TurnChangedList.tsx`, `src/pages/conversation/ConversationComposer.tsx`, `src/pages/conversation/PlaybookPublish.tsx`, `src/stores/playbook-publish.ts`, `src/pages/conversation/useStartPlaybook.ts`, `src/pages/conversation/PlaybookPanel.tsx` |
| `services/titration` | Library facts per item; who named a playbook; assumptions in the Guide; Publish gates | `.agents/skills/backend/SKILL.md`, `Titration.Application/Analyses/ListLibrary/`, `Titration.Application/Analyses/Pages/LibraryListDto.cs`, `Titration.Domain/Playbooks/Drafts/PlaybookGuide.cs`, `Titration.Application/Playbooks/Drafts/PublishGates.cs`, `Titration.Application/Analyses/Pages/TitleNaming.cs`, migration `050_page_analysis_title_set_by.sql` |
| `services/mcp` | Tools give the new facts; links point to the caller's conversation | `services/mcp/Titration/PageAnalysisVersionTools.cs`, `PageAnalysisTools.cs` (`LinkTo`, 406-415), `PageReportTools.cs` 433-435 (precedent), `PlaybookDraftTools.cs`, `PageAnalysisNameTools.cs` |
| `docs/` | Boards P8 and P9, the five briefs, ADR 0018, ADR 0038 amendment, pending rows, canvas | `.agents/skills/refine-canvas/`, `docs/design/03-artifacts.md`, `docs/design/mockups/reference_shots.py` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-question-box` | The Assistant asks in one box, one question at a time; answered, it is the person's message | 4 |
| `02-saved-analysis-opens` | A free question opens the saved analysis that fits with today's data and says which | 4 |
| `03-asks-which-saved` | When several fit equally the Assistant asks which in the box; "Open a different one" asks again | 2 |
| `04-playbook-name-and-details` | The Assistant names the playbook and writes its details unprompted; the person's name is kept | 5 |
| `05-publish-asks` | Publish is never off on a playbook with an analysis; it asks the assumptions in the box and publishes | 3 |

## Design gaps recorded

Rows added to `docs/design/05-pending.md` on `feat/assistant-question-box` (numbers in that file): the settled points L1, L2, L5, L7, L9, L13 that no board draws; asking about assumptions before Publish, open until there is feedback from use; boards P8, P9, P21 and A25 to redraw.

## Open questions

None. The briefing does not end with open questions.
