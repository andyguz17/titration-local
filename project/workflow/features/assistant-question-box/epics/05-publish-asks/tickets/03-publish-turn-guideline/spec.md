# Ticket 03 · The Assistant's guideline for the Publish turn

Feature: `assistant-question-box` · Epic: `05-publish-asks` · Size: M · Depends on: `05-publish-asks/02-publish-always-on-starts-a-turn`, `01-question-box/04-box-in-the-conversation`

## Read first

- `docs/modules/12-playbooks/playbook-publish-asks/brief.md` (Behaviour, Scenarios), read with `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md`: decisions 4, 5, 6, L13 and L14 override the feature brief
- `AGENTS.md` (rules 1, 2, 9, 13, 15, 20, 21)
- `services/assistant/.agent/README.md` (how knowledge files are written) and `.agent/skills/TEMPLATE.md`
- `services/assistant/.agent/skills/product/playbook-studio/SKILL.md` (14-16, 62-70, 86 say the person publishes with the button)
- `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md` (14, 27: how a control kind is taught) and `.agent/agents/assistant.md` ("Asking the person", line 69 on controls)
- The ask tool as left by `01-question-box/03-ask-tool-carries-the-box`: title, questions with why, answers with a flag for the suggested or assumed one, own answer, foot sentence, last button, second action
- The MCP tools left by ticket 01 (what is open, assumption into rule, publish leaving analyses out, publish keeping assumptions, the waiting mark) and `titration_write_playbook_about`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` and `strands-assistant-harness.spec.ts` (how structure is tested)
- `docs/design/05-pending.md` rows 362, 364, 366

## Requirement

The Assistant knows what the Publish control means and has what it needs to carry it through. The knowledge goes in `services/assistant/.agent/skills/product/playbook-studio/SKILL.md` as a guideline of purpose and outcomes, with the product-drawn words as data:

- What the control is: the person pressed Publish on the playbook open on the right; publishing is in progress, never refused for something the Assistant can settle or ask.
- First it reads what is open. What it can write itself (purpose, questions it answers, the Guide) it writes without asking. What only a person can decide it asks, once, in this turn, through the question box: each assumption it made, and each analysis that no longer runs.
- What the box carries for Publish, drawn by the product: the title "Before I publish"; the foot sentence "Your answers become rules in the Guide."; the second, quiet action "Publish as it is"; an own answer offered on every question; the composer placeholder "Answer here, or pick an answer above". The question, its line of why and the answers are the Assistant's own.
- Its assumption is one of the answers and is flagged as assumed, so the box shows it picked with "Assumed".
- A question is about what the person sees in the numbers; it never mentions the Guide (decision 6). The line of why says what the answer changes.
- An analysis that no longer runs is one more question of the same box, naming the analysis, with exactly two answers: fix it, or publish without it.
- While it waits, the draft is marked as waiting with the number of answers; the mark is cleared when the wait ends.
- With the answers: each becomes a rule given by the person; when an answer differs from the assumption and changes a count, the analyses are run again before publishing and the Assistant has the result; then it publishes. "Publish as it is" publishes at once and keeps the assumptions. No Plan is proposed after the box: the last button approved (decision 4).
- With nothing open it publishes with no question.
- The lines that say the person publishes with the button and the old refusal reasons are corrected in the same file, and in any other knowledge file or README that repeats them.

## Acceptance

1. Given a turn started by the Publish control on a draft with two open assumptions (harness test with the tools stubbed), then the Assistant calls the ask tool once, with the title "Before I publish", the foot sentence "Your answers become rules in the Guide.", the second action "Publish as it is", one question per open item, an own answer offered, and on each assumption exactly one answer flagged as assumed.
2. Given that turn resumed with answers, then the tool that turns an assumption into a rule is called once per answered assumption and the publish tool is called after them; no Plan confirmation is requested.
3. Given that turn resumed with the second action, then the publish tool is called keeping assumptions and no rule is written.
4. Given a draft with nothing open, then the publish tool is called and the ask tool is not.
5. Given a draft with an analysis that does not run, then the ask carries a question for it with exactly two answers.
6. The knowledge-file checks pass: the skill stays within the limits of `.agent/README.md`, and the control kind is named in it.
7. In the running product: pressing Publish on a new playbook ends either in a box titled "Before I publish" or in a published playbook, never in a refusal.

## Constraints

- The Assistant is never scripted (AGENTS.md rule 21): the skill gives purpose, the tools, the product-drawn words and the outcomes; it fixes no sentence of the Assistant and holds no list of triggers. Never tell it what it cannot do or what used to exist.
- No prompt text in TypeScript; all knowledge is Markdown under `.agent/`, English, product vocabulary, under 150 lines with the essentials in the first 20.
- Tests depend on structure only: which tool was called, with which typed fields, in which order. No test reads the Assistant's prose.
- The orchestrator file stays generic; specifics of Publish live in the playbook-studio skill.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The box, the tool's shape and the web (epic 01, ticket 02).
- The service changes of ticket 01.
- Asking about assumptions while the person works (pending row 362).
- Wording the name, the purpose or the Guide (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that asserted the old instruction text are changed in this ticket.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
