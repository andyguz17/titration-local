# Ticket 02 · Docker-free launcher test

Feature: `ci-cleanup` · Epic: `02-ingest-green` · Size: M · Depends on: `02-ingest-green/01-declared-build-dependencies`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 12, 13, 15)
- `/home/andres/Helios/titration/.claude/workflow/council/2026-10-29-ingest-docker-tests-in-ci.md`, section "Verdict" (the decision this ticket implements, word for word)
- `services/ingest/Ingest.Tests/Profiles/hfs_network_test.py` (the test to rewrite)
- `services/ingest/Ingest.Tests/Profiles/ProfileModelTests.cs` (lines 93-118: the Fact and the `RunPython` helper)
- `services/ingest/Profiles/launch_hfs.py` (`create_arguments` 26-31, `inspect` 34-37, `verify_container` 40-49, `main` 52-109)
- `services/ingest/Profiles/setup.py` (`verify_hfs_image` 96-102), `services/ingest/Profiles/safety.py` (`require`)
- `services/ingest/Profiles/resource_operator.py` (line 29 calls `verify_container` before pause, resume, status)
- `services/ingest/Ingest.Tests/Profiles/preparation_test.py` (line 177: `patch.object` on `verify_hfs_image` and `subprocess.run`) and `runtime_recipe_test.py` (lines 252-275: a fake `subprocess` namespace), the folder's existing Docker-free patterns
- `services/ingest/Profiles/runtime.md` (lines 1-20) and `docs/decisions/0023-ci-release-and-compose-stack.md` (dated lines style)

## Requirement

Implement the council verdict of 2026-10-29:

1. `hfs_network_test.py` no longer runs the `docker` command. It keeps one `unittest.TestCase` with three tests: `create_arguments` yields exactly one `--network` and it is `host`, no `--publish`/`-p`, both ownership labels, the `/data` bind mount and the entrypoint; `verify_container` accepts a hand-written inspect document shaped like the one `docker inspect` returns for an owned, unstarted container and raises `ValueError` for one mutation of every field it checks (name, image, each label, NetworkMode, PortBindings, the mount, each env value, Entrypoint/Cmd, and the new networks check); `verify_hfs_image` passes with `subprocess.run` patched to return the expected inspect JSON and raises `ValueError` when the Id, platform or revision label differs. No live Docker, no sleeps.
2. `launch_hfs.py` `verify_container` gains the check that `NetworkSettings.Networks` is a subset of `{"host"}` (one `require`), so the runtime guard carries what the old test asserted on its own. `main()` and `resource_operator.py` need no change: they already call `verify_container`.
3. The Fact in `ProfileModelTests.cs` is renamed to state what the test now proves (the launcher's arguments and guards, no Docker) in the file's Snake_case sentence style; its doc comment, if any, tells the truth (rule 13).
4. ADR 0023 gets one dated line after its last dated line: `2026-10-29: a test brings its own prerequisites: the documented toolchain, a pinned pull, or a build command CI repeats; a check that needs one machine's artifact is a runtime precondition that refuses to proceed, never a test (council 2026-10-29, ingest HFS launcher test).` `runtime.md` gets one dated line in its own style saying that the launcher test is Docker-free and the networks check lives in `verify_container`.

## Acceptance

1. Given Docker stopped, when `python -I services/ingest/Ingest.Tests/Profiles/hfs_network_test.py` runs, then it prints `OK` and exits 0.
2. Given the test file, when it is searched for the string `"docker"` as a subprocess argument, then nothing is found.
3. Given the Services run on the pull request, when `ingest` finishes, then it is green.
4. Given `launch_hfs.py`, when `verify_container` receives an inspect document whose `NetworkSettings.Networks` contains a key other than `host`, then it raises `ValueError`.
5. Given `ProfileModelTests.cs`, when searched for `Actual_Docker_construction`, then nothing is found, and the renamed Fact still runs `hfs_network_test.py`.
6. ADR 0023 and `runtime.md` each contain one new line dated 2026-10-29 about this.

## Constraints

- Do not touch `verify_hfs_image`'s pinned tag, Id or revision, nor any pin to HFS commit e0bd5cb: the qualification pin is out of scope by decision.
- No `[Trait]`, no `Skip`, no CI filter, no change to any workflow (council verdict).
- No new dependency: the standard library's `unittest.mock` is what the folder already uses.
- English only; no attribution trailers.

## Out of scope

- Publishing or rebuilding `titration-hfs-sqlite-test`.
- Any other `Actual_*` test.

## Definition of done

- `python -I services/ingest/Ingest.Tests/Profiles/hfs_network_test.py` passes locally.
- `pnpm --filter @titration/ingest check` is green.
- `git status --short` lists only `services/ingest/Ingest.Tests/Profiles/hfs_network_test.py`, `services/ingest/Ingest.Tests/Profiles/ProfileModelTests.cs`, `services/ingest/Profiles/launch_hfs.py`, `services/ingest/Profiles/runtime.md`, `docs/decisions/0023-ci-release-and-compose-stack.md`.
- Nothing committed; the report lists the files touched.
