# Ticket 02 · Publish is always on and starts a turn of the Assistant

Feature: `assistant-question-box` · Epic: `05-publish-asks` · Size: M · Depends on: `05-publish-asks/01-publish-no-longer-refuses`, `04-playbook-name-and-details/04-save-as-playbook-starts-a-turn`

## Read first

- `docs/modules/12-playbooks/playbook-publish-asks/brief.md` (Scope, States, Acceptance; boards P9 and P10), read with `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md`: decisions 4, 5, 6, L13 and L14 override the feature brief
- `AGENTS.md` (rules 1, 2, 3, 9, 10, 13, 15, 20, 21)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/pages/conversation/PlaybookPublish.tsx` (`GatedPublish` 43-55, `blockReason` 16-32, `PublishControl` 76), `PlaybookPanel.tsx` (213, 234), `PlaybookDetails.tsx` (`publishOffCopy`, `usePublishOffCopy` 94)
- `apps/web/src/stores/playbook-publish.ts` (`GATES`, `run` 76-104, `recordPublished` 59-73)
- `apps/web/src/services/assistant/assistant.contract.ts` (`TurnControl` 53-54), `apps/web/src/shell/turnControl.ts`, `apps/web/src/shell/controlWords.ts`, and the shared control request that `04-playbook-name-and-details/04-save-as-playbook-starts-a-turn` made from `useCreateReport.ts`
- `apps/web/src/shell/AssistantConversation.tsx` (114-117, the tag of a control turn), `apps/web/src/shell/playbookLines.ts`, `apps/web/src/shell/TurnChangedList.tsx`
- `apps/web/src/pages/conversation/ConversationComposer.tsx` (`studioNoteOf` 59-66) and commit `fee604085`
- `packages/ui/README.md` and `packages/ui/src/components/turn-summary/`
- The list of web consumers reported by ticket 01

## Requirement

In the playbook studio, Publish brings the Assistant in instead of publishing directly or being off.

- Publish can be pressed whenever the playbook has at least one analysis and something not yet published. It is off in two cases only: the playbook has no analysis, and right after publishing, when it reads "Published", until something changes. It never carries a note or tooltip saying why it cannot be pressed. "Publish this version" of a published playbook follows the same rule.
- Pressing Publish starts a turn of the Assistant through a control of its own kind, with the playbook as the item. The conversation shows the tag "You chose Publish" once, on the person's side, drawn from the control; the web no longer records a separate "chose" action for Publish, and no longer calls the publish endpoint itself. While any turn runs, Publish cannot start another.
- The notes "Publish is off: …" of Details and every use of the retired gate codes are removed from the web. Details is otherwise unchanged (decision 5).
- While a publish waits for answers, the header shows "Publishing · waiting for N answers" in the place of the Publish button ("1 answer" for one), read from the draft so it is there after a reload; the playbook on the right is unchanged. The note is a new part of `@helios/ui`.
- After publishing: the header subtitle reads "Playbook · version 1.0.0 · published for <Organization>"; the button reads "Published" and cannot be pressed; the version line reads "Version 1.0.0", "People get this version", "Published today <time>"; the line under the composer reads "Published. A change you ask for now makes the next version, not published until you choose Publish." What already exists is kept, not rebuilt.
- The turn's list of what changed ends with the line of the playbook's version and what it did, when the turn made one, and the line "Published for <Organization> and installed · version 1.0.0", with "See it in Playbooks" going to Playbooks. One list per turn.
- A publish that fails is told: the person sees that it could not be published and why, and Publish can be pressed again.

## Acceptance

1. Given a playbook with one analysis and no purpose, questions or Guide written, when the person looks at Publish, then it can be pressed and has no title or note explaining an off state.
2. Given that playbook, when the person presses Publish, then the conversation shows "You chose Publish" exactly once and a turn of the Assistant starts; no request to the publish endpoint leaves the browser.
3. Given a playbook with no analysis, then Publish cannot be pressed.
4. Given Details open on an unpublished playbook, then no text starting with "Publish is off" is on the page.
5. Given a publish waiting for 2 answers, then the header shows "Publishing · waiting for 2 answers" where the button was, before and after a reload; with 1 it reads "waiting for 1 answer".
6. Given a published playbook with nothing changed, then the button reads "Published" and cannot be pressed, and the subtitle, the version line and the line under the composer read as worded above.
7. Given the turn that published, then its list of what changed is one list whose last line reads "Published for <Organization> and installed · version 1.0.0".
8. Given a publish the service refuses or fails, then the conversation or the header says it could not be published, and Publish can be pressed again.

## Constraints

- The app composes and the library draws: the waiting note is built in `packages/ui` with a story, exported from its index and added to the library map of the ui skill; no custom CSS or hand-rolled control in `apps/web`.
- The control kind is added to the `TurnControl` union and to both records of `turnControl.ts`; the words come from `controlWords.ts`. The hidden prompt of the control says what the person pressed, not how the Assistant must answer (AGENTS.md rule 21).
- Copy exactly as in this spec; vocabulary of AGENTS.md rule 9. Boards P9 and P10 are followed where the decisions do not override them; the sentence P9 draws under the composer is a board caption and is never shown.
- Tests that assert the retired behaviour (a disabled Publish with a reason, the direct publish, the recorded "chose" action for Publish) are changed in this ticket, with no compatibility path. Looks are not tested.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The box and its behaviour (epic 01); what the Assistant asks and does in the turn (ticket 03).
- Any change to the fields of Details.
- The orb in the top bar and the tag in the list of conversations while a question waits (`assistant-question-waiting-mark`).
- Publish for every Organization.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `test`, `pnpm --filter @titration/web check` and `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
