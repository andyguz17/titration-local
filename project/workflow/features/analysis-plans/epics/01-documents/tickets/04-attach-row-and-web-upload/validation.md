# Validation 04 · Attach row and web upload

Feature: `analysis-plans` · Epic: `01-documents` · Ticket: `04-attach-row-and-web-upload`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`.

```sh
pnpm install --frozen-lockfile
pnpm --filter @titration/titration build
pnpm --filter @helios/ui build
# (the web check resolves @helios/ui from its dist)
pnpm --filter @helios/ui dev
```

Last command in the background. Ready when: `GET http://localhost:6006` answers 200.

## Preconditions

- Port 6006 free. Browser 1440 × 900.
- No files are needed on disk: steps 4 and 5 build the files in the page (the validator has no tool for the native file chooser).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` then `pnpm --filter @helios/ui test` | Both exit 0; passing tests whose names contain `Attach` |
| 2 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test` | Both exit 0; passing tests whose names contain `documents` (store and service) |
| 3 | Open http://localhost:6006 and navigate to the story Components › Attach › Default (`?path=/story/components-attach--default`) | A row with the text `Attach a document (a policy, a protocol, a paper)` and no items |
| 4 | In that story (id `components-attach--default`, Actions panel open), inject the file instead of using the native chooser: `browser_evaluate` on the Storybook page (not inside the iframe URL) with: `() => { const w = document.querySelector('#storybook-preview-iframe').contentWindow; const d = w.document; const input = d.querySelector('input[type=file]'); const dt = new w.DataTransfer(); dt.items.add(new w.File([CONTENT], NAME, { type: TYPE })); input.files = dt.files; const n = input.files.length; input.dispatchEvent(new w.Event('change', { bubbles: true })); return n; }` (the component clears the input after the event, so count before dispatching) with CONTENT `['Potassium is retested after 12 hours.
']`, NAME `'policy.md'`, TYPE `'text/markdown'` | The call returns 1 and the Actions panel shows `onAdd` whose argument is an array with exactly one entry of class `File` (Storybook shows it as `__className__: "File"`; it does not show the name, which the `Attach` unit tests of step 1 cover) |
| 5 | Same call with CONTENT `['MZ']`, NAME `'fake.exe'`, TYPE `'application/x-msdownload'` | The Actions panel shows `onReject` with reason `Only PDF, images, text, Markdown and CSV`; no new `onAdd` entry |
| 6 | Open Components › Attach › With items (`components-attach--with-items`) | Two items, each with a name, a size ending in `KB` or `MB`, and a `Remove` button; clicking the first Remove logs `onRemove` with its id |
| 7 | Open Components › Attach › With error (`components-attach--with-error`) | The line `Only PDF, images, text, Markdown and CSV` under the row |
| 8 | Open Components › Attach › Dark (`components-attach--dark`) | The row, items and error are readable on the dark background (text contrast visible, no white box) |
| 9 | `pnpm --filter @helios/ui fidelity -- --all` | Every comparison passes except two known failures that predate this feature and also fail on `main` (`home/Home-Dark` dark ~0.69%, `transforms/Main` light ~1.77%); any other failing comparison is a FAIL |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop Storybook
```
