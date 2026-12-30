# Council 2026-12-07 · Where the picture of an analysis page is taken (feature `analysis-page-craft`, in analysis)

**Decision:** Where is each revision of an Assistant-written analysis page rendered so the Assistant receives a picture of what it drew, and does that renderer replace today's page check in the person's tab?

**What binds:** `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (points 3, 4, 6, 7 and the 2026-12-01 amendment), `docs/decisions/0014-titration-service.md` point 7 (disclosure check before the model), `0016` (Assistant and MCP opt-in), `0020` (client tools, stable system prompt), `0041` (model providers), `0023`/`0025` (Compose deploy). Owner's constraints: the most robust option; the check with a picture takes no longer than today's check on the same stack (browser kept warm); the Assistant fixes only what is broken (overlapping, cut, empty, not drawn), never aesthetics, inside the existing 3-fix budget; pages will carry their own drawing and animation, so defects in a page's own markup must be caught; a 1,700-line page must be handled.

**Options:**
- A. A headless browser on the server renders the revision, runs the check and returns a screenshot as an image block in the write's tool result; the client-tool check goes away. Owner leans here.
- B. The check stays in the person's tab; the frame rasterizes itself in the same pass (needs `img-src data: blob:` in the frame's policy; redraws rather than photographs).
- C. A beside B: server picture only, the tab keeps the functional check.

**Must settle:** (1) server or tab; (2) replace or beside; (3) which service owns the renderer and how it reads the calculation results without the person's session; (4) how model-written code is isolated on the server; (5) what crosses to the model and what ADR 0014/0035 must say; (6) a provider or model that takes no image; (7) keeping image bytes out of the stored session (the SDK serializes them as base64 into Postgres).

**Where it lands:** `services/assistant` (page-check, tool results, providers), `apps/web` (artifact frame, check client tool), `apphost/`, `infra/compose/`, possibly a new workspace under `services/`.

**Paths worth reading:**
- `services/assistant/src/conversation/infrastructure/page-check.ts`
- `apps/web/src/pages/conversation/checkAnalysisPage.ts`
- `apps/web/vite.artifact-frame.ts` and `apps/web/src/artifact-frame/messages.ts`
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md`
- `services/assistant/src/providers/model-provider.ts`

## Positions

**Simplicity.** A, replacing the tab's check, with no new workspace: a pinned stock Playwright container (`run-server`) driven by the Assistant opens a web entry hosting today's frame and check code (as `apps/web/frame-test/harness.tsx`), returns the PageCheck plus a picture. The Assistant answers the browser's requests (`page.route`) with the turn's identity headers. No secrets, no network but the Assistant's link, Chromium sandboxed, fresh context per check. Tiles the model does not shrink. `ModelProvider` flag (off for OpenRouter). `saveSnapshot` replaces image blocks with a text line. Deletes `KeptWrite`, `AbsentWrite`, `closedWriteResult`; dropping pause/resume pays for the screenshot. B adds a DOM-to-image library, a wider frame policy and three engines, and keeps the pause.

**Robustness.** A hardened, replacing; the tab only displays. New `services/page-render`, no identity; requests return to the Assistant. Own container: `network_mode: none`, limits, `init`, Chromium sandbox via seccomp, one context per check, 60 s then kill, bounded slots; down or full is today's "not checked", `/health` degraded. The value-free PageCheck stays the gate and the renderer measures overlap, cut, empty and not drawn as value-free problems so the gate never needs vision. Picture is data like rows: never logged, traced, streamed, stored. Facts: the Responses adapter fails the whole call when a model takes no image; verdicts live only in the tab (`stores/page-checks.ts`); no Compose container has limits today.

**Coherence.** A replacing `check_analysis_page`; one check, one renderer built from the frame's own code. New deployable on CI's pinned Playwright image, `assistant` profile, no identity. `artifactFramePolicy` kept; seccomp for that container (ADR 0029 point 6). Amend ADR 0035 point 7 and ADR 0014 point 7 (a picture crosses like rows); ADR 0018's check step gains `analysis`, `revision`, `passed`. `passed` never depends on the picture; `ModelProvider.acceptsImages`. `saveSnapshot` strips images.

## Rebuttals

**Simplicity.** Adopts the two facts of robustness, the ADR 0018 fields, the deadline, limits, `init`, seccomp and "not checked" when down. Against a workspace (both designs route requests through the Assistant anyway), against `network_mode: none` (custom transport; an internal network suffices), against a geometric gate (false positives replace a correct answer; TPAD overlaps on purpose) and against rewriting history after the read (breaks `ASSISTANT_HISTORY_CACHE`): strip only in `saveSnapshot`.

**Robustness.** Concedes the network: an `internal: true` network with only the Assistant. Holds the measured problems: otherwise `holdsAnswer` never holds a visual defect and a model without images never sees one; measure conservatively. `script-src 'self'` lets page code ask any same-origin path, and routed with identity that is an authenticated read: route only the calculation endpoints from the host page and abort the rest. Stock `run-server` runs `npx -y playwright@…`, which cannot download offline and ties the Assistant's client to another image's server.

**Coherence.** Moves to no workspace (Compose already runs stock images; CI pins the Playwright image to the lockfile). Sides with robustness on measured problems as `PartProblem`s: errors hold the answer, warnings are the model's judgement. Against spending a fix on a rewrite after a pass (ADR 0035 counts failed checks) and against stripping images per call (cache prefix, ADR 0020): strip once in `saveSnapshot`.

## Verdict

Decision: Each revision is rendered and checked by a warm headless Chromium on the server, in a container of its own driven by the Assistant, and the check in the person's tab is removed; the write's result carries the value-free PageCheck plus tiles of the page as image blocks when the model takes images. The gate stays value-free: the renderer measures what is unambiguously broken (nothing drawn, invalid geometry, zero size, a script error) as errors that hold the answer, and overlap and cut as warnings the model judges with the picture.
Because:
- Unanimous on server and replace: it removes the pause/resume of every check and the turn that waits on a closed tab, and that time pays for the screenshot; a tab can only redraw itself.
- Two of three on no workspace of ours and on measured problems as the gate; the answer must be held without vision so every provider is protected.
- Images are stripped once in `saveSnapshot` (prompt cache), sent only when `ModelProvider` declares image input, never logged, traced or stored; the container sits on an internal network with only the Assistant, which routes only the frame's assets and the calculation result endpoints.
Dissent: Robustness, on no workspace: stock `run-server` downloads Playwright at start and ties the Assistant's client version to another image. Answered by a first ticket that proves the stock image starts offline at the lockfile's version; if it does not, a thin image (a Dockerfile, no service code) is built with the release.
Reopen if: the check with a picture measures slower than today's check on the same stack; the deploy host cannot run Chromium sandboxed; or a page with no turn (a playbook copy at install) must be checked, in which case titration calls the renderer.
Record: ADR draft (amends 0035 points 4 and 7, 0014 point 7, 0018, 0041) travels with the feature's pull request; written in the worktree, not on main.
