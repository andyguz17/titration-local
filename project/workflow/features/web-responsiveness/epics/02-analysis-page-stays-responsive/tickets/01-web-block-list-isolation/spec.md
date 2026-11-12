# Ticket 01 · The block list ignores text deltas

Feature: `web-responsiveness` · Epic: `02-analysis-page-stays-responsive` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 2, 9, 13, 18)
- `.agents/skills/ui/SKILL.md`, `.agents/skills/commit-and-pr/SKILL.md` (the ROADMAP line)
- `docs/design/modules/02-analysis/brief.md`, Decision log v6
- `apps/web/src/pages/analyses/BlockList.tsx` (lines 71-91), `askedBlock.ts` (line 9), `useBlockConversationCounts.ts` (15-16)
- `ROADMAP.md`, line 104
- GitHub issue #124

## Requirement

`BlockRows` reads the asked block and the per-block Conversation counts through selectors that change whenever any Conversation changes, so the block list renders on every text delta. When the ticket is done, the block list renders only when the asked block id or a per-block count actually changes; a text delta in any Conversation renders it zero times. The marks and counts it shows are the same as today. `ROADMAP.md` moves the #124 line out of "Decided fixes" to the shipped section, in that file's format.

## Acceptance

Each statement is covered by a test in `apps/web/src/pages/analyses/BlockList.isolation.test.tsx` whose title is the quoted text.

1. "a text delta does not render the block rows": with a Conversation asked from block 3, 50 deltas on its last turn render `BlockRows` zero more times.
2. "asking from another block moves the mark": the asked mark moves from block 3 to block 5 when a Conversation is asked from block 5.
3. "a new Conversation on a block raises its count by one".
4. `ROADMAP.md` no longer lists the #124 line under "0 · Decided fixes" and lists it once in the shipped section.

## Constraints

- Another feature (`health-version-and-fixes`) adds an "Add block" footer to `BlockList.tsx`: change only what the selectors need, do not reorder or reformat the file (AGENTS.md rule 18).
- No markup or copy change. `scrollIntoView` of the selected row keeps running only on selection change.
- Tests count renders; none asserts elapsed time. No new dependency.

## Out of scope

- The re-render of the block list on each keystroke in the code editor (issue #31, measured separately).
- Serving query rows in windows (#116).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
