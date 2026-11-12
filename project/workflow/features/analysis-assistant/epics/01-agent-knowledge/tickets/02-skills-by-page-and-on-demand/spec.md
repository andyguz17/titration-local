# Ticket 02 · Skills by page and on demand

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Size: M · Depends on: `01-agent-knowledge/01-page-context-every-turn`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decision 4)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0010-strands-harness-for-the-assistant.md` (skills are a harness capability)
- `services/assistant/src/conversation/infrastructure/skill-folders.ts`, `harness-agent-factory.ts`, `strands-event-mapper.ts` (tool source `skill`), `src/capabilities/`, `src/config/app-config.ts` (`ASSISTANT_SKILLS_DIR`)
- `services/assistant/README.md`, "Configuration", "Capabilities", "Layout"
- `docs/design/modules/01-home/brief.md` (what Home shows; source of the first page guide)
- `apps/web/src/pages/home/` (the labels Home really uses)

## Requirement

Skills are folders under `services/assistant/.agent/skills/<id>/SKILL.md` with frontmatter `name` and `description`; the id is the folder name and is stable (an Organization override can shadow it later without renaming anything).

- Page guides: a skill whose id is `page-<kind>` is the guide of that page kind. When a turn's `context.page.kind` has a guide, its body is added to the system prompt for that turn, after the context block, under the heading `## This page`. No other skill is added by itself.
- On demand: every other skill is offered to the model the way the harness offers skills (name and description visible, body loaded when the model asks). Loading one is a step of the turn: event `skill` with `{ name }`, stored in the turn's `steps` with `kind: "skill"`, and shown by the existing step rendering.
- `GET /capabilities` lists `skills: [{ id, name, description, autoload: "page" | null }]`.
- The first guide exists: `page-home/SKILL.md`, written from the Home brief and the labels of the Home page: what the page is for, what each zone shows, what each control does, and what a person typically asks there. The second file is `titration-overview/SKILL.md` with the five concepts (Organization, analysis, block types, run, version and publish) in a page or less; ticket 05 completes the rest.
- The `.agent` folder is part of the service: shipped by the Dockerfile and read at start; a missing folder is a start-up error with a clear message.

## Acceptance

1. Given a turn on Home, when the prompt is built, then it contains the `## This page` heading followed by the body of `page-home` (unit test on the prompt builder).
2. Given a turn on the page kind `analysis-editor` before its guide exists, when the prompt is built, then it has no `## This page` section and the turn still answers.
3. Given a turn asking "Load the skill titration-overview and tell me in one sentence what a run is", when the stream is read, then it has an event `skill` with `"name":"titration-overview"` and `GET /conversations/:id` shows a step `{ "kind": "skill", "name": "titration-overview" }`.
4. Given `GET /capabilities`, when it is read, then `skills` lists `page-home` with `autoload: "page"` and `titration-overview` with `autoload: null`.
5. Given `ASSISTANT_SKILLS_DIR` pointing to a folder that does not exist, when the service starts, then it exits with a message naming the path.

## Constraints

- The skills folder stays `services/assistant/.agent/skills` (the current `ASSISTANT_SKILLS_DIR` default); the Dockerfile copies it.
- Skill files are English, plain words, under 150 lines each; names of controls copied from the page, not invented.
- No skill body in TypeScript; no prompt text outside `.agent`.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Agents and `delegate_*` tools (ticket 04); the remaining guides and skills (ticket 05).
- Per-Organization overrides of skills.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
