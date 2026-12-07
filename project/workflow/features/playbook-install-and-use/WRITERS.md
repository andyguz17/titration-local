# Instructions for the agent that writes one epic of `playbook-install-and-use`

You write planning documents only. Never edit source code, never run a stack, never commit. English only.

Read, in this order:
1. `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` (the agreed requirement; its "Contracts fixed here" names are binding: use them verbatim, never invent another endpoint, status code, folder, file name or copy).
2. `/home/andres/Helios/titration/.claude/workflow/templates/epic.md`, `spec.md`, `validation.md` (fill every placeholder; keep the section order).
3. `/home/andres/Helios/titration/.claude/workflow/README.md` sections "One slot per feature", "Implement first, validate last", "Sizes and models".
4. `/home/andres/Helios/titration/docs/modules/12-playbooks/playbook-install-and-use/brief.md` and `docs/design/modules/12-playbooks/brief.md`.
5. Only what you need of the repo (read-only; the code is in the worktree `/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use`) to give each ticket real "Read first" paths. Start from the brief's "Areas touched".

Write, under `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/epics/<epic id>/`:
- `epic.md`
- `tickets/<ticket id>/spec.md` and `tickets/<ticket id>/validation.md` for every ticket of your epic.
Ids, sizes and dependencies are in `state.json` of the feature folder; use them exactly.

Rules:
- `epic.md`: goal; why it is one unit a person without code knowledge can verify; Start is exactly `python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-install-and-use up` and the slot's URL (or "No server is needed" for an epic verified through files only); scenarios in Given/When/Then with exact observable outcomes (texts, status codes, counts). At most four scenarios, short: the person runs them by hand.
- `spec.md`: behaviour, not implementation; acceptance statements observable from outside; "Read first" (first item always `docs/modules/12-playbooks/playbook-install-and-use/brief.md`, then the workflow brief, then real paths); constraints (AGENTS.md rules that bind, vocabulary of rule 9: Assistant, Conversation, Organization; never "chat", "tenant", "mapping", "import", "sync"; Organization scoping with a test; structured logs without PHI; no modals, no cards, list and detail, tokens only for UI); out of scope; definition of done (tests written, checks green, README of the workspace updated when behaviour is added). No judgement call may be left to the implementer: if the brief does not decide something you need, pick the simplest reading consistent with the brief and state it in the spec as a decision under Constraints, marked "(analyst)".
- `validation.md`: Setup is either "No server is needed" (offline checks: grep, file existence, a named test command) or "The stack of slot 3 is up (the orchestrator starts it with stack.py)" with the slot's URLs from the brief. The validator never starts, stops or kills anything, cannot see source code under `services/`, `apps/`, `packages/` (files under `docs/`, `.agents/` and data files it is told to read are fine), and runs only after the whole feature is implemented, in parallel with other validators. So every step must hold on the finished feature, must create and remove its own test state (install then remove a sample playbook; never leave one installed; never depend on another ticket's state), and must tolerate another validator installing or removing the same sample at the same time only where unavoidable: prefer read-only checks, and for install/remove flows use the sample named for your ticket in the list below. Numbered steps with exact expectations; each acceptance statement of the spec maps to at least one step. "Ready when" and preconditions a person can create. Teardown of test data only. No watch mode, no wall-clock bounds, one browser action per step, local-zone times.
- Web URLs `http://localhost:5474`, titration `http://localhost:5462`, assistant `http://localhost:3300`, HFS `http://localhost:5470`. Never the base ports.
- The local stack loads both sample playbooks (`example-lab-reports-by-status`, every requirement met; `example-missing-data`, one requirement unmet). Nothing else is in the catalog.
- Which sample a stack validation may install and remove: epic 03 uses `example-lab-reports-by-status` through the API only; epic 04 ticket 03 uses it through the page; epic 05 uses it through the API. Because these would collide, each of those validation files must begin its steps by making sure the sample is not installed (DELETE, expect 204) and end by removing it, and must say in Setup: "Run alone: the orchestrator runs the validations that install a sample one at a time."
- Do not paste source code. Do not restate the whole brief; point to it.

Report when done: the files written, one line each, and any decision you had to mark "(analyst)".
