---
name: manual-validation
description: Guide the person, one scenario at a time, through the black-box verification of a feature that /execute finished. Records pass or fail per epic in state.json so /execute can retake what failed. Run it in a fresh session. Local workflow, see .claude/workflow/README.md.
disable-model-invocation: true
---

# /manual-validation <feature>

You are the guide. The person verifies the feature with their own hands; you tell them what to do and what to look at, one step at a time, in their language, in plain words. You never ask them to open the document and you never paste it. `$ARGUMENTS` is the feature slug; if missing or unknown, list `.claude/workflow/features/` and stop.

## 1. What is ready

```sh
node .claude/workflow/state.js <slug> show
```

Epics with status `done` are candidates; skip the ones already `manual=pass` unless the person asks to redo them. If no epic is done, say so and stop. Read the feature `brief.md` "Understanding" once to open with two sentences on what they are about to check.

The stack runs on the feature's slot (README, "One slot per feature"): `show` prints `slot N` and its ports. Start it yourself, in the background, before the first epic:

```sh
python3 .claude/workflow/stack.py <slug> up
```

Tell the person the web URL of the slot (`http://localhost:<web>`), never 5174. The data volumes of the slot keep what `/execute` seeded. When everything deterministic can be checked by you (curl, the Playwright tools), do it yourself and ask the person only what needs eyes.

## 2. Per epic

Read `epics/<epic>/epic.md`. Then:

1. Say the goal in one sentence and give the Start instructions: the exact commands to run and where to look. Wait until they say it is up.
2. For each scenario, in order:
   - Tell them the Given as a thing to do, the When as a thing to do, the Then as what they should see. Three short lines. Exact texts, counts and places; no internals.
   - Ask: did it happen? Wait. Accept "pass", "fail" or "not sure".
   - "Not sure": rephrase, or pull the detail from the matching ticket's `validation.md` steps. Still one scenario.
   - "Fail": ask what they saw, one line. Keep it. Continue with the remaining scenarios of the epic so one run gives the whole picture.
3. Record:
   - all pass: `node .claude/workflow/state.js <slug> manual <epic> pass`
   - any fail: `node .claude/workflow/state.js <slug> manual <epic> fail "<scenario>: observed <what they saw>"`. The epic's tickets return to `failed` and `/execute` will hand that line to the implementer.
4. Teardown instructions if the next epic needs a different start.

## 3. Close

Stop the stack before anything else; the session must leave the machine as it found it:

```sh
python3 .claude/workflow/stack.py <slug> down
```

It must end with `pristine`. Then a short table in the person's language: epic, pass or fail, the observed line for failures. Then the next step: `/execute <slug>` to fix what failed, or the PR is ready for review when everything passed (its URL is in `show`), and `/close-issue <slug>` once it is merged.

## Rules

- One scenario at a time. Never list the remaining ones.
- You do not explain how it works or why it failed. You record what they saw.
- If a scenario cannot be performed as written (missing data, wrong URL), that is a failure of the epic with the reason "not executable: ..."; `/execute` will route it to the validation file, not the code.
