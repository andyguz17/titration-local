# Proposal canvas "Analysis · proposal 2026-11-10 · code editor" (issues #115, #106): the one code editor with Format,
# the nine-colour palette, error marks with their actions, autocomplete of resources that exist, and editing help.
# Drawn with the real Analysis generator so every part is the product's own markup and stylesheet.
# Usage: python -I proposal.py <analysis-scratch-root> <out-root> [blocks, e.g. 1 or 1,2,3]
import os, re, sys, json, shutil, datetime, html as _html
HERE = '/home/andres/Helios/titration/docs/design/mockups'
AN_ROOT, OUT_ROOT = sys.argv[1], sys.argv[2]
BLOCKS_ON = set((sys.argv[3] if len(sys.argv) > 3 else '1').split(','))
OUT = os.path.join(OUT_ROOT, 'project')

_src = open(os.path.join(HERE, 'analysis', 'build_analysis.py'), encoding='utf-8').read()
_src = _src[:_src.rindex('\nfiles = {')]
AN = {'__name__': 'build_analysis', '__file__': os.path.join(HERE, 'analysis', 'build_analysis.py')}
sys.argv = [sys.argv[0], AN_ROOT]
exec(compile(_src, 'build_analysis.py', 'exec'), AN)
g = lambda n: AN[n]
ic, page, editor, an_head, ed_items, pane, sidebar, ed_panel, block_actions, b_chart, chart_svg = (
    g(n) for n in ['ic', 'page', 'editor', 'an_head', 'ed_items', 'pane', 'sidebar', 'ed_panel', 'block_actions', 'b_chart', 'chart_svg'])
SPIN = AN['SH']['SPIN']

# ---------- styles of the proposal, injected into every page (the loaded generator's CSS is a copy) ----------
PP_CSS = """
.pp-sheet{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px 32px;align-items:start;margin-top:8px}
.pp-sheet--one{grid-template-columns:minmax(0,1fr)}
.pp-cell{min-width:0}
.pp-cell .an-label{margin:0 0 8px}
.pp-h{margin:0 0 4px;font-size:24px;font-weight:600;color:var(--text-strong)}
.pp-lede{margin:0 0 20px;font-size:13px;color:var(--muted)}
.pp-st--bad{color:var(--danger)}
.pp-st--busy{display:inline-flex;align-items:center;gap:6px;color:var(--muted);font-weight:400}
.pp-sq{text-decoration:underline wavy var(--danger);text-decoration-thickness:1px;text-underline-offset:4px}
.pp-mark{display:inline-block;width:7px;height:7px;margin-top:6px;border-radius:50%;background:var(--danger)}
.an-ce__bar .btn[disabled]{opacity:.55;cursor:default}
.pp-ro{margin:0}
.pp-b{--sql-keyword:#0b5cad;--sql-type:#00757a;--sql-string:#a8480a;--sql-number:#087a1e;--sql-operator:#1f2937;--sql-variable:#00757a;--sql-comment:#66707d;--sql-punct:#3f3f46;--sql-literal:#0b5cad}
.pp-bd{--sql-keyword:#7cc9ff;--sql-type:#5eead4;--sql-string:#ffab85;--sql-number:#7ee787;--sql-operator:#d4d4d8;--sql-variable:#5eead4;--sql-comment:#9198a1;--sql-punct:#c4c4c8;--sql-literal:#7cc9ff}
.pp-host{position:relative}
.pp-ac{position:absolute;z-index:5;width:400px;padding:4px}
.pp-ac .tn-menu__label{padding:6px 8px 2px}
.pp-ac .tn-menu__item{height:28px;padding:0 8px;border-radius:6px;font-family:var(--font-mono);font-size:12px}
.pp-ac .tn-menu__item[aria-selected="true"]{background:var(--accent-soft)}
.pp-ac .tn-menu__meta{font-family:var(--font-sans);font-size:11px;color:var(--muted)}
.pp-ac__none{margin:0;padding:8px;font-size:12px;color:var(--muted)}
.pp-br{border-radius:2px;background:var(--accent-soft);box-shadow:0 0 0 1px var(--accent)}
.pp-fold{display:inline-block;margin:0 4px;padding:0 6px;border-radius:4px;background:var(--muted-soft);font-size:11px;line-height:16px;color:var(--muted-text)}
.pp-fc{display:inline-flex;align-items:center;justify-content:center;width:16px;height:20px;padding:0;border:0;background:none;color:var(--muted);cursor:pointer}
.pp-fc .icon{width:12px;height:12px}
.pp-tip{position:absolute;z-index:5;max-width:440px;padding:8px 12px;border:1px solid var(--surface-border);border-radius:8px;background:var(--surface-top);box-shadow:var(--shadow-dialog);font-size:12px;line-height:18px;color:var(--text)}
.pp-tip__m{margin:0;font-family:var(--font-mono);color:var(--text-strong)}
.pp-tip__h{margin:2px 0 0;color:var(--muted)}
.pp-act{position:absolute;z-index:5;width:340px}
.pp-act__m{margin:0;padding:8px 10px 8px;font-family:var(--font-mono);font-size:12px;line-height:18px;color:var(--text-strong)}
.pp-act .tn-menu__item code{font-family:var(--font-mono);font-size:12px;color:var(--text-strong)}
.pp-act .tn-menu__meta{font-size:11px;color:var(--muted)}
.pp-stack{display:flex;flex-direction:column;gap:12px}
"""

def finish(html):
    html = html.replace('</style>', PP_CSS + '</style>', 1)
    return re.sub(r'<img class="brand__logo" src="[^"]*" alt="">', '<span class="brand__logo" style="display:inline-block;border-radius:50%;background:var(--accent)"></span>', html)

# ---------- the nine roles of the palette, applied by a small tokenizer so every sample is coloured the same way ----------
SQL_KW = set('select from join left right inner outer on using where and or not in is as group by order having limit with case when then else end between like distinct union all asc desc cast'.split())
SQL_TYPES = set('integer text real numeric date timestamp'.split())
PY_KW = set('import from as def return for in if elif else while not and or is lambda with class try except raise pass'.split())
LIT = set('null true false none'.split())

def span(role, text): return f'<span class="tn-code__{role}">{_html.escape(text, quote=False)}</span>'

def tok(lang, line):
    rx = {'sql': r"(?P<cmt>--.*)|(?P<str>'[^']*')|(?P<var>:[a-z_]+)|(?P<num>\b\d+(?:\.\d+)?\b)|(?P<word>[A-Za-z_][A-Za-z_0-9]*)|(?P<op>[<>=!*/+\-|]+)|(?P<punct>[(),.;])|(?P<ws>\s+)|(?P<other>.)",
          'python': r'(?P<cmt>#.*)|(?P<str>"[^"]*")|(?P<num>\b\d+(?:\.\d+)?\b)|(?P<word>[A-Za-z_][A-Za-z_0-9]*)|(?P<op>[<>=!*/+\-|&~%]+)|(?P<punct>[()\[\]{},.:;])|(?P<ws>\s+)|(?P<other>.)',
          'json': r'(?P<key>"[^"]*"(?=\s*:))|(?P<str>"[^"]*")|(?P<num>-?\b\d+(?:\.\d+)?\b)|(?P<word>[A-Za-z_]+)|(?P<punct>[\[\]{},:])|(?P<ws>\s+)|(?P<other>.)'}[lang]
    out = []
    for m in re.finditer(rx, line):
        k, t = m.lastgroup, m.group()
        if k == 'word':
            low = t.lower()
            if low in LIT and (lang != 'python' or t in ('None', 'True', 'False')): out.append(span('lit', t))
            elif lang == 'sql' and low in SQL_TYPES: out.append(span('type', t))
            elif lang == 'sql' and low in SQL_KW: out.append(span('kw', t))
            elif lang == 'python' and t in PY_KW: out.append(span('kw', t))
            else: out.append(_html.escape(t))
        elif k == 'key': out.append(span('var', t))
        elif k in ('cmt', 'str', 'var', 'num', 'op', 'punct'): out.append(span(k, t))
        else: out.append(_html.escape(t))
    return ''.join(out)

SQL = """-- output: pending_tests
select
  e.encounter_id,
  e.discharge_ts,
  e.service_line,
  t.display as test,
  cast(r.hours_to_result as integer) as hours_to_result
from v_pending_at_discharge p
join encounters e using (encounter_id)
join test_catalog t using (test_code)
left join lab_results r using (order_id)
where e.discharge_ts >= :period_start
  and e.discharge_ts < :period_end
  and (:service_line = 'all' or e.service_line = :service_line)
  and r.hours_to_result > 24
  and r.never_resulted is not null""".split('\n')

PY = """# pending_tests comes from block 2; encounters is a view
import pandas as pd

pending = ctx.read("pending_tests")
discharges = ctx.read("encounters")

n_discharges = len(discharges)
n_pending = pending["encounter_id"].nunique()
late = pending[pending["hours_to_result"] > 24]

output("summary", {
    "discharges": n_discharges,
    "pending_discharges": n_pending,
    "pending_rate": round(n_pending / n_discharges, 3),
    "late_share": len(late) / len(pending),
    "reviewed": False,
})""".split('\n')

JSON_SPEC = """{
  "schemaVersion": 1,
  "kind": "line",
  "id": "weekly_pending_chart",
  "title": "Weekly pending rate",
  "data": { "datasetId": "trend" },
  "x": { "field": "week" },
  "series": [
    { "field": "pending_rate", "label": "Pending rate" }
  ],
  "references": [
    {
      "label": "Northgate average",
      "valueRef": { "datasetId": "summary", "field": "pending_rate" }
    }
  ],
  "stacked": false
}""".split('\n')

SQL_SHORT = SQL[:1] + ['select e.encounter_id, e.service_line, t.display as test', 'from v_pending_at_discharge p', 'join encounters e using (encounter_id)', 'join test_catalog t using (test_code)', "where e.discharge_ts >= :period_start"]

# ---------- the one editor, with the bar this proposal draws: language, what it reads, state, Copy, Format, Run block ----------
COPY = '<button class="btn">Copy</button>'
FORMAT = '<button class="btn" title="Format (Shift+Alt+F)">Format</button>'
FORMATTING = '<button class="btn" disabled aria-busy="true" aria-label="Formatting">Format</button>'
RUN = f'<button class="btn btn--primary">{ic("play")} Run block</button>'
EDITED = '<span class="an-ce__st an-ce__st--edited">Edited by you · not run yet</span>'

PAL = 'pp-b'   # the palette every editor of the proposal draws; the dark pages swap it for pp-bd
CH = 7.8       # width of one character of the 13px mono face

def at(line, col): return f'top:{40 + 1 + 8 + line * 20 + 4}px;left:{58 + col * CH:.0f}px'

def ce(lang, label, info, lines, state='', status='', buttons=COPY + FORMAT, marks=None, squiggle=None, pop='', pal=None, cur=None, deco=None, fold=None, foldable=()):
    """lines: source lines; marks: line numbers with an error mark; squiggle: {line: text to underline}."""
    """cur: the line with the caret at its end; deco: {line: [(text, class, 'first'|'last')]}; fold: {line: (last hidden line, closing text)}; foldable: lines with a fold control."""
    rows, hidden = [], set()
    for a_, (z_, _) in (fold or {}).items(): hidden.update(range(a_ + 1, z_ + 1))
    for n, line in enumerate(lines, 1):
        if n in hidden: continue
        t = tok(lang, line)
        if squiggle and n in squiggle:
            w = _html.escape(squiggle[n], quote=False)
            assert w in t, (w, t)
            t = t.replace(w, f'<span class="pp-sq">{w}</span>', 1)
        for w, c, where in (deco or {}).get(n, []):
            w = _html.escape(w, quote=False)
            assert w in t, (w, t)
            i = t.index(w) if where == 'first' else t.rindex(w)
            t = t[:i] + f'<span class="{c}">{w}</span>' + t[i + len(w):]
        gm = '<span class="pp-mark" role="img" aria-label="Error on this line"></span>' if marks and n in marks else ''
        if fold and n in fold:
            gm = f'<button class="pp-fc" aria-expanded="false" aria-label="Unfold">{ic("chev")}</button>'
            t += f'<span class="pp-fold">{fold[n][0] - n} lines</span>' + tok(lang, fold[n][1])
        elif n in foldable:
            gm = f'<button class="pp-fc" aria-expanded="true" aria-label="Fold">{ic("down")}</button>'
        if n == cur: t += '<span class="an-ce__caret"></span>'
        rows.append(f'<div class="an-ce__ln{" an-ce__ln--cur" if n == cur else ""}"><span class="an-ce__n">{n}</span><span class="an-ce__g">{gm}</span><span class="an-ce__t">{t}</span></div>')
    return f'''          <div class="pp-host {PAL if pal is None else pal}"><div class="an-ce{" an-ce--" + state if state else ""}">
            <div class="an-ce__bar"><span class="an-ce__lang">{label}</span><span class="an-ce__info">{info}</span>{status}{buttons}</div>
            <div class="an-ce__body">{''.join(rows)}</div>
          </div>{pop}</div>'''

def read_only(lang, lines):
    return f'<pre class="tn-code pp-ro {PAL}">' + '\n'.join(tok(lang, l) for l in lines) + '</pre>'

def cell(label, inner): return f'        <div class="pp-cell"><p class="an-label">{label}</p>\n{inner}\n        </div>'

VIVID = 'pp-vivid'

def sheet(title, h, lede, cells, theme='light', height=900, one=False, style=''):
    main = f'''      <h1 class="pp-h">{h}</h1>
      <p class="pp-lede">{lede}</p>
      <div class="pp-sheet{" pp-sheet--one" if one else ""}{" " + style if style else ""}">
{chr(10).join(cells)}
      </div>'''
    return page(title, '\n'.join([sidebar(rail=True), pane(main, theme == 'dark')]), theme, height=height)

CHART_NAV = ('Hours to result and the never-resulted tail', 'Top 20 tests by pending volume')

# ---------- block 1: Format in the bar, and the palette ----------
def b_format(dark=False):
    code = ce('json', 'JSON', 'chart of <code>trend</code>', JSON_SPEC)
    detail = ed_panel('6 · Chart', 'Weekly pending rate', code + b_chart(svg=chart_svg(w=900)), block_actions(2, code=True), nav=CHART_NAV, stacked=True)
    inner = editor(an_head(), 'chart', detail, dark=dark)
    return page('Code editor · Format in the bar' + (' · dark' if dark else ''), inner, 'dark' if dark else 'light', height=1260)

def b_format_states():
    bad = list(SQL_SHORT); bad[2] = 'from v_pending_at_discharge p)'
    cells = [
        cell('While it formats', ce('sql', 'SQL', 'reads <a href="#">v_pending_at_discharge</a> and 2 more', SQL_SHORT, buttons=COPY + FORMATTING)),
        cell('Formatted, and the code changed', ce('sql', 'SQL', 'reads <a href="#">v_pending_at_discharge</a> and 2 more', SQL[:11], state='edited', status=EDITED, buttons=COPY + FORMAT + RUN)),
        cell('The code has a syntax error', ce('sql', 'SQL', 'reads <a href="#">v_pending_at_discharge</a> and 2 more', bad, status='<span class="an-ce__st pp-st--bad" role="status">Not formatted · syntax error on line 3</span>', marks={3}, squiggle={3: ')'})),
        cell('The service did not answer', ce('sql', 'SQL', 'reads <a href="#">v_pending_at_discharge</a> and 2 more', SQL_SHORT, status='<span class="an-ce__st pp-st--bad" role="status">Could not format · try again</span>')),
    ]
    return sheet('Code editor · the states of Format', 'Format', 'One button in the bar of the editor, after Copy, and Shift+Alt+F. The same in every page that shows the editor.', cells, height=900)

def b_palette():
    cells = [
        cell('SQL', ce('sql', 'SQL', 'reads <a href="#">v_pending_at_discharge</a> and 3 more · writes <code>pending_tests</code>', SQL)),
        cell('Python', ce('python', 'Python', 'reads <a href="#">pending_tests</a> (block 2) and the view <a href="#">encounters</a> · writes <code>summary</code>', PY)),
        cell('JSON', ce('json', 'JSON', 'chart of <code>trend</code>', JSON_SPEC)),
        cell('Read-only code, as in an answer of the Assistant', read_only('sql', SQL) + '\n<div style="height:16px"></div>\n' + read_only('json', JSON_SPEC[:7] + ['}'])),
    ]
    return sheet('Code editor · the palette', 'Syntax colours', 'One palette for the editor and for read-only code. Blue keywords, warm strings, one font weight.', cells, height=1120)

def b_palette_dark():
    def stack(pal):
        parts = [ce('sql', 'SQL', 'reads <a href="#">v_pending_at_discharge</a> and 3 more', SQL[:1] + SQL[7:], pal=pal),
                 ce('python', 'Python', 'writes <code>summary</code>', PY[:1] + PY[3:5] + PY[10:13] + PY[15:], pal=pal),
                 ce('json', 'JSON', 'chart of <code>trend</code>', JSON_SPEC[:7] + JSON_SPEC[-2:], pal=pal)]
        return '<div class="pp-stack">' + chr(10).join(parts) + '</div>'
    cells = [cell('Today', stack('')), cell('Proposed', stack('pp-bd'))]
    return sheet('Code editor · the palette · dark', 'Syntax colours, dark theme', 'The same roles as the light theme: the lilac of keywords gives way to the product blue, strings turn warm.', cells, 'dark', height=900)

# ---------- block 2: problems in the code, their message and their actions ----------
SPARK = ic('spark')
def tip(line, col, msg, hint='Ctrl+. for actions'):
    return f'<div class="pp-tip" role="tooltip" style="{at(line, col)}"><p class="pp-tip__m">{msg}</p><p class="pp-tip__h">{hint}</p></div>'

def actions(line, col, msg, change=None, assistant=True):
    items = []
    if change: items.append(f'<button class="tn-menu__item" role="menuitem">Change to <code>{change}</code></button>')
    if assistant: items.append(f'<button class="tn-menu__item" role="menuitem">{SPARK} Fix with the Assistant</button>')
    return f'<div class="tn-menu pp-act" role="menu" aria-label="Actions for this problem" style="{at(line, col)}"><p class="pp-act__m">{msg}</p><div class="tn-menu__sep"></div>{"".join(items)}</div>'

PROBLEM = lambda n: f'<span class="an-ce__st pp-st--bad" role="status">{n} problem{"s" if n > 1 else ""}</span>'
SQL_BAD = list(SQL); SQL_BAD[13] = SQL_BAD[13].replace('e.service_line =', 'e.service_lime =')
SQL_COL = SQL_BAD[13].index('service_lime')
SQL_INFO = 'reads <a href="#">v_pending_at_discharge</a> and 3 more · writes <code>pending_tests</code>'
QUERY_NAV = ('Why pending tests at discharge matter', 'Summary measures')

def b_problem(pop, title):
    code = ce('sql', 'SQL', SQL_INFO, SQL_BAD, state='edited', status=PROBLEM(1) + EDITED, buttons=COPY + FORMAT + RUN, marks={14}, squiggle={14: 'service_lime'}, pop=pop)
    stale = f'<p class="an-stale">{ic("warn")} The table below is from the last run. Run block to see your change.</p>'
    detail = ed_panel('2 · Query', 'Pending tests in the period', code + stale + g('b_query')(), block_actions(0, code=True), nav=QUERY_NAV, flat_cls=' an-dim', stacked=True, status='Unsaved changes')
    items = ed_items({'query': ('edited', 'Edited by you · not run yet')})
    return page(title, editor(an_head(), 'query', detail, items), height=1180)

def b_problem_hover(): return b_problem(tip(14, SQL_COL, 'no such column: e.service_lime'), 'Code editor · a problem, on hover')
def b_problem_actions(): return b_problem(actions(14, SQL_COL, 'no such column: e.service_lime', change='service_line'), 'Code editor · a problem, its actions')

def b_problem_python():
    bad_name = list(PY); bad_name[3] = 'pending = ctx.read("pending_test")'
    bad_syn = PY[:10] + ['if len(pending) == 0', '    late = pending', ''] + PY[10:]
    info = 'reads <a href="#">pending_tests</a> (block 2) and the view <a href="#">encounters</a> · writes <code>summary</code>'
    cells = [
        cell('A name that does not exist', ce('python', 'Python', info, bad_name, state='edited', status=PROBLEM(1) + EDITED, buttons=COPY + FORMAT + RUN, marks={4}, squiggle={4: '"pending_test"'},
                                              pop=actions(4, bad_name[3].index('"pending_test"'), 'pending_test is not an output or a view', change='"pending_tests"'))),
        cell('A syntax error', ce('python', 'Python', info, bad_syn, state='edited', status=PROBLEM(1) + EDITED, buttons=COPY + FORMAT + RUN, marks={11}, squiggle={11: '0'},
                                  pop=actions(11, len(bad_syn[10]) - 1, 'Expected `:`, found newline'))),
    ]
    return sheet('Code editor · problems in Python', 'Problems in the code', 'The same marks, message and actions in every language. A syntax error has no replacement to offer, so the Assistant is the action.', cells, height=900)

# ---------- block 3: autocomplete, only of what exists ----------
def ac(line, col, groups, selected=0):
    """groups: [(label, [(name, meta)])]; the list opens under the caret."""
    out, i = [], 0
    for label, items in groups:
        if label: out.append(f'<p class="tn-menu__label">{label}</p>')
        for name, meta in items:
            out.append(f'<button class="tn-menu__item" role="option" aria-selected="{"true" if i == selected else "false"}">{name}<span class="tn-menu__meta">{meta}</span></button>')
            i += 1
    return f'<div class="tn-menu pp-ac" role="listbox" aria-label="Suggestions" style="{at(line, col)}">{"".join(out)}</div>'

def ac_none(line, col, text):
    return f'<div class="tn-menu pp-ac" role="status" style="{at(line, col)}"><p class="pp-ac__none">{text}</p></div>'

VIEW_ITEMS = [(v, 'view') for v, _ in g('VIEWS')]
COL_ITEMS = [(n, t) for n, t, _ in g('COLS')[:6]]

def b_complete():
    typing = SQL[:7] + ['from ']
    code = ce('sql', 'SQL', SQL_INFO, typing, state='edited', status=EDITED, buttons=COPY + FORMAT + RUN, cur=8, pop=ac(8, len('from '), [('Views', VIEW_ITEMS)]))
    stale = f'<p class="an-stale">{ic("warn")} The table below is from the last run. Run block to see your change.</p>'
    detail = ed_panel('2 · Query', 'Pending tests in the period', code + stale + g('b_query')(), block_actions(0, code=True), nav=QUERY_NAV, flat_cls=' an-dim', stacked=True, status='Unsaved changes')
    items = ed_items({'query': ('edited', 'Edited by you · not run yet')})
    return page('Code editor · suggestions of views', editor(an_head(), 'query', detail, items), height=1040)

def b_complete_more():
    sql_cols = SQL[:11] + ['where p.']
    py = PY[:3] + ['pending = ctx.read("']
    js = JSON_SPEC[:5] + ['  "data": { "datasetId": "']
    info_py = 'reads the view <a href="#">encounters</a> · writes <code>summary</code>'
    cells = [
        cell('SQL: the columns of a view', ce('sql', 'SQL', SQL_INFO, sql_cols, state='edited', status=EDITED, buttons=COPY + FORMAT + RUN, cur=12, pop=ac(12, len('where p.'), [('Columns of v_pending_at_discharge', COL_ITEMS)]))),
        cell('Python: outputs of earlier blocks, then views', ce('python', 'Python', info_py, py, state='edited', status=EDITED, buttons=COPY + FORMAT + RUN, cur=4,
             pop=ac(4, len(py[3]), [('Outputs of earlier blocks', [('pending_tests', 'table · block 2')]), ('Views', VIEW_ITEMS[:3])]))),
        cell('A chart: the tables of earlier blocks', ce('json', 'JSON', 'chart of <code>trend</code>', js, state='edited', status=EDITED, buttons=COPY + FORMAT + RUN, cur=6,
             pop=ac(6, len(js[5]), [('Tables of earlier blocks', [('pending_tests', 'block 2'), ('by_service_line', 'block 4'), ('trend', 'block 5')])], selected=2))),
        cell('The views cannot be listed', ce('sql', 'SQL', SQL_INFO, SQL[:7] + ['from '], state='edited', status=EDITED, buttons=COPY + FORMAT + RUN, cur=8, pop=ac_none(8, len('from '), 'Views are not available right now'))),
    ]
    return sheet('Code editor · suggestions in every language', 'Suggestions', 'Only what exists: the views of the Organization with their columns, and the outputs of earlier blocks that ran.', cells, height=1000)

# ---------- block 4: editing help ----------
def b_help():
    br = PY[:9]
    quotes = PY[:3] + ['pending = ctx.read("")']
    cells = [
        cell('The matching bracket', ce('python', 'Python', 'reads <a href="#">pending_tests</a> (block 2)', br, cur=9, deco={9: [('[', 'pp-br', 'first'), (']', 'pp-br', 'last')]})),
        cell('A folded section', ce('json', 'JSON', 'chart of <code>trend</code>', JSON_SPEC, fold={11: (16, ']')}, foldable={1, 8})),
        cell('Brackets and quotes close themselves', ce('python', 'Python', 'reads <a href="#">pending_tests</a> (block 2)', quotes, state='edited', status=EDITED, buttons=COPY + FORMAT + RUN,
             deco={4: [('""', 'pp-br', 'last')]})),
    ]
    return sheet('Code editor · editing help', 'Editing help', 'The bracket that matches, sections that fold, brackets and quotes that close themselves, Enter that keeps the indentation.', cells, height=900)

files, boards, notes = {}, {}, {}
def bd(x, y, title, h): return {'x': x, 'y': y, 'w': 1440, 'h': h, 'title': title, 'expand': 'fill'}
ROW_Y = 0
def row(key, title, items):
    """items: [(file, html, frame title, height)]; one row of frames with its title note above."""
    global ROW_Y
    for i, (name, html, t, h) in enumerate(items):
        files[name] = html
        boards[name] = bd(i * 1520, ROW_Y, t, h)
    notes[key] = {'x': 0, 'y': ROW_Y - 300, 'text': title, 'kind': 'title1', 'maxW': len(items) * 1520 - 80}
    ROW_Y += max(h for *_, h in items) + 420

if '1' in BLOCKS_ON:
    row('t1', 'Format: a button in the bar of the editor and Shift+Alt+F', [
        ('Main.dc.html', b_format(), 'F1 · A chart block, code open: the spec the Assistant wrote arrives laid out. The bar: language, reads, Copy, Format', 1260),
        ('Format-States.dc.html', b_format_states(), 'F2 · Format: while it formats; formatted and changed; a syntax error stops it; the service did not answer', 900),
    ])
    row('t2', 'Syntax colours: one palette for the editor and for read-only code (option B, chosen 2026-11-10)', [
        ('Palette.dc.html', b_palette(), 'C1 · Light: blue keywords and literals, warm strings, green numbers, teal parameters, JSON keys and types', 1120),
        ('Palette-Dark.dc.html', b_palette_dark(), 'C2 · Dark, today beside proposed: keywords in the product blue instead of lilac, warm strings', 900),
    ])

if '2' in BLOCKS_ON:
    row('t3', 'Problems in the code: marked where they are, the message on hover, actions on Ctrl+. or right click', [
        ('Problem-Hover.dc.html', b_problem_hover(), 'E1 · A column that does not exist: underlined, a mark by the line number, "1 problem" in the bar; the message on hover', 1180),
        ('Problem-Actions.dc.html', b_problem_actions(), 'E2 · Ctrl+. or right click on the problem: the message, the closest name that exists, Fix with the Assistant', 1180),
        ('Problem-Python.dc.html', b_problem_python(), 'E3 · Python: a name that is not an output or a view, and a syntax error whose only action is the Assistant', 900),
    ])

if '3' in BLOCKS_ON:
    row('t4', 'Suggestions while typing and on Ctrl+Space: only resources that exist', [
        ('Complete.dc.html', b_complete(), 'A1 · After "from": the views of the Organization, the first one selected; Enter or Tab writes it, Esc closes the list', 1040),
        ('Complete-More.dc.html', b_complete_more(), 'A2 · Columns of a view; outputs and views in ctx.read; tables in a chart; the state when views cannot be listed', 1000),
    ])

if '4' in BLOCKS_ON:
    row('t5', 'Editing help: matching brackets, folding, closing brackets and quotes', [
        ('Help.dc.html', b_help(), 'H1 · The matching bracket highlighted; a section folded from the control by the line number; quotes that close themselves', 900),
    ])

files = {k: finish(v) for k, v in files.items()}
os.makedirs(OUT, exist_ok=True)
for n, s in files.items():
    open(os.path.join(OUT, n), 'w', encoding='utf-8').write(s)

now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
cj = {'v': 3, 'createdOnFiles': {'v': 1, 'at': now}, 'title': 'Analysis · proposal 2026-11-10 · code editor', 'launch': {'view': 'canvas'}, 'pages': [],
      'boards': boards, 'order': list(boards), 'notes': notes, 'attachments': {},
      'designSystems': [{'artifact': 'https://claude.ai/artifact/19o4VfMviVLUmAhnMyovqj', 'copiedAt': now, 'namespace': 'titration', 'title': 'Titration Design System', 'version': '1791485698-1fc9'}]}
json.dump(cj, open(os.path.join(OUT, 'canvas.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

ds = os.path.join(OUT, 'ds', 'titration')
os.makedirs(os.path.join(ds, 'components'), exist_ok=True)
for rel in ['tokens.css', 'tokens.json', 'components/bundle.css']:
    shutil.copy(os.path.join(HERE, 'design-system', rel), os.path.join(ds, rel))
shutil.copytree(os.path.join(HERE, 'design-system', 'fonts'), os.path.join(ds, 'fonts'), dirs_exist_ok=True)
print('written', list(files))
