# Validation 01 · A keystroke renders the editor only

Feature: `web-responsiveness` · Epic: `03-typing-renders-only-the-editor` · Ticket: `01-web-keystroke-isolation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/web-responsiveness.
```

Ready when: `node --version` prints v26 after `. /home/andres/Helios/titration/.claude/toolchain/env.sh`.

## Preconditions

- Every command below is prefixed with `. /home/andres/Helios/titration/.claude/toolchain/env.sh && `.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test` | Exit code 0, no failed test |
| 2 | `pnpm --filter @titration/web exec vitest run src/pages/analyses/BlockDetail.keystroke.test.tsx --reporter=verbose` | Exit code 0. The output lists as passed: "keystrokes after the first do not render the block rows", "keystrokes after the first do not render the block output", "the draft survives switching blocks", "the first keystroke enables Save version and marks the block as edited" |
| 3 | `pnpm --filter @titration/web exec vitest run src/pages/analyses/AnalysisCode.test.tsx --reporter=verbose` | Exit code 0; "mounts exactly one editor" is listed as passed |
| 4 | `pnpm --filter @titration/web check` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
