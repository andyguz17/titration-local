# Ticket 02 · The release skill

Feature: `ci-release-compose` · Epic: `04-release-workflow` · Size: S · Depends on: `04-release-workflow/01-release-yml`

## Read first

- `AGENTS.md` (rules 3, 8, 13, 16, 19; the Skills section and its table)
- `.agents/skills/README.md` (how a skill is written: frontmatter `name` and `description`, numbered steps, under 150 lines, a row in the table and in `AGENTS.md`)
- `.agents/skills/pre-push/SKILL.md` and `.agents/skills/commit-and-pr/SKILL.md` (tone, length, how they reference each other)
- `.github/workflows/release.yml` (what the tag triggers), `infra/compose/README.md` (the install-from-Release steps to link, not repeat)
- HIE's `RELEASING.md` for the shape of a release procedure (`gh api repos/HeliosSoftware/hie/contents/RELEASING.md -q .content | base64 -d`); this repo keeps it as a skill, not a root file (rule 7)
- `docs/decisions/0023-ci-release-and-compose-stack.md`

## Requirement

`.agents/skills/release/SKILL.md` (frontmatter `name: release`, a one-sentence `description` saying when to use it) with these numbered steps, each with the exact command: (1) preconditions: `main` is what you want to ship and its latest CI run is green (`gh run list --branch main --workflow ci.yml --limit 1`); (2) choose the version: semantic versioning, `vX.Y.Z` for a release, `vX.Y.Z-rc.N` for a pre-release, the tag is the version and no file is bumped; (3) create and push the annotated tag from an up-to-date `main` checkout (`git switch main && git pull --ff-only`, `git tag -a vX.Y.Z -m "Titration X.Y.Z"`, `git push origin vX.Y.Z`); (4) watch the run (`gh run list --workflow release.yml --limit 1`, `gh run watch <id>`); (5) verify the Release (`gh release view vX.Y.Z`: fourteen assets, the pre-release flag as expected, notes present) and do the install smoke on a Docker host following `infra/compose/README.md`; (6) if the run failed: nothing to undo when no Release was created; when it was, `gh release delete vX.Y.Z --cleanup-tag --yes`, fix on a branch through a pull request (rule 19), then tag again with the same version only if nothing was published; (7) what is explicitly not part of a release today (no registry, no deploy) with a link to the ADR. Under 150 lines.

A row in the table of `.agents/skills/README.md` and in the skills table of `AGENTS.md` ("Cutting a release" → `release`). The `commit-and-pr` and `pre-push` skills gain one sentence each pointing at `release` where a person would look for it.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `.agents/skills/release/SKILL.md` exists, starts with frontmatter containing `name: release` and a `description:` line, and has under 150 lines.
2. It contains the commands `git tag -a`, `git push origin`, `gh run watch`, `gh release view`, `gh release delete` and the strings `-rc.`, `infra/compose/README.md`, `0023`.
3. `grep -c "release" .agents/skills/README.md` prints `1` or more on a table row (a line starting with `|`), and `grep -n "release" AGENTS.md` shows a line in the skills table.
4. Every command in the skill is in a fenced code block or inline code; no step says "see the workflow" without the command.
5. No new root file.

## Constraints

- English; the skill describes how, the ADR decides what; link, do not repeat.
- Never a command that pushes to `main` or force-pushes; tags are pushed by name only.
- Follow the existing skill format exactly.

## Out of scope

- Automating the tag (a `workflow_dispatch` that creates it was declined in the briefing).
- Changing `release.yml`.

## Definition of done

- Acceptance statements 1 to 5 hold.
- No TODO; no sentence that will be false after the registry arrives without saying so ("today").
- Nothing committed; the report lists the files touched.
