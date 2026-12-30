#!/usr/bin/env python3
"""Test data for the validations of playbook-edit-installed, made through the public routes of slot 8.

  pb.py RUN new [--library] [--no-draft]   a Conversation, an analysis with a page ("one") and a calculation
                                           that ran, saved to the Library or not, and the playbook draft made from it
  pb.py RUN start                          the draft, after "new --no-draft"
  pb.py RUN empty                          a Conversation with an empty draft (New playbook)
  pb.py RUN add TITLE [--turn T]           one more analysis in the Conversation, with a page
  pb.py RUN write N WORD [--turn T] [--long]   the page of analysis N of the playbook (1 is the first) says WORD
  pb.py RUN publish                        publishes the draft
  pb.py RUN show                           name, versions and analyses of the draft
  pb.py RUN call METHOD PATH [JSON] [--pick EXPR]   any titration route; prints the status, then the body or EXPR over d
  pb.py RUN use TITLE [--save]             an analysis started from the installed playbook, saved to the Library or not;
                                           {U1} {U2} ... are their ids, in the order they were made
  pb.py RUN rename NAME                    gives the playbook another name and publishes it
  pb.py RUN forget                         deletes the Conversation the playbook was made in, as the product does
  pb.py RUN clean                          takes the test data away

RUN is a short word of your own, one per validation. PATH, JSON and EXPR may hold {K} the Conversation, {D} the draft,
{A} the analysis the playbook was made from, {P} the playbook once published, {1} {2} ... the analyses in the playbook.
"""
import json, re, sys, time, urllib.error, urllib.request
from pathlib import Path

T, S = "http://localhost:5962", "http://localhost:3800"
H = {"X-Organization-Id": "northgate-health", "X-User-Id": "maya", "X-User-Role": "editor", "Content-Type": "application/json"}


def http(method, url, body=None, **extra):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method=method, headers={**H, **extra})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            status, text = r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        status, text = e.code, e.read().decode()
    try:
        return status, json.loads(text) if text else None
    except ValueError:
        return status, text


def ok(result, what):
    status, body = result
    if not 200 <= status < 300:
        sys.exit(f"step 0 failed: {what} answered {status}: {body}")
    return body


def option(args, name):
    if name in args:
        i = args.index(name)
        value = args[i + 1]
        del args[i:i + 2]
        return value
    return None


def flag(args, name):
    found = name in args
    if found:
        args.remove(name)
    return found


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    run, cmd, args = sys.argv[1], sys.argv[2], sys.argv[3:]
    kept = Path(f"/tmp/pb-{run}.json")
    s = json.loads(kept.read_text()) if kept.exists() else {}

    def keep(**more):
        s.update(more)
        kept.write_text(json.dumps(s))

    def draft():
        return ok(http("GET", f"{T}/playbook-drafts/{s['D']}"), "the draft")

    def page(analysis, word, turn, long=False):
        body = f"<p>{word}</p>" * (150 if long else 1)
        source = f"export default function Page() {{ return <div>{body}</div>; }}"
        ok(http("PUT", f"{T}/analyses/{analysis}/page", {"source": source, "change": f"Page {word}"}, **{"X-Turn-Id": turn}), "the page")

    def conversation():
        ts = str(int(time.time()))
        k = ok(http("POST", f"{S}/conversations", {"origin": {"path": "/", "label": "Start"}}), "the Conversation")["id"]
        s.clear()
        keep(ts=ts, K=k, N=f"Validation {run} {ts}")

    def analysis(title):
        body = {"title": title, "conversationId": s["K"], "origin": {"kind": "assistant"}}
        return ok(http("POST", f"{T}/analyses/pages", body, **{"X-Turn-Id": turn}), "the analysis")["id"]

    def describe():
        about = {"name": s["N"], "topic": "Validation", "purpose": "Checks the playbook studio.", "questions": [f"{s['N']} question?"]}
        ok(http("PATCH", f"{T}/playbook-drafts/{s['D']}/about", about, **{"X-Turn-Id": turn}), "the details")
        guide = {"sections": [{"key": "when-to-use", "entries": [{"id": "fits", "text": "When someone asks for the validation total."}]}]}
        ok(http("PUT", f"{T}/playbook-drafts/{s['D']}/guide", guide, **{"X-Turn-Id": turn}), "the Guide")

    def start(analysis_id=None):
        body = {"conversationId": s["K"]}
        if analysis_id:
            body["analysisId"] = analysis_id
        keep(D=ok(http("POST", f"{T}/playbook-drafts", body, **{"X-Turn-Id": turn}), "the draft")["id"])

    def links():
        print("conversation", f"http://localhost:5974/conversations/{s['K']}")
        if "D" in s:
            print("studio      ", f"http://localhost:5974/conversations/{s['K']}?playbook={s['D']}")
        print("playbook    ", s["N"])

    turn = option(args, "--turn") or f"turn-{run}-{time.time_ns()}"

    if cmd == "new":
        conversation()
        view = f"val_{re.sub('[^a-z0-9]', '', run.lower())}_{s['ts']}"
        columns = [{"name": "patient_id", "path": "id", "type": "id", "description": "The patient id of the row"},
                   {"name": "gender", "path": "gender", "type": "code", "description": "The gender of the row"}]
        definition = {"resourceType": "ViewDefinition", "name": view, "description": "One row per patient: the recorded gender",
                      "resource": "Patient", "select": [{"column": columns}]}
        ok(http("POST", f"{T}/analyses/views", {"definition": definition}, **{"Idempotency-Key": view}), "the view")
        a = analysis(f"{s['N']} analysis")
        keep(A=a)
        page(a, "one", turn)
        calc = {"language": "sql", "code": f"select gender, count(*) as n from {view} group by gender", "parameters": [], "reads": []}
        ok(http("PUT", f"{T}/analyses/{a}/calculations/total", calc, **{"X-Turn-Id": turn}), "the calculation")
        result = ok(http("POST", f"{T}/analyses/{a}/calculations/total/results", {"parameters": {}}), "the result")["id"]
        for _ in range(60):
            if '"status": "ok"' in json.dumps(http("GET", f"{T}/analyses/{a}/calculation-results?ids={result}")[1]):
                break
            time.sleep(2)
        else:
            sys.exit("step 0 failed: the calculation did not end")
        if flag(args, "--library"):
            ok(http("PUT", f"{T}/analyses/{a}/library"), "Save to Library")
        if not flag(args, "--no-draft"):
            start(a)
            describe()
        links()
    elif cmd == "start":
        start(s["A"])
        describe()
        links()
    elif cmd == "empty":
        conversation()
        start()
        links()
    elif cmd == "add":
        page(analysis(args[0]), "added", turn)
        print("added", args[0])
    elif cmd == "write":
        long = flag(args, "--long")
        page(draft()["pieces"][int(args[0]) - 1]["id"], args[1], turn, long)
        print("written", args[1])
    elif cmd == "publish":
        body = ok(http("POST", f"{T}/playbook-drafts/{s['D']}/publish"), "Publish")
        keep(P=draft()["playbookId"])
        print("published", body["version"])
    elif cmd == "use":
        save = flag(args, "--save")
        name = ok(http("GET", f"{T}/playbooks/{s['P']}/guide"), "the Guide")["analyses"][0]["name"]
        n = s.get("used", 0) + 1
        body = {"title": args[0], "conversationId": f"{s['K']}-use-{n}", "origin": {"kind": "playbook", "playbook": s["P"], "analysis": name}}
        a = ok(http("POST", f"{T}/analyses/pages", body, **{"X-Turn-Id": turn}), "the analysis")["id"]
        keep(**{"used": n, f"U{n}": a})
        if save:
            ok(http("PUT", f"{T}/analyses/{a}/library"), "Save to Library")
        print("saved" if save else "not saved", args[0])
    elif cmd == "rename":
        about = {"name": args[0], "topic": "Validation", "purpose": "Checks the playbook studio.", "questions": [f"{args[0]} question?"]}
        ok(http("PATCH", f"{T}/playbook-drafts/{s['D']}/about", about, **{"X-Turn-Id": turn}), "the new name")
        body = ok(http("POST", f"{T}/playbook-drafts/{s['D']}/publish"), "Publish")
        keep(N=args[0])
        print("published", body["version"], args[0])
    elif cmd == "forget":
        ok(http("POST", f"{S}/conversations/delete", {"ids": [s["K"]]}), "deleting the Conversation")
        print("conversation", http("GET", f"{S}/conversations/{s['K']}")[0])
    elif cmd == "show":
        d = draft()
        print({k: d.get(k) for k in ("name", "status", "version", "nextVersion", "unpublishedChanges")})
        for i, p in enumerate(d["pieces"], 1):
            print(i, p["name"])
    elif cmd == "call":
        pick = option(args, "--pick")
        names = {k: str(v) for k, v in s.items()}
        if "D" in s and any(re.search(r"\{\d+\}", a) for a in [*args, pick or ""]):
            names.update({str(i): p["id"] for i, p in enumerate(draft()["pieces"], 1)})
        fill = lambda text: re.sub(r"\{(\w+)\}", lambda m: names.get(m[1], m[0]), text)
        body = json.loads(fill(args[2])) if len(args) > 2 else None
        status, d = http(args[0], T + fill(args[1]), body, **{"X-Turn-Id": turn})
        print(status)
        print(eval(fill(pick), {"d": d}) if pick else json.dumps(d, ensure_ascii=False))
    elif cmd == "clean":
        if "P" in s:
            print("uninstall", http("DELETE", f"{T}/playbooks/{s['P']}/install")[0])
        elif "D" in s:
            print("discard", http("DELETE", f"{T}/playbook-drafts/{s['D']}")[0])
        print("analyses", http("POST", f"{T}/analyses/pages/delete-by-conversation", {"conversationIds": [s["K"]]})[0])
        print("conversation", http("POST", f"{S}/conversations/delete", {"ids": [s["K"]]})[0])
        kept.unlink()
    else:
        sys.exit(__doc__)


main()
