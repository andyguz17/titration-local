# Validation 04 · Remove the dock parts from `@helios/ui`

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Ticket: `04-remove-dock-parts-from-ui`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/conversation-page.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/conversation-page rev-parse --abbrev-ref HEAD` prints `feat/conversation-page`.

## Preconditions

- The built library is in `packages/ui/dist`, built by the orchestrator from the finished branch before the validation phase: `ls packages/ui/dist/index.js packages/ui/dist/code.js` prints both paths. This validation reads that folder and never rebuilds it, because the web of the running stack reads the same folder while other validations use it.
- Every command runs from the worktree folder of Setup. The greps read only the built output (`packages/ui/dist`) and two documents.
- `REMOVED` is this command; it counts the built files that still name a removed part:

```sh
grep -rlwE 'AssistantConversationTabs|AssistantAllConversations|AssistantWiden|ConversationListItem|AskFieldShortcut|CommandDialog|CommandPaletteAsk|SelectionToolbarAction|ConversationMarker|AttentionRowAsk|AttentionRowSkeleton|UpcomingEntryTime' packages/ui/dist | wc -l
```

- `KEPT` is this command; it prints one line per part that must still be exported:

```sh
for name in Composer ComposerStop SlashMenu Trace AssistantTurn AssistantQuestion AssistantAnswer TurnStatus RichText SplitConversation AssistantUnavailable; do if grep -rqw "$name" packages/ui/dist; then echo "ok $name"; else echo "MISSING $name"; fi; done
```

- `README_GONE` is this command:

```sh
grep -cwE 'AssistantPanel|ConversationList|AskField|CommandDialog|SelectionToolbar|AttentionRow|UpcomingEntry' packages/ui/README.md
```

- `SKILL_GONE` is this command:

```sh
grep -cE 'AssistantPanel\*|ConversationList\*|`AskField`|`Command\*`|CommandDialog|SelectionToolbar|AttentionRow\*|UpcomingEntry\*' .agents/skills/ui/SKILL.md
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check; echo exit=$?` (allow up to 10 minutes) | Last line `exit=0` |
| 2 | `pnpm --filter @helios/ui test; echo exit=$?` (allow up to 10 minutes) | Last line `exit=0` |
| 3 | Run `REMOVED` | `0` |
| 4 | Run `KEPT` | Eleven lines, every one starting with `ok` |
| 5 | Run `README_GONE` | `0` |
| 6 | `grep -cw 'Composer' packages/ui/README.md; grep -cw 'SlashMenu' packages/ui/README.md; grep -cw 'Trace' packages/ui/README.md` | Three numbers, each 1 or more |
| 7 | Run `SKILL_GONE` | `0` |
| 8 | `grep -c 'Composer\*' .agents/skills/ui/SKILL.md; grep -c 'SlashMenu\*' .agents/skills/ui/SKILL.md` | Two numbers, each 1 or more |
| 9 | `pnpm --filter @titration/web check; echo exit=$?` (allow up to 10 minutes) | Last line `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
