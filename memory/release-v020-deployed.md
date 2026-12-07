---
name: release-v020-deployed
description: "v0.2.0 released and deployed 2026-11-24 from 3ed1abad; rehearsal first, HIE secret key created, a release has ten assets"
metadata:
  node_type: memory
  type: project
  originSessionId: f4645641-2148-4c05-bb70-4578af6b9b52
  modified: 2026-11-24T03:25:37.783Z
---

v0.2.0 was tagged on `3ed1abad` and deployed green on 2026-11-24 (run 45315706870; seed 708 s, 3475 patients, HIE 0.2.0, HFS 0.2.8). Andy chose 0.2.0 over 0.1.13 for the conversation-first redesign.

- The deploy job requires the repo secret `TITRATION_HIE_SECRET_KEY` since PR #271; it did not exist and Andy created it himself on 2026-11-24 with `openssl rand -base64 32 | gh secret set`. Before a release, diff `release.yml` against the last tag and compare its required names with `gh secret list`.
- A rehearsal tag `v0.0.0-rehearsal.<YYYYMMDDHHMM>` ran first (about 25 min) and was deleted with `gh release delete --cleanup-tag`; that also removes the local tag.
- A Release has ten assets (four images, the Compose bundle, a `.sha256` each). RELEASING.md still says twelve in steps 2 and 4: stale, not fixed yet.
- Annotated tags need the identity too: see [[git-identity-dev-worker3]].
- The install smoke was not run (no Docker host named for it).

Related: [[no-release-until-pipelines-verified]], [[release-v0111-deployed]].
