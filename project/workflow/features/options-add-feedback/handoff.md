# Issue 778 handed to preview-eye-travel (2026-12-22)

Andy's decision: issue #778 is worked in the same feature and the same pull request as #776 (`feat/preview-eye-travel`), so one PR closes both and nothing overlaps. `/analyze 778` stopped here: no worktree, no slot, no tickets, no pending rows were created for `options-add-feedback`. This folder holds only the proposal sources.

## The issue in one paragraph

In a Conversation, pressing "Add the N chosen" or "Add all N" in the box of options makes the box vanish with no sign of work, and when the version lands the page of the analysis does not go to the new parts. Issue #778 lists 14 strict manual validation steps.

## Design approved by Andy (proposal canvas, "me agrada como se ve")

Canvas: https://claude.ai/artifact/37HFLWjcL9Duga9SgXzXfp (slug `1112c0ab-b88d-40a0-b4e6-a69524da706b`, title "Analysis · proposal 2026-12-22", private). Board `Add-Chosen.dc.html`, 14 s loop. Sources: `proposal/build.py` (composes from `gen/after_demo/block6.py`), `proposal/project/`, `proposal/shots.py` (local stills at given seconds). The canvas is yours to fold and delete.

Adding the chosen options follows the same language as adding a preview (your boards):

1. Click: the controls of the box go off (busy on the primary) and the page of the analysis goes to the place.
2. The space opens with the dashed prism frame turning, labelled "Being added to the analysis".
3. Each chosen option travels from the box (prism border) and settles in the frame, one after another. The one in view leaves from its large card, the others from their small ones.
4. The box goes; the thread shows "You chose …" and a live line of work "Adding the 2 chosen to the analysis".
5. The frame keeps turning while the Assistant writes the version (seconds, unlike a preview, which is immediate). This is the one new state.
6. Version drawn: the frame folds into the rule, the flash, "New in version 2" pops; the line under the header shows the count.

Also approved: the "New in version N" tag in the three colours (soft tint, drifting), already relayed to you.

Andy's corrections on the way, to respect:
- Charts in the page of the analysis are drawn at the page's scale (`cv-chart`, viewBox 708, 11 px text), never the box's small drawing stretched. Board A31 `Options-Chosen` has that defect today (`CHOSEN_FIGS` uses `px-mini` at 520 px); fix it when folding.
- Parts never appear "from nothing"; the first proposal (box goes, work line, parts appear and the page scrolls) was rejected for that.
- A canvas whose first board is the animated one showed frozen to him; a still board first fixed it (your tip).

## Findings from the code (read only, not reproduced)

- No live work line is possible today: `apps/web/src/shell/trace.ts:60` counts a turn as running only while `turn.answer === ""`, and `offer_options` always streams an answer before pausing. A text alone in `liveText` shows nothing. "Drawing more options" (board A43) is probably broken the same way; `trace.test.tsx:150` asserts the current rule.
- The box stays busy until the first SSE event of the resume (`assistant.ts:257-266`, 10 s limit), then `markResumed` (`assistant.ts:413-416`) clears `waitingFor` and the box goes (`AssistantConversation.tsx:90`).
- A reveal is already asked for on every version the Assistant writes (`useRevealWhenWritten`, `ShownPageFrame.tsx:73-99`). Candidates for it not happening: (A) the "person scrolled" flag is cleared only when `asking` turns true and `waiting` counts as asking, so a scroll made while choosing suppresses the reveal after Add; natural hook: `changeAsked(analysisId)` in `answerOffer` for a `chosen` reply, reading `analysisId` from `waitingFor` before `markResumed`. (B) when the newest version was made in the same turn as the offer, the add continues that version, the number does not rise and nothing is revealed. (C) with an earlier version or Source open, `answerOffer` does not bring back the newest version in Visual (issue step 9 has no code).
- No event carries a version number; the web learns it from `rereadAfterWrite` (`assistant.ts:455-464`), and the new page is drawn after `page_check` passes (`pages/conversation/shownPage.ts:42-50`).
- Adjacent new parts are joined into one mark and counted once (`packages/ui/src/page/new-mark.tsx`, brief 02-analysis Decision log v14 point 2): two chosen options read "1 new in this version", not "2" as issue step 4 says. The board draws 1.
- A false "Not sent" is possible when the first event takes over 10 s while the service already claimed the turn.
- Cancel must show no "Adding…" line; `step.choice` tells chosen from cancelled.
- Tests around it: `shell/AssistantOptionsBox.test.tsx`, `shell/ConversationOffer.test.tsx`, `stores/assistant.offer.test.ts`, `shell/trace.test.tsx`, `pages/conversation/useRevealWhenWritten.test.tsx`, `stores/page-frame.test.ts`, `frame-test/part-in-view.spec.ts`.

## Design sources that touch it

Boards A20, A21, A42 (before), A31 and A34 (after), A32 (cancel), A43 (work line), A15/A44/A45 (yours). ADR 0045 (one change, one version, at the offered place) and 0046. Brief `docs/modules/02-analysis/assistant-options-carousel/brief.md` says after Add "the box goes"; `analysis-new-mark` said "no arrival motion" on a new part, which your feature already reopens. Pending rows near it: 330, 357, 358, 360.

## Open with Andy (asked, not answered)

What the person sees when the add fails after the pieces travelled. My recommendation, A: the frame closes, the pieces leave, the page is as it was; the turn says it failed with Retry; the box does not come back (web only). B, the box comes back with its ticks, needs the Assistant service because the call is already answered (`assistant.offer.ts:53-55`). Tied to it: a reload while adding can leave neither box nor parts (issue step 11); that also needs the service, and I would leave it out as its own issue.

## Settled by logic (tell Andy, do not ask)

- Work line words: "Adding the N chosen to the analysis"; for "Add all N" the same with N.
- The page goes to the place at the click (the person's own act). When the version is drawn it does not move a person who scrolled meanwhile.
- Reduced motion: no travel, no turning; the scroll is instant (already so in `part-reveal.ts:94`).
- Nothing travels when the analysis is not in view in Visual or the option is out of view (pending row 358, same rule as a preview).
- Options with no drawing (filters, board A34): no travel; the line of work only.
- On Add with an earlier version or Source open, the newest version opens in Visual.
- The reveal must also happen when the version number does not rise (case B above).
