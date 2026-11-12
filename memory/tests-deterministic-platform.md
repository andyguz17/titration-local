---
name: tests-deterministic-platform
description: "Andy's rules on tests (2026-10-29, repeated 2026-11-05): deterministic, never wall-clock bounds; an intermittent failure is fixed at the root before any rerun (pipelines are expensive); Linux is the only target, Windows is his dev box; system-guarantee tests declare their platform precondition and skip with a reason"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d27517dc-ac1d-4ecb-9c58-dedfd92c2055
  modified: 2026-11-04T17:03:21.238Z
---

Tests must be deterministic: no wall-clock thresholds, no "arbitrariedades". Anything red gets fixed, not explained away; and a scratch commit that adds nothing to a branch gets removed. Production runs on Linux only; Windows is just Andy's development machine. Pure-logic tests must be portable; tests of system guarantees (Unix file modes, Linux-only SQL trust, Docker networking, sockets, signals) may be Linux-only but must declare the precondition and skip with a reason on Windows, never time out or fail confusingly. Tracking: issue #65 for the ingest suite.

**Why:** the ingest timing test (0.75 s bound) failed once on a slow CI runner and passed on rerun; Andy wants tests that never depend on the machine. The 144 ingest failures on Windows are platform assumptions, not product defects.

**Intermittent tests (2026-11-04, "Si hay tests intermitentes, estos se deben arreglar, no podemos tener tests que fallan aleatoriamente"):** a test that fails once in CI and passes alone is a defect to fix at the root (race in the test's synchronisation or in the code), never a `gh run rerun` to get green; reruns are only a data point. First case: `DatabaseConfigurationHandoverTests.Adoption_supersedes_never_accepted_Start…("reserved", initialBulk: true)` on PR #93.

**Second case (2026-11-05, "no puede haber intermitencia... los pipelines son caros"):** `Provisioning_scripts_and_registry_pass_their_offline_checks` failed on the v0.1.7 release run after passing twice on the same commit. I reran first and investigated second; Andy corrected the order. Root cause: the fixture wheel used `writestr(name)`, which stamps zip entries with the wall clock at 2-second resolution, so equal sources built across that boundary differ in bytes. Fix: `ZipInfo` with a fixed date (PR #111). Order from now on: investigate and fix the root cause first, in a PR; a rerun is only acceptable to keep a release moving while the fix PR is already open, and I say so.

**Third case (2026-11-05, same day):** `Peak_memory_does_not_grow_with_the_snapshot_bytes` measured the process-wide live heap (`GC.GetTotalMemory(true)`, documented not to collect everything) against a 12 MiB bound; isolating it in a non-parallel collection (e5b4ad05) had not fixed it. Rewritten in PR #111 around weak references + `GC.Collect()` at batch boundaries, verified with a buffering mutation. Pattern: any assertion on process-wide memory, wall-clock budgets that can decide a result, or machine state (cert stores, "first" of anything) is nondeterministic by construction; prove the property structurally instead. Two more candidates tracked in the ingest issue opened the same day.

**How to apply:** when a validator reports a timing or platform failure, fix the test (fake clock, named pipe, declared dependency, skip-with-reason), never a retry or a looser bound. Do not spend effort porting Linux-only guarantees to Windows. Destructive git (reset/force-push) is blocked for me by the classifier: hand Andy the exact command to run with `!`. Related: [[local-delivery-workflow]], [[validation-file-pitfalls]].
