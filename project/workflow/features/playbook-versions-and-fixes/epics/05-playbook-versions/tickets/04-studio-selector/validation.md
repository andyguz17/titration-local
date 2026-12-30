# Validation 04 · The studio of a published playbook: the selector

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Ticket: `04-studio-selector`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3600/health` prints `200`.

## Preconditions

- No model is used: the changes are made through titration's routes and read in the browser. One shell session and one browser tab. Inside the table a pipe is written `\|`; type it as a plain pipe.
- Make a real Conversation, then the publishable draft of `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/epics/05-playbook-versions/tickets/01-versions-stored/validation.md` (the code block under Preconditions) inside it: type the three lines below, then that block from its second line on. Its last line prints `True`. Then `echo "$K | $N"` and keep both.

```sh
T=http://localhost:5762; TS=$(date +%s); N="Validation 05-04 $TS"
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
K=$(curl -s -X POST http://localhost:3600/conversations "${H[@]}" -d '{"origin":{"path":"/","label":"Start"}}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")
```

- "The selector" is the group named "Version" under the panel's header. "Reload" means reload the page and wait until the region named "Playbook" shows the name N.
- `texts` stands for evaluating once in the page: `[...document.querySelectorAll('p,span,button,small')].map(e => e.textContent.trim()).filter(t => /Published for\|People get\|You are (making\|changing)\|Could not publish/.test(t))`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5774/conversations/K` and wait until the region "Playbook" shows N | The subtitle reads "Playbook · draft, not published" or starts with it; a button "Publish" is enabled; there is no group named "Version"; under the message box: "You are making a playbook. Nothing is published until you choose Publish." |
| 2 | Press "Publish" and wait until the Conversation shows a text starting "Published for" | "Published for Northgate Health and installed · version 1.0.0" shows once, with "See it in Playbooks". The panel is still open with the tabs Page, Try it, About, Source |
| 3 | Read the panel's header and the selector | Subtitle "Playbook · version 1.0.0 · published for Northgate Health"; the header has no button "Publish", no word "Installed" and no bin; the selector reads "People get this version", a button "Version 1.0.0", the tag "Installed" and "First published"; no line under the message box about a playbook |
| 4 | `page two`; `code -X PUT $T/playbook-drafts/$D/what-changed -d '{"text":"Page two of the validation"}'`; Reload | `200` twice. Subtitle "Playbook · version 1.0.0 published · 1 change not published"; a button "Publish changes", enabled; the selector reads "People get version 1.0.0", "Version 1.1.0", "Not published", "Page two of the validation"; the analysis in the strip carries "Changed"; under the message box: "You are changing a published playbook. People keep version 1.0.0 until you choose Publish changes." |
| 5 | Read the line above the strip with the analysis shown | It holds "published with version" between two version numbers, the first higher, and "preview with Northgate Health data" |
| 6 | Press the button "Version 1.1.0" | A list labelled "Versions" with two rows: "Version 1.1.0" with "Not published" and "Page two of the validation"; "Version 1.0.0" with "Installed" and "First published". No row reads "Latest" |
| 7 | Press Escape; press "Publish changes"; wait until the Conversation shows "version 1.1.0" | The list closed. The Conversation holds two lines: "… installed · version 1.0.0" and "Published for Northgate Health and installed · version 1.1.0"; "See it in Playbooks" shows once. Selector: "People get this version", "Version 1.1.0", "Installed", "Page two of the validation". No button "Publish changes"; no line under the message box about a playbook |
| 8 | `P=$(draft "d['playbookId']"); curl -s $T/playbooks/installed "${H[@]}" \| field "[p['version'] for p in d['items'] if p['id']=='$P']"` | `['1.1.0']` |
| 9 | Press "Version 1.1.0", then the row "Version 1.0.0" | The address holds `version=1.0.0`. The selector reads "People get version 1.1.0", "Version 1.0.0", "First published", a control "Back to version 1.1.0"; the header shows a button "Publish this version"; the page of the analysis shows the text `one` and not `two`; the strip has no Add button |
| 10 | Press the tab "About" | The name N and the question show; pressing the name opens no text box; there is no "Add a question" |
| 11 | Reload | Still "Version 1.0.0" with "Back to version 1.1.0" and "Publish this version" |
| 12 | Press "Back to version 1.1.0" | The selector reads "Version 1.1.0", "Installed"; no "Publish this version"; the address holds no `version=` |
| 13 | Choose "Version 1.0.0" again, press "Publish this version" and wait until the Conversation shows a third line starting "Published for" | The third line reads "Published for Northgate Health and installed · version 1.0.0". The selector reads "People get this version", "Version 1.0.0", "Installed"; opened, it lists "Version 1.1.0" with no tag and "Version 1.0.0" with "Installed"; no row for 1.2.0 |
| 14 | `curl -s $T/playbooks/installed "${H[@]}" \| field "[p['version'] for p in d['items'] if p['id']=='$P']"`; press "Back to version 1.1.0" and read the header | `['1.0.0']`; the selector reads "People get version 1.0.0", "Version 1.1.0" with no tag; the header shows "Publish this version" and no "Publish changes" |
| 15 | Reload, then `texts` | Three entries start "Published for"; one entry starts "People get"; none starts "You are" or "Could not publish" |
| 16 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes && PRE pnpm --filter @titration/web exec vitest run src/shell/PlaybookStudioVersions.test.tsx --reporter=verbose 2>&1 \| tail -20` | Exit code 0, no failed test; listed as passed: "keeps the studio after Publish and says the version in the selector", "offers Publish changes when something differs", "shows an earlier version read-only and publishes it", "keeps the version people get when a publish fails" |
| 17 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes && PRE pnpm --filter @helios/ui exec vitest run src/components/version-list --reporter=dot 2>&1 \| tail -6` | Exit code 0, no failed test |

`PRE` stands for this literal prefix: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. Steps 16 and 17 are offline; step 16 proves the failed publish ("Could not publish", "Try again"), which a healthy stack cannot show.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The published playbook stays in the catalog, not installed; its name carries this run's timestamp.

```sh
code -X DELETE $T/playbooks/$(draft "d['playbookId']")/install
code -X POST $T/analyses/pages/delete-by-conversation -d '{"conversationIds":["'$K'"]}'
```

Then, in `http://localhost:5774/conversations`, select the Conversation K and delete it.
