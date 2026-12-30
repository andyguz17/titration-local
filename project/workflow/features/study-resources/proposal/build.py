# Proposal canvas "Study · proposal 2026-12-22" (issue #780): what the Assistant made and used, on the three
# pages of Study. Composed from the current boards of the conversation-first canvas; nothing in the repo changes.
# Usage: python3 -I build.py
import json, os, random, re, shutil

ROOT = "/home/andres/Helios/titration"
SRC = f"{ROOT}/docs/design/mockups/conversation-first/project"
DS = f"{ROOT}/.claude/workflow/features/assistant-study/proposal/project/ds"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "project")
os.makedirs(OUT, exist_ok=True)

FWD = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5"/></svg>'
PLUG = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 2.5v3M10 2.5v3M4 5.5h8v2.5a4 4 0 0 1-8 0zM8 12v1.5"/></svg>'
FLAG = '<svg class="icon tr-flag sv-n" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 14V2.5M4 3h8l-2 2.75L12 8.5H4"/></svg>'

CSS = """
/* ==== proposal: what the Assistant made and used (issue 780) ==== */
.rs{margin:6px 0 0;padding-top:22px;border-top:1px solid var(--surface-border)}
.rs-k{display:inline-block;flex:none;padding:1px 7px;font-style:normal;font-size:11px;font-weight:700;line-height:16px;color:var(--text-strong);background:color-mix(in srgb,var(--k) 22%,var(--bg-content));white-space:nowrap}
.rs-k.kv{--k:var(--series-2)}.rs-k.kc{--k:var(--series-1)}.rs-k.kq{--k:var(--series-6)}.rs-k.ks{--k:var(--series-4)}
.rs-o{flex:none;padding:1px 7px;font-style:normal;font-size:11px;font-weight:600;line-height:16px;white-space:nowrap;color:var(--text-strong)}
.rs-o.here{background:color-mix(in srgb,var(--series-3) 30%,var(--bg-content))}
.rs-o.there{box-shadow:inset 0 0 0 1px var(--muted);background:var(--bg-content)}
.rs-ld{display:grid;grid-template-columns:400px minmax(0,1fr);gap:0 48px;align-items:start;margin-top:12px}
.rs-grp{display:flex;align-items:baseline;gap:8px;margin:18px 0 0;padding:0 0 6px;border-bottom:2px solid var(--g);font-size:12px;font-weight:700;color:var(--text-strong)}
.rs-grp span{font-weight:500;color:var(--muted)}
.rs-grp.here{--g:var(--series-3)}.rs-grp.there{--g:var(--muted)}
.rs-item{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:3px 9px;align-items:center;width:100%;min-height:56px;padding:8px 10px;border:0;border-bottom:1px solid var(--surface-border);background:none;font:inherit;font-size:13px;color:var(--text);text-align:left;cursor:pointer;transition:background .15s ease}
.rs-item:hover{background:color-mix(in srgb,var(--series-2) 7%,transparent)}
.rs-item.is-on{background:color-mix(in srgb,var(--series-2) 16%,transparent)}
.rs-item b{font-family:var(--font-mono);font-size:13px;font-weight:600;color:var(--text-strong);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rs-item u{text-decoration:none;font-size:12px;color:var(--text);white-space:nowrap;font-variant-numeric:tabular-nums}
.rs-item small{grid-column:1/3;margin:0;font-size:12px;color:var(--muted)}
.rs-item.all{grid-template-columns:minmax(0,1fr) auto;min-height:44px}
.rs-item.all b{font-family:var(--font-sans);font-size:14px}
.rs-list>small{display:block;margin:10px 0 0;font-size:12px;line-height:17px;color:var(--muted)}
.rs-qs{display:flex;gap:3px;justify-self:end}
.rs-qs i{display:block;width:18px;height:16px;font-style:normal;font-size:10px;font-weight:600;line-height:16px;text-align:center;color:var(--muted);background:var(--bg)}
.rs-qs i.on{color:var(--text-strong);background:color-mix(in srgb,var(--series-2) 45%,var(--bg-content))}
.rs-flag{display:inline-flex;align-items:center;gap:5px;flex:none;font-size:12px;font-weight:600;color:var(--text-strong);white-space:nowrap}
.rs-th3{display:flex;align-items:center;gap:9px;margin:0;font-size:17px;font-weight:600;color:var(--text-strong)}
.rs-th3 code{font-family:var(--font-mono);font-size:16px}
.rs-th3 small{font-size:12px;font-weight:500;color:var(--muted)}
.rs-sum{margin:5px 0 0;font-size:13px;line-height:20px;color:var(--muted)}
.rs-qh{display:flex;align-items:baseline;gap:10px;margin:20px 0 0;padding:0 0 7px;border-bottom:1px solid var(--surface-border);font-size:13px}
.rs-qh b{flex:none;font-weight:700;color:var(--text-strong)}
.rs-qh span{color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rs-ev{display:grid;grid-template-columns:44px 58px minmax(0,1fr) auto 14px;gap:0 10px;align-items:center;min-height:42px;padding:0 6px 0 0;border-bottom:1px solid var(--surface-border);text-decoration:none;font-size:14px;color:var(--text-strong);transition:background .15s ease,padding-left .15s ease;animation:rs-in .45s cubic-bezier(.2,.9,.2,1) both}
.rs-ev:hover{background:var(--bg);padding-left:4px}
.rs-ev em{font-style:normal;font-size:12px;color:var(--muted);white-space:nowrap}
.rs-ev>span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rs-ev code{font-family:var(--font-mono);font-size:13px;font-weight:600}
.rs-ev code:empty{display:none}
.rs-ev small{margin-left:10px;font-size:12px;color:var(--muted)}
.rs-ev u{text-decoration:none;font-size:12px;color:var(--muted);font-variant-numeric:tabular-nums}
.rs-ev.bad u{color:var(--danger);font-weight:600}
.rs-ev .icon{width:14px;height:14px;color:var(--muted)}
.rs-v{display:block;padding:2px 0;font-style:normal;font-size:11px;font-weight:700;line-height:16px;text-align:center;color:var(--text-strong)}
.rs-v.made{background:color-mix(in srgb,var(--series-3) 34%,var(--bg-content))}
.rs-v.used{background:color-mix(in srgb,var(--series-2) 30%,var(--bg-content))}
.rs-v.read{box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--series-2) 60%,var(--bg-content))}
.rs-v.look{background:var(--bg)}
.rs-v.fail{background:color-mix(in srgb,var(--series-5) 34%,var(--bg-content))}
.rs-none{margin:0;padding:11px 0;border-bottom:1px solid var(--surface-border);font-size:13px;color:var(--muted)}
.rs-why{display:flex;align-items:flex-start;gap:8px;margin:12px 0 0;padding:10px 12px;background:color-mix(in srgb,var(--series-6) 12%,var(--bg-content));font-size:13px;line-height:19px;color:var(--text)}
.rs-why .icon{flex:none;margin-top:3px}
.rs-why b{color:var(--text-strong)}
@keyframes rs-in{from{opacity:0;translate:0 6px}to{opacity:1;translate:0 0}}
@keyframes rs-draw{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){.rs-ev,.rs-tr .bar i{animation:none}}
.tr-steps{grid-template-columns:380px minmax(0,1fr)}
.tr-step span code{margin-left:5px;font-family:var(--font-mono);font-size:12px;color:var(--text-strong)}
.tr-step span code:empty{display:none}
.rs-touch{display:flex;align-items:center;gap:8px;margin:-8px 0 20px;padding:9px 12px;background:color-mix(in srgb,var(--series-2) 10%,var(--bg-content));text-decoration:none;font-size:13px;color:var(--text)}
.rs-touch code{font-family:var(--font-mono);font-size:13px;font-weight:600;color:var(--text-strong)}
.rs-touch small{font-size:12px;color:var(--muted);min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rs-touch>span{display:inline-flex;align-items:center;gap:4px;margin-left:auto;flex:none;font-size:12px;font-weight:600;color:var(--accent-text)}
.rs-touch .icon{width:14px;height:14px}
.rs-switch{display:flex;align-items:center;gap:16px;margin:0 0 10px}
.rs-switch>span{font-size:12px;color:var(--muted)}
.rs-figs{display:flex;gap:0;margin:14px 0 8px}
.rs-figs div{padding:0 32px 0 0;margin-right:32px;border-right:1px solid var(--surface-border)}
.rs-figs div:last-child{border-right:0}
.rs-figs dd{margin:0;font-size:28px;font-weight:600;line-height:34px;letter-spacing:-.4px;color:var(--text-strong);font-variant-numeric:tabular-nums}
.rs-figs dt{font-size:12px;color:var(--muted)}
.rs-thd,.rs-tr{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1.1fr) 150px 50px 80px minmax(0,1.3fr);gap:0 22px;align-items:center}
.rs-thd{padding:8px 0;font-size:11px;color:var(--muted);border-bottom:1px solid var(--surface-border)}
.rs-tr{min-height:48px;border-bottom:1px solid var(--surface-border);text-decoration:none;font-size:13px;color:var(--text);transition:background .15s ease}
.rs-tr:hover{background:var(--bg)}
.rs-tr>span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rs-tr>span.from{white-space:normal;line-height:17px;font-size:12px}
.rs-tr .what{display:flex;align-items:center;gap:8px}
.rs-tr .what b{font-family:var(--font-mono);font-size:13px;font-weight:600;color:var(--text-strong);overflow:hidden;text-overflow:ellipsis}
.rs-tr .bar{display:grid;grid-template-columns:minmax(0,1fr) 26px;gap:0 10px;align-items:center;font-variant-numeric:tabular-nums}
.rs-tr .bar i{display:block;height:10px;background:var(--series-2);transform-origin:left;animation:rs-draw .8s cubic-bezier(.2,.9,.2,1) both}
.rs-tr .num{text-align:right;font-variant-numeric:tabular-nums;color:var(--text-strong)}
.rs-thd .num{text-align:right}
.rs-more{display:inline-flex;align-items:center;gap:3px;margin-left:auto;font-size:12px;font-weight:600;color:var(--accent-text);text-decoration:none;white-space:nowrap}
.rs-more .icon{width:14px;height:14px}
.rp-title{display:flex;align-items:center;gap:12px}
.rp-title code{font-family:var(--font-mono)}
.rp-how{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;min-height:46px;padding:0 4px 0 0;border-bottom:1px solid var(--surface-border);font-size:14px;color:var(--text)}
.rp-how span{display:flex;align-items:center;gap:10px}
.rp-how .rs-v{width:46px}
.rp-how b{font-size:15px;font-weight:600;color:var(--text-strong);font-variant-numeric:tabular-nums}
.rp-how u{position:absolute;left:0;bottom:-1px;height:3px;background:var(--series-2);transform-origin:left;animation:rs-draw .8s cubic-bezier(.2,.9,.2,1) both}
.rp-rep{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:3px 9px;align-items:center;padding:10px 4px 10px 0;border-bottom:1px solid var(--surface-border);text-decoration:none;font-size:12px;color:var(--text)}
.rp-rep b{font-family:var(--font-mono);font-size:13px;font-weight:600;color:var(--text-strong);overflow:hidden;text-overflow:ellipsis}
.rp-rep small{grid-column:1/-1;font-size:12px;color:var(--muted)}
.rp-days svg{display:block;width:100%;height:auto;margin-top:14px}
.rp-days text{font-family:var(--font-sans);font-size:11px;fill:var(--muted);font-variant-numeric:tabular-nums}
.rp-days .day{font-size:12px;font-weight:600;fill:var(--text-strong)}
.rp-days .v{font-weight:600;fill:var(--text-strong)}
.rp-days .gl{stroke:var(--muted);stroke-width:1;opacity:.5}
.rp-bar{transform-box:fill-box;transform-origin:bottom;animation:rp-grow .7s cubic-bezier(.2,.9,.2,1) both}
@keyframes rp-grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.rp-ref{display:grid;grid-template-columns:auto auto minmax(0,1fr) 120px 60px;gap:0 10px;align-items:center;min-height:42px;border-bottom:1px solid var(--surface-border);text-decoration:none;font-size:13px;color:var(--text)}
.rp-ref b{font-family:var(--font-mono);font-size:13px;font-weight:600;color:var(--text-strong)}
.rp-ref small{font-size:12px;color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rp-ref span{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.rp-cvh,.rp-cv{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1.5fr) 60px 80px 80px 14px;gap:0 22px;align-items:center}
.rp-cvh{padding:8px 0;font-size:11px;color:var(--muted);border-bottom:1px solid var(--surface-border)}
.rp-cv{min-height:54px;border-bottom:1px solid var(--surface-border);text-decoration:none;font-size:13px;color:var(--text);transition:background .15s ease}
.rp-cv:hover{background:var(--bg)}
.rp-cv b{display:block;font-weight:600;color:var(--text-strong)}
.rp-cv small{font-size:12px;color:var(--muted)}
.rp-cv .bad{color:var(--danger);font-weight:600}
.rp-cv .icon{width:14px;height:14px;color:var(--muted)}
.rp-cvh .num,.rp-cv .num{text-align:right;font-variant-numeric:tabular-nums}
@media (prefers-reduced-motion:reduce){.rp-bar,.rp-how u{animation:none}}
.fb{display:inline-block;margin-left:8px;padding:0 6px;font-style:normal;font-size:10px;font-weight:700;line-height:16px;color:var(--text-strong);vertical-align:1px;white-space:nowrap}
.fb:empty{display:none}
.fb.ag{background:color-mix(in srgb,var(--series-1) 30%,var(--bg-content))}
.fb.hd{background:color-mix(in srgb,var(--series-4) 34%,var(--bg-content))}
.tr-note i.fb{width:auto;height:auto;border-radius:0}
.tr-note small{display:block;margin:2px 0 0;}
.tr-note-x small{margin-left:6px;font-size:12px;color:var(--muted)}
.tr-note+.tr-note{margin-top:6px}
.na-key{display:flex;gap:14px;margin:12px 0 0;font-size:12px;color:var(--muted)}
.na-key span{display:inline-flex;align-items:center;gap:5px}
.fl-x{border:0;background:none;padding:0;font:inherit;font-size:12px;font-weight:600;color:var(--accent-text);cursor:pointer}
.tr-lanes{margin-top:18px}
.fl-form{margin:0 0 22px;padding:16px 18px 18px;background:color-mix(in srgb,var(--series-4) 9%,var(--bg-content));animation:rs-in .35s cubic-bezier(.2,.9,.2,1) both}
.fl-form h3{margin:0 0 12px;font-size:15px;font-weight:600;color:var(--text-strong)}
.fl-form label{display:block;margin:0 0 5px;font-size:12px;font-weight:600;color:var(--text)}
.fl-in{display:block;width:100%;box-sizing:border-box;margin:0 0 8px;padding:8px 10px;border:1px solid var(--surface-border);border-radius:2px;background:var(--bg-content);font:inherit;font-size:14px;color:var(--text-strong)}
textarea.fl-in{height:64px;resize:none;line-height:20px}
.fl-sug{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:0 0 14px;font-size:12px;color:var(--muted)}
.fl-sug button{border:0;padding:2px 8px;background:var(--bg-content);box-shadow:inset 0 0 0 1px var(--surface-border);font:inherit;font-size:12px;color:var(--text);cursor:pointer}
.fl-row{display:flex;align-items:center;gap:12px;margin:0 0 14px;font-size:12px;font-weight:600;color:var(--text)}
.fl-act{display:flex;align-items:center;gap:8px;margin-top:6px}
.fl-act small{margin-left:8px;font-size:12px;color:var(--muted)}
/* ==== end of proposal ==== */

"""


def read(name):
    return open(os.path.join(SRC, name), encoding="utf-8").read()


def data_of(html, marker="data() { return "):
    """The JSON literal the board's script returns, with where it starts and ends."""
    a = html.index(marker) + len(marker)
    value, n = json.JSONDecoder().raw_decode(html[a:])
    return value, a, a + n


def put_data(html, value, a, b):
    return html[:a] + json.dumps(value, ensure_ascii=False) + html[b:]


def once(html, old, new):
    assert html.count(old) == 1, (html.count(old), old[:90])
    return html.replace(old, new)


def resize(html, old, new):
    html = once(html, f"min-height:{old}px", f"min-height:{new}px")
    return once(html, f'"height":{old}', f'"height":{new}')


# ---------------------------------------------------------------- one Conversation
VIEW_DEF = """{
  "resourceType": "ViewDefinition",
  "name": "service_request_flat",
  "resource": "ServiceRequest",
  "select": [{ "column": [
    { "name": "id", "path": "getResourceKey()" },
    { "name": "patient_id", "path": "subject.getReferenceKey(Patient)" },
    { "name": "status", "path": "status" },
    { "name": "code", "path": "code.coding.first().code" },
    { "name": "ordering_service", "path": "requester.display" },
    { "name": "authored_on", "path": "authoredOn" }
  ] }]
}
8 more columns"""
ENCOUNTER_DEF = """{
  "resourceType": "ViewDefinition",
  "name": "encounter_flat",
  "resource": "Encounter",
  "select": [{ "column": [
    { "name": "id", "path": "getResourceKey()" },
    { "name": "patient_id", "path": "subject.getReferenceKey(Patient)" },
    { "name": "class", "path": "class.code" },
    { "name": "discharge_date", "path": "period.end" }
  ] }]
}
5 more columns"""
MADE_DEF = """{
  "resourceType": "ViewDefinition",
  "name": "discharge_pending_flat",
  "resource": "ServiceRequest",
  "select": [{ "column": [
    { "name": "id", "path": "getResourceKey()" },
    { "name": "patient_id", "path": "subject.getReferenceKey(Patient)" },
    { "name": "status", "path": "status" },
    { "name": "code", "path": "code.coding.first().code" },
    { "name": "authored_on", "path": "authoredOn" }
  ] }],
  "where": [{ "path": "status = 'active'" }]
}"""
CALC_SQL = """select s.code, count(*) as pending
from service_request_flat s
join encounter_flat e on e.patient_id = s.patient_id
where s.status = 'active'
  and e.discharge_date between '2026-07-01' and '2026-09-30'
group by s.code
order by pending desc"""

QUESTIONS = [(1, "How many tests were still pending when patients were discharged in Q3?"), (2, "Break it down by the service that ordered them"), (3, "What does the attached policy say about follow-up?")]
# question, step, verb class, verb, words before the name, name, words after, note, seconds, what it touches
EVENTS = [
    (1, 2, "look", "Looked", "at what there was to use", "", "", "31 views", 2.5, ["a", "b"]),
    (1, 4, "made", "Made", "the view ", "discharge_pending_flat", "", "checked on 142 rows", 1.3, ["d"]),
    (1, 5, "made", "Made", "the calculation ", "pending_at_discharge", "", "SQL · reads service_request_flat and encounter_flat", 2.1, ["c"]),
    (1, 5, "used", "Used", "the calculation ", "pending_at_discharge", ", over service_request_flat and encounter_flat", "142 rows", 2.1, ["a", "b", "c"]),
    (2, 3, "fail", "Failed", "a query to the view ", "service_request_flat", "", 'column "requester_service" does not exist', 2.4, ["a"]),
    (2, 5, "read", "Read", "the definition of the view ", "service_request_flat", "", "14 columns", 0.4, ["a"]),
    (2, 7, "used", "Used", "the view ", "service_request_flat", ", with a query", "6 rows", 3.9, ["a"]),
]
# id, kind class, kind, name, made here, where from, status, flag, why, definition caption, definition
RESOURCES = [
    ("d", "kv", "View", "discharge_pending_flat", True, "made in question 1", "never used", "Never used",
     "Nothing after step 4 reads it: the calculation written next goes to service_request_flat, a view that was already there with the same columns and more.", "What it is · as it was made", MADE_DEF),
    ("c", "kc", "Calculation", "pending_at_discharge", True, "made in question 1", "used 1 time", "", "", "What it is · as it was written", CALC_SQL),
    ("a", "kv", "View", "service_request_flat", False, "part of the product", "used 2 times · 1 failed", "", "", "What it is · as it was when last read, in question 2", VIEW_DEF),
    ("b", "kv", "View", "encounter_flat", False, "part of the product", "used 1 time", "", "", "What it is · as it was when last read, in question 1", ENCOUNTER_DEF),
]
TOTAL_WAIT = 133


def seconds_of(events):
    return sum(v for _, v in {((e[0], e[1]), e[8]) for e in events})


def resource(row):
    rid, k, kind, name, here, frm, status, flag, why, cap, definition = row
    mine = [e for e in EVENTS if rid in e[9]]
    touched = {e[0] for e in mine}
    return {"id": rid, "k": k, "kind": kind, "name": name, "here": here, "from": frm, "status": status, "flag": flag, "flagged": bool(flag), "plain": not flag, "why": why,
            "qs": [{"n": n, "cls": "on" if n in touched else ""} for n, _ in QUESTIONS],
            "origin": "Made here" if here else "Already there", "o": "here" if here else "there",
            "facts": f"{len(mine)} moment{'s' if len(mine) != 1 else ''} in {len(touched)} question{'s' if len(touched) != 1 else ''} · {seconds_of(mine):.1f} s of the {TOTAL_WAIT} s the person waited",
            "defCap": cap, "def": definition}


def event(e):
    q, step, v, verb, a, c, z, note, sec, ids = e
    return {"q": q, "step": f"step {step}", "v": v, "verb": verb, "a": a, "c": c, "z": z, "note": note, "dur": "failed" if v == "fail" else f"{sec:.1f} s", "bad": "bad" if v == "fail" else "", "ids": ids}


ITEM = f"""<button class="rs-item {{{{ r.cls }}}}" onClick="{{{{ r.pick }}}}"><i class="rs-k {{{{ r.k }}}}">{{{{ r.kind }}}}</i><b>{{{{ r.name }}}}</b><sc-if value="{{{{ r.flagged }}}}" hint-placeholder-val="{{{{ false }}}}"><span class="rs-flag">{FLAG}{{{{ r.flag }}}}</span></sc-if><sc-if value="{{{{ r.plain }}}}" hint-placeholder-val="{{{{ true }}}}"><u>{{{{ r.status }}}}</u></sc-if><small>{{{{ r.from }}}}</small><span class="rs-qs"><sc-for list="{{{{ r.qs }}}}" as="q" hint-placeholder-count="3"><i class="{{{{ q.cls }}}}">{{{{ q.n }}}}</i></sc-for></span></button>"""
SECTION = f"""<section class="rs" aria-label="What it made and used">
        <h2 class="tr-h">What it made and used<span>2 made here · 2 that were already there · 1 made and never used</span></h2>
        <div class="rs-ld">
          <nav class="rs-list" aria-label="What it made and used">
            <button class="rs-item all {{{{ allCls }}}}" onClick="{{{{ allPick }}}}"><b>Everything, in order</b><u>7 moments</u></button>
            <p class="rs-grp here">Made here<span>new in this Conversation</span></p>
            <sc-for list="{{{{ made }}}}" as="r" hint-placeholder-count="2">{ITEM}</sc-for>
            <p class="rs-grp there">Already there<span>it existed before, the Assistant used it</span></p>
            <sc-for list="{{{{ there }}}}" as="r" hint-placeholder-count="2">{ITEM}</sc-for>
            <small>The squares say in which questions it was touched. Pick one to follow only that one.</small>
          </nav>
          <div class="rs-trace">
            <sc-if value="{{{{ showAll }}}}" hint-placeholder-val="{{{{ true }}}}"><h3 class="rs-th3">Everything, in order</h3><p class="rs-sum">7 moments in 2 questions · 12.6 s of the 133 s the person waited</p></sc-if>
            <sc-if value="{{{{ showOne }}}}" hint-placeholder-val="{{{{ false }}}}"><h3 class="rs-th3"><i class="rs-k {{{{ cK }}}}">{{{{ cKind }}}}</i><code>{{{{ cName }}}}</code><em class="rs-o {{{{ cO }}}}">{{{{ cOrigin }}}}</em><small>{{{{ cFrom }}}}</small><a class="rs-more" href="Study-Resource.dc.html">Across all Conversations {FWD}</a></h3><p class="rs-sum">{{{{ cFacts }}}}</p></sc-if>
            <sc-if value="{{{{ cFlagged }}}}" hint-placeholder-val="{{{{ false }}}}"><p class="rs-why">{FLAG}<span><b>{{{{ cFlag }}}}.</b> {{{{ cWhy }}}}</span></p></sc-if>
            <sc-for list="{{{{ groups }}}}" as="g" hint-placeholder-count="3"><p class="rs-qh"><b>{{{{ g.title }}}}</b><span>{{{{ g.text }}}}</span></p><sc-for list="{{{{ g.events }}}}" as="e" hint-placeholder-count="3"><a class="rs-ev {{{{ e.bad }}}}" href="Study-Question.dc.html"><em>{{{{ e.step }}}}</em><i class="rs-v {{{{ e.v }}}}">{{{{ e.verb }}}}</i><span>{{{{ e.a }}}}<code>{{{{ e.c }}}}</code>{{{{ e.z }}}}<small>{{{{ e.note }}}}</small></span><u>{{{{ e.dur }}}}</u>{FWD}</a></sc-for><sc-if value="{{{{ g.none }}}}" hint-placeholder-val="{{{{ false }}}}"><p class="rs-none">{{{{ g.noneText }}}}</p></sc-if></sc-for>
            <sc-if value="{{{{ showOne }}}}" hint-placeholder-val="{{{{ false }}}}"><p class="tr-cap" style="margin-top:22px">{{{{ cDefCap }}}}</p><pre class="tr-code">{{{{ cDef }}}}</pre></sc-if>
          </div>
        </div>
      </section>
    """
CONVERSATION_LOGIC = """renderVals() {
    const d = this._d || (this._d = this.data());
    const sel = this.state && this.state.sel !== undefined ? this.state.sel : 8;
    const res = this.state && this.state.res !== undefined ? this.state.res : PICKED;
    const go = (v) => this.setState({ sel: v });
    const pickRes = (v) => this.setState({ res: v });
    const out = { reqs: d.reqs.map((r) => ({ ...r, cls: r.ix === sel ? 'is-on' : '', pick: () => go(r.ix) })), finds: d.finds.map((f) => ({ ...f, pick: () => (typeof f.go === 'string' ? pickRes(f.go) : go(f.go)) })), qrows: d.qrows };
    const c = d.reqs[sel];
    Object.keys(c).forEach((k) => { out['cur' + k.charAt(0).toUpperCase() + k.slice(1)] = c[k]; });
    const row = (r) => ({ ...r, cls: r.id === res ? 'is-on' : '', pick: () => pickRes(r.id) });
    out.made = d.res.filter((r) => r.here).map(row); out.there = d.res.filter((r) => !r.here).map(row);
    out.allCls = res === null ? 'is-on' : ''; out.allPick = () => pickRes(null);
    const one = d.res.find((r) => r.id === res);
    out.showAll = !one; out.showOne = !!one;
    out.groups = d.qs.map((q) => { const ev = d.events.filter((e) => e.q === q.n && (!one || e.ids.indexOf(res) >= 0)); return { ...q, events: ev, none: ev.length === 0, noneText: one ? 'Not touched in this question.' : 'Made and used nothing in this question.' }; });
    const o = one || { k: '', kind: '', name: '', o: '', origin: '', from: '', facts: '', flagged: false, flag: '', why: '', defCap: '', def: '' };
    Object.keys(o).forEach((k) => { out['c' + k.charAt(0).toUpperCase() + k.slice(1)] = o[k]; });
    return out;
  }
}"""


def conversation(picked, height):
    html = read("Study-Conversation.dc.html")
    data, a, b = data_of(html)
    data["res"] = [resource(r) for r in RESOURCES]
    data["events"] = [event(e) for e in EVENTS]
    data["qs"] = [{"n": n, "title": f"Question {n}", "text": text} for n, text in QUESTIONS]
    for f in data["finds"]:
        f.update({"by": "", "fb": ""})
    data["finds"].insert(1, {"sev": "sv-w", "go": 5, "t": "Counts orders, not tests, in question 2", "d": "", "n": "step 7", "by": "Agent", "fb": "ag"})
    data["finds"].append({"sev": "sv-n", "go": "d", "t": "Made a view and never used it", "d": "", "n": "1.3 s", "by": "", "fb": ""})
    html = put_data(html, data, a, b)
    html = once(html, "<span>{{ f.t }}</span><b>{{ f.n }}</b>", '<span>{{ f.t }}<i class="fb {{ f.fb }}">{{ f.by }}</i></span><b>{{ f.n }}</b>')
    e1 = html.index(" Export</button>") + len(" Export</button>")
    e0 = html.rindex('<button class="cv-pill-btn">', 0, e1)
    html = html[:e0] + f'<div class="tr-top__tools"><button class="cv-pill-btn">{PLUG} Copy a review request</button>' + html[e0:e1] + "</div>" + html[e1:]
    html = once(html, "Rose is urgent, grey is a note.", "Rose is urgent, amber is to watch, grey is a note. Agent: found by an agent through the connector, not by a fixed rule.")
    end = html.index("</div>", html.index("</section>")) + len("</div>")
    html = html[:end] + "\n      " + SECTION + html[end:]
    r0 = html.index("renderVals() {")
    r1 = html.index("</script>", r0)
    html = html[:r0] + CONVERSATION_LOGIC.replace("PICKED", picked) + "\n" + html[r1:]
    html = once(html, "Pick one and the chart goes to where it happened.", "Pick one and the page goes to where it happened.")
    return resize(html, 880, height)


# ---------------------------------------------------------------- one question
TOUCHES = {2: ("Queried the view", "moment 3 of 5"),
           4: ("Read the view", "moment 4 of 5"),
           6: ("Queried the view", "moment 5 of 5")}


def question(flagging=False):
    html = read("Study-Question.dc.html")
    steps, a, b = data_of(html)
    for i, s in enumerate(steps):
        tool = s["name"]
        s.update({"act": tool, "res": "", "touch": False, "touchNote": ""})
        if i in TOUCHES:
            act, note = TOUCHES[i]
            s.update({"act": act, "res": "service_request_flat", "touch": True, "touchNote": note,
                      "name": f"{act} service_request_flat", "mono": "", "meta": f"{tool} · {s['meta']}"})
    html = put_data(html, steps, a, b)
    html = once(html, "<span>{{ p.name }}</span><u>{{ p.dur }}</u>", "<span>{{ p.act }}<code>{{ p.res }}</code></span><u>{{ p.dur }}</u>")
    html = once(html, '<p class="meta">{{ curMeta }}</p>',
                '<p class="meta">{{ curMeta }}</p>\n          <sc-if value="{{ curTouch }}" hint-placeholder-val="{{ true }}"><a class="rs-touch" href="Main.dc.html"><i class="rs-k kv">View</i><code>{{ curRes }}</code>'
                f'<em class="rs-o there">Already there</em><small>{{{{ curTouchNote }}}}</small><span>See it through the Conversation {FWD}</span></a></sc-if>')
    html = html.replace('href="Study-Conversation.dc.html"', 'href="Main.dc.html"')
    agent = (f'<p class="tr-note sv-w">{FLAG.replace("sv-n", "sv-w")}<span><b><span class="tr-sev sv-w">Watch</span>Counts orders, not tests.<i class="fb ag">Agent</i></b> '
             'Step 7 counts one row per order; an order with three tests is counted once, so the 142 is low.<small>Claude, through the connector · today 11:02</small></span><button class="fl-x">Remove</button></p>')
    n0 = html.index('<p class="tr-note sv-u">')
    n1 = html.index("</p>", n0) + 4
    html = html[:n1] + "\n      " + agent + html[n1:]
    form = ('<sc-if value="{{ flagging }}" hint-placeholder-val="{{ false }}"><div class="fl-form"><h3>Flag this step</h3>'
            '<label for="fl-kind">What is wrong, in a few words</label><input id="fl-kind" class="fl-in" value="Ignores cancelled orders">'
            '<p class="fl-sug">Or one that exists:<button>Guessed a column</button><button>Counts orders, not tests</button><button>Answered another question</button><button>Answer hard to read</button></p>'
            '<div class="fl-row"><span>How urgent</span><div class="tn-segmented" role="group" aria-label="How urgent"><button class="tn-segmented__opt" aria-pressed="false">Urgent</button><button class="tn-segmented__opt" aria-pressed="true">Watch</button><button class="tn-segmented__opt" aria-pressed="false">Note</button></div></div>'
            '<label for="fl-why">Why</label><textarea id="fl-why" class="fl-in">The query keeps status = active only, so tests of orders cancelled after discharge are left out and nobody is told.</textarea>'
            '<div class="fl-act"><button class="cv-pill-btn cv-pill-btn--primary" onClick="{{ closeFlag }}">Save flag</button><button class="cv-pill-btn" onClick="{{ closeFlag }}">Cancel</button><small>It shows in Study as By hand, with your name.</small></div></div></sc-if>')
    html = once(html, '<sc-if value="{{ curHasThought }}"', form + '\n          <sc-if value="{{ curHasThought }}"')
    html = once(html, '<div class="tr-nav">', f'<div class="tr-nav"><button class="cv-pill-btn" onClick="{{{{ openFlag }}}}">{FLAG.replace(" sv-n", "")} Flag this step</button>')
    html = once(html, "    return out;\n", "    const fl = this.state && this.state.fl !== undefined ? this.state.fl : %s;\n    out.flagging = fl; out.openFlag = () => this.setState({ fl: true }); out.closeFlag = () => this.setState({ fl: false });\n    return out;\n" % ("true" if flagging else "false"))
    if flagging:
        html = once(html, "this.state.sel : 2;", "this.state.sel : 6;")
    return resize(html, 900, 1470 if flagging else 1010)


# ---------------------------------------------------------------- the period
NEW_INSIGHTS = [
    ("Made what was there", "The Assistant makes a view that was already there", "7 views were made with the same columns as a view the Organization already had.", "7",
     "7 views · about 4 s to make each", "a view is made on the same resource and with the same columns as one that exists", 7),
    ("Made, never used", "Made and never used", "6 views or calculations were made and nothing after them read or ran them.", "5",
     "6 made · 11 s of tools", "nothing later in the Conversation reads or runs what was made", 6),
    ("Ran the same again", "The same calculation was run again with nothing changed", "A calculation was worked out again with the same values and the same data, where the result it had would have served.", "9",
     "14 questions · 52 s of tools", "a calculation runs twice with the same values and no new data in between", 14),
]
# kind class, kind, name, where from, Conversations, uses, tool time, flag
WEEK = [
    ("kv", "View", "service_request_flat", "Part of the product", 41, 212, "9 min 20 s", ""),
    ("kv", "View", "encounter_flat", "Part of the product", 33, 121, "4 min 02 s", ""),
    ("kv", "View", "observation_lab_flat", "From the playbook Tests pending at discharge", 18, 77, "3 min 31 s", ""),
    ("kq", "SQL query", "pending_at_discharge", "From the playbook Tests pending at discharge", 12, 31, "1 min 48 s", ""),
    ("kv", "View", "hba1c_results", "15 Dec · in Repeat HbA1c inside 90 days", 6, 19, "44 s", ""),
    ("kc", "Calculation", "repeat_inside_90_days", "15 Dec · in Repeat HbA1c inside 90 days", 2, 9, "38 s", "Ran the same again"),
    ("kv", "View", "lab_results_wide", "16 Dec · in Oncology send-out tests", 1, 2, "9 s", "Same as observation_lab_flat"),
    ("kv", "View", "discharge_pending_flat", "Today · in Tests pending at discharge, Q3 2026", 1, 0, "1.3 s", "Never used"),
]
WEEK_BLOCK = f"""<sc-if value="{{{{ showR }}}}" hint-placeholder-val="{{{{ true }}}}"><dl class="rs-figs"><div><dd>23</dd><dt>views and calculations made this week</dt></div><div><dd>81%</dd><dt>of the uses were of something already there</dt></div><div><dd>6</dd><dt>made and never used</dt></div><div><dd>7</dd><dt>made though the same was already there</dt></div></dl>
      <div class="rs-thd"><span>What</span><span>Where it came from, or when it was made</span><span>Conversations that used it</span><span class="num">Uses</span><span class="num">Tool time</span><span>What was flagged</span></div>
      <p class="rs-grp here">Made by the Assistant this week<span>23 · the most used first</span></p>
      <sc-for list="{{{{ rsMade }}}}" as="r" hint-placeholder-count="4"><a class="rs-tr" href="Study-Resource.dc.html"><span class="what"><i class="rs-k {{{{ r.k }}}}">{{{{ r.kind }}}}</i><b>{{{{ r.name }}}}</b></span><span class="from">{{{{ r.from }}}}</span><span class="bar"><i style="{{{{ r.w }}}}"></i>{{{{ r.nc }}}}</span><span class="num">{{{{ r.uses }}}}</span><span class="num">{{{{ r.time }}}}</span><span><sc-if value="{{{{ r.flagged }}}}" hint-placeholder-val="{{{{ false }}}}"><span class="rs-flag">{FLAG}{{{{ r.flag }}}}</span></sc-if></span></a></sc-for>
      <p class="rs-grp there">Already there, used this week<span>31 · the most shared first</span></p>
      <sc-for list="{{{{ rsThere }}}}" as="r" hint-placeholder-count="4"><a class="rs-tr" href="Study-Resource.dc.html"><span class="what"><i class="rs-k {{{{ r.k }}}}">{{{{ r.kind }}}}</i><b>{{{{ r.name }}}}</b></span><span class="from">{{{{ r.from }}}}</span><span class="bar"><i style="{{{{ r.w }}}}"></i>{{{{ r.nc }}}}</span><span class="num">{{{{ r.uses }}}}</span><span class="num">{{{{ r.time }}}}</span><span><sc-if value="{{{{ r.flagged }}}}" hint-placeholder-val="{{{{ false }}}}"><span class="rs-flag">{FLAG}{{{{ r.flag }}}}</span></sc-if></span></a></sc-for></sc-if>
    """


def period():
    html = read("Study.dc.html")
    data, a, b = data_of(html)
    rnd = random.Random(780)
    for k, (chip, t, d, n, cost, rule, questions) in enumerate(NEW_INSIGHTS):
        ix = 6 + k
        data["insights"].append({"ix": ix, "sev": "sv-n", "sevName": "Note", "col": "var(--series-6)", "chip": chip, "t": t, "d": d, "n": n, "cost": cost, "rule": f"Flagged when {rule}."})
        for bar in rnd.sample(data["bars"], questions):
            bar["ins"].append(ix)
    spread = {6: (1, 3, 6), 7: (0, 2, 8), 8: (1, 4, 7)}
    names = [c["t"] for c in data["convs"]]
    for ix, places in spread.items():
        for p in places:
            conv = data["convs"][p] if ix != 7 or p else data["convs"][names.index("Tests pending at discharge, Q3 2026")]
            if ix not in conv["ins"]:
                conv["ins"].append(ix)
                conv["chips"].append({"t": NEW_INSIGHTS[ix - 6][0], "sev": "sv-n"})
    data["rs"] = [{"k": k, "kind": kind, "name": name, "from": frm, "nc": nc, "w": f"width:{nc / 41 * 100:.0f}%;animation-delay:{i * 60}ms", "uses": uses, "time": time, "flag": flag, "flagged": bool(flag), "made": i >= 4}
                  for i, (k, kind, name, frm, nc, uses, time, flag) in enumerate(WEEK)]
    html = put_data(html, data, a, b)
    last = re.search(r'<button class="tr-rr sv-n \{\{ i3\.on \}\}".*?</button>', html, re.S).group(0)
    more = "".join(last.replace("i3.", f"i{6 + k}.").replace("Cache lost", chip).replace("<b>19</b>", f"<b>{n}</b>").replace("width:100%", f"width:{int(n) / 19 * 100:.0f}%")
                   for k, (chip, _, _, n, *_) in enumerate(NEW_INSIGHTS))
    html = once(html, last, last + more)
    by = [("i5", "sv-u", "var(--series-5)", "Urgent", "No answer", "<b>3</b>", "width:16%", "Counts orders, not tests", "ag", "Agent", "4", "The Assistant counts orders where the person asked for tests",
           "An order with several tests is counted once, so the totals the person reads are low.", "4 questions · wrong numbers given to the person", "Found by Claude through the connector on 18 and 20 Dec. Not a fixed rule: the agent described it in its own words."),
          ("i4", "sv-w", "var(--series-4)", "Watch", "Asked again", "<b>8</b>", "width:42%", "Answered another question", "ag", "Agent", "3", "The answer is about something else than what was asked",
           "The person asked for one unit and the answer gives the whole hospital.", "3 questions", "Found by Claude through the connector on 20 Dec. Not a fixed rule: the agent described it in its own words."),
          ("i8", "sv-n", "var(--series-6)", "Note", "Ran the same again", "<b>9</b>", "width:47%", "Answer hard to read", "hd", "By hand", "2", "The answer is hard to read",
           "A long paragraph where a short table would have served.", "2 questions", "Flagged by hand by Maya Okafor and Daniel Reyes.")]
    for k, (after, sev, col, sev_name, old_chip, old_n, old_w, chip, fb, who, n, t, d, cost, rule) in enumerate(by):
        ix = 9 + k
        data["insights"].append({"ix": ix, "sev": sev, "sevName": sev_name, "col": col, "chip": chip, "t": t, "d": d, "n": n, "cost": cost, "rule": rule})
        for bar in rnd.sample(data["bars"], int(cost.split()[0])):
            bar["ins"].append(ix)
        conv = data["convs"][(k * 3 + 1) % len(data["convs"])]
        conv["ins"].append(ix)
        conv["chips"].append({"t": chip, "sev": sev})
        row = re.search(r'<button class="tr-rr %s \{\{ %s\.on \}\}".*?</button>' % (sev, after), html, re.S).group(0)
        new = row.replace(after + ".", f"i{ix}.").replace(f"<span>{old_chip}</span>", f'<span>{chip}<i class="fb {fb}">{who}</i></span>').replace(old_n, f"<b>{n}</b>").replace(old_w, f"width:{int(n) / 19 * 100:.0f}%")
        assert new != row and chip in new
        html = once(html, row, row + new)
    a2 = html.index("data() { return ") + len("data() { return ")
    html = put_data(html, data, a2, a2 + json.JSONDecoder().raw_decode(html[a2:])[1])
    n0 = html.index('<h2 class="tr-h">Needs attention</h2>')
    n1 = html.index("</nav>", n0)
    rows = re.findall(r'<button class="tr-rr (sv-[uwn]) .*?</button>', html[n0:n1], re.S)
    rows = [m.group(0) for m in re.finditer(r'<button class="tr-rr sv-[uwn] .*?</button>', html[n0:n1], re.S)]
    rows.sort(key=lambda r: ("uwn".index(re.search(r"tr-rr sv-([uwn])", r).group(1)), -int(re.search(r"<b>(\d+)</b>", r).group(1))))
    key = "".join(f'<span>{FLAG.replace("sv-n", "sv-" + k)}{word}</span>' for k, word in (("u", "urgent"), ("w", "to watch"), ("n", "a note")))
    rail = ('<h2 class="tr-h">Needs attention<span>' + str(len(rows)) + ' kinds this week</span><sc-if value="{{ picked }}" hint-placeholder-val="{{ false }}"><button onClick="{{ all.pick }}">Show everything</button></sc-if></h2>\n          '
            + "".join(rows) + f'\n          <p class="na-key">{key}</p>\n          <small>The number is how many Conversations it touches. Agent and By hand: found by an agent or a person, not by a fixed rule. An agent has reviewed 31 of the 96 Conversations, the last today at 11:02.</small>\n        ')
    html = html[:n0] + rail + html[n1:]
    head = '<h2 class="tr-h">Conversations<span>{{ rowsNote }}</span></h2>'
    switch = ('<div class="rs-switch"><div class="tn-segmented" role="group" aria-label="What to list"><button class="tn-segmented__opt" aria-pressed="{{ tabC }}" onClick="{{ pickC }}">Conversations</button>'
              '<button class="tn-segmented__opt" aria-pressed="{{ tabR }}" onClick="{{ pickR }}">What it made and used</button></div><span>{{ listNote }}</span></div>\n      ')
    start = html.index(head)
    end = html.index("</main>", start)
    end = html.rindex("</div>", start, end)
    table = html[start + len(head):end].strip()
    html = html[:start] + switch + '<sc-if value="{{ showC }}" hint-placeholder-val="{{ false }}">' + table + "</sc-if>\n      " + WEEK_BLOCK + html[end:]
    html = once(html, "    return out;\n", "    const tab = this.state && this.state.tab !== undefined ? this.state.tab : 'r';\n"
                "    out.showC = tab === 'c'; out.showR = tab === 'r'; out.tabC = String(tab === 'c'); out.tabR = String(tab === 'r');\n"
                "    out.pickC = () => this.setState({ tab: 'c' }); out.pickR = () => this.setState({ tab: 'r' });\n"
                "    out.rsMade = d.rs.filter((r) => r.made); out.rsThere = d.rs.filter((r) => !r.made); out.listNote = tab === 'c' ? out.rowsNote : '54 this week: 23 made by the Assistant, 31 that were already there';\n    return out;\n")
    html = html.replace('href="Study-Conversation.dc.html"', 'href="Main.dc.html"')
    return resize(html, 1370, 1620)



# ---------------------------------------------------------------- one view, query or calculation across Conversations
DAYS = [("Mon 14", 24, 2), ("Tue 15", 31, 2), ("Wed 16", 38, 3), ("Thu 17", 29, 1), ("Fri 18", 34, 3), ("Sat 19", 22, 1), ("Sun 20", 34, 2)]
HOW = [("Queried directly", 118, "used"), ("Used through a calculation", 61, "used"), ("Its definition was read", 33, "read")]
REFS = [("kq", "SQL query", "pending_at_discharge", "playbook Tests pending at discharge", 12, 31), ("kc", "Calculation", "pending_by_ward", "analysis Pending tests by ward, in Library", 4, 13),
        ("kc", "Calculation", "repeat_inside_90_days", "made by the Assistant on 15 Dec", 2, 9), ("kc", "Calculation", "cancelled_by_unit", "analysis Cancelled orders by unit, in Library", 3, 8)]
REPEATS = [("discharge_pending_flat", "made today · same resource, 5 of its 14 columns", "Never used"), ("service_orders_active", "made on 17 Dec · same resource, 9 of its 14 columns", "used 2 times")]
USED_IN = [("Blood cultures still pending at discharge", "Priya Raman · yesterday 16:31", "queried 9 times, used through 2 calculations", 11, "2 failed", "38 s"),
           ("Cancelled orders by unit", "Daniel Reyes · yesterday 10:28", "queried 6 times, read once", 7, "", "21 s"),
           ("Oncology send-out tests", "Maya Okafor · today 09:05", "queried 5 times, read twice", 7, "1 failed", "17 s"),
           ("Tests pending at discharge, Q3 2026", "Maya Okafor · today 10:42", "queried 2 times, read once, used through 1 calculation", 4, "1 failed", "11.3 s"),
           ("Pending tests, September only", "Maya Okafor · 18 Dec 15:14", "used through 1 calculation, 3 runs", 3, "", "6.4 s")]
assert sum(d[1] for d in DAYS) == 212 == sum(h[1] for h in HOW) and sum(d[2] for d in DAYS) == 14 and sum(r[5] for r in REFS) == 61


def resource_page():
    html = read("Study-Conversation.dc.html")
    a = html.index('<div class="cv-content tr-page">')
    b = html.index("</main>")
    s0 = html.index("<script type=\"text/x-dc\"")
    top = max(d[1] for d in DAYS)
    bars = ""
    for i, (day, uses, failed) in enumerate(DAYS):
        x = 40 + i * 96
        h, hf = uses / top * 150, failed / top * 150
        bars += (f'<rect class="rp-bar" style="animation-delay:{i * 70}ms" x="{x}" y="{190 - h:.1f}" width="56" height="{h - hf:.1f}" fill="var(--series-2)"/>'
                 f'<rect class="rp-bar" style="animation-delay:{i * 70}ms" x="{x}" y="{190 - hf:.1f}" width="56" height="{hf:.1f}" fill="var(--series-5)"/>'
                 f'<text class="v" x="{x + 28}" y="{182 - h:.1f}" text-anchor="middle">{uses}</text><text class="day" x="{x + 28}" y="210" text-anchor="middle">{day}</text>')
    how = "".join(f'<div class="rp-how"><span><i class="rs-v {v}">{"Read" if v == "read" else "Used"}</i>{name}</span><b>{n}</b><u style="width:{n / 118 * 100:.0f}%"></u></div>' for name, n, v in HOW)
    refs = "".join(f'<a class="rp-ref" href="#"><i class="rs-k {k}">{kind}</i><b>{name}</b><small>{frm}</small><span>{nc} Conversations</span><span>{runs} runs</span></a>' for k, kind, name, frm, nc, runs in REFS)
    reps = "".join(f'<a class="rp-rep" href="#"><i class="rs-k kv">View</i><b>{name}</b>' + (f'<span class="rs-flag">{FLAG}{st}</span>' if st == "Never used" else f"<span>{st}</span>") + f"<small>{note}</small></a>" for name, note, st in REPEATS)
    rows = "".join(f'<a class="rp-cv" href="Study-Conversation-Picked.dc.html"><span><b>{t}</b><small>{who}</small></span><span>{did}</span><span class="num">{n}</span><span class="bad">{bad}</span><span class="num">{time}</span>{FWD}</a>' for t, who, did, n, bad, time in USED_IN)
    content = f"""<div class="cv-content tr-page">
      <p class="tr-crumb"><a href="Study.dc.html">Study</a>{FWD}<b>service_request_flat</b></p>
      <div class="tr-top" style="margin-bottom:18px"><div><h1 class="page-head__title rp-title"><i class="rs-k kv">View</i><code>service_request_flat</code><em class="rs-o there">Already there</em></h1><p class="page-head__lede">Part of the product · reads ServiceRequest · 14 columns · the last 7 days</p></div></div>
      <dl class="tr-stats"><div><i class="tl"></i><dd>41</dd><dt>of 96 Conversations used it</dt></div><div><i class="m"></i><dd>212</dd><dt>uses</dt></div><div><i class="f"></i><dd>14</dd><dt>failed</dt></div><div><i class="an"></i><dd>4</dd><dt>calculations read it</dt></div><div><i class="sl"></i><dd>9 min 20 s</dd><dt>of tools</dt></div></dl>
      <div class="tr-dash">
        <nav class="tr-rail" aria-label="How it was used">
          <h2 class="tr-h">How it was used</h2>
          {how}
          <h2 class="tr-h" style="margin-top:30px">Made again<span>views that repeat it</span></h2>
          {reps}
          <small>A view repeats another when it reads the same resource and its columns are among the other's.</small>
        </nav>
        <section class="tr-main">
          <h2 class="tr-h">Its uses, day by day<span>212 this week · in rose, the ones that failed</span></h2>
          <div class="rp-days"><svg viewBox="0 0 720 220" role="img" aria-label="Uses of the view per day of the week, 212 in all, 14 failed"><line class="gl" x1="26" x2="720" y1="190" y2="190"/>{bars}</svg></div>
          <div class="tr-at"><h2 class="tr-h">Where it is referenced<span>what reads it when it runs</span></h2>{refs}</div>
        </section>
      </div>
      <h2 class="tr-h">Conversations that used it<span>41 this week, the most uses first</span></h2>
      <div class="rp-cvh"><span>Conversation</span><span>What the Assistant did with it there</span><span class="num">Uses</span><span>Failed</span><span class="num">Tool time</span><span></span></div>
      {rows}
    </div>
  """
    script = html[s0:html.index("class Component", s0)] + "class Component extends DCLogic {\n  renderVals() { return {}; }\n}\n</script>\n</body>\n</html>\n"
    out = html[:a] + content + html[b:s0] + script
    out = re.sub(r"<title>.*?</title>", "<title>Study · one view across Conversations</title>", out, count=1)
    return resize(out, 880, 1180)


BOARDS = [
    ("Main.dc.html", conversation("null", 1560), 1560, "1 · One Conversation: below the chart, what it made and what was already there, and beside it everything it did with them in order, question by question (works on Play)"),
    ("Study-Conversation-Picked.dc.html", conversation("'a'", 1760), 1760, "2 · The same page with one view picked: only its moments, question by question, and what it is (works on Play)"),
    ("Study-Conversation-Flagged.dc.html", conversation("'d'", 1660), 1660, "3 · The same page with the view that was made and never used picked: why it is flagged (works on Play)"),
    ("Study-Question.dc.html", question(), 1010, "4 · One question: the steps say what they touched in plain words; under the rule that fired, a flag an agent left through the connector, with who found it and Remove (works on Play)"),
    ("Study-Question-Flagging.dc.html", question(True), 1470, "4b · Flag this step, by hand: the form opens in the place, with the kinds that exist to pick from or a new one in your words (works on Play)"),
    ("Study-Resource.dc.html", resource_page(), 1180, "5 · One view across Conversations: how much it is used and how, day by day, what reads it, which views repeat it and the Conversations that used it"),
    ("Study.dc.html", period(), 1620, "6 · Study, the week: on the left one list of what was found this week, the most urgent first, with no fixed groups and nothing at zero, each saying if an agent or a person found it; beside Conversations, what the Assistant made and what it used that was already there (works on Play)"),
]
canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-22T20:00:00Z"}, "title": "Study · proposal 2026-12-22", "launch": {"view": "canvas"}, "pages": [], "boards": {}, "order": [],
          "notes": {"t1": {"x": 0, "y": -300, "kind": "title1", "maxW": 10560, "text": "Issue 780 · Study shows what the Assistant made, used and used again"}}, "designSystems": []}
x = 0
for name, html, h, title in BOARDS:
    assert "{{ p.name }}" not in html or name != "Study-Question.dc.html"
    open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n").write(html)
    canvas["boards"][name] = {"x": x, "y": 0, "w": 1440, "h": h, "title": title, "is_interactive": True}
    canvas["order"].append(name)
    x += 1520
json.dump(canvas, open(os.path.join(OUT, "canvas.json"), "w"), indent=1)
css = open(os.path.join(SRC, "conversation-first.css"), encoding="utf-8").read()
open(os.path.join(OUT, "conversation-first.css"), "w", encoding="utf-8", newline="\n").write(css + CSS)
if not os.path.isdir(os.path.join(OUT, "ds")):
    shutil.copytree(DS, os.path.join(OUT, "ds"))
print("written", [b[0] for b in BOARDS])
