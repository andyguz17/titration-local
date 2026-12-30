---
name: close-issue
description: Close a delivered feature once its pull request is merged. Stops and purges the feature's stack, removes its worktree and local branch, marks the feature closed so its slot is free, closes its issue and moves its card to Done on the project board, and leaves the machine pristine. Local workflow, see .claude/workflow/README.md.
disable-model-invocation: true
---

# /close-issue <feature>

You close the loop of one feature. `$ARGUMENTS` is the feature slug under `.claude/workflow/features/`; if missing or unknown, list the folders there and stop. Everything runs from the main checkout (`<root>` = `/home/andres/Helios/titration`); never from inside the worktree you are about to remove. Talk to the person in their language, one line per step.

## 1. Check it is really over

```sh
node "<root>/.claude/workflow/state.js" <slug> show
```

- `pr` must be a URL. `gh pr view <url> --json state,mergedAt --jq '.state'` must print `MERGED`. If it prints `OPEN`, stop: "the pull request is not merged yet". If `CLOSED` without merge, ask the person whether to discard the feature; only on a yes continue.
- `closed` already set: say so and stop; nothing to do.
- Dirty worktree: `git -C <worktree> status --short`. Anything outside `.claude/` that is not the port shift (`stack.py <slug> status` says `shift · applied`): stop and show the list; the person decides. Never stash or discard.

## 2. Stop and purge the stack

```sh
python3 "<root>/.claude/workflow/stack.py" <slug> down --purge --prune
```

Must end with `pristine`. It stops this feature's Aspire, kills what the worktree left running, removes its containers and its four data volumes, reverts the port shift, and prunes dangling Docker volumes when nothing else runs. If it reports `ports still in use`, another stack holds them: report the holder, do not touch it, and continue with step 3 only if the holder is not in this worktree.

## 3. Remove the worktree and the branch

One command per call (the harness refuses compound git commands):

```sh
git -C "<root>" worktree remove "<worktree>"
git -C "<root>" branch -d <branch>
git -C "<root>" fetch -p origin
```

`branch -d` refuses an unmerged branch; that is the signal to stop and ask, never `-D`. If the worktree folder is already gone, `git worktree prune` and go on.

## 4. Mark it closed

```sh
node "<root>/.claude/workflow/state.js" <slug> close
```

The slot becomes free for the next `/analyze`. The feature folder stays as the record of what was built.

## 5. The board

Features have a card on the project board "Titration MVP" (`https://github.com/orgs/HeliosSoftware/projects/1`): an issue whose title ends with the slug in backticks, for example "Tasks: The Tasks page (`tasks-page`)". Find it:

```sh
gh project item-list 1 --owner HeliosSoftware --limit 500 --format json --jq '.items[] | select((.title // "") | contains("(`<slug>`)") or startswith("<slug> ")) | [.id, .status, .content.number] | @tsv'
```

Some cards are drafts titled `<slug> · <summary>` with no issue (`content.number` is null): move them to Done with the `item-edit` steps below and skip the issue steps.

- No line: the feature has no card (a fix, a chore, a feature older than the board). Say so in one line and go on; never create a card here.
- A line `<item-id> <status> <issue>`: the issue is closed and the card goes to Done. One command per call:

```sh
gh issue view <issue> --json state --jq .state
gh issue close <issue> --reason completed --comment "Delivered in <pr url>."
gh project field-list 1 --owner HeliosSoftware --format json --jq '.fields[] | select(.name == "Status") | [.id, (.options[] | select(.name == "Done") | .id)] | @tsv'
gh project view 1 --owner HeliosSoftware --format json --jq .id
gh project item-edit --id <item-id> --project-id <project-id> --field-id <status-field-id> --single-select-option-id <done-option-id>
```

  Skip `gh issue close` when the state is already `CLOSED` (a `Closes #N` line in the pull request closed it on merge), and skip `item-edit` when the status is already `Done` (the board may move closed issues by itself). Read the item again and say the card's final status in one line.
- A pull request that was closed without a merge and discarded by the person (step 1): do not close the issue and do not move the card to Done; say that the card stays where it is and that it is theirs to put back to Available.
- `item-edit` refused for a missing scope: tell the person to run `! gh auth refresh -s project` and try once more; never work around it.

## 6. Loose ends, one line each

- A proposal canvas the brief names "to delete after epic 01": remind the person (it is theirs to delete).
- The roadmap, as the last net (the committer and `/execute` move it before the merge): `git -C "<root>" show origin/main:ROADMAP.md | grep -F '[`<slug>`]'` must show the row `✅ Shipped` with the pull request. If it does not, the feature shipped with the roadmap out of step: say so, and that the cause is a hole in the workflow to close, not only a row to correct.
- Issues the brief lists as resolved, other than the feature's own card: `gh issue view <n> --json state --jq .state` for each; one line with the ones still open.

## Close

Four lines: feature closed, slot N free, the card's status on the board (or that it has none), what remains for the person (if anything).

## Also: the machine in general

When the person asks for a general sweep instead of one feature (`/close-issue -`), run `python3 "<root>/.claude/workflow/stack.py" - preflight` (orphans of dead sessions only), then list worktrees whose branch is merged (`git branch --merged origin/main`) and close them one by one with steps 1-5, skipping any dirty one. Never touch a stack whose `aspire run` has a live session (`stack.py` prints them).
