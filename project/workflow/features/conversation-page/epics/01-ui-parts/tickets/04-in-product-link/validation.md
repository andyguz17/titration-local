# Validation 04 · A link in an answer that opens inside the product

Feature: `conversation-page` · Epic: `01-ui-parts` · Ticket: `04-in-product-link`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/conversation-page.
```

Ready when: `PRE pnpm --version` prints a version number.

## Preconditions

- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH="/home/andres/.nvm/versions/node/v26.13.1/bin:/usr/local/bin:/usr/bin:/bin"`.
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- Every command runs from `/home/andres/Helios/titration/.claude/worktrees/conversation-page`. A command may take up to ten minutes; it has timed out only after that.
- Other validators run at the same time in the same folder. Do not run `pnpm --filter @helios/ui build`: step 5 builds into a folder that belongs to this ticket alone.
- No data is needed.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `PRE pnpm --filter @helios/ui check > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 2 | `PRE pnpm --filter @helios/ui test > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` |
| 3 | `PRE pnpm --filter @helios/ui exec vitest run src/components/rich-text/rich-text.test.tsx --reporter=verbose 2>&1 \| grep -cE '✓.* RichText > (hands an in-product link to the caller and never opens a new tab\|keeps opening a link to another site in a new tab\|treats an address that starts with two slashes as another site\|opens links in a new tab without handing over the page)'` | `4` (one passed line for each of: "hands an in-product link to the caller and never opens a new tab"; "keeps opening a link to another site in a new tab"; "treats an address that starts with two slashes as another site"; "opens links in a new tab without handing over the page") |
| 4 | `PRE pnpm --filter @helios/ui exec vitest run src/components/rich-text > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (every RichText test passes, the ones for an answer that is still arriving included) |
| 5 | `PRE pnpm --filter @helios/ui exec tsdown --out-dir node_modules/.validation/04-in-product-link > /dev/null 2>&1 && echo ok \|\| echo failed` | `ok` (the library builds, into a folder of this ticket only) |
| 6 | `grep -cw "onNavigate" packages/ui/node_modules/.validation/04-in-product-link/components/rich-text/rich-text.d.ts` | `1` or more |
| 7 | `grep -cw "RichText" packages/ui/node_modules/.validation/04-in-product-link/code.d.ts` | `1` or more |
| 8 | `grep -c 'title: "Code/RichText"' packages/ui/src/components/rich-text/rich-text.stories.tsx` | `1` |
| 9 | `grep -cE '^export const (InProductLink):' packages/ui/src/components/rich-text/rich-text.stories.tsx` | `1` |
| 10 | `grep -cw "onNavigate" packages/ui/README.md` | `1` or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only: the build folder of this ticket.

```sh
rm -rf /home/andres/Helios/titration/.claude/worktrees/conversation-page/packages/ui/node_modules/.validation/04-in-product-link
```
