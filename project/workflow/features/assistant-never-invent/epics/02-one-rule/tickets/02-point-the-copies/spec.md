# Ticket 02 · Point the copies

Feature: `assistant-never-invent` · Epic: `02-one-rule` · Size: M · Depends on: `02-one-rule/01-write-the-rule`

## Read first

- `AGENTS.md` (rules 2, 3, 13)
- `services/assistant/.agent/README.md` (Contribute: 150 lines, flags)
- `services/assistant/.agent/agents/assistant.md` (the rule written by ticket 01)
- The files that repeat a not-inventing rule today: `agents/assistant.md` (the lines on a view that cannot be read and on "If you do not know or cannot do something"), `agents/page-explainer.md:14`, `skills/pages/page-conversation/SKILL.md:46`, `page-analyses`, `page-reports`, `page-report-editor`, `page-report-document`, `page-monitoring`, `skills/blocks/report-section/SKILL.md`, `skills/product/analysis-page/SKILL.md` (lines 77, 108-112, 128, 136; it carries flag markers), `skills/product/data-exploration/SKILL.md`, `skills/product/tool-choice/SKILL.md`

## Requirement

Rules that repeat the general rule are removed from those files or reduced to a pointer, so the rule is stated in one place. A line stays when it is specific to that page or tool and not a repeat: a tool's own constraint (the sources line comes from the tool, never typed; a peek is never the answer; a status is the person's; no Plan, no change) or what the product cannot do on that page. None of the kept lines may say "never estimate" in a way that contradicts the one rule.

## Acceptance

1. No file other than `agents/assistant.md` states in general terms that the Assistant must not invent, guess or estimate.
2. Lines about a specific tool, page or block constraint are kept.
3. Every file stays under 150 lines as an agent reads it, with no flag and with every flag on; `analysis-page` flag markers are intact.
4. `page-conversation` says to answer from what a tool returned in one line that points to the rule, or drops the line.
5. Nothing in these files says what the Assistant cannot do or what used to exist.

## Constraints

- Markdown only; no TypeScript
- Do not rewrite a file beyond the lines it repeats

## Out of scope

- New behaviour; tests (ticket 03)

## Definition of done

- `pnpm --filter @titration/assistant test` green
- Nothing committed; the report lists each file and the lines removed or pointed
