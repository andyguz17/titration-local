# One door for outside agents

Branch: `feat/external-agents-connector` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/external-agents-connector`

Request (product owner, 2026-12-22): build the whole feature, not only a proof, on a branch that is deleted if the experiment does not convince. Writing code is cheap; the potential can only be judged on the finished thing.

The requirement is in the repo, on this branch:

- `docs/decisions/0053-one-door-for-external-agents.md`
- `docs/modules/14-external-agents/README.md`
- `docs/modules/14-external-agents/connector-analyses/brief.md`

Scope here: features 1, 2 and 3 of the module README in one branch (analyses, the view inside the agent, reports and tasks). The phone and ChatGPT use the same door and need only a public address.

Decisions taken after the brief was written:

- Settings follow the Assistant service's style: `CONNECTOR_KEYS`, `CONNECTOR_PUBLIC_URL`, `CONNECTOR_MCP_URL`, `CONNECTOR_PAGE_RENDERER_URL`, and Aspire's `services__<name>__http__0` for titration, assistant and web.
- `services/connector/guides/` is written by the orchestrator, never by an implementer.
- Nothing in `services/titration`, `services/assistant`, `services/mcp` or `apps/web/src` changes. A ticket that needs it reports BLOCKED.

Open questions: None.
