# Council · Ingest Docker-dependent tests and the CI suite (2026-10-29)

- **Question:** Which ingest `Actual_*` tests belong in the suite CI runs, and what rule does the repo adopt for a test that cannot run in CI? Concretely: `ProfileModelTests.Actual_Docker_construction_has_no_implicit_default_network_and_leaves_no_test_container` fails on GitHub-hosted `ubuntu-24.04` because `hfs_network_test.py` first calls `verify_hfs_image()` (`services/ingest/Profiles/setup.py`), which requires the locally built, never published image `titration-hfs-sqlite-test:e0bd5cb35f99` with a hard-coded image ID (HFS commit e0bd5cb, an intermediate merge between v0.2.5 and v0.2.6; HFS publishes ghcr images only on tags, also as `sha-<commit>`). The rest of the test checks `launch_hfs.py` semantics: `docker create` with one `--network host`, no published ports, no Aspire default network, ownership labels, container removed on cleanup. `launch_hfs.py` serves only the local ingest integration stack under Aspire 13.6.1 (whose container creator forces a default network); Compose and the release never use it. First real CI run: 1536/1540 ingest tests pass; the other three failures are build prerequisites, out of scope.
- **Binds:** AGENTS.md rule 15 (green before push: `pnpm test` is the gate) and rule 5; `docs/decisions/0023-ci-release-and-compose-stack.md` (CI runs what the gate runs); `docs/decisions/0024-synthea-fixtures-committed-modules.md` ("skip when missing" rejected: a silent skip hides drift); `docs/decisions/0021-ingestion-boundary.md`-era contract `docs/modules/05-sources/new-source-fhir-server/ingestion-contract.md#fixed-local-validation-profile-and-qualification-recipes` and `hfs-qualification.md` (pin provenance P = e0bd5cb, every live result UNVERIFIED); design intent in `services/ingest/Profiles/runtime.md`.
- **Options:** (a) split: launcher contract stays in CI with any image or published `hfs:0.2.6` by digest; fixture identity becomes a declared qualification-only trait. (b) delete the Docker-construction test; keep pure checks of `create_arguments` only. (c) keep as is, exclude in CI by trait with a written reason. (d) make the fixture portable: move the qualification pin to a published digest (`hfs:0.2.6` or `sha-<commit>`), verify `RepoDigests` not `Id`.
- **Owner's position (Andy):** tests must be isolated and self-sustaining; environment juggling for a test is a code smell; Aspire is local-only, so he doubts the launcher integration needs tests at all; CI is the suite of record.
- **Lands in:** `services/ingest/Ingest.Tests/Profiles/ProfileModelTests.cs`, `hfs_network_test.py`, `services/ingest/Profiles/setup.py`, `launch_hfs.py`, `runtime.md`; possibly `.github/workflows/ci.yml` (test filter) and a new ADR on test tiers.
- **Read:** `services/ingest/Ingest.Tests/Profiles/hfs_network_test.py`, `services/ingest/Profiles/launch_hfs.py`, `services/ingest/Profiles/setup.py` (lines 85-105), `services/ingest/Profiles/runtime.md` (lines 1-20), `docs/decisions/0024-synthea-fixtures-committed-modules.md`.

## Positions

### Simplicity

Recommendation: Option (b), rewrite rather than delete. Rewrite `hfs_network_test.py` so it runs without Docker: check that `create_arguments` gives exactly one `--network host`, no publish flag and the owned labels; check that `verify_container` accepts a made-up inspect document and still refuses the default-network change. Remove `verify_hfs_image()` and every Docker call from the test. Rename the Fact in `ProfileModelTests.cs` so its name no longer claims Docker. Every ingest test stays in CI, `ci.yml` does not change. No new ADR: rule 15 and ADR 0023 already mean a test in the suite needs only what CI provides; checks that need local retained state belong in the operator recipe.

Because: these checks already run where the image exists (`launch_hfs.py` lines 66 and 87; `profile_route_and_network` in `runtime.md` line 706 inspects live containers). CI still guards against Aspire's default network through `Sdk_model_keeps_only_Hfs_as_executables…`. `launch_hfs.py` is registered only for the allocated Linux integration stack (`apphost/ProfileHosting.cs` 14-19); nothing in `infra/` uses it. Precedent: `preparation_test.py:177` already stubs `verify_hfs_image`. (c) leaves local `pnpm test` red for anyone without the image and splits CI from the gate; an xUnit Skip makes `qualification.py` (line 96, every result Passed) reject the report. (a) adds an image pull, another pin and a trait tier only to re-prove how Docker handles `--network host`. (d) moves pin P, 125 occurrences in 7 files. No doc or required-test list in `qualification.py` names this test.

Costs accepted: CI no longer proves that Docker turns our flags into host mode; a bad flag fails safely at the operator's first launch. The PR must show every assertion on our own code survives. Like every option, it invalidates the r2 admission.

Would change my mind if: Compose, the release or an everyday dev flow starts using `launch_hfs.py`, or the recipe stops running `verify_container` on live containers.

### Robustness

Recommendation: Option (b), hardened. Replace `hfs_network_test.py` and its `[Fact]` with tests that need no Docker: one for `create_arguments`, one for `verify_container` (accepts the owned shape, rejects each mutation), one for `verify_hfs_image` with `subprocess.run` patched as `preparation_test.py:177` already does. Move the `NetworkSettings.Networks ⊆ {host}` assertion, which today only the test makes, into `verify_container`. Rule, with no test tiers: tests bring their own images (pulled or built in the job); a check that needs an artifact from one machine is a fail-closed runtime precondition, never a test.

Because: the runtime already checks this on the right Docker daemon (`launch_hfs.py` 66, 87, before `docker start` at 94; `resource_operator.py:29` before every pause or resume; `profile_route_and_network()` re-checks running containers). The pinned `Id` belongs to one local build and CI cannot reproduce it. (c) is green only where the image was built and splits CI from the gate, the hidden skip ADR 0024 rejected; a `Skip` attribute breaks admission (`qualification.py:96`). (d) moves P (125 times, 7 files, 56 in `hfs-qualification.md`) and replaces revision `source-real-e0bd5cb35f99-r1` (`setup.py:200,204`), which per `ingestion-contract.md:705` puts every saved real-HFS binding on hold, and makes CI depend on HFS's ghcr packages. (a) only re-checks the runner's Docker for properties the guard already enforces at every launch.

Costs accepted: if Docker changes its inspect output we learn at the next local startup as `hfs_runtime_failed` (container created, never started, fictional data only), not in the PR; hand-written inspect data can drift from real Docker.

Would change my mind if: HFS at P can be built reproducibly in CI to the same `Id`, or `launch_hfs.py` becomes part of Compose or the release.

### Coherence

Recommendation: Option (a), but without a trait. The test stays in `pnpm test` and in CI with no filter. It stops calling `verify_hfs_image()` and pulls `ghcr.io/heliossoftware/hfs:0.2.5` itself; `create_arguments` and `verify_container` gain an `image=IMAGE_ID` parameter. The pin check stays where it already runs (`setup.py prepare`, `launch_hfs.py main()`). ADR 0023 gets a dated rule: a gate test gets its prerequisites from the documented toolchain, a public image it pulls, or a repo build command CI repeats; a missing prerequisite fails the test; CI excludes nothing.

Because: the gate and CI are the same commands (rule 15, ADR 0023 "must stay in step", pre-push "never skip or delete a failing test to get green", ADR 0024 rejected skipping on a missing prerequisite); no `[Trait]` or CI filter exists anywhere in the repo, which rules out (c) and the trait half of (a). Precedent to copy: `Titration.Tests/Hfs/HfsViewsIntegrationTests.cs` pulls `hfs:0.2.5`, "a missing one fails the test, it never skips"; local images come from README commands CI repeats (`ci.yml` 136-140). Nothing builds `titration-hfs-sqlite-test`, so `pnpm test` is red for every newcomer. This test is the odd one out (`preparation_test.py:177` patches `verify_hfs_image`; `HermeticEnvironment.cs` says tests never inherit the host). "Aspire is local-only" does not justify (b): local Aspire wiring is already tested (`HostWebStartupTests`, `PreflightAppHostModelTests`), and this is the only check of `verify_container` against real `docker inspect` output, which `resource_operator.py` reuses. (d) rewrites about 129 references across seven files; moving the pin is a qualification decision, not a CI fix.

Costs accepted: the test proves launcher behaviour on 0.2.5, not on the pinned image; a fifth `0.2.5` reference to bump; the pull must fit `RunPython`'s 40-second limit; touched files invalidate the source closure in `qualification.py` (publication pending since 2026-10-25 anyway).

Would change my mind if: `launch_hfs.py` is being retired (the test goes with it), or the qualification owner is already moving the pin to a published release ((d) gives one HFS reference).

## Rebuttals

### Simplicity

Agree with: Robustness on moving the `Networks ⊆ {host}` check into `verify_container` (one `require`, keeps the only container-shape check my rewrite dropped) and on the `verify_hfs_image` test with `subprocess.run` patched (the Docker test was the only thing that ever ran that function). Coherence on no trait and no CI filter (the repo has neither) and on a dated line in ADR 0023 rather than a new ADR.

Disagree with: Coherence's image pull. The container never starts, so `hfs:0.2.5` only lets `docker create` succeed, and only on the runner's Docker; `launch_hfs.py` already runs `verify_container` on the operator's Docker before `docker start` (lines 87, 94) and refuses to start if it fails. The cited precedent `HfsViewsIntegrationTests` starts and queries HFS on a product path with five minutes per Docker call (line 261); this pull would have to fit `RunPython`'s 40 seconds on a runner with no cached image. The `image=` parameters exist only for the test, yet sit in a function `resource_operator.py:29` also calls.

Final: changed from round one. Option (b) as Robustness hardened it: Docker-free tests of `create_arguments`, `verify_container` and `verify_hfs_image`; move `Networks ⊆ {host}` into `verify_container`; rename the Fact; `ci.yml` unchanged; one dated line in ADR 0023: "A test brings its own prerequisites: the toolchain, a pinned pull, or a build that CI repeats. A check that needs one machine's artifact is a runtime precondition that refuses to proceed, never a test."

### Robustness

Agree with: Simplicity on rewriting rather than deleting, renaming the Fact, `ci.yml` unchanged; `Sdk_model_keeps_only_Hfs_as_executables…` still checks in CI, without Docker, that Aspire attaches no default network. Coherence that no `[Trait]` exists in the repo (rules out (c) and the trait half of (a)), that moving pin P is a qualification decision, and that the rule should be a dated line in ADR 0023 because rule 15 alone let this test land. Concession: a ghcr pull is not new to the gate (`HfsViewsIntegrationTests.cs:189` pulls `hfs:0.2.5`).

Disagree with: Coherence's "only check of `verify_container` against real Docker output". Real Docker proves only that the guard accepts our own container on the runner's daemon; if the guard wrongly refuses on a real daemon it fails closed before `docker start` (`launch_hfs.py:87`). Safety lives in the refusal checks, plain comparisons that need no Docker. The pull must finish within `RunPython`'s 40 seconds, and on timeout the Python child is not killed (`ProfileModelTests.cs:114-117`). An `image=` parameter adds a knob to the guard that `resource_operator.py:29` runs before `docker pause`. Simplicity's single network mutation is too little: test a mutation of every field `verify_container` checks.

Final: substance unchanged, option (b) with a mutation test per field and the one-line guard check; the rule lands as Coherence's dated line in ADR 0023, adding "a check that needs one machine's artifact is a runtime precondition, not a test".

### Coherence

Agree with: both, the runtime already checks real Docker output (`launch_hfs.py:87` before start at 94, `resource_operator.py:29` before pause/resume, `runtime.md:722` on running containers), so my claim that the test was the only real inspect check was wrong in substance; if Docker's output drifts the launch fails closed locally, on fictional data only. Simplicity: the launcher is qualification tooling (`apphost/ProfileHosting.cs` 14-19), not the everyday loop. Robustness: moving `Networks ⊆ {host}` into `verify_container` makes the runtime guard stronger than any CI test. (b) matches this folder's own pattern: its tests already fake Docker (`runtime_recipe_test.py` 252-275, `preparation_test.py:177`), with no extra pin, pull or test-only parameter in production code.

Disagree with: Simplicity's "no written rule". The rule implied by rule 15 and ADR 0023 did not stop this test from being written; record Robustness's rule as one dated line in ADR 0023, which already carries dated lines.

Final: changed from (a) to Robustness's hardened (b). Rename the Fact (rule 13), add a dated line to `runtime.md`, leave `ci.yml` unchanged.

## Verdict

Decision: Option (b), hardened. `hfs_network_test.py` becomes Docker-free: it tests `create_arguments` (exactly one `--network host`, no published ports, the ownership labels), `verify_container` against a hand-written inspect document with one mutation per checked field, and `verify_hfs_image` with `subprocess.run` patched. The `NetworkSettings.Networks ⊆ {host}` assertion moves into `verify_container`, so the runtime guard carries it at every launch, pause and resume. The Fact is renamed so it no longer claims Docker. `ci.yml` does not change; no trait, no filter, no skip. The rule is recorded as a dated line in ADR 0023: "A test brings its own prerequisites: the documented toolchain, a pinned pull, or a build command CI repeats. A check that needs one machine's artifact is a runtime precondition that refuses to proceed, never a test." `runtime.md` gets a dated line pointing at it. Pin P and the qualification revision stay untouched.

Because:
- All three members converged on it in round two; the runtime already runs `verify_hfs_image` and `verify_container` on the right daemon before `docker start`, before every pause or resume, and on running containers, so CI re-proving Docker's `--network host` added a pull and a pin for nothing.
- It is the pattern this folder already uses (`preparation_test.py`, `runtime_recipe_test.py` fake Docker) and keeps the gate and CI identical, as rule 15, ADR 0023 and ADR 0024 require; no `[Trait]` or filter exists in the repo and none is introduced.
- Moving the pin (d) is a qualification decision with 125 references and an admission revision behind it; excluding the test (c) is the hidden skip ADR 0024 rejected and breaks `qualification.py` admission.

Dissent: Coherence in round one argued the test was the only check of `verify_container` against real `docker inspect` output and proposed pulling `hfs:0.2.5`; it withdrew after Simplicity and Robustness showed the runtime guard runs the same check before every start, pause and resume. Residual cost accepted: a change in Docker's inspect shape is found at the next local launch as a closed failure, not in a PR.

Reopen if: `launch_hfs.py` becomes part of Compose, the release or the everyday dev loop; or HFS publishes an image for pin P (or the qualification moves to a published release), which would make a real-Docker test self-sufficient.

Recording: the dated line in ADR 0023 and the `runtime.md` note travel with the fix branch (feature `ci-cleanup`), per rule 19; nothing was changed on `main` by this council.
