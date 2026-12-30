---
name: workflow-slots-and-cleanup
description: Since 2026-11-09 every feature worktree runs its stack on a slot (ports base+slot*100, own volumes) through stack.py; sessions end with down; gate.js runs only CI's areas; /close-issue removes worktree and branch after the merge
metadata:
  type: feedback
---

Andy (2026-11-09): sessions in parallel worktrees "se chocan demasiado"; a new /execute session must be fully isolated (ports, data), must not inherit errors from other worktrees, must close every process and container of its worktree when done and leave the machine pristine, and the local gate must apply CI's rule: never test or build what the change did not touch. Plan approved with "Vamos".

**Why:** collisions and leftovers (orphan MSBuild nodes, 549 dangling volumes, 20 merged worktrees, shared `titration-postgres-data`) made every gate slow or red by load, and the full `pnpm test` of the repo ran for frontend-only changes.

**How to apply (all local under `.claude/`, never pushed):**
- `node state.js <slug> slot auto` in /analyze; `show` prints `slot N`, ports and volumes; every epic.md/validation.md uses the slot's ports (never 5174/5162/3000).
- `python3 <root>/.claude/workflow/stack.py <slug> up|down|status|revert|preflight`: the only way a stack starts or stops. `up` sweeps orphans (no live `claude` ancestor), checks ports, applies the 8-file port shift (uncommitted), starts aspire detached (log `features/<slug>/stack.log`, pid `stack.pid`), waits for health. `down` stops, kills worktree processes, removes containers, reverts the shift, keeps data volumes (`--purge` removes, `--prune` prunes dangling when idle). /execute step 4.0 and /manual-validation close run `down`.
- python-runtime is shared: its provisioning reuses the running container when the fingerprint matches, and the fingerprint includes the two consumer tokens Aspire generates per checkout; stack.py passes the same tokens (plus Anthropic key and postgres password) to every worktree from `.claude/workflow/secrets/secrets.json` as `Parameters__<name>` env vars, so only the first stack pays the ~15 min. A feature changing `apphost/python_runtime_setup.py`, `build_helpers.sh`, `helpers.Dockerfile`, `python-runtime.compose.yaml`, `python-runtime.release.json` or `packages/titration-transforms` re-provisions it (up warns).
- `node <root>/.claude/workflow/gate.js <slug> [--dry-run]`: reads ci.yml `changes` filters, runs only the touched areas' CI commands after `pnpm install --frozen-lockfile`, lock `locks/gate.lock` around titration/ingest tests, refuses while the shift is applied. The committer's pr mode runs it instead of pnpm check/test/build.
- `/close-issue <slug>` after the merge: `down --purge --prune`, `git worktree remove`, `git branch -d`, `state.js close` (frees the slot). `/close-issue -` = general sweep.
- The hardcoded key literal in main `apphost/apphost.cs` was removed 2026-11-09; the key lives in secrets.json. Running the stack from the main checkout now needs `--Parameters:anthropic-api-key`.
- Baseline done 2026-11-09: 21 merged worktrees removed, 53.6 GB of dangling volumes pruned, orphan MSBuild nodes killed.
Related: [[parallel-stacks-temp-ports]], [[orphan-server-cleanup]], [[local-delivery-workflow]], [[worktree-assistant-key]].
- Smoke test 2026-11-09: slot 1 first boot healthy in 800 s (provisioned python-runtime), slot 2 beside it healthy in 166 s reusing the runtime ("reused as is"), both `down` ended pristine, slot 1 unaffected by slot 2 up/down. Secrets as `Parameters__<name>` env vars work (assistant model configured, database ready).

2026-12-22 (/execute study-resources): two slot stacks cannot run at once. `apphost/PostgresHosting.cs` publishes the guard ports 127.0.0.1:22191 and 127.0.0.1:20129 on every postgres container and `stack.py` does not shift them, so the second stack's postgres fails ("Bind for 127.0.0.1:20129 failed: port is already allocated" in `~/.aspire/logs/cli_*.log`) and `up` waits 30 min before ERROR. Before `up`, check `stack.py <slug> status` for "other aspire run" and `docker ps` for another `titration-postgres-data-*` holding 20129; coordinate with that session. The fix belongs in stack.py (shift both ports per slot), which is not editable from a worktree session.
