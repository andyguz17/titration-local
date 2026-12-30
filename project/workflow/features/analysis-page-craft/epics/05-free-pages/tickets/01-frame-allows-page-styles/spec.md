# Ticket 01 · A page may carry its own styles and animations

Feature: `analysis-page-craft` · Epic: `05-free-pages` · Size: M · Depends on: `02-server-page-check/03-assistant-drives-renderer`

## Read first

- `AGENTS.md` (rules 1, 2, 8, 9, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/brief.md` (the decisions of the briefing bind this ticket)
- `apps/web/vite.artifact-frame.ts` (`artifactFramePolicy`), `apps/web/artifact-frame.html`, `apps/web/Caddyfile`, `apps/web/src/artifact-frame/ArtifactFrame.tsx`
- `apps/web/frame-test/artifact-frame.spec.ts` (what the frame blocks today: image, fetch, navigation, popup, form, storage)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` point 3 and Consequences (accepted channels out of the frame)

## Requirement

The frame's policy lets a page define its own CSS: a `<style>` element with rules and `@keyframes` written by the page applies, in the person's panel and in the renderer alike. Everything else the frame blocks stays blocked: images of any source, fetch, navigation, popups, forms, storage, fonts from elsewhere. A style may not load anything: `url()` to any source is still refused by the policy.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A page with `<style>{`@keyframes rise{from{opacity:0}to{opacity:1}} .bar{animation:rise .4s}`}</style>` shows its bars with that animation running.
2. With reduced motion requested, a page that writes its animation under `@media (prefers-reduced-motion: no-preference)` shows no motion.
3. A style with `background:url(https://example.com/x.png)` loads nothing; the frame test for a blocked image still passes.
4. The existing frame tests for fetch, navigation, popup, form and storage still pass.
5. The policy string is asserted by a test, in the built frame and in the dev server.

## Constraints

- Only `style-src` changes; `script-src`, `img-src`, `connect-src`, `font-src` and the sandbox do not.
- The policy is one fact in `vite.artifact-frame.ts`; Caddy and the renderer read the same.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Tailwind classes compiled for a page.
- Audio, video or canvas policy changes.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; a test that contradicts this ticket changes or goes in the same change (AGENTS.md rule 20).
- `pnpm --filter <workspace> check` and `pnpm --filter <workspace> test` are green for every workspace touched.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code; comments and READMEs touched tell the truth.
- Structured logs with ids, no protected health information, no secrets, no picture bytes.
- Nothing committed; the report lists the files touched.
