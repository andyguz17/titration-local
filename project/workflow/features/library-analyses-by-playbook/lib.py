#!/usr/bin/env python3
"""Test data for the validations of library-analyses-by-playbook, made through titration's public routes on slot 6.

  lib.py RUN new            two installed playbooks, "<N> Alpha" and "<N> Beta", and the saved analyses, oldest update first:
                              "<N> free one"   no playbook, no report
                              "<N> beta one"   from Beta, 2 reports
                              "<N> alpha one"  from Alpha, no report
                              "<N> alpha two"  from Alpha, 1 report, on version 2
                              "<N> free two"   no playbook, no report (the newest update of all)
                            and "<N> draft", from Alpha, not saved. N is "Val <RUN> <time>"; it is printed.
  lib.py RUN save TITLE     one more analysis from Alpha, saved now
  lib.py RUN many COUNT     COUNT more saved analyses from Beta, "<N> many 001" and on
  lib.py RUN uninstall      uninstalls Beta
  lib.py RUN get PATH [EXPR]   GET any titration route; prints the status, then the body or EXPR over d
  lib.py RUN name           prints N
  lib.py RUN clean          takes the test data away

RUN is a short word of your own, one per validation. PATH and EXPR may hold {N} (url-encoded in PATH) and {id:TITLE},
the id of an analysis by the end of its title, for example {id:alpha two}.
"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

T = "http://localhost:5762"
H = {"X-Organization-Id": "northgate-health", "X-User-Id": "maya", "X-User-Role": "editor", "Content-Type": "application/json"}


def http(method, path, body=None, **extra):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(T + path, data=data, method=method, headers={**H, **extra})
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


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    run, cmd, args = sys.argv[1], sys.argv[2], sys.argv[3:]
    kept = Path(f"/tmp/lib-{run}.json")
    s = json.loads(kept.read_text()) if kept.exists() else {}
    if not s and cmd != "new":
        sys.exit(f"step 0 failed: run \"lib.py {run} new\" first")

    def keep():
        kept.write_text(json.dumps(s))

    def turn():
        return {"X-Turn-Id": f"turn-{run}-{time.time_ns()}"}

    def page(analysis, word):
        source = f"export default function Page() {{ return <p>{word}</p>; }}"
        ok(http("PUT", f"/analyses/{analysis}/page", {"source": source, "change": f"Page {word}"}, **turn()), "the page")

    def result(analysis):
        rid = ok(http("POST", f"/analyses/{analysis}/calculations/total/results", {"parameters": {}}), "the result")["id"]
        for _ in range(60):
            if '"status": "ok"' in json.dumps(http("GET", f"/analyses/{analysis}/calculation-results?ids={rid}")[1]):
                return
            time.sleep(2)
        sys.exit("step 0 failed: the calculation did not end")

    def analysis(title, origin, conversation=None):
        body = {"title": f"{s['N']} {title}", "conversationId": conversation or f"{s['K']}-{time.time_ns()}", "origin": origin}
        a = ok(http("POST", "/analyses/pages", body, **turn()), f"the analysis {title}")["id"]
        s["analyses"][title] = a
        keep()
        return a

    def save(a):
        ok(http("PUT", f"/analyses/{a}/library"), "Save to Library")

    def copy(title, playbook):
        p = s["playbooks"][playbook]
        return analysis(title, {"kind": "playbook", "playbook": p["id"], "analysis": p["analysis"]})

    def report(a, title):
        body = {"conversationId": f"{s['K']}-report", "analysisId": a, "title": f"{s['N']} {title}"}
        s["reports"].append(ok(http("POST", "/reports/pages", body, **turn()), "the report")["report"]["id"])
        keep()

    def playbook(word, view):
        conversation = f"{s['K']}-{word}"
        a = analysis(f"source {word}", {"kind": "assistant"}, conversation)
        page(a, "one")
        calc = {"language": "sql", "code": f"select gender, count(*) as n from {view} group by gender", "parameters": [], "reads": []}
        ok(http("PUT", f"/analyses/{a}/calculations/total", calc, **turn()), "the calculation")
        result(a)
        d = ok(http("POST", "/playbook-drafts", {"conversationId": conversation, "analysisId": a}, **turn()), "the draft")["id"]
        name = f"{s['N']} {word}"
        about = {"name": name, "topic": "Validation", "purpose": "Checks the Library.", "questions": [f"{name} question?"]}
        ok(http("PATCH", f"/playbook-drafts/{d}/about", about, **turn()), "the details")
        guide = {"sections": [{"key": "when-to-use", "entries": [{"id": "fits", "text": "When someone asks for the validation total."}]}]}
        ok(http("PUT", f"/playbook-drafts/{d}/guide", guide, **turn()), "the Guide")
        ok(http("POST", f"/playbook-drafts/{d}/publish"), "Publish")
        p = ok(http("GET", f"/playbook-drafts/{d}"), "the draft")["playbookId"]
        first = ok(http("GET", f"/playbooks/{p}/guide"), "the playbook")["analyses"][0]["name"]
        s["playbooks"][word] = {"id": p, "analysis": first}
        keep()

    def fill(text, encode=False):
        def one(m):
            if m[1] == "N":
                return urllib.parse.quote(s["N"]) if encode else s["N"]
            if m[1].startswith("id:"):
                return s["analyses"][m[1][3:]]
            return m[0]
        return re.sub(r"\{([^{}]+)\}", one, text)

    if cmd == "new":
        ts = str(int(time.time()))
        s.update(N=f"Val {run} {ts}", K=f"val-{run}-{ts}", analyses={}, playbooks={}, reports=[])
        view = f"val_{re.sub('[^a-z0-9]', '', run.lower())}_{ts}"
        columns = [{"name": "patient_id", "path": "id", "type": "id", "description": "The patient id of the row"},
                   {"name": "gender", "path": "gender", "type": "code", "description": "The gender of the row"}]
        definition = {"resourceType": "ViewDefinition", "name": view, "description": "One row per patient: the recorded gender",
                      "resource": "Patient", "select": [{"column": columns}]}
        ok(http("POST", "/analyses/views", {"definition": definition}, **{"Idempotency-Key": view}), "the view")
        playbook("Alpha", view)
        playbook("Beta", view)
        free = {"kind": "assistant"}
        a = analysis("free one", free); page(a, "one"); save(a)
        a = copy("beta one", "Beta"); result(a); save(a); report(a, "report one"); report(a, "report two")
        a = copy("alpha one", "Alpha"); result(a); save(a)
        a = copy("alpha two", "Alpha"); page(a, "two"); result(a); save(a); report(a, "report three")
        a = analysis("free two", free); page(a, "one"); save(a)
        copy("draft", "Alpha")
        print(s["N"])
    elif cmd == "save":
        save(copy(args[0], "Alpha"))
        print("saved", f"{s['N']} {args[0]}")
    elif cmd == "many":
        for i in range(1, int(args[0]) + 1):
            save(copy(f"many {i:03}", "Beta"))
        print("saved", args[0])
    elif cmd == "uninstall":
        print("uninstall", http("DELETE", f"/playbooks/{s['playbooks']['Beta']['id']}/install")[0])
    elif cmd == "get":
        status, d = http("GET", fill(args[0], encode=True))
        print(status)
        print(eval(fill(args[1]), {"d": d}) if len(args) > 1 else json.dumps(d, ensure_ascii=False))
    elif cmd == "name":
        print(s["N"])
    elif cmd == "clean":
        print("reports", [http("DELETE", f"/reports/pages/{r}")[0] for r in s["reports"]])
        print("analyses", sorted({http("DELETE", f"/analyses/{a}")[0] for a in s["analyses"].values()}))
        print("playbooks", [http("DELETE", f"/playbooks/{p['id']}/install")[0] for p in s["playbooks"].values()])
        kept.unlink()
    else:
        sys.exit(__doc__)


main()
