# Validation 01 · The preview uses the width of the detail

Feature: `playbook-preview-width` · Epic: `01-preview-width` · Ticket: `01-use-the-detail-width`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.

Ready when: GET http://localhost:5274 answers 200 and http://localhost:5274/playbooks lists "Specimen rejection".

## Preconditions

- None. The playbook "Specimen rejection" comes with the product. Do not install it.

## Measuring

"Measure" means running this with `browser_evaluate` while Preview is selected. `detail` is the content box of the detail area; `sheet` is the box of the preview; `note` is the text "Example data" beside the tabs.

```js
() => {
  const box = (e) => { const r = e.getBoundingClientRect(); return { left: Math.round(r.left), right: Math.round(r.right), width: Math.round(r.width) }; };
  const sheetOf = (e) => { while (e && parseFloat(getComputedStyle(e).minHeight) !== 360) e = e.parentElement; return e; };
  const texts = [...document.querySelectorAll('*')].filter((e) => e.children.length <= 1);
  const last = (pattern) => texts.filter((e) => pattern.test(e.textContent.trim())).pop();
  const frame = [...document.querySelectorAll('iframe')].find(sheetOf) ?? null;
  const said = last(/^(Opening the preview|This preview could not be shown)/);
  const note = last(/^Example data$/);
  const sheet = sheetOf(frame ?? said);
  if (!sheet) return 'no preview on screen';
  const parent = sheet.parentElement, p = parent.getBoundingClientRect(), s = getComputedStyle(parent);
  const left = p.left + parent.clientLeft + parseFloat(s.paddingLeft);
  return { detail: { left: Math.round(left), right: Math.round(left + parent.clientWidth - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight)) }, sheet: box(sheet), frame: frame && box(frame), note: note && box(note) };
}
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Resize the browser to 1420 x 900. Open http://localhost:5274/playbooks, pick "Specimen rejection", press Preview, wait until the analysis is drawn, and measure | `sheet.left` equals `detail.left` and `sheet.right` equals `detail.right`, each within 2 px; `sheet.width` is more than 800; `frame.width` is within 4 px of `sheet.width` |
| 2 | From the same measure | `note.right` is at most `sheet.right` and no more than 24 px from it |
| 3 | Take a snapshot of the page | The foot reads "Example data: these are not", the Organization's name and "numbers. Install the playbook to see this on your own data.", with a button "Install" |
| 4 | With `browser_evaluate`, compare the right edge of that "Install" button in the foot (the last button "Install" of the page) with `sheet.right` | The button ends inside the sheet, no more than 40 px from its right edge |
| 5 | Resize to 1920 x 1000 and measure | `sheet.left` and `sheet.right` equal those of `detail`, each within 2 px; `sheet.width` is more than 1200 |
| 6 | Resize to 1420 x 900. Reload the page, pick "Specimen rejection" and stay on About. Run the script "Hold" below, then press Preview and measure while "Opening the preview" is on screen | `frame` is null; `sheet.left` and `sheet.right` equal those of step 1, each within 10 px |
| 7 | Reload the page, pick "Specimen rejection" on About, run the script "Fail" below, press Preview, wait for "This preview could not be shown" and measure | `frame` is null; "Try again" is on screen; `sheet.left` and `sheet.right` equal those of step 1, each within 10 px |
| 8 | In `/home/andres/Helios/titration/.claude/worktrees/playbook-preview-width`, run `git diff --name-only origin/main...HEAD -- apps packages` | Exactly one line: `apps/web/src/pages/playbooks/PlaybookPreview.tsx` (About and the shared components are untouched) |
| 9 | In `/home/andres/Helios/titration/.claude/worktrees/playbook-preview-width`, run `grep -c "at most 700 px" docs/modules/12-playbooks/playbook-preview/brief.md` | `0` |
| 10 | There, run `grep -rn "max-width:700px" docs/design/mockups/conversation-first --include=*.css` | No output |
| 11 | There, run `grep -c "^. 2026-12-22 .*771" docs/design/modules/12-playbooks/brief.md` | `1` |

"Hold" keeps the request of the preview unanswered and "Fail" answers it with an error. Both last until the page is reloaded.

Hold:

```js
() => { const real = window.fetch; window.fetch = (input, init) => /\/playbooks\/[^/]+\/preview/.test(String(input?.url ?? input)) ? new Promise(() => {}) : real(input, init); }
```

Fail:

```js
() => { const real = window.fetch; window.fetch = (input, init) => /\/playbooks\/[^/]+\/preview/.test(String(input?.url ?? input)) ? Promise.resolve(new Response('{}', { status: 500, headers: { 'content-type': 'application/json' } })) : real(input, init); }
```

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it).

```sh
nothing
```
