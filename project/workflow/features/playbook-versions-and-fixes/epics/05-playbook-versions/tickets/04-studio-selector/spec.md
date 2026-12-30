# Ticket 04 · The studio of a published playbook: the selector

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Size: L · Depends on: `05-playbook-versions/02-publish-again-and-choose`

## Read first

- `AGENTS.md` (rules 2, 9, 20) and `.agents/skills/ui/SKILL.md`; `docs/decisions/0012-helios-ui-component-library.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/brief.md` (decisions 1 to 5, 7, 9)
- `../01-versions-stored/spec.md` and `../02-publish-again-and-choose/spec.md`: the fields, routes and codes, exactly as written there
- Boards, each with its folded board in `docs/design/mockups/conversation-first/project/`: A1 `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/proposal/project/Main.dc.html`, A2 `…/proposal/project/Version-Menu.dc.html`, A3 `…/proposal/project/Republished.dc.html`, A4 `…/proposal/project/Publish-Asking.dc.html`; exact copy in `…/proposal/build.py` (`runline`, `NOTPUB`, `INST`, lines 101 to 123 and 205 to 222). The existing boards `Studio-Published` and `Studio-Publish-Failed` in the same canvas.
- `packages/ui/src/components/version-list/` (`version-line.tsx`, `version-list.tsx`, stories, test)
- `apps/web/src/pages/conversation/`: `ArtifactVersionLine.tsx`, `AnalysisVersionLine.tsx`, `AnalysisVersionView.tsx`, `PlaybookPanel.tsx`, `PlaybookPublish.tsx`, `PlaybookPieces.tsx`, `PlaybookAbout.tsx`, `PlaybookSource.tsx`, `GuideView.tsx`, `ConversationComposer.tsx` (`STUDIO_NOTE`)
- `apps/web/src/stores/playbook-draft.ts` (`draftInStudio`), `playbook-publish.ts`, `apps/web/src/services/playbook-drafts`, `apps/web/src/shell/useConversationStudio.ts`, `useOpenPlaybook.ts`, `PlaybookPublishedLine.tsx`, `AssistantConversation.tsx` (where the published line is placed), `PlaybookStudioPublish.test.tsx`

## Requirement

After Publish the conversation stays the studio, and one selector under the header says everything about versions. The web shows what titration answers; it never works out a version number, a "what changed" line or what differs.

**The studio stays.** `draftInStudio` holds a published draft too: the panel, its tabs, the strip, About and the Guide work as on a draft being made, and the draft is read again after every turn, as today.

**Header** of a published playbook:

| State | Subtitle | Button |
|---|---|---|
| No change, the working draft shown | "Playbook · version {version} · published for {Organization}" | none |
| `unpublishedChanges`, the working draft shown | "Playbook · version {version} published · 1 change not published" ("{n} changes not published"; n is the length of `changes`) | "Publish changes" |
| A stored version shown that is not the one people get | as the row above it would read | "Publish this version" |

No "Installed" tag in the header and no Discard bin, whatever the state. "Publish changes" is off, with the gate's reason as its title, as Publish is today (`…/publish-checks`, read again after each turn). While a publish runs the button reads "Publishing…". A draft never published keeps its header (ticket `04-studio-clarity/04-draft-versions` owns its texts).

**The selector**: a line under the header, only for a published playbook, built with `VersionLine` and `VersionList` through `ArtifactVersionLine`, fed by `GET /playbook-drafts/{id}/versions` (read when the panel opens, after each turn and after each publish).

- Left: "People get this version" when the version shown is the one people get; else "People get version {version}".
- The button: "Version {x}", x the version shown. With nothing chosen, the version shown is the first item of the list (the not published one when there is one, else the newest).
- After the button, a tag: "Not published" (muted) for the item with `notPublished`, "Installed" (ok) for the item with `installed`, none otherwise. Then the item's `whatChanged` and its `at` as the analysis line writes a time.
- Open (A2): the label "Versions" and one row per item, newest first: "Version {x}", its tag, its time, its `whatChanged`. A row carries no "Latest" tag.
- The list while it is read and when it cannot be read: the texts `ArtifactVersionLine` already has.

`@helios/ui` gains what the boards add and the components lack, as optional props that leave the analysis and report lines unchanged: a text at the left of `VersionLine`, a tag after its button, a tag on a `VersionList` row in place of "Latest", and the earlier state decided by the caller. Each with a story and a test, per ADR 0012.

**An earlier version chosen.** The address keeps it (`version`, among the studio's parameters), so a reload shows it. The line takes the earlier-version look and offers "Back to version {x}", x the first item. Everything is read-only and comes from the stored version, never from the working draft:

- Page: the strip from `GET …/versions/{version}` (`pieces`); an analysis piece at its packaged version as `AnalysisVersionView` shows a version of an analysis; the Guide from `…/versions/{version}/guide`, with no Changed marks; no Add button.
- About: name, what it is for, the questions, what is inside and the labels of what it needs, from the same read; nothing is editable.
- Source: `…/versions/{version}/files` and `…/files/{path}`.
- The composer keeps working and its messages change the working draft, as always.

"Publish this version" calls `POST …/versions/{version}/publish`; then the list is read again, the chosen version stays shown with "Installed" and "People get this version", and the button goes. When the first item is a stored version that people do not get (after going back, with nothing changed), the same button shows without choosing anything.

**The line under the composer.** Published with `unpublishedChanges`: "You are changing a published playbook. People keep version {version} until you choose Publish changes." Published with none: no line. Never published: `STUDIO_NOTE`, unchanged.

**The thread.** One line per entry of `publications`, each placed after the turn at or before its `at` as the single line is placed today: "Published for {Organization} and installed · version {x}", or the existing not-installed wording with `missingCount` when `installed` is false. "See it in Playbooks" follows the last one only.

**A publish that does not work** follows `Studio-Publish-Failed`: the existing note "Could not publish" with "Try again", shown for a published playbook too; nothing else changes on screen and the selector still names the version people had. A gate at the press reads the checks again; `nothing_to_publish` and `version_already_published` read the draft and the list again and show no failure. `requirements_not_met` shows the note with "Your data is missing something this version needs. Nothing was published."

**Loading and unavailable** follow the existing studio (`ReadNotShown`, `NOT_SHOWN`); a stored version or one of its pieces that cannot be read uses the same texts.

Each piece of a published playbook says its versions with the draft's fields: in the strip "Analysis · version {version}" and the mark "Changed" when `changed`; on the preview line "Version {version} · published with version {publishedVersion} · preview with {Organization} data" when they differ, "Version {version} · published · preview with {Organization} data" when equal. If `04-draft-versions` already draws the first part, extend it, do not draw it twice.

Add one row to `docs/design/05-pending.md` for what no board draws: the earlier version shown read-only (Page, About, Source), the `requirements_not_met` sentence, and the header while an earlier version is shown.

## Acceptance

1. After Publish the panel stays, the selector reads "People get this version", "Version 1.0.0", "Installed", "First published"; no header tag, no button, no bin; the thread has the published line once.
2. After a change: the subtitle, "Publish changes", the selector ("People get version 1.0.0", "Version 1.1.0", "Not published", the line of what changed), the composer line and the piece's "Changed" are as above.
3. The open list shows both versions with their tags and lines; Escape closes it.
4. "Publish changes" ends with a second thread line for 1.1.0, the selector on 1.1.0 "Installed", no button and no composer line.
5. Choosing 1.0.0 shows its pieces read-only with "Back to version 1.1.0" and "Publish this version"; a reload keeps it; "Back to version 1.1.0" returns.
6. "Publish this version" makes 1.0.0 the installed one; 1.1.0 stays listed; a third thread line names 1.0.0.
7. A failed publish shows "Could not publish" with "Try again" and leaves the selector as it was.

## Constraints

- Vocabulary (rule 9) and the UX rules: no modal, no card, no overflow menu; the selector is the one place that says Installed.
- No version arithmetic, no derived "what changed" and no comparison of pieces in the web.
- Rule 20: in `PlaybookStudioPublish.test.tsx`, "shows the published form after Publish" and any test that expects the studio to close, the header "Installed" badge or `draft_published` handling are rewritten; say which in the report. New tests in `apps/web/src/shell/PlaybookStudioVersions.test.tsx`, by these names: "keeps the studio after Publish and says the version in the selector", "offers Publish changes when something differs", "shows an earlier version read-only and publishes it", "keeps the version people get when a publish fails".
- Follow the existing structure of the workspaces; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Playbooks page (ticket 05); a draft never published (epic 04); Try it; deleting a version.
- Any change in titration, the Assistant or the MCP server.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass or were changed under rule 20.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Console warnings carry ids and a status only.
- Nothing committed; the report lists the files touched and the tests changed or deleted.
