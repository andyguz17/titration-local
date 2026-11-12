# Ticket 03 · Documentation and the roadmap line

Feature: `code-editor-assist` · Epic: `07-suggestions` · Size: S · Depends on: `07-suggestions/02-suggestions-in-the-editor`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `ROADMAP.md` (the line with #115 and #106 under "0 · Decided fixes to what is shipped", "How this document is kept", "Last updated")
- `.agents/skills/ui/SKILL.md` ("Component library", the CodeEditor row; "Rules fixed by the design")
- `packages/ui/README.md`, `services/titration/README.md`, `services/mcp/README.md`, `apps/web/README.md`
- `docs/modules/02-analysis/README.md` and the feature briefs under it that name the code editor
- `.agents/skills/commit-and-pr/SKILL.md`

## Requirement

Bring the documents in line with what the feature built. `ROADMAP.md`: move the line of #115 and #106 to Shipped with today's date and the pull request placeholder the document's own rule uses, and update "Last updated". `.agents/skills/ui/SKILL.md`: the CodeEditor row of "Component library" names the Format, Problems and suggestions parts, and "Rules fixed by the design" gains: the editor's tooltip, actions menu and suggestions list are its own floating affordances and the only exception to "no popovers for content". `packages/ui/README.md`: a short section on the code editor (parts, engine props for problems and suggestions, the nine roles). `services/titration/README.md`: the code service in one section (the three endpoints, the tools environment, the configuration section, the catalog cache). `apps/web/README.md`: one paragraph on Format, problems and suggestions and that they call titration only. Remove any statement these documents still make that the editor only colours four roles or has no formatting.

## Acceptance

1. `ROADMAP.md` has the line with #115 and #106 under Shipped and no longer under Next; "Last updated" is today.
2. The ui skill names `CodeEditorFormat` and states the floating-affordance exception.
3. `services/titration/README.md` names `/code/format`, `/code/diagnose` and `code-resources`, and the `CodeTools` section.
4. `packages/ui/README.md` has a section on the code editor that names problems and suggestions.
5. No document says the editor colours only keywords, strings, comments and parameters.

## Constraints

- English; facts only, no workflow notes (the repository is non-opinionated).
- Vocabulary (AGENTS.md rule 9): the Assistant, a Conversation, Save version, transform, Organization; never "chat", "commit", "mapping", "tenant".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Any code.
- The Analysis brief and the ADR (epic 01).

## Definition of done

- English everywhere; vocabulary of AGENTS.md rule 9.
- Nothing committed; the report lists the files touched.
