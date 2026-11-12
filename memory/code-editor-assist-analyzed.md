---
name: code-editor-assist-analyzed
description: "code-editor-assist CLOSED 2026-11-11 (PR #188 merged, slot 4 free); leftovers for Andy and for a session with write access to .claude/workflow"
metadata:
  node_type: memory
  type: project
  originSessionId: e034061e-0661-41b3-b042-671f9c0ea918
  modified: 2026-11-11T04:01:27.374Z
---

Feature `code-editor-assist` (issues #115, #106) is CLOSED since 2026-11-11: PR #188 merged, worktree, branch and volumes removed, slot 4 free. Decisions that outlive it: the Assistant's code arrives formatted and a person's code is saved as written; the code service is independent of the analysis runtimes; palette B. The code service ADR is 0031 (0030 is ECharts), the Analysis brief is v12, canvas v29 with 48 artboards, pending row 186.

Left open at close (verify before acting, they may be done):
- The regenerated Analysis (v29) and Design System canvases were never published and the proposal canvas `4sEAxUzohDosJzTsDDU9c9` was never deleted.
- `gate.js` line 56 still filters `@titration/titration-transforms`, a package that does not exist: the local gate goes red on `packages` for any feature touching packages. On 2026-11-10 Andy said to skip gate.js that day and let CI judge (he had no access to the PC); that was for that day, not a standing rule.
- With HFS down the code-resources endpoint still takes 40 s (5 s catalog deadline plus about 35 s of another HFS call) and the analysis page takes about a minute to open; no issue was opened for it.
- Issue #189: flaky `LimitedAnalysisComputeTests` memory-limit test and a general flakiness review.

Related: [[web-serves-ui-dist]], [[workflow-slots-and-cleanup]].
