# Epic 05 · The Assistant uses a playbook

Feature: `playbook-install-and-use` · Status: see `state.json`

## Goal

After this epic a question that an installed playbook covers is answered with that playbook's analysis, and the analysis says "from the playbook" followed by the playbook's name. A question asked when no playbook is installed is answered from the data and says "made by the Assistant, no playbook". Titration gives the Assistant three things and nothing else: the list of the Organization's installed playbooks in each turn's context, a tool that reads one playbook's Guide, and a way to start an analysis as a copy of a playbook's analysis. How the Assistant words its answer, and whether it judges that a question fits a playbook, is the Assistant's own judgement and is never scripted.

## Why this is one testable unit

A person verifies it in a Conversation at `http://localhost:5474`: they ask one of the playbook's own questions and read the line under the title of the analysis that opens. The origin line is written by Titration from stored fields, not by the Assistant, so it is the same on every run. The two endpoints the Assistant reads can be called by hand on `http://localhost:5462`.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-install-and-use up
```

Open: `http://localhost:5474`. Ready when: Start shows the box "Ask about your lab, or say what you want to make" and `GET http://localhost:5462/playbooks` with the header `X-Organization-Id: northgate-health` answers 200.

These scenarios use the model. When the Assistant answers a question in text without opening an analysis, ask the same question once more in a new Conversation before calling the scenario failed.

## Scenarios

### S1 · A fitting question is answered with the installed playbook

- Given: on Playbooks (`http://localhost:5474/playbooks`) the sample whose state is "Ready to install" (id `example-lab-reports-by-status`) is installed with Install; note its name and the first line under "Questions it answers"
- When: the person opens Start, types that question and presses Enter
- Then: an analysis opens beside the Conversation and the line under its title reads "Analysis · draft, not saved yet · from the playbook " followed by the playbook's name; the page of the analysis shows its content, not an empty page

### S2 · With no playbook the analysis says so and nothing is offered

- Given: the playbook of S1 removed with Remove on Playbooks, so nothing is installed
- When: the person opens Start, types the same question and presses Enter
- Then: the analysis that opens reads "Analysis · draft, not saved yet · made by the Assistant, no playbook", and nothing in the Conversation links to Playbooks or offers to install anything

### S3 · An analysis made from a playbook survives Remove

- Given: the Conversation of S1, and the playbook removed (the state S2 left)
- When: the person opens Conversations and opens the Conversation of S1, then its analysis
- Then: the analysis still shows its page and still reads "from the playbook " followed by the playbook's name

### S4 · What the Assistant is given follows Install and Remove

- Given: nothing installed
- When: the person sends `GET http://localhost:5462/playbooks/installed` and `GET http://localhost:5462/playbooks/example-lab-reports-by-status/guide`, both with the header `X-Organization-Id: northgate-health`; then installs the playbook on Playbooks and sends both again
- Then: before Install the first answers 200 with no playbook listed and the second answers 404; after Install the first lists one playbook with `id`, `name`, `version` and `whenToUse`, and the second answers 200 with the Guide

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-titration-playbook-for-the-assistant` | L | `03-install-and-remove/02-install-and-remove` | Titration and the MCP gateway: the installed list, the Guide read, `titration_read_playbook`, and a page analysis started as a copy of a playbook's analysis with its origin and version |
| `02-assistant-and-mcp` | M | `05-assistant-uses-a-playbook/01-titration-playbook-for-the-assistant` | The assistant service: installed playbooks named in each turn's context, an unchanged system prompt, and the skill text describing the two tools |
