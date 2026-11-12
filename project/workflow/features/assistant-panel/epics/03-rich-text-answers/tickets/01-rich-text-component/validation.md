# Validation 01 · Rich text component

Feature: `assistant-panel` · Epic: `03-rich-text-answers` · Ticket: `01-rich-text-component`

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
| 1 | `grep -E '"(react-markdown|remark-gfm|rehype-raw|rehype-sanitize)"' packages/ui/package.json` | Four lines, one per package |
| 2 | `grep -cE "react-markdown|rehype-sanitize" docs/decisions/0012-helios-ui-component-library.md` | 1 or more |
| 3 | Open http://localhost:6006, search the sidebar for "RichText", open the story "Kitchen sink"; snapshot the preview | A heading, a bulleted list, a table with a header row, a code block whose keywords (for example `SELECT`) have a different colour from the identifiers, a link, and bold text where `<b>` was used; no literal `<b>` text |
| 4 | Evaluate in the preview frame: the link's `target` and `rel` attributes | `_blank` and a value containing `noopener` and `noreferrer` |
| 5 | Open the story "Unsafe input"; check the console messages and for any dialog | No dialog opened; no `script` element inside the story root; no element with an `onerror` attribute; no link whose `href` starts with `javascript:` |
| 6 | Stop Storybook; run `pnpm --filter @helios/ui check` | Exit code 0 |
| 7 | `pnpm --filter @helios/ui test` | Exit code 0; a test file for rich text is listed as passed |
| 8 | `pnpm --filter @helios/ui build` | Exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# Storybook already stopped in step 6
```
