# Ticket 02 · Test runner

Feature: `shell-frame` · Epic: `01-app-foundation` · Size: S · Depends on: `01-app-foundation/01-library-consumer`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` (Scope: "A test runner for `apps/web`")
- `AGENTS.md` (rules 13, 15)
- `packages/ui/package.json` (`test` script, vitest, testing-library, jsdom versions), `packages/ui/vitest.config.ts`, `packages/ui/vitest.setup.ts`
- `turbo.json` (the `test` task already exists and depends on `^build`)
- `apps/web/package.json`, `apps/web/tsconfig.app.json`

## Requirement

`apps/web` runs tests with the same stack as `packages/ui`: vitest, jsdom, `@testing-library/react`, `@testing-library/jest-dom`, at the same versions. A `test` script (`vitest run`) exists so `pnpm test` at the root includes the app. Test files live next to the code as `*.test.tsx` or `*.test.ts` under `src/`. One smoke test renders `App` and asserts the "Titration" page head is in the document. TypeScript covers the test files (vitest globals or explicit imports, as `packages/ui` does).

## Acceptance

1. Given a clean install, when `pnpm --filter @titration/web test` runs, then it reports one test file, one passing test, exit code 0.
2. Given the root, when `pnpm test` runs, then the Turborepo output lists `@titration/web#test` as executed and the run ends green.
3. Given `apps/web/package.json`, when it is read, then it has a `test` script and dev dependencies for vitest, jsdom, `@testing-library/react` and `@testing-library/jest-dom` at the versions `packages/ui` uses.
4. Given `pnpm --filter @titration/web check`, when it runs, then it is green with the test file included in the TypeScript program.

## Constraints

- Copy the configuration shape of `packages/ui` (config file, setup file, include pattern); do not invent another layout.
- `pnpm install --frozen-lockfile` must stay valid after the lockfile update: run `pnpm install` once to update `pnpm-lock.yaml` and include the lockfile in the files touched.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Coverage thresholds, CI, lint configuration, browser tests.

## Definition of done

- The smoke test passes; `pnpm --filter @titration/web check`, `test` and `build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
