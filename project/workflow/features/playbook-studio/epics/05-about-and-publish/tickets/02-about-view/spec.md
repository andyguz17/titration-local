# Ticket 02 · The About view

Feature: `playbook-studio` · Epic: `05-about-and-publish` · Size: M · Depends on: `05-about-and-publish/01-derived-requirements`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` and the workflow brief `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decisions 1 and 4, Givens)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md` for `packages/ui` and `apps/web`; `.agents/skills/backend/SKILL.md` for the routes and the MCP tool
- `docs/design/modules/12-playbooks/brief.md` ("Walkthrough and why", "Patterns fixed here", Decision log)
- Artboards, in `docs/design/mockups/conversation-first/project/` (after epic 01 folds them; until then the proposal boards in `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/proposal/project/`): `Studio-About.dc.html` (the view, corrected: no "Everyone on Titration"), `Main.dc.html` (Publish off while a question is open), `About-Ready.dc.html`
- `packages/ui/README.md`, `packages/ui/src/components/` (`piece-line`, `requirement-line`, `field`, `chip`, `button`): the parts About is made of
- `apps/web/README.md` (pages never call HTTP, stores do; only `shell/` imports the router; `shell/boundary.test.ts`), the studio panel with its tabs from `02-studio-and-draft/03-studio-mode-in-conversation`, the Guide view from `04-guide-and-source/03-guide-view`, `apps/web/src/pages/playbooks/` (`PlaybookDetail.tsx`, `rows.ts`: how the catalog words a requirement), `apps/web/src/stores/playbooks.ts`, `apps/web/src/services/titration/openapi.gen.ts` (generated, ADR 0015)
- `services/titration/Titration.Application/Playbooks/` (`IPlaybookCatalog.cs`, `PlaybookRejections.cs`), `services/titration/Titration.Api/Playbooks/PlaybooksEndpoints.cs`, and the draft store of `02-studio-and-draft/01-draft-store` (use cases under `Titration.Application/Playbooks/Drafts/`)
- `services/mcp/README.md`, `services/mcp/Titration/PlaybookDraftTools.cs` (the studio tools, from `02-studio-and-draft/02-assistant-tools-and-context`), `services/mcp/Titration.Mcp.Tests/PlaybookToolTests.cs`, and the Assistant's studio skill `services/assistant/.agent/skills/product/playbook-studio/`

## Requirement

### `AboutField` in `packages/ui`

A field of About: a label, an optional hint under it, and its content (whatever the caller puts in). Folder `packages/ui/src/components/about-field/` with the component, a story and tests, exported as the other parts are. It draws the label and hint as `Studio-About.dc.html` does, with tokens, never a hex colour; it knows nothing of playbooks.

### The routes in `services/titration`

- `GET /playbook-drafts/{id}/about` (operation `GetPlaybookDraftAbout`): 200 `{ "name", "purpose", "topic", "questions": ["…"], "choices": ["…"] }`. `topic` is the playbook's topic as the catalog row shows it for a native playbook ("Patient safety"); it may be empty. `choices` are the names of the parameters the calculations of the draft's analyses declare, once each, in the order of the pieces: what people will choose at the top of the page.
- `PATCH /playbook-drafts/{id}/about` (operation `UpdatePlaybookDraftAbout`; use case `UpdatePlaybookDraftAbout`, under `Titration.Application/Playbooks/Drafts/`), body with any of `name`, `purpose`, `topic`, `questions`: only the fields sent change; it answers 200 with the same shape as the `GET`. `questions` replaces the whole list, in the order sent; blank ones are dropped.
  - A `name` that another playbook of the Organization's catalog already has (a native one or one the Organization published, compared without regard to case or surrounding spaces) or that another draft of the Organization has: 409 `name_taken`; nothing changes.
  - A blank `name`, a `name` over 80 characters, a `purpose` over 500, a `topic` over 60, more than 20 questions or a question over 200: 400 `invalid_about`; nothing changes. An empty `topic` is allowed.
  - A draft whose status is `published`: 409 `draft_published`; nothing changes.
- Both are scoped by `X-Organization-Id`; a draft of another Organization or one that does not exist answers 404 `draft_not_found`. A change moves the draft's `updatedAt`, and `GET /playbook-drafts/{id}` shows the new `name`, `purpose` and `questions`.

### The tool in `services/mcp`

`titration_write_playbook_about`, in `PlaybookDraftTools` beside the other studio tools: the Assistant writes the `name`, the `purpose`, the `topic` and the `questions` of the draft of its conversation, any of them, through the `PATCH` above. Same rules and the same codes (`name_taken`, `invalid_about`, `draft_published`, `draft_not_found`), answered to the Assistant as the other studio tools answer a refusal, so it can say why. The studio skill (`services/assistant/.agent/skills/product/playbook-studio/`) gets its line: what the tool writes, that the topic is a short plain phrase for the catalog row, and that the questions are the ones the playbook answers, worded as a person would ask them. When and how the Assistant uses it is its judgement.

### The About view in `apps/web`

The About view of the studio panel (the tab About; the address `?playbook=<draftId>&view=about`, from `02-studio-and-draft/03`) shows these fields, in this order, each an `AboutField`, as `Studio-About.dc.html` draws them. The topic is not a field of About: the Assistant writes it and the catalog row shows it.

1. **Name**: the draft's name. Editable in place.
2. **What it is for**: the draft's purpose. Editable in place. While it is empty it reads "Not written yet" in the muted colour (derived wording).
3. **What is inside**, hint "The guide is always there. Analyses and reports are optional.": one line per piece with the existing piece line: "Guide for the Assistant" / "Always · when to use it, definitions, how to read the result"; each analysis by its name / "Analysis"; each report by its name / "Report · filled from the analysis".
4. **Questions it answers**, hint "The Assistant uses this playbook when someone asks one of these, in their own words.": the list of questions, each editable in place, and "Add a question" under it.
5. **Choices people get**, hint "Shown at the top of the page.": one chip per choice. With none it reads "No choices yet" (derived wording).
6. **What it needs from the data**, hint "Worked out from the page. Anyone installing it sees this list checked against their own data.": one requirement line per item of `GET /playbook-drafts/{id}/requirements`, with its `label`; a met one reads "<Organization> has it" (the Organization's shown name, for example "Northgate Health has it"); one not met shows its `note` in the missing state; when the answer's `checked` is false every line reads "Not checked", as the Playbooks page says it. With no item it reads "Nothing yet. It is worked out when the playbook has an analysis." (derived wording).
7. **Who can install it**, hint "A playbook made here is for this Organization.": the Organization's shown name, as plain text. No choice, no control, nothing about any other Organization.

Editing in place: pressing the text of Name, What it is for or a question (or focusing it and pressing Enter) turns it into a text box labelled with the field's label ("Name", "What it is for", "Question 1", "Question 2", …) holding the current text. Enter or leaving the box saves through the `PATCH`; Escape puts the earlier text back and saves nothing. A question saved empty is removed. "Add a question" adds an empty box at the end of the list, focused; left empty it adds nothing. While a save runs the box is disabled. Nothing opens over the page.

- A name refused with `name_taken`: the box stays open with what was typed and, under it, in the destructive colour and announced as an alert: "A playbook with this name already exists. Choose another name." (derived wording). The draft's name, in the panel's header too, stays the earlier one.
- Any other failed save: the box stays open with what was typed and under it "It could not be saved. Try again." (derived wording).
- After a save that worked, the header of the panel and the Playbooks page show the new name without a reload of the app.

The note at the top of About, above Name, when Publish is off (one note, the first that applies):

| When | Title | Body | Link |
|---|---|---|---|
| The draft has no analysis among its pieces | "Publish is off: the playbook has no analysis yet" (derived) | "Ask for an analysis in the conversation. It shows here as the first piece." | none |
| The Guide was never drafted (`drafted` false in `GET /playbook-drafts/{id}/guide`, from `04-guide-and-source/02`) | "Publish is off: the Guide is not written yet" (derived) | "Ask the Assistant for the Guide." (derived) | none |
| `openQuestions` is 1 | "Publish is off: 1 question for you is still open in the Guide" | "Answer it in the conversation, or tell the Assistant it does not apply." | "Go to the Guide" |
| `openQuestions` is N, more than 1 | "Publish is off: N questions for you are still open in the Guide" | "Answer them in the conversation, or tell the Assistant they do not apply." (derived plural) | "Go to the Guide" |

"Go to the Guide" shows the Guide: the Page view with the Guide chosen in the strip of pieces (`?playbook=<draftId>&piece=<the Guide's piece id>`), in the same panel. With an analysis, a drafted Guide and no open question, no note shows. The note for a piece that does not run belongs to ticket `03-publish-and-install`, which adds it in the same place and shape.

About reads again after every turn of the conversation that ends, so what the Assistant changed (a piece, a question answered) shows without a reload.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a draft with an analysis, when About is opened, then the seven fields show in order with the hints above, "What is inside" lists the Guide and the analysis, and "Who can install it" reads the Organization's name with "A playbook made here is for this Organization." and no control; the text "Everyone on Titration" is nowhere.
2. Given the requirements route answers a met item, then its line reads its label and "Northgate Health has it".
3. Given the name is pressed, changed and Enter pressed, then the field and the panel's header read the new name, `GET /playbook-drafts/{id}` answers it, and it stays after a reload. Given Escape is pressed instead, then the earlier name stays and no request was sent.
4. Given the name of a native playbook ("Lab Reports by Status") is typed and Enter pressed, then the `PATCH` answers 409 `name_taken`, the box stays open with the alert "A playbook with this name already exists. Choose another name.", and the header and `GET /playbook-drafts/{id}` keep the earlier name.
5. Given "Add a question" is pressed, a question typed and Enter pressed, then the question is in the list, `GET /playbook-drafts/{id}/about` answers it last, and it stays after a reload; given a question is emptied and saved, then it is gone.
6. Given a draft with no analysis, then the note "Publish is off: the playbook has no analysis yet" shows above Name with its body and no link; given a draft with an analysis whose Guide was never drafted, then "Publish is off: the Guide is not written yet" / "Ask the Assistant for the Guide." with no link.
7. Given `openQuestions` is 1, then the note reads "Publish is off: 1 question for you is still open in the Guide" / "Answer it in the conversation, or tell the Assistant it does not apply." and "Go to the Guide" shows the Guide; given 2, the plural texts; given 0, an analysis and a drafted Guide, no note.
8. `PATCH` with a blank name answers 400 `invalid_about`; another Organization's `GET` or `PATCH` answers 404 `draft_not_found`; the OpenAPI document lists `GetPlaybookDraftAbout` and `UpdatePlaybookDraftAbout`.
9. Given the tool `titration_write_playbook_about` is called with a topic and two questions, then `GET /playbook-drafts/{id}/about` answers them; called with a native playbook's name it answers the refusal `name_taken` and nothing changes; the list of tools the MCP server offers holds it.

## Constraints

- UI implements the boards (rule 10): no modal, no card, confirmation and errors in place, only `@helios/ui` parts, tokens not hex. Texts marked "derived" above are the only ones no board draws.
- Decision 1 of the workflow brief: nothing on screen offers publishing for anyone but this Organization, not even disabled.
- The web reads and writes About only through the stores, which call the routes above and `GET /playbook-drafts/{id}/requirements`; the web never works out a requirement or a choice by itself. Generated types are regenerated from the OpenAPI document.
- The Guide is not edited here. Pieces are not added or removed here.
- Vocabulary (AGENTS.md rule 9): Assistant, Conversation, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping".
- Logs of the routes carry the draft id and which fields changed; never the name, the purpose or a question's text.
- Tests the validation runs by name: `packages/ui/src/components/about-field/about-field.test.tsx`; `apps/web/src/shell/PlaybookStudioAbout.test.tsx` with tests titled "shows the note for one open question with Go to the Guide", "shows the plural note for several open questions", "shows the note when the playbook has no analysis", "shows the note when the Guide is not written yet", "shows no note when nothing holds Publish", "keeps the box open and says the name is taken after 409 name_taken", "puts the earlier text back on Escape without a request", "says Not checked when the data could not be checked", "shows what is missing for a requirement that is not met"; service tests in classes whose names start with `PlaybookDraftAbout`; MCP tests in `services/mcp/Titration.Mcp.Tests/` in a class whose name starts with `PlaybookDraftAboutTool`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Publish, the Publish button's state and title, the published form of About, the note for a piece that does not run (ticket 03).
- A field for the topic in About; editing "What is inside", the choices or the requirements by hand.
- Telling the Assistant when to write About: its judgement.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `test`, `pnpm --filter @titration/web check` and `test` (the boundary test included), `pnpm --filter @titration/titration check` and `test`, `pnpm --filter @titration/mcp check` and `test`, `pnpm --filter @titration/assistant check` and `test` are green.
- The OpenAPI document is updated for the two routes and the web's generated types are regenerated from it.
- `AboutField` has its story and is exported from `@helios/ui`.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
