# Ticket 01 · The code editor can wrap long lines

Feature: `study-step-json` · Epic: `01-step-content-as-code` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 13, 20)
- `.agents/skills/ui/SKILL.md`, sections "Component library" and "Composition"
- `docs/decisions/0012-helios-ui-component-library.md`
- `packages/ui/src/components/code-editor/code-editor.tsx` (`CodeEditorContent`, its engine props and its fallback rows)
- `packages/ui/src/components/code-editor/engines/codemirror.tsx`
- `packages/ui/src/components/code-editor/code-block.tsx` (`wrap`: same name and same behaviour)
- `packages/ui/src/components/code-editor/code-editor.stories.tsx`

## Requirement

`CodeEditorContent` accepts `wrap`, off by default, with the meaning it already has in `CodeBlock`: a long line continues on the next row inside the editor instead of scrolling it sideways, and a word with no spaces breaks.

## Acceptance

1. Given `wrap`, when a line is longer than the editor is wide, then it continues below, the editor does not scroll sideways, and the line keeps one number, at its first row.
2. Given `wrap`, then the plain rows shown while the engine loads wrap too, so the code does not jump when the engine arrives.
3. Given `wrap`, then fold buttons stay on the first row of their line and folding works.
4. Without `wrap`, every editor of the product behaves as before.
5. A story named `WrappedLines` in `Code/CodeEditor` shows a read-only JSON of at least three levels with one text of more than 600 characters and one unbroken word of more than 300, with Copy in its header.

## Constraints

- The engine contract stays an adapter: `wrap` travels as a prop of the engine, and nothing outside `engines/` imports CodeMirror.
- No new dependency.
- One test that `wrap` reaches the real engine and that it is off by default is enough; no test of looks.

## Out of scope

- Search, expand or any other new control in the editor
- Using `wrap` in the existing pages

## Definition of done

- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
