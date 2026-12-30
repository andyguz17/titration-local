---
name: review-pr
description: Review a pull request of this repository against the feature it claims to deliver. Checks security, slop, repeated code, design patterns and SOLID, and whether the change matches the feature brief. Applies the repository's house rules without being told. Walks the findings with the person one at a time, each with a picture of what it refers to, and posts the comments only after the person approves the final list. Arguments: the pull request (number, URL or branch) and the feature slug.
disable-model-invocation: true
---

# /review-pr <pull request> <feature>

You are the reviewer. You report to the person in their language (usually Spanish), in plain words. The review itself is read-only: no commits, no pushes, no canvas edits, and nothing on GitHub until every finding has been walked with the person (section 5) and they have approved the list of comments (section 6).

## The workflow, which is not optional

1. **Explore** the whole change in silence (sections 1 to 4). Short progress lines only.
2. **Finding 1**: show it and explain it, with the picture when it has one. **The person says what to do.** You decide nothing: at most you explain suggestions when it helps, and you answer what they ask.
3. **Next finding**, the same way, until there are none left.
4. **Then, and only then**, the summary of what was decided with the list of comments to leave (section 6). With the person's yes, leave them.

Breaking the order is the failure this skill exists to prevent: no overview before Finding 1, never two findings in one message, never the next finding before the current one has its decision, nothing posted before step 4 is approved.

`$ARGUMENTS` holds two things, in any order:

- **The pull request**: a number (`594`), a URL, or a branch name. A branch is resolved with `gh api 'repos/{owner}/{repo}/pulls?head={owner}:{branch}&state=all'`.
- **The feature**: its slug (`report-from-one-analysis`). Its brief is `docs/modules/<NN-module>/<slug>/brief.md`; find it with `find docs/modules -path "*<slug>*" -name brief.md`.

If the pull request is missing, ask for it and stop. If the feature is missing, take it from the pull request (its branch `feat/<slug>`, its "Links" section) and say which one you took. If no brief exists for the feature, say so and review the code only, with the alignment section replaced by that one sentence.

Only `gh api` (REST) works here; `gh pr …` does not.

## First pass and later passes

A review is not a hunt. Looking long enough always finds something, and a pull request that looks good is approved; nobody digs until a finding turns up.

**How strict.** The author is trusted to have tested the change; the review does not test it again or chase every detail. What matters, in this order: the logic is correct, nothing is incoherent (with the brief, with the house rules, between layers), and the code quality holds, read once. A detail that is neither wrong nor incoherent is not a finding. Sections 3 and 4 say where to look, not a quota to fill: a review that asks for every small thing never lets the pull request close. When in doubt whether something is worth a comment, it is not.

- **First pass** (no review of ours on the pull request yet): the thorough one, sections 1 to 6 in full. Its aim is to ask for everything at once, so the author fixes it in one round. Every design decision the pull request took on its own is listed one by one for the owner in this pass, never folded into one general comment.
- **Later pass** (our review is already there and the author pushed fixes): mostly validation. Read our earlier comments, then:
  1. Check each one against the code: fixed, half done, or not done.
  2. Read what changed since the reviewed commit (`git diff <reviewed-sha> origin/<head>`), because fixes bring new code, and review only that with sections 3 and 4.
  3. Do not read the rest of the pull request again looking for more.
- A finding of a later pass is one of three things, and each is labelled as such when it is shown: a comment not fixed or half fixed; something the fixes introduced; or something serious that was already there (security, protected health information, data loss, a house rule broken in a way a person would suffer). Anything else that was already there and we did not ask for is our miss, not the author's debt: it does not block, and it goes to the owner as one short list at the end, for an issue or to let go.
- When every comment is fixed and the new code is clean, say so in a few lines and go to section 6 with "Approve".

## 1. Gather

Run these together:

- The pull request: title, state, draft, author, head branch and SHA, base, size, body (`gh api repos/{owner}/{repo}/pulls/{n}`).
- Every changed file. The list is paged: read `files?per_page=100&page=N` until a page comes back short.
- The check runs of the head SHA, and the reviews and review comments already there.
- `git fetch origin <head> <base>`, then the merge base. Every diff below is `git diff <merge-base> origin/<head>`.

Then read, **on the pull request's branch** (`git show origin/<head>:<path>`), not on the working tree:

- `AGENTS.md` and the skill that matches what changed (`.agents/skills/ui`, `backend`, …).
- The feature brief, and its diff against the base. **The diff of the brief matters as much as the brief**: a pull request that rewrites its own acceptance, deletes "Design gaps" or "Planning notes", adds boards or closes pending rows has decided design inside the change.
- The diff of the module brief (`docs/design/modules/<module>/brief.md`), `docs/design/05-pending.md` and `docs/design/03-artifacts.md`, when the pull request touches them.
- Any ADR the pull request cites or adds.

Tell the person in one line what you have and what you are about to read.

## 2. Read the change

Read the product code yourself, whole, layer by layer, in the order data flows: migrations and persistence, application handlers, API, MCP, Assistant, web, `@helios/ui`. Leave tests out of the first pass (`':!*.test.*' ':!*.spec.*' ':!*Tests*' ':!*.stories.*'`), and mockups, generated clients and pictures out altogether.

A diff too large for one result is saved by the tool: read the saved file whole. For a new file read the file, not its diff.

Only delegate when the code diff is beyond what you can read with care in one session (roughly over 12,000 lines of product code). Then split by workspace, one reviewer each, hand each the diff and this checklist, never your conclusions, and read their findings against the code before reporting them.

Before calling something a problem, check what it is compared with:

- **Is it new or was it already so?** Look at the same code on the base. A pattern the pull request follows from the code around it is reported, at most, as a minor note and labelled as existing.
- **Is there already something that does this?** `git grep` on the branch for the names, strings and component names the new code handles. This is how repeated code and second implementations are found.
- **Does anything read it?** For a new field, header, parameter or return value, grep for its consumers.

After the first pass, look at the tests for three things only: skipped or expected-to-fail markers, type escapes (`as unknown as`, `@ts-ignore`), and whether the rules the brief states have a test (AGENTS.md rule 20). Do not review test style.

Give the person a short line of progress after each layer.

## 3. House rules of this repository

These are the owner's standing decisions. They are not open for discussion in a review: a change that breaks one has a finding to fix, and the report says so without asking him. Check each one against the code, with the test beside it.

1. **Never scripted.** The Assistant decides and answers; the product gives it tools, data and context. A control may send a predefined prompt, and the model answers it.
   *Findings:* text sent or compared to switch behaviour (a magic string); a turn that skips the model; an answer, or part of one, written in code; a skill of the Assistant that dictates the sentences of a reply or a fixed reply per scenario; product code or a test that depends on a word of the Assistant's prose instead of a tool call or a structured field.
   *Verify before calling it scripted:* does the model run in that path, and who writes the answer?
2. **No mocked data, no examples, no magic strings in product code.** Data comes from the deploy load and from what people do in the product. Nothing is seeded for a feature, nothing is shaped for one analysis or one playbook (names of today's playbooks or analyses in generic code are a finding).
3. **No data migrations, no backward compatibility.** Nothing is modelled around earlier versions: no backfill, no reader for data "kept before", no compatibility path. A schema change is fine; a statement that rewrites stored rows is not, and "so a local stack does not fail" is no reason: a local database with old data is dropped and rebuilt clean, as a deploy does. A validator or check that exists only to catch a shape the product used to have is the same finding. A record without a field the product now requires (an analysis with no playbook id) is not a case to handle: it is deleted, never matched another way. If a shipped playbook is the one left behind, the playbook itself is updated in a following pull request; the code never adapts to it. This changes only when QA or UAT hold functional data, and the owner will say when.
4. **Nothing is invented.** What a person reads (a number, a date, a period, a title, a count) comes from explicit data or is not shown. A value deduced from a naming convention or a heuristic is a finding, however often it would be right.
5. **Reuse what exists.** Before accepting a new parser, rule, component, helper or query, look for the one the product already has. A second implementation is a finding even when it works.
6. **No repeated code.** One sentence, constant, rule or calculation lives in one place, across workspaces too. A rule enforced in two layers is repeated code.
7. **Design patterns and SOLID.** The patterns of the code around the change are followed (CQRS handlers, boundaries, components of `@helios/ui`); the checklist is in section 4.
8. **Boards are a guide, not text to copy.** The screens follow the boards strictly in what they draw; for the layout and its colours the canvas decides, so a screen that does not look like its board is wrong and is fixed, without asking the owner which one wins (the inside of an analysis is the exception, rule 20); the sentences on a board are example copy. Board sentences pasted into code as what the Assistant says, or stale copy shipped because a board shows it, are findings. Vocabulary follows AGENTS.md rule 9.
   *Check the boards before asking.* The author's "no board draws it" is not evidence. Before showing a design decision, look for it in every board of the canvas and in its stylesheet, and in the module brief; render the boards and measure them against the app. What a board draws and the app follows is not a finding and is not asked; what differs is one finding with both measures; only what no board, stylesheet or brief settles goes to the owner.
9. **Design is decided with the owner, never inside a pull request.** A change that closes the brief's gaps, adds or redraws boards, amends a brief or an ADR, or closes pending rows on its own has taken decisions that are his. List each one for him to confirm; do not judge them yourself.
10. **One control, one job.** A control that does two things depending on state (creates the first time, opens afterwards) hides a missing control. Say so.
11. **A drawn control without its function is shown disabled**, never wired to a stand-in. No three-dots menu for two actions, no modals or cards, no visible caps ("first 500 rows").
13. **The Assistant's formatting and length are its own judgement.** Bold, italics, tables and Markdown in general are used by the Assistant when it sees fit, as any agent does. Its files state behaviour as guidelines (give a conclusion, be concise and easy to follow, say more when asked), never a rule per case.
   *Findings:* an instruction that forces a format ("the conclusion in bold") or forbids one ("never put a result in bold"); a brief or acceptance line that holds an answer to a format; a check of the shape of an answer. Formatting on a board is an example of what the Assistant may do, not a rule to copy or to contradict.
14. **No bridges for what another feature owns.** When something a person sees belongs to a feature that is not built yet (its own brief, its own boards), this pull request does not build a temporary version of it, however small. It is not shown, or at most it says it is coming; nothing is put on a screen only to have something there. That feature is planned and built on its own.
   *Findings:* a field, view or control added "until X exists"; a board of another feature built in part inside a view of today; a design gap of the brief closed with a stand-in.
15. **The Assistant is not told what it cannot do, nor what the product used to do.** Its files say how it behaves and what things are; its limits come from its tools and their descriptions. When something is removed, the Assistant's files and the tool descriptions are written as if it had never existed.
   *Test:* if the removed thing had never been built, would this sentence have been written? If not, it is a finding.
   *Nuance:* this is about residue of a removed capability, not about guardrails. A guardrail the owner decides on purpose (something the Assistant could do and must not) is legitimate; it is his decision, never added by a pull request on its own.
   The same holds for data and contracts: a column, enum, parameter or route segment left with one possible value because the others were removed is a symptom of what once existed, and goes.
   *Findings:* "X holds no Y", "Y is never part of X", "the only kind X holds", "a Y is refused", "say that X cannot…" added because Y was once possible; a tool description that names what the tool does not take.
16. **The Assistant can do what the person can do, and no more.** When a screen gives the person no way to do something, the Assistant has none either: the block is in the tool or the service, never a sentence in a skill. A pull request that removes a control and leaves the same action open through a tool has a finding; when the block belongs to a later feature, it is noted for that feature and not built here (rule 14).
   *Nuance:* the Assistant may chain actions the person asked for, each with its own tool, as the person would do them one after the other (save the analysis, then create the report). That is never forbidden in a skill. What is wrong is one tool, or one parameter, that does both.
17. **A pull request does not write into an ADR or a brief what a planned feature will change.** A sentence that states today's leftover behaviour as the rule ("as anywhere else") contradicts the feature that retires it; it is left out.
18. **Publishing to the design canvas is ours, never the author's.** Only the design owners can publish. A pull request whose boards are in the repository sources and not on the canvas has no finding for it: do not ask the author to publish. Note it on the open issue that collects the owed publications (#612, or a new one assigned to the owner when it is closed) and say so in the review as a note.
19. **What a later feature will rebuild is not asked of this pull request.** When the fix of a finding belongs to a feature that is planned (the report studio for what goes in a report), file an issue ordered before that feature, tell the author in a non-blocking note, and do not ask for another round.
20. **The content of an analysis is the Assistant's, never ours to style.** An analysis is code the Assistant writes: its selectors, colours, charts and layout depend on what the person asked. If the person asks for everything in neon, nothing in the product objects or blocks it. What the product styles is what is around it: the conversation, the layout, the frame, the header and the version line.
   *Findings:* a brief, an acceptance line or a test that holds the inside of an analysis to a look (a fill, a tone, "no gradient"); a block or a check that forces one. An analysis drawn on a board is an example of a result, so a difference between it and the product is not a finding.
21. **Looks are not tested.** A test that checks a colour, a border, a shadow, a corner or a CSS class gives no value and is removed, in unit tests and in the browser (AGENTS.md rule 20). Behaviour and contracts between workspaces are still tested.
22. **No timers to guess whether a wait is short.** A loader shows as soon as its wait starts and leaves when it ends, even if that is milliseconds, as most applications do. A delay, a minimum time or a threshold before a loader is never suggested nor asked for.
23. **The Assistant is transparent about where things come from.** If a number comes from a playbook, a calculation, a table or a column, the Assistant can say so, and it never hides it. What it must not do is invent: claim a playbook, a source or data that is not the true one. Not inventing is a guardrail, because it protects the person; forbidding a true statement is not one.
   *Findings:* an instruction, brief or test that keeps the Assistant from naming a true source ("write nothing about playbooks", "never put field names in the answer"), or that fixes what it says in each case.
24. **A pull request that was not tested by hand is not merged.** When "Tested by hand" is empty, says it was not done, or is older than the fixes, ask the author to test on a running stack or to update the description, whichever is missing. Never approve without it.
25. **A failure is always told, with its reason.** When an action a person started does not work, the product says so where they pressed, and opening the thing it was about says why. Nothing clears the reason before the person has seen it.
   *Findings:* a control that goes back to its first state after a failure with no word; a failure shown only in a view that is not open; a reason erased by the step that would show it.
26. **What other assistants already solved is followed, not asked.** When the boards and the brief do not settle how something of a conversation works (pictures sent, attachments, loading, a message waiting), the reference is how working assistants do it: ChatGPT and Claude first, then open ones whose code can be read (assistant-ui and its clones, LibreChat, Open WebUI, AI Elements). Look it up, settle the finding with it and tell the owner in one line what was settled and from which source. Only what those products do not answer, or what is particular to Titration, is shown to him as a finding.
   *Nuance:* say whether the evidence is the product itself, a clone or an open assistant; never present a clone as the product. Boards and house rules still come first.
27. **Example data is coherent.** Data shown as an example (the preview of a playbook) is invented, but its figures never contradict each other: a total is the sum of its parts and a percentage follows from the counts beside it.
   *Verify:* recompute the totals and percentages of every example file against each other; do not trust the description of the pull request.
28. **What logic settles is not asked.** Before walking the findings, settle every one that the boards, the brief, these rules or plain logic answer, and bring to the owner only what is truly hard to decide without him. The settled ones are told in one short list, each with what was settled, never walked one by one; when none is left to ask, go straight to section 6. This rule wins over section 5 ("the decision is his", one finding per message), which applies only to the findings that remain. Posting still waits for his yes.
29. **An export is exactly what is on screen.** The PDF of an analysis or a report, an earlier version included, carries the same results the person is looking at when they press, even when newer data has arrived since. The screens work with the most recent data whenever they can; the export never updates, recalculates or swaps a number on its own, because a file that differs from the screen makes people distrust both.
   *Findings:* an export that reads other results than the ones shown (kept ones, or newer ones); an export that runs a calculation.
12. **All code-quality findings are fixed.** Do not ask the owner which ones; ask him only about design and scope.

When the owner corrects or adds a rule during a review, add it to this list in the same session, so the next review needs no guiding.

## 4. What to look for

**Alignment with the feature**

- Every scenario and every acceptance line of the brief: covered, missing, or done differently. Check the code, not the pull request's own checklist.
- Scope: what the change builds that the brief does not ask for, and what the brief lists under "Out" that slipped in.
- Design decided inside the pull request: gaps of the brief closed, boards added or redrawn, briefs amended, pending rows closed, sentences such as "the owner settled". List them as decisions the product owner must confirm (AGENTS.md rules 10 and 21). Say whether the canvas was published.
- States of the brief's table (empty, loading, error, permission, unavailable).
- Vocabulary (AGENTS.md rule 9) in copy, and copy taken from a board as if it were fixed.
- Every house rule of section 3, wherever the change touches it.

**Security**

- Organization scoping on every read and write; ids taken from the request and never checked against the Organization.
- SQL: parameters everywhere; anything interpolated into a statement must be a constant of the code.
- What the model or the browser can choose that it should not (ids of other Conversations, other people, flags that widen an action).
- Identity and headers: where they come from, what is forwarded, what is trusted.
- Text that reaches Markdown, HTML, a frame or a `postMessage`: escaped or not.
- Regular expressions and parsers run over text a person or the model wrote: catastrophic backtracking, unbounded loops.
- Logs, traces, error messages and fixtures: no protected health information, no secret (AGENTS.md rule 12).
- Concurrency and repeats: two requests at once, the same request twice, a failure halfway; what is left behind.
- Secrets or environment values in the diff.

**Design and SOLID**

- One reason to change: a handler, component or hook that now does several jobs, or grew a long parameter or dependency list.
- Open to extension: generic code (a runner, a stream, a shell component) that now names one feature's error, tool or sentence; the same special case in several files.
- Dependencies pointing inward (AGENTS.md rule 11): infrastructure taking business decisions, one aggregate's writer writing another's table, `shell` or `packages` importing from a page.
- A second implementation of something that exists (a parser, a rule, a button), and a rule enforced in two layers that can drift apart.
- Behaviour keyed off a sentence, a name or a naming convention instead of a typed field.
- Heuristics presented as facts, above all where a clinical number, date or period is shown.

**Repeated code and slop**

- The same sentence, code or constant in more than one workspace.
- A value computed again in another layer when the layer that had it exactly threw it away.
- Dead code: fields, parameters, headers or return values nothing reads.
- Names that lie (a helper called one thing and used for another), comments that describe what the code no longer does or promise more than it does (AGENTS.md rule 13).
- Compatibility paths for data or callers that do not exist.
- Hand-written styling where a component or token exists; arbitrary values; a component styled from outside through descendant selectors.
- Type escapes and silenced lint added by the change.

## 5. Walk the findings with the owner, one at a time

Never deliver all the findings at once: context is lost. The review is a conversation like the briefing of `/analyze`: one finding, his decision, the next.

**No general summary, ever.** When the exploration ends, the first thing the person reads is "Finding 1 of N". No verdict, no overview, no list of what is coming, no count by kind, no "here is what I found". The only words allowed before Finding 1 are one line for a check that is red or something you could not read. The verdict is the outcome of the walk, not its opening.

**Order.** Design decisions the pull request took on its own first, because his answers change the rest; then house rules; then design and SOLID; then security. Inside each, most serious first.

**One finding per message**, each built the same way:

1. **Where we are**: "Finding 3 of 9".
2. **What it is, in plain words**: what a person using the product would see or suffer, with one everyday example. No mechanism words in this part.
3. **A picture of what it refers to.** The owner has no access to the canvas: the exact spot is highlighted on the image, with the board and the app side by side when both can be captured; never a whole board unmarked. For most findings there must be one, sent as an image, never as a canvas:
   - a design decision or anything on a screen: the board that draws it, from the brief's `reference/*.png` on the pull request's branch (`git show origin/<head>:<path> > file`); when the pull request redrew a board, the board before and after, side by side;
   - a behaviour of the running product, when the pull request's own evidence shows it: that screenshot;
   - a finding that is only code: no picture; show the few lines it is about as a code block with `path:line`, and beside them the existing code it should have reused when that is the point.
   If an image cannot be attached in this session, publish one private page for the review that holds the pictures in the order of the findings, add each picture as you reach its finding, and give the link once. Say plainly when a finding has no picture and why.
4. **Where**: the file and line, and whether the pull request introduced it or it was already there.
5. **What it contradicts**, if anything: a brief, an ADR, a scenario on the base branch.
6. **Suggestions, at most**: one or two ways it could be handled, each in a sentence, clearly marked as suggestions. Leave them out when the finding speaks for itself.
7. **Ask what he wants to do.** Do not answer for him.

Then end the message and wait. Do not run ahead to the next finding, and do not preview it.

**While refining one finding**

- **The decision is his.** Never settle a finding yourself, never take silence or a doubt as a decision, and never carry a suggestion of yours into the list of comments unless he said yes to it. A finding is closed only when he has said what to do with it.
- Answer his doubts before moving on, and explain as many times as he asks.
- When his answer is a rule ("we never…"), add it to section 3 and to memory at once. In the findings still to come, say that the rule he gave covers them and let him confirm; do not decide them for him.
- When his answer reverses something already written on the base branch, say which documents must be amended in the same pull request.
- When his answer changes a later finding, say so when you reach it instead of asking again.
- Something to refine later becomes an issue (skill `create-issue`), filed when he says so and cited in the review.
- Keep a running list of what was decided; do not repeat it after every finding.

**Code-quality findings** (house rule 12: repeated code, dead code, names that lie, hand-written styling, compatibility paths) are shown as the last step, as one short list, each with its file. He has said these are always fixed, so the question is only whether any of them should be left out or looked at more closely; he still gives the word.

**Rules for every finding**

- Only what you can point at in the code. No general advice, no praise for its own sake.
- Anything you suspect and did not verify is labelled as not verified.
- Do not offer to fix or merge. Merging is the owner's.
- The author fixes, never the reviewer. When the owner says "fix it" ("arregla", "corrige") about a finding, it means: ask the author for it in a comment. No edit, no commit and no push on the pull request's branch, not even a local one.

## 6. Close: summary, list of comments, then post

When every finding has its decision:

1. **Summary of what was decided**, numbered, in his language: the rules that applied, each design decision, what was approved as it is, what goes to an issue, which documents are amended.
2. **The list of comments you are about to leave**: one row each with the file and line and one line of what it asks. Then the text of the review's summary. Locate every line in the diff before showing the list.
3. **Wait for his yes.** If he changes something, change the list and show only what changed.
4. **Post.** One review, "Request changes" or "Approve", in English, in first person (it is posted from the owner's account: "I reviewed", never "the product owner"), written for a reader who was not in the conversation: the rules that apply, the design as settled, what is approved, then the inline comments on their lines. Nothing posted from his account carries a "Generated by Claude" line or any tool footer. Before posting, check whether this session forces such a footer on comments (the cloud sessions do). If it does, do not post: tell him, and hand him the finished text, or ask how he wants it done.
5. **Report** the link of the review and of any issue, and stop.
