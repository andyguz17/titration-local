# Validation 02 · Answer with sources

Feature: `assistant-panel` · Epic: `03-rich-text-answers` · Ticket: `02-answer-with-sources`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
pnpm --filter @helios/ui storybook
```

Ready when: GET http://localhost:6006 answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:6006, search the sidebar for "rich text", open the story "Assistant answer · rich text"; snapshot the preview | A question, then an answer with a heading, a bulleted list, a table with a header row, a SQL code block with coloured keywords, a link; under the answer the text "From run_01JA7Q… · de-identified sample · data as of 2026-10-06 04:12" |
| 2 | Evaluate the answer link's `target` and `rel` | `_blank`; `rel` contains `noopener` and `noreferrer` |
| 3 | Check for dialogs and evaluate whether a `script` element exists inside the story root | No dialog; no `script` element; no literal `<script>` text shown |
| 4 | Search the preview text for "chat", "import" and "sync", case-insensitive | No match |
| 5 | Stop Storybook; run `pnpm --filter @helios/ui test` | Exit code 0 |
| 6 | `pnpm --filter @titration/web check` | Exit code 0 |
| 7 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; a test whose name or file mentions an answer or sources is listed as passed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# Storybook already stopped in step 5
```
