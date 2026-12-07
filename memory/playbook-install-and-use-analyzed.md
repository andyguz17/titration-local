---
name: playbook-install-and-use-analyzed
description: "playbook-install-and-use analyzed 2026-11-26: slot 3, 5 epics / 14 tickets, Andy's playbook rules (native in repo, none shipped, DataRequirement, strict install gate), next /execute"
metadata:
  node_type: memory
  type: project
  originSessionId: bf9c9488-9be3-46aa-9364-5b9da2d0acb1
  modified: 2026-11-26T21:03:26.809Z
---

`/analyze playbook-install-and-use` finished 2026-11-26. Folder `.claude/workflow/features/playbook-install-and-use/`, worktree `.claude/worktrees/playbook-install-and-use` on `feat/playbook-install-and-use` (two docs commits: pending rows 273-276, canvas Version 48 with P11-P14), slot 3, issue #380. Next: `/execute playbook-install-and-use`.

Andy's decisions (2026-11-26), which outlive the feature:
- Helios-made ("native") playbooks are files tracked in the repo (`services/titration/playbooks/`), added by pull request, shipped with each release; "publishing as Helios" is a PR, not an admin screen. Laboratory-made ones come with `playbook-studio`, private to the Organization; publishing between laboratories is post-MVP or never.
- No playbook ships with a feature that is not about that playbook: "no hard-coded data to deploy" also covers playbooks. TPAD is a feature of its own later. Samples live in `services/titration/playbooks-samples/`, local stack and tests only. See [[no-titration-seed-data]].
- Agents add playbooks by following a strict template and skill (`.agents/skills/playbook-authoring`).
- Requirements are FHIR `DataRequirement` (Steve's discussion #436), about resources and never views ("a client never has the same views as another"), checked by titration with HFS as it is. The exact check inside HFS is tracking only: titration#463 and hfs#3014, not to be touched until both teams agree.
- Install only with every requirement met ("legalmente no deberíamos poder instalar"); the playbook's views are made at Install.
- Report pieces of a playbook arrive with `report-artifact`.

Council verdict in the feature folder (`council/2026-11-26-playbook-as-stored-thing.md`); the ADR is ticket 01/01.

Canvas feedback the same day: boxed notice banners "desalinean totalmente"; he accepted flat notice lines in the shape of a requirement line (icon at the column edge, bold line, quiet line, hairlines). Reviewing a canvas on the phone inflates text (iOS text autosizing); `text-size-adjust:100%` is now in `conversation-first.css`. See [[ux-rules]], [[canvas-proposal-quality]].

The proposal canvas was deleted on 2026-11-26 at his request (two earlier delete prompts were dismissed, apparently by accident from the phone). Leftover worktree `take-playbook-install-and-use` (branch `docs/take-playbook-install-and-use`) from an earlier session was left alone.

CLOSED 2026-11-27 with /close-issue: PR #466 merged (merge commit e67a1c9c), manual validation 5/5 pass (run by me on 2026-11-26), stack purged, worktree removed, slot 3 free, issue #380 closed and card Done, ROADMAP row Shipped. Local branch `feat/playbook-install-and-use` left for Andy to delete (`branch -d` refused because local main was behind origin/main; the branch is an ancestor of origin/main).

Seen during manual validation, outside this feature, not filed: a row on the Conversations page does not open its Conversation (only Recent in the menu does); the answer footer shows the data time in UTC while the analysis header shows it in local time; after "Try it now" the browser needs one back more than expected to return to Playbooks.

Close pitfall repeated: root-owned `apphost/hie/samples/*/processed` makes `git worktree remove` fail after deregistering; see [[loads-through-hie-analyzed]] for the recipe.
