# Ticket 02 · The count on the line and its click to the next part

Feature: `analysis-new-mark` · Epic: `01-mark-and-count` · Size: M · Depends on: `01-mark-and-count/01-marked-part`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` (keyboard reach, focus ring from tokens, no hand-rolled button)
- `docs/modules/02-analysis/analysis-new-mark/brief.md` ("The line under the header", S2, S6) and `reference/Proposed-Kept-A.png`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-new-mark/brief.md` (decisions 2 to 5, 8, 11)
- `docs/design/mockups/conversation-first/project/conversation-first.css`, rule `px-seen`; `Proposed-Kept-A.dc.html`, the `cv-runline` line (order of the line)
- `packages/ui/src/components/version-list/version-line.tsx` and its tests and story
- `apps/web/src/pages/conversation/ArtifactVersionLine.tsx`, `AnalysisVersionLine.tsx`, `AnalysisVersionView.tsx`, `AnalysisPageFrame.tsx`
- `apps/web/src/artifact-frame/messages.ts`, `useArtifactFrameHost.ts`, `frame/main.tsx`, `frame/page-view.tsx` and their tests; `apps/web/README.md` (the frame and its messages)

## Requirement

The line under the header of an analysis says how many marked parts the page has and takes the person to them.

## Acceptance

1. With marked parts on the page, the line shows, after the sentence of what the version changed and its time, a 7 px dot in the strong accent token and the text "N new in this version" (12 px, weight 600, accent text token), on the same line. N is the number of marked parts drawn (ticket 01, acceptance 3): "1 new in this version", "2 new in this version".
2. With no marked part the line shows no count and no dot.
3. The count is a control: reachable with Tab, activated with Enter and Space, with the focus ring and the hover of the product's text links (pending row 334).
4. The first activation scrolls the page inside the frame so the first marked part is in view; each further activation goes to the next marked part in page order; after the last it goes back to the first.
5. The scroll honours reduced motion (no smooth scrolling when the system asks for reduced motion).
6. The count is right after a reload and after the page inside the frame is drawn again.
7. The version line of a report and of a playbook shows no count.

## Constraints

- The count carries `data-slot="new-count"`.
- The count is a slot of `VersionLine` in `@helios/ui`; no custom CSS in the app. `VersionLine` is shared with reports and playbooks: they pass nothing and look as before.
- The marked parts live inside the sandboxed frame and the line outside it: the frame tells the host how many parts it drew and the host asks the frame to go to the next one, through the existing message contract of `apps/web/src/artifact-frame/messages.ts` (validated keys, documented in `apps/web/README.md`). No other channel.
- Copy exactly "N new in this version"; the singular and the plural read the same.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Hiding the count for an earlier version (ticket 03).
- A count for the playbook studio or reports.
- Any button at the foot of the page.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that asserted what this ticket retires is changed or removed here (AGENTS.md rule 20), with no compatibility path left.
- `pnpm check`, `pnpm test` and `pnpm build` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that describes what was removed.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
