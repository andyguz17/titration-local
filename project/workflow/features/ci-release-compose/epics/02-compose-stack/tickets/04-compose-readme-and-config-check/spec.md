# Ticket 04 · Compose README and the config check

Feature: `ci-release-compose` · Epic: `02-compose-stack` · Size: S · Depends on: `02-compose-stack/03-sample-and-assistant-profiles`

## Read first

- `AGENTS.md` (rules 3, 7, 8, 9, 13; the `infra/` row of the map)
- `.agents/skills/repo-hygiene/SKILL.md` (where infra files go; READMEs short and current)
- `docs/decisions/0023-ci-release-and-compose-stack.md`, `0007-terraform-local-modules-and-envs.md`
- `infra/README.md` (its tree and its "No scripts, no pipelines" sentence), `apphost/README.md` (the tone and length of a how-to-run README in this repo)
- `infra/compose/compose.yaml` and `.env.example` as left by tickets 01 to 03
- `/home/andres/Helios/titration/.claude/workflow/features/ci-release-compose/brief.md` (the install story agreed with the person: tag, Release assets, `docker load`, `.env`, `up`, upgrade, data in volumes)

## Requirement

`infra/compose/README.md`, in English and under 120 lines, tells a person who has never seen the repo how to run the stack, in this order: what it is and what it is not (the deployment artifact of the full stack; Aspire is the development path, link ADR 0023 and 0006); prerequisites (Linux host or Docker Desktop with Linux containers, Docker Engine with Compose v2, cgroup v2, roughly how much disk and memory); install from source (`cp .env.example .env`, the variables table with one line each, `DOCKER_GID` and how to get it, `docker compose build`, `docker compose up -d --wait`, the URL); install from a GitHub Release (download the assets, `docker load -i` each image, the Compose bundle, set `TITRATION_VERSION` in `.env` to the release version, `up`); profiles `sample` and `assistant` (including the web rebuild for the Assistant switch and the pending row); where the data lives (the two volumes) and how to back it up; upgrade (load the new images, change `TITRATION_VERSION`, `up -d`); stop and remove (`down`, `down -v` deletes the data); troubleshooting (an unfilled `.env` fails `docker compose config` naming the variable; a missing `DOCKER_GID`; a run that fails because the runtime images are absent, fixed by `docker compose build`).

`infra/README.md` gets a `compose/` entry in its tree and its "No scripts, no pipelines" sentence becomes true again: Terraform still deploys the demo by `terraform apply`; the CI workflows (ADR 0023) build and release but do not deploy. `AGENTS.md`'s `infra/` row mentions `compose/` in one clause.

The config behaviour is confirmed, not changed: `docker compose config -q` with an unfilled `.env` fails naming the first missing variable; with a filled one it passes; `docker compose config --images` lists only pinned tags. The README quotes the exact failure line a person sees.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `infra/compose/README.md` exists, has under 120 lines, and contains the words `docker load`, `TITRATION_VERSION`, `DOCKER_GID`, `--profile sample`, `--profile assistant`, `down -v`, `0023`, `0006`.
2. `infra/README.md` names `compose/` in its tree, and `grep -c "No scripts, no pipelines" infra/README.md` prints `0` or the sentence is followed by the CI clarification (either the sentence is rewritten or qualified; the validator checks that the word `ci.yml` or `ADR 0023` appears in `infra/README.md`).
3. `grep -c "compose" AGENTS.md` prints `1` or more, on the `infra/` row.
4. With an unfilled copy of `.env.example`, `docker compose config -q` fails and its message contains a variable name that the README's variables table lists.
5. Every variable name in `.env.example` (lines matching `^[A-Z_]+=`) appears in the README.
6. No new file in the repository root.

## Constraints

- Vocabulary: Organization, receiving, transform; no "chat".
- The README does not repeat what the ADR decides or what each service's README says about its configuration; it links.
- No scripts added; the commands are the person's to type.

## Out of scope

- Changing `compose.yaml` beyond comments, unless a README sentence cannot be made true without it (then state it).
- The release procedure (epic 04 writes the `release` skill and links this README).

## Definition of done

- Acceptance statements 1 to 6 hold.
- No TODO, no stale sentence ("CI arrives later", "no pipelines" unqualified).
- Nothing committed; the report lists the files touched.
