---
name: close-issue
description: Close a delivered feature once its pull request is merged. Stops and purges the feature's stack, removes its worktree and local branch, marks the feature closed so its slot is free, and leaves the machine pristine. Local workflow, see .claude/workflow/README.md.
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

## 5. Loose ends, one line each

- A proposal canvas the brief names "to delete after epic 01": remind the person (it is theirs to delete).
- A row of `ROADMAP.md` the feature was supposed to move: `gh pr view <url> --json files --jq '.files[].path' | grep -c ROADMAP.md`; if 0, say so.
- Issues the brief lists as resolved: `gh issue view <n> --json state --jq .state` for each; one line with the ones still open.

## Close

Three lines: feature closed, slot N free, what remains for the person (if anything).

## Also: the machine in general

When the person asks for a general sweep instead of one feature (`/close-issue -`), run `python3 "<root>/.claude/workflow/stack.py" - preflight` (orphans of dead sessions only), then list worktrees whose branch is merged (`git branch --merged origin/main`) and close them one by one with steps 1-4, skipping any dirty one. Never touch a stack whose `aspire run` has a live session (`stack.py` prints them).
