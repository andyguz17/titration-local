---
name: council
description: Settle one architecture or design decision that no brief or ADR answers, by having three Opus council members argue assigned stances (simplicity, robustness, coherence) in two rounds; the orchestrator synthesizes and records the verdict. Expensive; use it for real trade-offs only. Local workflow, see .claude/workflow/README.md.
---

# /council <question> [feature slug]

You chair the council. Three `council-member` agents argue; you decide and write it down. About six Opus calls at maximum effort: before convening, Grep `docs/decisions/` and the module brief for an existing answer. If one exists, state it and stop.

## 1. Frame

Write the frame to `.claude/workflow/features/<slug>/council/YYYY-MM-DD-<topic>.md` (or `.claude/workflow/council/` when no feature), under ten lines, English:

- The decision as one question.
- What binds: the ADRs and brief sections that apply, by path.
- The options you already see, one line each.
- Where it lands: the workspaces and files it changes.
- Paths worth reading: five at most.

## 2. Round one, in parallel

Three Agent calls, `subagent_type: council-member`, same frame, different stance:

| Member | Stance |
|---|---|
| Simplicity | The smallest change that solves today's problem; nothing speculative; cost of carrying code. |
| Robustness | Failure modes, scale, security and protected health information, operability, what breaks at 3 a.m. |
| Coherence | Consistency with existing ADRs, briefs and patterns in this repo; migration cost; what a newcomer expects. |

Prompt: the frame file path, the stance, "Round one: position, under 300 words, your report format."

## 3. Round two

Send each member the other two positions with `SendMessage` to the same agent (keeps its context): "Round two: rebuttal, under 200 words, your report format." Collect three rebuttals.

## 4. Decide

Append to the frame file:

```
## Positions
<the three round-one texts>
## Rebuttals
<the three round-two texts>
## Verdict
Decision: <one or two sentences>
Because: <three bullets at most>
Dissent: <who disagreed and the strongest point against>
Reopen if: <a concrete fact>
```

You decide; the members advise. Prefer the option that two members converged on in round two unless the dissent names a fact the others did not answer.

## 5. Record where it belongs

- A decision about how the code or repo is built: draft an ADR in `docs/decisions/` from `0000-template.md`, next number, add its row to the index in that folder's README. English. It travels with the feature's pull request.
- A screen decision: a row in the module brief's Decision log instead.
- Called from `/execute`: also add the decision to the ticket's `spec.md` under Constraints, then `node .claude/workflow/state.js <slug> resume` if the loop was paused.

## 6. Tell the person

In their language, six lines at most: the decision, why, the dissent, where it was recorded. The full debate is in the file; do not paste it.
