# Ticket 03 · Install, Remove and Try it now

Feature: `playbook-install-and-use` · Epic: `04-playbooks-page` · Size: M · Depends on: `04-playbooks-page/02-list-and-detail`, `03-install-and-remove/02-install-and-remove`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md` (Scope: Install, Remove; scenarios S3 and S6)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` (decisions 7, 8, 9, 11; "Contracts fixed here": `POST /playbooks/{id}/install` with its status codes, `DELETE /playbooks/{id}/install`, `GET /playbooks?fresh=true`, and "Copy")
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` and `apps/web/README.md` (sections "Rules", "Stores": the paragraphs on the `assistant` store and `startConversation`)
- `docs/design/modules/12-playbooks/brief.md`, "Walkthrough and why" point 2
- Artboards in `docs/design/mockups/conversation-first/project/`: `Playbooks-Installed.dc.html` (P2), `Playbooks-Installing.dc.html` (P12), `Playbooks-Install-Failed.dc.html` (P13), `Playbooks-Unchecked.dc.html` (P14)
- The page, store and service of ticket 02: `apps/web/src/pages/playbooks/`, `apps/web/src/stores/playbooks.ts`, `apps/web/src/services/playbooks/`, `apps/web/src/shell/PlaybooksPage.test.tsx`
- `apps/web/src/shell/useStartConversation.ts` (how Start starts a Conversation with a first message and goes to it), `apps/web/src/pages/conversation/WaysToStart.tsx` (a caller that starts one from a picked item), `apps/web/src/shell/StartPage.test.tsx` (how that path is tested)
- `apps/web/src/services/http/` (`HttpError` and its `code`: how a rejection code of the service is read)
- `packages/ui/src/components/requirement-line/` (the danger and warning lines with the action)

## Requirement

On the detail of the Playbooks page a person installs a playbook, removes it and asks one of its questions.

**Install.** Pressing `Install` sends `POST /playbooks/{id}/install`. While it runs, as P12: the button reads `Installing…` and is disabled, and the playbook's row is tagged `Installing`. Then, by the answer:

| Answer | What the person sees |
|---|---|
| 200 | As P2: `Installed just now` and `Remove` in place of Install; `Try it now` in place of `Questions it answers`; the row is tagged `Installed`; Installed goes up by one and Available down by one |
| 409 `view-name-taken`, 502 `views-not-made`, and any failure not named in this table (no answer, 500) | As P13: a danger line with `Not installed` and `Something it needs could not be prepared in your data. Nothing was changed.` `Install` is enabled again and the row has its earlier tag |
| 409 `requirements-not-met` | No line. The list and the detail are read again and show what the service now says (Install disabled, the missing requirement) |
| 503 `requirements-unchecked` | The unchecked state below |
| 409 `already-installed` | No line. The list and the detail are read again and show the playbook installed |
| 404 | The list is read again; the detail says the playbook does not exist (ticket 02) |

**Unchecked** (P14). When the playbook's `state` is `unchecked`, or Install answered 503: a warning line with `Your data could not be checked just now`, `Install waits until it is.` and the action `Check again` at the right; `Install` is disabled. `Check again` reads `GET /playbooks?fresh=true` and then the detail again; while that runs the action is disabled. When the answer no longer says `unchecked` the line goes away and the page shows the new state; when it still does, or the read fails, the line stays.

**Installed.** Whenever the playbook's `state` is `installed`: `Remove` is enabled and the questions are listed under `Try it now`, each one an action. `Installed just now` shows only for a playbook installed during this visit to the Playbooks page, and stays until the page is left or the playbook is removed.

**Remove.** Pressing `Remove` sends `DELETE /playbooks/{id}/install` at once, with no confirmation (installing again undoes it). On 204 the list and the detail are read again: `Install` is back, the questions are under `Questions it answers` as plain text, the row has its tag of before and the counts move back. While it runs `Remove` is disabled. If it fails: a danger line with `Not removed` and `Nothing was changed.`, and `Remove` enabled again.

**Try it now.** Clicking a question starts a new Conversation with that question as its first message, through the same path Start uses for a typed message, and takes the person to `/conversations/<id>`. Nothing else is sent with it (no command, no documents). When the Assistant cannot create the Conversation, the person lands on the Conversation that is not created yet with the question kept, exactly as from Start.

A danger line goes away when the person presses Install or Remove again or selects another playbook.

## Acceptance

1. With `example-lab-reports-by-status` not installed, pressing `Install` on its detail ends with `Installed just now`, a `Remove` button, the title `Try it now` over the playbook's questions and no `Questions it answers`; its row is tagged `Installed`; the filter reads Installed 1 more and Available 1 less than before.
2. Clicking a question under `Try it now` opens `/conversations/<id>` and the first message of that Conversation is the question, word for word.
3. Back on `/playbooks/example-lab-reports-by-status` after leaving the page, the playbook shows `Remove` and `Try it now` and no `Installed just now`.
4. Pressing `Remove` asks nothing and ends with `Install` enabled, `Questions it answers`, the row tagged `Ready to install` and the counts as before the install. `GET /playbooks/example-lab-reports-by-status` then has `state` `ready`.
5. Component tests in `apps/web/src/shell/PlaybooksInstall.test.tsx` with these exact names pass:
   - `shows Installing… and tags the row Installing while the install runs`
   - `shows Not installed and enables Install again after 409 view-name-taken`
   - `shows Not installed and enables Install again after 502 views-not-made`
   - `reads the list and the detail again after 409 requirements-not-met`
   - `shows that the data could not be checked after 503 requirements-unchecked`
   - `shows that the data could not be checked for a playbook that is unchecked`
   - `Check again reads the list with fresh=true and then the detail`
   - `removes at once without asking`
   - `shows Not removed when Remove fails`
   - `starts a Conversation with the question picked under Try it now`
   - `sends install and remove for the Organization of the session`
6. The exact texts are on the page in their states: `Installing…`, `Installing`, `Installed just now`, `Not installed`, `Something it needs could not be prepared in your data. Nothing was changed.`, `Your data could not be checked just now`, `Install waits until it is.`, `Check again`.

## Constraints

- Copy of the brief's "Copy" list is binding and used word for word.
- The danger and warning lines are the `RequirementLine` of ticket 01 in its `danger` and `warning` states, placed where P13 and P14 draw them, aligned with the detail column. Never a boxed banner, a toast, a modal or a confirmation dialog.
- The page never decides whether a playbook can be installed: it shows the service's `state` and the service's answer. It never retries an install by itself.
- The service's `message` is never shown; only the fixed texts above. No protected health information and no question text in a console message.
- Install, Remove and Check again live in the `playbooks` store and its service module; the page does not call the service. Types and paths come from the generated client.
- Try it now uses `useStartConversation` (or the function it is built on) unchanged in behaviour for Start; it is not copied. If it has to accept the page the question comes from, Start's own behaviour and tests stay as they are.
- Decisions the brief leaves open, taken here (analyst):
  - Any install failure that is not one of the named codes shows the P13 line: the contract says nothing is recorded on any failure, so the sentence is true.
  - 409 `already-installed` and 404 are answered by reading again, with no line.
  - A failed Remove shows `Not removed` + `Nothing was changed.` in the danger line (new label; the second sentence is the brief's).
  - `Installed just now` is kept for the visit to the page, not stored; a playbook installed earlier shows `Remove` and `Try it now` only.
  - `Try it now` shows for every installed playbook, not only right after Install.
  - After a 503 the detail is not read again until `Check again`.
  - `Installing…` is written with the ellipsis character, as the brief's task list does.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization; never "chat", "tenant", "mapping", "import", "sync".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change to `services/titration`, `services/assistant` or `services/mcp`.
- The Assistant answering with the playbook (epic 05); the question groups and "No playbooks" on Start (`conversation-playbook-questions`).
- Deleting views, asking for confirmation before Remove, an undo, an update of an installed playbook.
- Who may install (pending row 234).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `apps/web/README.md`: the "Playbooks page" section says what Install, Remove, Check again and Try it now call and what each answer shows.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
