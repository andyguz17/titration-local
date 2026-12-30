import os, re, json, shutil
SRC = "/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus/docs/design/mockups/conversation-first/project"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "project")
def read(n): return open(os.path.join(SRC, n), encoding="utf8").read()
def must(s, a, b):
    assert a in s, a[:80]
    return s.replace(a, b, 1)
svg = lambda d: f'<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="{d}"/></svg>'
I_SEARCH = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="4.5"/><path d="M10.5 10.5 14 14"/></svg>'
I_PB = svg("M2.5 2.5h4.5v4.5H2.5zM9 2.5h4.5v4.5H9zM2.5 9h4.5v4.5H2.5zM11.25 9v4.5M9 11.25h4.5")
I_REP = svg("M4 2.5h6l2.5 2.5v8.5H4zM10 2.5V5h2.5M6 8h4.5M6 10.5h4.5")
I_AN = svg("M2.5 13.5h11M4.5 11V7.5M8 11V4M11.5 11V8.5")
I_CONV = svg("M2.5 3.5h11v7h-6l-3 2.5v-2.5h-2z")
I_TASK = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 2.5h11v11h-11z"/><path d="M5 8.2l2.2 2.2L11 6"/></svg>'
I_X = svg("M4 4l8 8M12 4l-8 8")
CSS = """
.pz-ctx{display:flex;align-items:center;gap:6px;margin:10px 12px 0 14px;font-size:12px;line-height:16px;color:var(--muted)}
.pz-ctx b{display:inline-flex;align-items:center;gap:6px;max-width:440px;padding:4px 10px 4px 9px;border-radius:var(--radius-pill);background:var(--accent-soft);color:var(--accent-text);font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pz-ctx--line b{background:var(--surface,#fff);border:1px solid var(--accent);color:var(--text-strong)}
.pz-ctx--line b .icon{color:var(--accent)}
.pz-ctx b .icon{width:13px;height:13px;flex:none}
.pz-ctx button{display:inline-flex;border:0;background:none;padding:0 0 0 2px;color:var(--muted);cursor:pointer}
.pz-ctx button .icon{width:12px;height:12px}
.pz-sent{display:flex;justify-content:flex-end;margin:-22px 0 24px;font-size:12px;line-height:16px;color:var(--muted);gap:5px;align-items:center}
.pz-sent .icon{width:12px;height:12px}
.pz-disabled{opacity:.45;pointer-events:none}
"""
def inject(s):
    assert "</style>\n</helmet>" in s
    return s.replace("</style>\n</helmet>", CSS + "</style>\n</helmet>", 1)
def item(label, icon, on=False, disabled=False):
    cls = "nav-item" + (" nav-item--on" if on else "") + (" pz-disabled" if disabled else "")
    cur = ' aria-current="page"' if on else ""
    return f'      <a class="{cls}"{cur} href="#">{icon}<span class="nav-item__label">{label}</span></a>\n'
def nav(s, items):
    s2, n = re.subn(r'(<nav class="nav" aria-label="Main">\n).*?(      <p class="nav__section cv-navsec">)',
                  lambda m: m.group(1) + "".join(items) + m.group(2), s, count=1, flags=re.S)
    assert n == 1; return s2
def menu(variant, on):
    rows = []
    if variant == "A": rows.append(item("Search", I_SEARCH, disabled=True))
    rows += [item("Playbooks", I_PB), item("Reports", I_REP, on=on == "reports"), item("Analyses" if variant == "A" else "Analysis", I_AN, on=on == "analyses")]
    if variant == "A": rows.append(item("Tasks", I_TASK))
    return rows
TABS = re.compile(r'<div class="px-tabs px-tabs--lib".*?</div><div class="px-swpage px-swpage--lib">', re.S)
def analyses_page(variant):
    s = read("Library-By-Playbook.dc.html")
    title = "Analyses" if variant == "A" else "Analysis"
    s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1)
    s = nav(s, menu(variant, "analyses"))
    s = must(s, '<h1 class="page-head__title">Library</h1><p class="page-head__lede">Everything you and your team saved. Reports are in their own tab.</p>',
             f'<h1 class="page-head__title">{title}</h1><p class="page-head__lede">Every analysis you and your team saved.</p>')
    s, n = TABS.subn('<div class="px-swpage px-swpage--lib">', s, count=1); assert n == 1
    s = must(s, "Search the Library", "Search the analyses")
    return inject(s)
def reports_page(variant, filtered=False):
    s = read("Library-Reports.dc.html")
    s = re.sub(r"<title>.*?</title>", "<title>Reports</title>", s, count=1)
    s = nav(s, menu(variant, "reports"))
    s, n = re.subn(r'<h1 class="page-head__title">Library</h1><p class="page-head__lede">.*?</p>',
               '<h1 class="page-head__title">Reports</h1><p class="page-head__lede">Every report you and your team made, each with the analysis it was made from.</p>', s, count=1); assert n == 1
    s, n = TABS.subn('<div class="px-swpage px-swpage--lib">', s, count=1); assert n == 1
    s = s.replace("Search the Library", "Search the reports")
    if filtered:
        s, n = re.subn(r'<input type="search"[^>]*>', '<input type="search" value="Pending tests · trend and services">', s, count=1); assert n == 1
    return inject(s)
def ctx_page(remove, sent, nothing=False, look='tint'):
    s = read("Artifact-Open.dc.html")
    s = re.sub(r"<title>.*?</title>", "<title>Context of the message</title>", s, count=1)
    x = f'<button aria-label="Ask about the conversation instead" title="Ask about the conversation instead">{I_X}</button>' if remove else ""
    label = f"{I_CONV} On the conversation" if nothing else f"{I_AN} On Tests pending at discharge, Q3 2026{x}"
    s = must(s, '          <label class="cv-sr" for="msg">', f'          <p class="pz-ctx{' pz-ctx--line' if look == 'line' else ''}"><b>{label}</b></p>\n          <label class="cv-sr" for="msg">')
    if nothing:
        s, n = re.subn(r'<section class="cv-artf".*?</section>', '', s, count=1, flags=re.S); assert n == 1
        s = s.replace("cv-art--on", "")
        s = s.replace("<span>Analysis · open on the right</span>", "<span>Analysis · Open</span>")
    if sent:
        add = ('        <div class="cv-said"><p>Remove the Name column</p></div>\n'
               f'        <p class="pz-sent">{I_AN} On Tests pending at discharge, Q3 2026</p>\n'
               '        <p class="cv-text">Done. The table of patients no longer has the Name column; only this analysis changed.</p>\n')
        s = must(s, '      </div>\n      <div class="cv-col cv-dock">', add + '      </div>\n      <div class="cv-col cv-dock">')
    return inject(s)
boards = []
def add(name, title, h, html):
    open(os.path.join(OUT, name), "w", encoding="utf8", newline="\n").write(html); boards.append((name, title, h))
add("M1-Analyses-Menu-A.dc.html", "726 · A · Search (disabled, as today) and Tasks stay · label Analyses · the page keeps By playbook / By date and search", 900, analyses_page("A"))
add("M2-Reports-Menu-A.dc.html", "726 · A · Reports, its own page · Made from the analysis opens that analysis", 900, reports_page("A"))
add("M3-Analysis-Menu-B.dc.html", "726 · B · Exactly the issue's order: Search leaves the menu, Tasks only from the bell · label Analysis", 900, analyses_page("B"))
add("M4-Reports-Of-One-Analysis.dc.html", "726 · '1 report' on an analysis row opens Reports searched by that analysis", 900, reports_page("A", filtered=True))
add("C1-Context-Tint.dc.html", "724 · Look A · the bubble in the accent tint, bold: a sign of where you are, never greyed", 1100, ctx_page(False, False))
add("C2-Context-Outline.dc.html", "724 · Look B · white with an accent outline and dark text", 1100, ctx_page(False, False, look='line'))
add("C3-Context-Nothing-Open.dc.html", "724 · Nothing open on the right, in look A: On the conversation", 1100, ctx_page(False, False, nothing=True))
shutil.copy(os.path.join(SRC, "conversation-first.css"), OUT)
c = {"boards": {}, "order": []}; x = 0; y = 0
for f, t, h in boards:
    if f.startswith("C1"): x = 0; y = 1100
    c["boards"][f] = {"x": x, "y": y, "w": 1440, "h": h, "title": t, "expand": "fill"}; c["order"].append(f); x += 1520
json.dump(c, open(os.path.join(OUT, "boards.json"), "w"), indent=1)
print("\n".join(b[0] for b in boards))
