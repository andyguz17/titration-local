# Ticket 05 · The roadmap, the web README and the design system say so

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Size: S · Depends on: `05-retire-dock-ask-palette-home/04-remove-dock-parts-from-ui`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Outcome", "Scope")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Understanding", "Scope", "Settled by logic": The orb, Keyboard shortcuts, Home)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/05-retire-dock-ask-palette-home/epic.md` (scenario S4, "Notes for the tickets")
- `AGENTS.md` (rules 3, 4, 8, 9, 13, 16, 18)
- `.agents/skills/commit-and-pr/SKILL.md` (the roadmap line of a pull request)
- `ROADMAP.md` ("How this document is kept", "Shipped", "Now", "Not planned")
- `apps/web/README.md` (the opening line, "Run", "Layers", "Describe it and the Plan", "Stores", "Assistant dock", "Client tools")
- `docs/design/01-design-system.md` (the paragraph about the agent glyph, after the component table)
- `docs/design/modules/00-shell/brief.md` ("Summary", "Patterns fixed here", "Decision log"), `docs/modules/00-shell/README.md`, `docs/modules/01-conversation/README.md`
- `apps/web/src/pages/conversation/` and `apps/web/src/stores/` as the earlier tickets left them, to describe what exists

## Requirement

The documents describe the product after this feature. Documentation only: no file under `apps/*/src`, `packages/*/src` or `services/` changes.

`ROADMAP.md`, following its own "How this document is kept":

- A line for this feature under "✅ Shipped", in the group "The frame and the Assistant". It starts with `- The conversation as a page:` and says in plain words what a person gets (Start with the greeting, the composer and four ways to start; every answer with "Worked for N s", the answer and up to three suggestions; a message can wait while the Assistant works). It ends with the date of the change and the pull request written as the literal `[#NN](https://github.com/HeliosSoftware/titration/pull/NN)`, which the committer replaces with the real number.
- The four lines the notes name say they are retired by it, each with the same pull request reference: the frame's ⌘K palette ([#6](https://github.com/HeliosSoftware/titration/pull/6); the sidebar and the themes of that line are not retired), the Assistant dock (#13), the Home page (#18) and the Assistant on Home (#222). The roadmap's rule reads "one that retires a feature moves it to Not planned with the reason"; whichever form is used, the line keeps its pull request link and the word "retired".
- By rule 13 the same mark goes on the part of any other Shipped line that names something this feature removed. Found in the file today: "Ask about a selection (⌘I) on any block" (#52), "Describe it in one shot" (#58), "Draft with assistant" and "Ask about a phrase, number, table or figure" in the line of #236, and "task from the Ask bar" and "Home lists your tasks" in the line of #204. The rest of those lines stays as it is.
- "Last updated" names the conversation as a page with the same `#NN` reference and the date of the change.

`docs/design/01-design-system.md`: the sentence "It never animates except as the running spinner's companion." is replaced. The glyph breathes on Start and while the Assistant works, and is still under reduced motion.

`apps/web/README.md` describes what exists:

- The opening line and "Run" no longer name the palette or the dock; `VITE_ASSISTANT_ENABLED` is described by what it gates now (with it off, Start still renders and sending shows the not-connected line).
- "Layers": `pages/` names the conversation pages instead of `home/`; `shell/` no longer lists the palette; `stores/` no longer names a Home store.
- "Describe it and the Plan": the Describe flow is gone; what remains true about the Plan card is said where the conversation page is described.
- "Stores": the `palette` row goes; the `assistant` row says what is persisted now (as the store was left by `03-start-and-conversation-page/02-one-conversation-per-page-store` and ticket 01 of this epic); the paragraph that says "the dock reads the store" is corrected.
- "Assistant dock" is replaced by a section about the conversation pages (Start and the conversation page: where they live, the thread, the composer, following the end of the thread, the queue), keeping only statements that are true of the page.
- "Client tools": the tools of the Analyses and Reports pages are gone; the Shell's `navigate` and `describe_page` remain.
- Any other sentence of the file that names the dock, the palette, the Ask bar or the Home page as something that exists is corrected or, when it is a dated history line, left as history.

Shell and Conversation module documents:

- `docs/design/modules/00-shell/brief.md`: "Patterns fixed here" says a drawn control without its functionality is disabled and that "this holds for New conversation, Search, Library, Playbooks, See all and opening a recent conversation". New conversation and opening a recent conversation are live after this feature; the sentence lists what is still disabled, and the "Summary" sentence "the dock, the palette and their shortcuts lose their visible entry then and are retired by Conversation" says they are retired. One row in its Decision log records the change with its date (rule 4).
- `docs/modules/00-shell/README.md`: read it; correct only a sentence that says the dock, the palette or the Ask bar still exist. Today it only says where their retirement is planned, which stays true.
- `docs/modules/01-conversation/README.md`: no change. Its Status cell is the committer's (`built (#PR)`).

## Acceptance

1. `ROADMAP.md` has exactly one line that starts with `- The conversation as a page`, under the Shipped heading, with a date and a pull request reference that is `#NN` or a number.
2. The lines of `ROADMAP.md` that link pull requests #6, #13, #18 and #222 each contain the word "retired".
3. The "Last updated" line of `ROADMAP.md` names the conversation as a page and no longer starts with the date 2026-11-22.
4. `docs/design/01-design-system.md` no longer says the glyph never animates; it says it breathes and names reduced motion.
5. `apps/web/README.md` does not contain the words "dock" or "palette", `AssistantDock`, `start=describe` or `pages/home`; it names the conversation pages and still explains `VITE_ASSISTANT_ENABLED`.
6. `docs/design/modules/00-shell/brief.md` no longer lists New conversation among the controls shown disabled.

## Constraints

- AGENTS.md rules 3, 4, 8, 9 and 13: each fact in one place, files edited in place with a dated line or a Decision log row, English, the product's vocabulary (the Assistant, a Conversation, a Plan; never "chat"), nothing stale left behind. No versioned copy of any document.
- The roadmap stays in plain words, one line per feature, with no technical detail and no roadmap ids.
- The pull request number is written as the literal `#NN` (in the link text and in the address) and nowhere else is a number invented.
- AGENTS.md rule 18: the "Now" row of Tasks ("The Assistant on tasks…", branch `feat/tasks-assistant`) describes another branch's work in progress and names controls this feature removed. It is not edited here; the report names it so the pull request can raise it.
- `docs/design/05-pending.md` is not edited: rows 239 to 245 were written by `/analyze`.
- `packages/ui/README.md` and `.agents/skills/ui/SKILL.md` were updated by ticket 04 and `services/titration/README.md` by ticket 03; they are not rewritten here.
- Follow the existing structure of each document; do not introduce a new section pattern without stating it in the report.

## Out of scope

- The Status of the feature in `docs/modules/01-conversation/README.md` and in the feature brief, and filling the pull request number: the committer.
- ADR 0013 and ADR 0018 amendments: written by `03-start-and-conversation-page/01-routes-and-new-conversation` and `02-assistant-in-a-conversation/01-conversation-page-kind`.
- Rewriting "What Titration is" and the module list of the roadmap for the conversation-first design: the banner of 2026-11-20 at its top covers them until the modules are replaced.
- A release, a version line, or any change to code.

## Definition of done

- Every command of the validation's steps gives the expected result when run in the worktree.
- `git status --short` shows only files under `docs/`, `ROADMAP.md` and `apps/web/README.md` changed by this ticket.
- No stale sentence, no TODO, no placeholder other than the roadmap's `#NN`.
- Nothing committed; the report lists the files touched and the roadmap lines changed.
