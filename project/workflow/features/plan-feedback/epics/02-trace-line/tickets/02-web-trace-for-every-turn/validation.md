# Validation 02 · The trace for every turn

Feature: `plan-feedback` · Epic: `02-trace-line` · Ticket: `02-web-trace-for-every-turn`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/plan-feedback`. The Assistant key is in the environment variable `ANTHROPIC_API_KEY` of the terminal that starts the stack; never print it.

Every shell command in this file starts with `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs` (Node 26, pnpm 12, .NET 10, Aspire CLI, Python 3.12, certificate trust).

```sh
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm install --frozen-lockfile
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @helios/ui build
env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/titration build
python3 /home/andres/Helios/titration/.claude/workflow/features/plan-feedback/start_stack.py
```

If the stack is already up (`GET http://localhost:5174` answers 200 and `curl -s http://localhost:3000/health` contains `"mcp":"available"`), it is this validation's stack started by the orchestrator: skip the three build commands and the start command and go to the steps. Otherwise: the last command starts `aspire run` in `apphost/` with the Assistant enabled, reading the key from the environment itself (a worktree session refuses `$ANTHROPIC_API_KEY` in a shell command); run it in the background with its output redirected to a log file. The titration build writes the untracked `services/titration/openapi/titration.json` that the web `generate` step needs. Ready when: `GET http://localhost:5174` answers 200 and `curl -s http://localhost:3000/health` contains `"mcp":"available"` (up to 3 minutes). If another stack already holds ports 5174 or 3000, stop and report `blocked: ports in use`.

## Preconditions

- Browser 1440 × 900 on http://localhost:5174/analyses; open the first analysis, then its Editor; open a Conversation with `Ask` in the head. Requests are typed in the composer, then Enter. "Wait" means until the composer shows `Send` again (up to 180 s).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check` and `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web test` (from the worktree root, BEFORE running the stack start command: the suite times out under the CPU load of a starting stack; a single red run under load is retried once with `--maxWorkers=4` appended) | Both exit 0; passing tests whose names contain `trace` |
| 2 | Type `What does the pending rate measure?`; take a snapshot within 2 s | Under the question exactly one status line with a spinner whose text is `Connecting…` or `Thinking…`; no line starting with `Wrote`, `Ran` or `Consulting` elsewhere in the turn |
| 3 | Wait | The status line reads `Thought for N s` (N a number) or, when the Assistant consulted a tool, `Worked for N s · k steps`; no spinner, a chevron; below it the answer text; no `Working` or action line remains |
| 4 | Click that status line (`Thought for…` or `Worked for…`) | A block opens under it with at least one paragraph of text; the line's `aria-expanded` is `true` |
| 5 | Click it again | The block closes; `aria-expanded` is `false` |
| 6 | Type `List the blocks of this analysis using read_analysis and nothing else.`; take a snapshot every 3 s until the answer starts | At some snapshot the single status line shows the tool activity: `Consulting <tool>` with the spinner or, when the call finished before the snapshot, the tool's own line (`Read …`); never more than one status line in the turn |
| 7 | Wait | The line reads `Worked for N s · 1 step` (or `· k steps` with k ≥ 1) |
| 8 | Click the `Worked for` line | The opened block lists the tool line(s) with a duration ending in ` s` on the right |
| 9 | Reload the page, reopen the same Conversation from `All conversations` | Both turns show their folded status lines (`Thought for…` or `Worked for…`) closed; the answers are still there |
| 10 | Type `Propose a plan with confirm_plan named Demo with exactly two steps of kind other: say A, say B. Wait for my approval.`; wait for the card | Above the Plan card a folded `Thought for N s` or `Worked for N s · k steps` line with no spinner; no status line under the card; the composer placeholder reads `Waiting for your answer` |
| 11 | Click `Approve plan`; take a snapshot within 2 s | A status line with a spinner appears under the card (not above it) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the aspire run (Ctrl+C in its terminal)
```
