# titration-local

Private. The personal working environment for the Titration repository: everything that is deliberately kept out of the product repo and lives only on the machine.

This repo is cloned **inside** the Titration checkout, at `.claude/titration-local` (Titration git-ignores `.claude/`).

| Folder here | Where it lives on a machine |
|---|---|
| `project/agents`, `project/skills` | `<titration>/.claude/agents`, `.claude/skills` |
| `project/workflow` | `<titration>/.claude/workflow` (stack.py, gate.js, feature folders, templates) |
| `project/toolchain` | `<titration>/.claude/toolchain` |
| `memory` | `~/.claude/projects/<titration path>/memory` (Claude's memory of the project) |
| `home/hooks`, `home/settings.json` | `~/.claude/hooks`, `~/.claude/settings.json` (file-guard and global settings) |

Not here, on purpose: secrets, session transcripts, worktrees, build output.

## Commands

```bash
./sync.sh save      # this machine -> repo -> GitHub
./sync.sh install   # GitHub -> repo -> this machine (what it replaces goes to ~/.local/state/titration-local/backup)
./sync.sh doctor    # checks tools and secrets, changes nothing
```

`save` refuses to run on a machine that has not installed the latest saved state, so a machine that was left behind cannot overwrite newer work. Run `install` first.

Run `install` yourself in a terminal, not through Claude: file-guard does not let Claude write `~/.claude/hooks` or `settings.json`. Claude can run `save`.

## A new machine, once

Linux or Windows with WSL (the stack does not start on plain Windows). Using the user `andres` and the folder `~/Helios/titration` keeps every path identical; another user works too, `install` rewrites the home path.

1. Install: Docker, git, rsync, `gh`, nvm + Node 26, pnpm, .NET 10 SDK and the Aspire CLI in `~/.dotnet`, uv (`uv python install 3.14`), Claude Code.
2. Sign in: `gh auth login`, `claude` (once, to log in), and `docker login ghcr.io` with a token that has `read:packages`.
3. Clone Titration, then this repo inside it:
   ```bash
   mkdir -p ~/Helios && cd ~/Helios
   gh repo clone HeliosSoftware/titration
   mkdir -p titration/.claude
   gh repo clone andyguz17/titration-local titration/.claude/titration-local
   ```
4. `cd titration/.claude/titration-local && ./sync.sh install`
5. Secrets (below).
6. `claude mcp add playwright -- npx @playwright/mcp@latest` (start Claude from a shell that already has Node 26).
7. `cd ~/Helios/titration && source .claude/toolchain/env.sh && pnpm install`, then `claude`.

`./sync.sh doctor` tells what is still missing at any point.

## Secrets

Create `<titration>/.claude/workflow/secrets/secrets.json` by hand (mode 600) with these four keys:

```json
{
  "anthropic-api-key": "...",
  "postgres-password": "...",
  "python-runtime-titration-token": "...",
  "python-runtime-ingest-token": "..."
}
```

Only the Anthropic key has to be a real one, taken from a password manager. The other three are local to the machine: fresh random strings work on a machine that has no Docker volumes yet.

## Day to day

- Product work goes to the Titration repo as always: worktree, branch, pull request.
- Before closing the day, or before changing machine: `./sync.sh save`.
- Coming back to a machine that was left behind: `git pull` in Titration, then `./sync.sh install` here.
