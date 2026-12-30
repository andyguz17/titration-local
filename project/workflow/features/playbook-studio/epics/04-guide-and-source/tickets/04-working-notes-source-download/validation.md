# Validation 04 · Working notes, Source and Download

Feature: `playbook-studio` · Epic: `04-guide-and-source` · Ticket: `04-working-notes-source-download`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

MCP is at http://localhost:5760. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5760/health` prints `200`.

The offline step (18) runs in `/home/andres/Helios/titration/.claude/worktrees/playbook-studio` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

Shell preamble (typed once per shell; `W` is a new empty folder for this run):

```sh
T=http://localhost:5762; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json'); W=$(mktemp -d)
```

To call the MCP server, save this helper as `$W/mcp.py` (it opens a session, calls one method and prints the result):

```python
import json, sys, urllib.request
url = "http://localhost:5760/mcp"
base = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "X-Organization-Id": "northgate-health", "X-User-Id": "maya", "X-User-Role": "editor"}
def post(body, extra=None):
    req = urllib.request.Request(url, json.dumps(body).encode(), {**base, **(extra or {})}, method="POST")
    with urllib.request.urlopen(req) as r:
        text = r.read().decode()
        data = [l[5:].strip() for l in text.splitlines() if l.startswith("data:")]
        return r.headers.get("Mcp-Session-Id"), json.loads(data[-1] if data else text)
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "valps44", "version": "1"}}})
extra = {"Mcp-Session-Id": sid} if sid else {}
try:
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, extra)
except Exception:
    pass
_, answer = post({"jsonrpc": "2.0", "id": 2, "method": sys.argv[1], "params": json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}}, extra)
res = answer["result"]
if sys.argv[1] == "tools/list":
    print(json.dumps([t for t in res["tools"] if t["name"] == "titration_write_playbook_notes"]))
else:
    print(json.dumps({"isError": res.get("isError", False), "text": res["content"][0]["text"]}))
```

To check the downloaded file, save this as `$W/check.py`:

```python
import json, re, sys, zipfile
z = zipfile.ZipFile(sys.argv[1]); names = sorted(n for n in z.namelist() if not n.endswith("/"))
listed = sorted(f["path"] for f in json.load(open(sys.argv[2]))["files"])
m = json.loads(z.read("playbook.json")); pid = m["id"]; prefix = pid.replace("-", "_") + "_"
problems = []
if names != listed: problems.append("entries differ from the list")
for need in ("playbook.json", "guide.md", "working-notes.md", "requirements.json"):
    if need not in names: problems.append("missing " + need)
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", pid): problems.append("id is not kebab-case")
if m.get("version") != "1.0.0" or not m.get("name"): problems.append("name or version")
top = {n.split("/")[0] for n in names}
if not top <= {"playbook.json", "guide.md", "working-notes.md", "requirements.json", "analyses", "views", "reports"}: problems.append("unexpected top-level entry")
if not m.get("analyses"): problems.append("no analyses in playbook.json")
for a in m.get("analyses", []):
    base = "analyses/" + a["name"] + "/"
    if base + "page.jsx" not in names or base + "calculations.json" not in names: problems.append("analysis files of " + a["name"]); continue
    for c in json.loads(z.read(base + "calculations.json")):
        ext = ".sql" if c["language"] == "sql" else ".py"
        if base + "calculations/" + c["name"] + ext not in names: problems.append("calculation file " + c["name"])
views = [n for n in names if n.startswith("views/")]
if not views: problems.append("no views")
for v in views:
    d = json.loads(z.read(v)); stem = v[len("views/"):-len(".json")]
    if not stem.startswith(prefix) or d.get("name") != stem or "id" in d or "url" in d: problems.append("view " + v)
if not isinstance(json.loads(z.read("requirements.json")), list) or not json.loads(z.read("requirements.json")): problems.append("requirements empty")
print("OK " + pid if not problems else "PROBLEMS: " + "; ".join(problems))
```

How to read and wait in the browser:

- Send a message by typing it in the composer named `Message to the Assistant` and pressing Enter once. Never click the send button afterwards: while a turn runs it is Stop.
- "The turn has ended" means the composer's placeholder reads `Ask a follow-up` again. Wait for it by condition, up to 600 s; never a fixed sleep.
- Source is on the outer page (not inside a frame). Wait for a text up to 20 s before reading it.

## Preconditions

- Conversation K and analysis A, made by asking, so the analysis reads the Organization's data through a view: open `http://localhost:5774`, send `How many patients do we have, by gender? Show it as an analysis titled VALPS44 Patients.`, wait up to 120 s for the text `Being made` on the right, then up to 600 s for it to go away and for the turn to end. Read K from the address `/conversations/K`. `curl -s "${H[@]}" "$T/analyses?conversationId=K"` lists one analysis: note its `id` as A and its `title` as NAME.
- Draft D: `curl -s -X POST "${H[@]}" $T/playbook-drafts -d '{"conversationId":"K","analysisId":"A"}'` → 201; note `id` as D.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 $W/mcp.py tools/list` | A list with one tool, `titration_write_playbook_notes`, with a non-empty `description`, a `title` that starts `Titration:` and `annotations.readOnlyHint` false |
| 2 | `curl -s "${H[@]}" $T/playbook-drafts/D/files/working-notes.md`; `curl -s "${H[@]}" $T/playbook-drafts/D/files`; `curl -s -o /dev/null -w '%{http_code}' "${H[@]}" $T/playbook-drafts/D/files/guide.md`; `curl -s -o $W/early.zip "${H[@]}" $T/playbook-drafts/D/download; unzip -l $W/early.zip`; then draft the Guide through the service: `curl -s -o /dev/null -w '%{http_code}' -X PUT "${H[@]}" $T/playbook-drafts/D/guide -d '{"sections":[{"key":"when-to-use","entries":[{"id":"by-gender","text":"VALPS44 How many patients do we have, by gender?"}]}]}'` | The notes: 200; `content` starts with `# Working notes` and has no other line with text. The list: no entry with the path `guide.md`; its first entry is `working-notes.md`. The file: `404`. The zip lists `working-notes.md` and `playbook.json` and no `guide.md`. The last call prints `200` |
| 3 | `python3 $W/mcp.py tools/call '{"name":"titration_write_playbook_notes","arguments":{"draftId":"D","text":"# Working notes · VALPS44\n\n## What answers what\npatients by gender -> analysis VALPS44\n\n## If something is missing\n- VALPS44 no gender recorded: counted as unknown.\n"}}'` (with the real D) | `isError` false; the text is JSON with `data.written` true and a `line` |
| 4 | `curl -s "${H[@]}" $T/playbook-drafts/D/files/working-notes.md` | 200; `path` `working-notes.md`; `language` `markdown`; `content` holds the lines `## What answers what` and `- VALPS44 no gender recorded: counted as unknown.` |
| 5 | `curl -s "${H[@]}" $T/playbook-drafts/D/files > $W/files.json` and read it | `playbookId` is lower kebab-case; `files[0]` is `{ path: "guide.md", name: "Guide", group: "guide" }`; `files[1]` is `{ path: "working-notes.md", name: "Working notes", group: "notes" }`; next an entry of group `page` whose `path` is `analyses/<name>/page.jsx` and whose `name` is `Page · NAME`; then one or more entries of group `calculation` whose `path` is under `analyses/<name>/calculations/` with `language` `sql` or `python`; then entries of group `other` that include `playbook.json`, `requirements.json`, `analyses/<name>/calculations.json` and at least one path under `views/` |
| 6 | For the first entry of group `calculation` (its path as P): `curl -s "${H[@]}" "$T/playbook-drafts/D/files/P"`; then `curl -s -o /dev/null -w '%{http_code}' "${H[@]}" $T/playbook-drafts/D/files/valps44/none.txt` | First: 200 with a non-empty `content` and the same `path`. Second: `404` |
| 7 | `curl -s -D $W/headers.txt -o $W/playbook.zip "${H[@]}" $T/playbook-drafts/D/download; grep -i 'content-type\|content-disposition' $W/headers.txt; unzip -l $W/playbook.zip` | `Content-Type` is `application/zip`; `Content-Disposition` is an attachment whose file name ends `.zip`; the listing holds `playbook.json`, `guide.md`, `working-notes.md`, `requirements.json`, `analyses/<name>/page.jsx`, `analyses/<name>/calculations.json`, at least one file under `analyses/<name>/calculations/` and at least one under `views/`; no entry starts with a folder other than `analyses/`, `views/` or `reports/` |
| 8 | `python3 -I $W/check.py $W/playbook.zip $W/files.json` | Prints `OK ` followed by the playbook id (the entries equal the list, the manifest names every analysis folder, every calculation has its file, every view is named with the id's prefix and has no `id` or `url`, the requirements are not empty) |
| 9 | `unzip -p $W/playbook.zip working-notes.md` and `unzip -p $W/playbook.zip guide.md` | The first holds the line `- VALPS44 no gender recorded: counted as unknown.`; the second holds `When to use it` and `VALPS44 How many patients do we have, by gender?` |
| 10 | `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: valps44-other-organization' $T/playbook-drafts/D/download` | Every call with the other Organization ends in `400` with code `invalid_organization`: this stack configures one Organization only, and an unknown one is refused before anything is read (isolation between Organizations is covered by the persistence tests). |
| 11 | Open `http://localhost:5774/conversations/K?playbook=D` and press the tab `Source` of the studio | The address holds `view=source`; a row of file tabs shows, in this order: `Guide`, `Working notes`, `Page · NAME`, then one tab per calculation of step 5 with `SQL` (or `Python`) beside its name; `Guide` is the selected tab; no tab reads `playbook.json` or `requirements.json`; at the right of the same row is `Download`; the strip of pieces (`Add an analysis or a report`) is not drawn |
| 12 | Press the tab `Working notes` | The address holds `file=working-notes.md`; the text shows with line numbers starting at 1; the first line is `# Working notes · VALPS44`; the line `- VALPS44 no gender recorded: counted as unknown.` is on screen |
| 13 | Click on a line of the text and type `zzz` | Nothing is inserted; `zzz` is not on the page; no editable field (role textbox) is in the panel body |
| 14 | Reload the page | The address still holds `view=source` and `file=working-notes.md`; `Working notes` is the selected tab and the same text shows |
| 15 | Press the tab `Page · NAME`, then the first calculation tab | Each shows numbered lines of code; the page's text holds `export default function Page`; the address holds the `path` of the file shown as `file=` |
| 16 | Press `Download` and list the network requests | A request to an address ending `/playbook-drafts/D/download` answered 200; no error line shows under the tabs |
| 17 | Open `http://localhost:5774/conversations/K?playbook=D&view=source&file=valps44-none.md` | Source shows the Guide (the `Guide` tab selected) and `file=valps44-none.md` is no longer in the address |
| 18 | Offline: `dotnet test services/titration/Titration.Tests -nologo --filter "FullyQualifiedName~PlaybookPackage" 2>&1 \| grep -E 'Passed!\|Failed!' \| tail -3` | A `Passed!` line with 1 or more tests passed, no `Failed!` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D
curl -s -X DELETE "${H[@]}" $T/analyses/A
rm -rf "$W"
```

If removing the folder `$W` is refused, leave it. Then, in `http://localhost:5774/conversations`, select the conversation K (the one whose first message names `VALPS44 Patients`) and delete it. Nothing was written under `services/titration/playbooks/`.


Note for the run: before step 1, wait until the Assistant's turn that makes the analysis has ended and the analysis has its page (`curl -s $T/analyses/<id>` shows a page source, or the panel shows the analysis drawn, not `Being made`). An analysis listed while its page is not written yet has no `page.jsx`: that is an unfinished turn, not a mismatch; wait and list again.
