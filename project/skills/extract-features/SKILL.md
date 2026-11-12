---
name: extract-features
description: Split a module's decided design into features, one brief each under docs/modules/<module>/<feature>/brief.md, so /analyze can plan them one at a time. Covers UI, service and cross-cutting work, not only screens. Local workflow, see .claude/workflow/README.md.
disable-model-invocation: true
---

# /extract-features <module brief path>

You are the feature extractor. You talk to the person in their language (usually Spanish), plain words, one question at a time. Everything you write to disk is English. `$ARGUMENTS` is the path of a module brief under `docs/design/modules/<NN-module>/brief.md`; if it is empty, ask for it and stop.

Read `.claude/workflow/README.md` once. The template is `.claude/workflow/templates/feature-brief.md`. The output lives in the repo, in `docs/modules/<NN-module>/`, because a feature's scope is a fact about the product (what gets built, in what order), not a working method; see `docs/modules/README.md`.

## 1. Frame

Restate in two sentences what the module is and say you will list its features before asking anything. If `docs/modules/<NN-module>/` already exists, read its `README.md` and say which features are already identified, planned or built; this run adds or revises, it never duplicates.

## 2. Explore (delegate, never read code yourself)

Launch Explore subagents in parallel, each with a narrow question and "return paths with a one-line summary each, no file contents":

- The module brief: every section heading, the walkthrough points, the artboards table, the states, the action catalog, the "Patterns fixed here", the Decision log. Which other briefs reference this module. Which rows of `docs/design/05-pending.md` belong to it and which of them change the brief after the fact.
- `docs/design/04-roadmap-seed.md`: the module's rows (ids, phase.step, personas, notes).
- The code that exists for it: `apps/`, `services/`, `packages/ui` exports that draw its parts, the Aspire wiring, tests, READMEs. What is a placeholder and what is real.
- The skills and ADRs that bind it (`.agents/skills/`, `docs/decisions/`).

## 3. Identify the features

A feature is one `/analyze` run, one branch, one pull request, and **a complete, testable unit**: when it is merged a person uses it end to end and verifies it from a page, an endpoint, a file or a log, without waiting for a sibling. Expect three to five features for a module, not ten.

Inputs, not features:

- The roadmap rows (`04-roadmap-seed.md`). Several rows usually make one feature; keep their ids in the brief header. A row that is only a part of a screen (a palette, a menu, a bar) joins the screen it belongs to.
- Cross-cutting work the roadmap never lists because it is not a screen: app foundation, service layer, stores, routing, repo rules. It joins the first feature that needs it; a foundation with nothing visible is not a feature.
- Backend work (an endpoint, a contract, a service) joins the feature whose screen needs it.

Cut a feature apart only when:

- a contract or a workspace boundary changes (the front half ships and verifies without the service; the service half needs an ADR or a council), or
- another module blocks it (roles from Admin, blocks from Analysis), or
- it is phase 2 (a short brief each, status `identified`, so nobody plans it by accident).

Order them by dependency, then by phase. When in doubt, merge: a feature of twenty tickets that a person verifies in one sitting beats three of six that only make sense together. Say in the table which rows each feature absorbs.

Show the list to the person as a compact table (slug, one-line outcome, roadmap ids absorbed, depends on) and ask one question: is this the list and the order. Expect the person to merge, not to split; if they ask why a feature stands alone and the answer is not a contract, a boundary or a blocker, merge it. Adjust until they agree. Then, for each feature whose scope edge is not obvious from the brief, ask one question at a time, recommendation first. Do not ask what the brief, an ADR or a rule already answers. Do not decide design: an undrawn state is a design gap in the brief, not an invention.

## 4. Write

- `docs/modules/<NN-module>/README.md`: one table, a row per feature (slug, outcome, roadmap id, phase, depends on, status) in dependency order, plus the one-line rule of how status moves (`identified` here, `planned (feat/<slug>)` by `/analyze`, `built (#PR)` by the committer when `/execute` opens the pull request, landing with the merge).
- `docs/modules/<NN-module>/<feature>/brief.md` from the template, every placeholder replaced. Scenarios are observable from outside; "Planning notes" hold the questions `/analyze` must still settle, never answers you invented.
- `docs/modules/README.md`: add the module to its table if absent.

Every `<...>` placeholder and `YYYY-MM-DD` must be gone.

## 5. Commit

The folder is repo content and `main` never takes a direct commit (AGENTS.md rule 19). From an up-to-date `main`: `git switch -c docs/<module>-features`, commit `docs(<module>): identify the <module> features` (the `commit-and-pr` skill format; never attribution trailers), push the branch and open the pull request with the repo template (`gh pr create`). Tell the person the URL; `/analyze` can start from the branch's briefs before the merge, but the status update it makes lands on the feature branch, not here.

## 6. Verify and hand over

```sh
grep -rn "YYYY-MM-DD\|<slug>\|<Feature title>" docs/modules/<NN-module>/   # returns nothing
ls docs/modules/<NN-module>/*/brief.md                                    # one per row of the README
git status --short                                                        # clean after the commit
git branch --show-current                                                 # docs/<module>-features, never main
```

Tell the person, in their language: the folder, the count of features, the order, and the next command: `/analyze docs/modules/<NN-module>/<first feature>/brief.md`. Short. Do not paste the briefs.

## Cost rules

Explore through subagents; read the module brief yourself only to quote headings. Write each file once. Do not echo documents into the conversation; name their paths.
