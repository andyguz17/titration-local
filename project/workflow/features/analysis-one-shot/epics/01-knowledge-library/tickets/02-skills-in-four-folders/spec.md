# Ticket 02 · Skills in four folders

Feature: `analysis-one-shot` · Epic: `01-knowledge-library` · Size: M · Depends on: `01-knowledge-library/01-skill-template-and-index`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 8, 9, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `services/assistant/.agent/README.md` (the index written by ticket 01; it names the target folder of each skill)
- `services/assistant/src/conversation/infrastructure/skill-library.ts` (how skills load today: `Skill.fromDirectory`, page autoload by kind, on-demand loading through the skills plugin)
- `services/assistant/src/conversation/infrastructure/agent-library.ts` (frontmatter `skills:` of agents)
- `services/assistant/src/conversation/infrastructure/system-prompt.ts` and `system-prompt.spec.ts`
- `services/assistant/src/config/app-config.ts` (`ASSISTANT_SKILLS_DIR`)
- `services/assistant/README.md`, sections Configuration and Agents

## Requirement

The skills move into four folders under `services/assistant/.agent/skills/` and the service loads them from there:

- `pages/`: `page-home`, `page-analyses`, `page-analysis-editor`, `page-analysis-data`, `page-analysis-document`, `page-analysis-runs`, `page-analysis-history`, `page-analysis-publish`
- `blocks/`: `analysis-sql`, `analysis-compute`, `analysis-chart`, `analysis-commentary`
- `product/`: `titration-overview`, `tool-choice`
- `analysis-types/`: created now, holding only a short `README.md` that says what belongs here (one skill per kind of analysis, kind `analysis-type`, written from the template; it informs and never prescribes) until ticket `04-one-shot-describe/01` adds the first skill

Skill names (ids) do not change. Agents keep referring to skills by name in their frontmatter; the loader resolves a name wherever it sits under the four folders. Page autoload by page kind works as before. On-demand loading lists the same skills with their descriptions. `ASSISTANT_SKILLS_DIR` still points at the skills root. A skill folder outside the four folders, or a folder name not in the four, fails the knowledge-files test with the path. The index test from ticket 01 now accepts only the nested layout. The README sections Configuration and Agents and `.agent/README.md` describe the folders.

## Acceptance

1. Given the worktree, when a person lists `services/assistant/.agent/skills/`, then it holds exactly `TEMPLATE.md`, `pages/`, `blocks/`, `product/` and `analysis-types/`, and the fourteen skill folders sit under the folders named above.
2. Given the service running, when a turn is sent on page kind `analysis-editor`, then the page guide `page-analysis-editor` is in the system prompt as before (the existing system-prompt tests pass unchanged except for paths).
3. Given a skill folder placed directly under `skills/` or under a fifth folder, when the unit tests run, then the knowledge-files test fails naming the path.
4. `GET /capabilities` and the e2e tests answer as before.

## Constraints

- Skill ids are stable (ADR 0020); no rename of a skill.
- No content change inside any `SKILL.md` beyond its path (ticket 03 rewrites them).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rewriting skill content.
- Any change to agents' behaviour.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green; `pnpm --filter @titration/assistant test:e2e` green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
