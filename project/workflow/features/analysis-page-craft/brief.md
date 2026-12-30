# Analysis pages the Assistant draws freely, sees and checks

Slug: `analysis-page-craft` · Created: 2026-12-07 · Branch: `feat/analysis-page-craft` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-page-craft`

## Request

The owner, over one conversation (translated): the best playbooks are made outside the product, with free drawing and no kit components; inside, the Assistant leans on the chart catalog and its pages come out basic and flat, needing much guidance. The average person asks simple questions and does not write good prompts, so the product must make up for it: elegant, modern pages with animation, like the TPAD playbook, without prompting. Drop ECharts; nothing predefined for showing data; validations instead of bias. The agent should see what it paints, to know whether it is broken, without adding dead time. The loading skeleton is grey rectangles with no animation and must follow the design. The mark of what is new does not always show: it must be deterministic and a rule. The agent should know what well-made pages look like from references, and a person should be able to show it a reference to build from.

## Understanding

A person asks a plain question and gets a composed page with drawing and animation of its own, in harmony with Titration, because the Assistant is told to do its best creative work on every page and can read well-made pages as references. Every revision is rendered and checked by a browser on the server, which catches what is broken whatever the page draws, shows the Assistant a picture of its page, and no longer depends on the person's tab. What differs from the previous version is always marked, the skeleton moves as drawn, and the chart catalog leaves the pages.

## Scope

In:
- The page check on the server, replacing the check in the person's tab, no slower than before
- Value-free detection of broken drawing in any markup, and of fields read that a calculation does not return
- A picture of each revision to the Assistant, and the person's attached image, for models that take images
- A page's own styles and animations in the frame
- Guidance: the standing creative brief, what a page can do, references in order, the kit as a reference
- Reads of the page of a playbook and of the Library's analyses as references
- The five plain native playbooks redrawn at the level of TPAD; the chart parts leave the page kit
- The mark on every block that differs from the previous version, worked out by the product
- The loading skeleton's shimmer
- The Sources pages' charts without the chart catalog; the unused recharts entry removed
- ECharts, the chart spec, the catalog, their schemas and their mirror in the service deleted; where a page of the earlier design drew a chart it shows the chart's rows as a table

Out:
- Deleting the earlier design's block pages and reports themselves: parallel work on the Library and `analysis-runs-and-schedule` own that
- Opening a web address as a reference: the person attaches a picture
- Checking a page that no turn wrote (a playbook copied at install)
- Playbook Studio

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | One feature or several | One feature with the Assistant's sight inside | The owner: the eyes are a condition, not a later step |
| 2 | Where the picture is taken | A headless browser on the server that also replaces the tab's check (council, `council/2026-12-07-page-picture-renderer.md`) | The most robust; removes the pause of every check and the turn that waits on a closed tab |
| 3 | How much time it may add | None: the check with a picture is no slower than today's, measured on the same stack; the browser stays warm | No dead time for the Assistant |
| 4 | What the Assistant fixes | Only what is broken (overlapping so it cannot be read, cut, empty, not drawn), inside the existing 3 fixes; never looks | Looks are the person's to ask; what is delivered must work |
| 5 | What is marked as new | Every block whose written content differs from the previous version, added or changed, worked out by the product from a fingerprint; a recalculation alone marks nothing | Deterministic; nothing left to the Assistant's memory. Changes pending row 280 |
| 6 | Where looks come from | What the person gives in the Conversation, then the Organization's analyses and playbooks, then the native playbooks (readable whether installed or not). Nothing about looks in the prompt | References are data; no hardcoded style |
| 7 | An Organization with nothing | The Assistant's own imagination, told as a standing brief to do its best creative work in harmony with Titration, plus the native playbooks as references | The person should not have to ask for it |
| 8 | What the Assistant draws with | Nothing predefined: no chart parts and no drawing helpers in the kit | No bias; validations catch what is broken; most use goes through playbooks, which cost the Assistant nothing |
| 9 | The rest of the kit | A reference of the product's common parts, form controls above all; guidelines the Assistant weighs, never a rule or a preference | The owner: there are nuances; the Assistant sees what is best |
| 10 | Design rules for pages | Pages the Assistant writes are exempt from product-map principle 8 and the design system's data visualization limits; reduced motion and theme tokens stay, unless the person gives colours | Animation and free composition are the goal |
| 11 | The skeleton | Follows the artboard `Artifact-Making` (shimmer), still under reduced motion | The code contradicted the design |
| 12 | ECharts | Deleted inside this feature, as its last epic; pages of the earlier design that drew a chart show its rows as a table until the parallel work deletes them | No remnants and no cleanup issue; it does not collide with the branch that deletes the block pages |
| 13 | Roadmap and board | No ROADMAP row, by the owner's choice; the feature has issue #533 and a card on the board "Titration MVP", In progress, assigned to him | The pull request closes #533 under Links |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/assistant` | The check in the renderer, the picture, image input, skills | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, ADR 0020, 0035, 0041 |
| `apps/web` | Frame policy, check code shared with the renderer, the panel, the marks, Sources charts | `.agents/skills/ui/SKILL.md`, `docs/design/modules/02-analysis/brief.md` |
| `packages/ui` | Skeleton, page kit without charts, the mark, own charts for Sources, recharts entry | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, ADR 0012, 0030 |
| `services/titration` | Block fingerprints, reference reads, native playbooks | `.agents/skills/backend/SKILL.md`, ADR 0035, 0038 |
| `services/mcp` | Reference tools, writes without `added` | `services/mcp/README.md` |
| `apphost`, `infra/compose` | The `page-renderer` container | `.agents/skills/aspire-apphost/SKILL.md`, ADR 0016, 0023, 0025 |
| `docs/decisions`, `docs/design` | ADR 0042, amendments, Decision log, pending rows | `docs/decisions/0000-template.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-loading-skeleton` | While an analysis loads, its grey bars shimmer as the artboard draws them, and stand still for a person who asked for reduced motion. | 1 |
| `02-server-page-check` | The Assistant's pages are rendered and checked by a browser on the server. A turn no longer depends on the person's tab, and the check takes no longer than before. | 5 |
| `03-broken-page-detection` | A page whose own drawing is empty, has invalid geometry, throws, or reads a field its calculation does not return fails the check, whatever markup it uses; overlap and cut content are warnings. | 2 |
| `04-assistant-sight` | The Assistant receives a picture of each revision it writes and the image a person attaches, when its model takes images; nothing of either is stored. It fixes what is broken and leaves looks to the person. | 3 |
| `05-free-pages` | With no playbook installed and a plain question, the Assistant composes a page with drawing and animation of its own, in harmony with Titration, and can read the pages of playbooks and of the Library as references. | 3 |
| `06-native-playbooks` | The five plain native playbooks have composed pages of their own drawing, and the chart parts are gone from the page kit. | 6 |
| `07-new-mark` | Every block that differs from the previous version carries the mark, whether it is a kit part or the page's own drawing, without the Assistant declaring anything. | 2 |
| `08-sources-charts` | The charts of the Sources pages are drawn by components of the library itself, looking as they did; the unused recharts entry is gone. | 2 |
| `09-chart-catalog-removal` | The drawing library, the chart spec, the catalog and their mirror in the service no longer exist in the repository; a page of the earlier design that drew a chart shows its rows as a table. | 3 |

## Notes for /execute

- **Baseline before ticket `02-server-page-check/03`.** After `02-renderer-container` is committed and before `03-assistant-drives-renderer` starts, bring the stack up once (the tab's check is still in place), ask `How many laboratory reports are there by status, and how did that change by month?` and `Which tests are repeated most often during a stay?` and one change request in the web, read the durations of the page checks from the turn's events, write their median to `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/baseline.md`, and bring the stack down. Ticket `05-check-timing` compares against it.
- **The five playbook tickets are creative work** sized L so the stronger model writes them. The owner (2026-12-07): they are examples, not polished work, so the implementers write them inside this feature; do not ask.
- **Epic 09 runs last, after `origin/main` is merged into the branch.** Parallel work deletes pages of the earlier design; a file a ticket of epic 09 names that no longer exists is simply out of that ticket.
- Epic 06's last ticket removes the chart parts; it runs after the five pages no longer import them.
- Validators of `test:frame` steps need the browsers of the lockfile's Playwright installed in the worktree.

## Design gaps recorded

Rows 284 and 285 of `docs/design/05-pending.md`, committed on the branch: the hover of the mark shows the sentence of what the version changed (the artboard draws a sentence per component); the shimmer applies to every skeleton of the library, the artboard draws only the analysis page.

## Open questions

None. The briefing does not end with open questions.
