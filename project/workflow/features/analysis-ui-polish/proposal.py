# Proposal canvas "Analysis · proposal 2026-11-05 · polish": the five polish issues (#41 block head, #33 Working copy
# row, #35 Restore and Deprecate boxes, #53 chart scale, #34 History count) drawn with the real Analysis generator so
# every part is the product's own markup and stylesheet. Usage: python -I proposal.py <analysis-scratch-root> <out-root>
import os, re, sys, json, shutil, datetime
HERE = '/home/andres/Helios/titration/docs/design/mockups'
AN_ROOT, OUT_ROOT = sys.argv[1], sys.argv[2]
OUT = os.path.join(OUT_ROOT, 'project')

_src = open(os.path.join(HERE, 'analysis', 'build_analysis.py'), encoding='utf-8').read()
_src = _src[:_src.rindex('\nfiles = {')]
AN = {'__name__': 'build_analysis', '__file__': os.path.join(HERE, 'analysis', 'build_analysis.py')}
sys.argv = [sys.argv[0], AN_ROOT]
exec(compile(_src, 'build_analysis.py', 'exec'), AN)
g = lambda n: AN[n]

ic, page, editor, an_head, an_bar, an_bar2, ed_items, pane, sidebar = (g(n) for n in ['ic', 'page', 'editor', 'an_head', 'an_bar', 'an_bar2', 'ed_items', 'pane', 'sidebar'])
code_editor, b_chart, chats, b_why, b_top, outline, b_history, b_publish = (g(n) for n in ['code_editor', 'b_chart', 'chats', 'b_why', 'b_top', 'outline', 'b_history', 'b_publish'])
CHART_EDIT = g('CHART_EDIT')

# ---------- styles of the proposal, injected into every page (the loaded generator's CSS is a copy) ----------
PP_CSS = """
.pp-head{display:flex;flex-direction:column;gap:6px;margin-bottom:18px}
.pp-head__row{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:30px}
.pp-head__meta{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.pp-head__meta .an-label{margin:0}
.pp-head__st{font-size:12px;font-weight:600;color:var(--warn)}
.pp-head .an-detail__t{margin:0}
.pp-head .an-actions{flex-wrap:nowrap;white-space:nowrap}
.icon-button[aria-pressed="true"]{background:var(--accent-soft);color:var(--accent-text)}
.pp-menu{position:relative;display:inline-flex}
.pp-menu .tn-menu{position:absolute;right:0;top:calc(100% + 6px);z-index:5;width:236px}
.pp-menu .tn-menu__item--danger{color:var(--danger)}
.pp-menu .tn-menu__item--danger > .icon{color:var(--danger)}
.pp-box{max-width:520px;margin:0 0 24px;padding:16px 18px;border:1px solid var(--surface-border);border-radius:var(--radius-input);background:var(--surface-top)}
.pp-box--danger{border-color:var(--danger)}
.pp-box__t{margin:0 0 4px;font-size:14px;font-weight:600;color:var(--text-strong)}
.pp-box__m{margin:0 0 14px;font-size:13px;line-height:19px;color:var(--muted)}
.pp-box__a{display:flex;justify-content:flex-end;gap:8px}
.pp-box--danger .btn--primary{background:var(--danger);border-color:var(--danger)}
"""

def finish(html):
    html = html.replace('</style>', PP_CSS + '</style>', 1)
    return re.sub(r'<img class="brand__logo" src="[^"]*" alt="">', '<span class="brand__logo" style="display:inline-block;border-radius:50%;background:var(--accent)"></span>', html)

# ---------- the block head, as proposed: one line for kind, status and badges with the actions, the title below ----------
def ed_panel2(label, title, inner, actions, status='', badge='', nav=None, foot='', flat_cls=''):
    st = f'<span class="pp-head__st">{status}</span>' if status else ''
    bd = f'<span class="tag tag--warn">{badge}</span>' if badge else ''
    prev_a = f'<a href="#">{ic("chev", "transform:rotate(180deg)")} {nav[0]}</a>' if nav and nav[0] else '<span></span>'
    next_a = f'<a href="#">{nav[1]} {ic("chev")}</a>' if nav and nav[1] else '<span></span>'
    navh = f'<div class="an-ednav">{prev_a}{next_a}</div>' if nav else ''
    return f'''        <div class="an-detail an-edd">
          <div class="pp-head">
            <div class="pp-head__row">
              <div class="pp-head__meta"><p class="an-label">{label}</p>{st}{bd}</div>
              <div class="an-actions">{actions}</div>
            </div>
            <h2 class="an-detail__t">{title}</h2>
          </div>
          <div class="an-flat{flat_cls}">
{inner}
          </div>{foot}
          {navh}
        </div>'''

REMOVE = f'<button class="icon-button" aria-pressed="true" aria-label="Remove from document" title="Remove from document">{ic("doc")}</button>'
ASK_ADD = f'<button class="btn">{ic("spark")} Ask to add</button>'
MORE = f'<button class="icon-button" aria-label="Block actions" aria-haspopup="menu">{ic("more")}</button>'
CODE_ON = f'<button class="btn btn--current">{ic("code")} Code</button>'
RUN = f'<button class="btn">{ic("play")} Run block</button>'

def more_menu(commentary=False):
    items = [f'<button class="tn-menu__item" role="menuitem">{ic("plus")} Add block after<span class="tn-menu__meta">{ic("chev")}</span></button>',
             f'<button class="tn-menu__item" role="menuitem">{ic("chev", "transform:rotate(-90deg)")} Move up</button>',
             f'<button class="tn-menu__item" role="menuitem">{ic("chev", "transform:rotate(90deg)")} Move down</button>',
             '<div class="tn-menu__sep"></div>',
             f'<button class="tn-menu__item tn-menu__item--danger" role="menuitem">{ic("x")} Delete block</button>']
    return f'<span class="pp-menu">{MORE.replace("aria-haspopup=\"menu\"", "aria-haspopup=\"menu\" aria-expanded=\"true\"")}<div class="tn-menu" role="menu" aria-label="Block actions">{"".join(items)}</div></span>'

# ---------- the chart drawn at the page's scale: one CSS pixel per unit, labels at the body's size ----------
Y = [134, 122, 113, 107, 98, 104, 92, 83, 125, 89, 74, 62, 53]
def chart_wide(w):
    left, right = 40, w - 20
    step = (right - left) / 12
    pts = ' '.join(f'{left + i * step:.1f},{y}' for i, y in enumerate(Y))
    lx = left + 12 * step
    ticks = ''.join(f'<text x="{left + i * step:.1f}" y="190" text-anchor="middle">W{i + 1}</text>' for i in (0, 4, 8, 12))
    return f'''<svg viewBox="0 0 {w} 200" width="{w}" height="200" role="img" aria-label="Line chart of the pending rate over Q3 2026" style="display:block;max-width:100%">
              <g style="stroke:var(--grid-line);stroke-width:1"><line x1="{left}" y1="170" x2="{right}" y2="170"/><line x1="{left}" y1="110" x2="{right}" y2="110"/><line x1="{left}" y1="50" x2="{right}" y2="50"/></g>
              <g style="fill:var(--muted);font-size:10px;font-family:var(--font-sans)"><text x="32" y="173" text-anchor="end">16%</text><text x="32" y="113" text-anchor="end">18%</text><text x="32" y="53" text-anchor="end">20%</text>{ticks}</g>
              <line x1="{left}" y1="92" x2="{right}" y2="92" style="stroke:var(--series-6);stroke-width:1.5;stroke-dasharray:5 4"/>
              <polyline points="{pts}" style="fill:none;stroke:var(--series-1);stroke-width:2;stroke-linecap:round;stroke-linejoin:round"/>
              <circle cx="{lx:.1f}" cy="53" r="3.5" style="fill:var(--series-1)"/><text x="{lx - 4:.1f}" y="44" text-anchor="end" style="fill:var(--text-strong);font-size:11px;font-weight:600;font-family:var(--font-sans)">19.9%</text>
            </svg>'''

# ---------- row 1: the block head (issue #41) ----------
CHART_NAV = ('Hours to result and the never-resulted tail', 'Top 20 tests by pending volume')

def b_head_a():
    code = code_editor('JavaScript', 'chart of <code>trend</code>', CHART_EDIT, 'edited')
    stale = f'<p class="an-stale">{ic("warn")} The chart below is from the last run. Run block to see your change.</p>'
    actions = f'{REMOVE}{chats(2)}{ASK_ADD}{CODE_ON}{RUN}{MORE}'
    detail = ed_panel2('6 · Chart', 'Weekly pending rate', code + stale + b_chart(svg=chart_wide(900)), actions, status='Unsaved changes', nav=CHART_NAV, flat_cls=' an-dim')
    items = ed_items({'chart': ('edited', 'Edited by you · not run yet')})
    return page('Block head · option A', editor(an_head(), 'chart', detail, items), height=1080)

def b_head_a_clinical():
    body = '''          <div class="tn-block__body an-prose an-draft">
            <p>A test is pending at discharge when it was ordered during the stay and has no final result at the moment the patient leaves. Northgate Health counts each discharge once, however many tests are pending, and reports both the share of discharges affected and the number of tests.</p>
            <p>Pending results are a recognised safety exposure: an actionable result that arrives after discharge needs a named owner within 48 hours, as the discharge checklist policy requires.</p>
          </div>'''
    foot = f'''
          <div class="an-clin an-clin--flat"><span><span class="an-agent">{ic('spark')} Drafted by the assistant</span> · changes requested by Dr. Andrew Fletcher · 2026-10-08 · “Name the policy and who owns the result.”</span></div>'''
    actions = f'{REMOVE}{ASK_ADD}{more_menu(commentary=True)}'
    detail = ed_panel2('1 · Commentary', 'Why pending tests at discharge matter', body, actions, status='Unsaved changes', badge='Clinical draft · changes requested', nav=('', 'Pending tests in the period'), foot=foot)
    items = ed_items({'why': ('clinical', 'Clinical draft · changes requested')})
    tag = '<span class="tag tag--warn" style="margin-left:0">1 clinical draft</span>'
    return page('Block head · option A · the menu open', editor(an_head('draft', extra_tag=tag), 'why', detail, items), height=1000)

def b_head_b():
    code = code_editor('JavaScript', 'chart of <code>trend</code>', CHART_EDIT, 'edited')
    stale = f'<p class="an-stale">{ic("warn")} The chart below is from the last run. Run block to see your change.</p>'
    actions = f'{chats(2)}{CODE_ON}{RUN}{MORE}'
    detail = ed_panel2('6 · Chart', 'Weekly pending rate', code + stale + b_chart(svg=chart_wide(900)), actions, status='Unsaved changes', nav=CHART_NAV, flat_cls=' an-dim')
    items = ed_items({'chart': ('edited', 'Edited by you · not run yet')})
    return page('Block head · option B', editor(an_head(), 'chart', detail, items), height=1080)

# ---------- row 2: History and Publish (issues #33, #35) ----------
def box(title, body, confirm, danger=False):
    cls = ' pp-box--danger' if danger else ''
    return f'''          <div class="pp-box{cls}" role="group" aria-label="{title}">
            <p class="pp-box__t">{title}</p>
            <p class="pp-box__m">{body}</p>
            <div class="pp-box__a"><button class="btn">Cancel</button><button class="btn btn--primary">{confirm}</button></div>
          </div>
'''

def b_history_restore():
    html = b_history()
    html = html.replace('<button class="btn">Open read-only</button><button class="btn">Restore</button>', '')
    html = html.replace('<div class="an-flat">\n          <p class="an-detail__m"', '<div class="an-flat">\n' + box('Restore version 1.3.0?', 'A new version 1.3.1 will be saved with its content. Unsaved changes on this page will be lost.', 'Restore') + '          <p class="an-detail__m"', 1)
    assert 'pp-box' in html
    return html.replace('<title>History</title>', '<title>History · Restore confirmed in place</title>')

def b_publish_deprecate():
    html = b_publish()
    html = html.replace('Deprecate this analysis</a></div>', 'Deprecate this analysis</a></div>\n' + box('Deprecate this analysis?', 'Scheduled runs stop and every view shows the notice. Reports that cite its versions keep working.', 'Deprecate', danger=True).replace('class="pp-box pp-box--danger"', 'class="pp-box pp-box--danger" style="margin:28px 0 0"'), 1)
    assert 'pp-box' in html
    return html.replace('<title>Validate and publish</title>', '<title>Publish · Deprecate confirmed in place</title>')

# ---------- row 3: the Document (issue #53) ----------
def b_document_chart():
    secs = []
    for n, build, c in [('Why pending tests at discharge matter', b_why, 0), ('Weekly pending rate', lambda: b_chart(svg=chart_wide(1000)), 2), ('Top 20 tests by pending volume', b_top, 0)]:
        ch = f'<span class="an-agent" style="font-size:11px">{ic("spark")} {c}</span>' if c else ''
        secs.append(f'''        <section class="an-docsec">
          <h2 class="an-doch">{n}{ch}<a class="an-docedit" href="#">Edit</a></h2>
          <div class="an-flat">
{build()}
          </div>
        </section>''')
    main = '\n'.join([an_head(), an_bar2(1), f'''      <div class="an-docgrid an-docgrid--left">
{outline().replace('class="an-outline"', 'class="an-outline an-outline--left"')}
      <article class="an-paper">
        <p class="an-docby">Tests Pending at Discharge · v1.3.0 · run run_01JA7Q… · data as of 2026-10-06 04:12</p>
{chr(10).join(secs)}
      </article>
      </div>'''])
    return page('Document · the chart at the page’s scale', '\n'.join([sidebar(rail=True), pane(main)]), height=1500)

files = {
 'Main.dc.html': b_head_a(),
 'Head-A-Clinical.dc.html': b_head_a_clinical(),
 'Head-B.dc.html': b_head_b(),
 'History-Restore.dc.html': b_history_restore(),
 'Publish-Deprecate.dc.html': b_publish_deprecate(),
 'Document-Chart.dc.html': b_document_chart(),
}
files = {k: finish(v) for k, v in files.items()}

os.makedirs(OUT, exist_ok=True)
for n, s in files.items():
    open(os.path.join(OUT, n), 'w', encoding='utf-8').write(s)

now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def bd(x, y, title, h): return {'x': x, 'y': y, 'w': 1440, 'h': h, 'title': title, 'expand': 'fill'}
boards = {
 'Main.dc.html': bd(0, 0, 'H1 · Option A: kind, status and badges on one line with the actions; the title below at full width. Visible: in the Document (icon), ✦ 2, Ask to add, Code, Run block, ⋯. The chart draws at the page’s scale', 1080),
 'Head-A-Clinical.dc.html': bd(1520, 0, 'H2 · Option A on the case of issue #41: Unsaved changes and Clinical draft · changes requested fit on the first line; the ⋯ menu holds Add block after, Move up, Move down, Delete block', 1000),
 'Head-B.dc.html': bd(3040, 0, 'H3 · Option B: only Code, Run block and ⋯ as the brief draws; in the Document and Ask to add go under ⋯ too', 1080),
 'History-Restore.dc.html': bd(0, 1500, 'R1 · History: the Working copy row keeps its lead and its label on one line (#33); Restore confirmed in a compact box at the top of the detail, text and buttons together, the head actions hidden while it is open (#35)', 900),
 'Publish-Deprecate.dc.html': bd(1520, 1500, 'R2 · Publish: Deprecate confirmed in the same box under the Publish line, danger tone (#35)', 1080),
 'Document-Chart.dc.html': bd(0, 3000, 'D1 · Document: the chart fills the reading column at one CSS pixel per unit, so axis and point labels stay at 10–11 px like the rest of the page (#53)', 1500),
}
notes = {
 't1': {'x': 0, 'y': -300, 'text': 'Editor block head (issue #41): what stays visible, what goes under ⋯', 'kind': 'title1', 'maxW': 4480},
 't2': {'x': 0, 'y': 1200, 'text': 'History and Publish (issues #33, #35): the Working copy row and the confirmation box in place', 'kind': 'title1', 'maxW': 2960},
 't3': {'x': 0, 'y': 2700, 'text': 'Document (issue #53): the chart at the page’s scale', 'kind': 'title1', 'maxW': 1440},
}
cj = {'v': 3, 'createdOnFiles': {'v': 1, 'at': now}, 'title': 'Analysis · proposal 2026-11-05 · polish', 'launch': {'view': 'canvas'}, 'pages': [],
      'boards': boards, 'order': list(boards), 'notes': notes, 'attachments': {},
      'designSystems': [{'artifact': 'https://claude.ai/artifact/19o4VfMviVLUmAhnMyovqj', 'copiedAt': now, 'namespace': 'titration', 'title': 'Titration Design System', 'version': '1791485698-1fc9'}]}
json.dump(cj, open(os.path.join(OUT, 'canvas.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

ds = os.path.join(OUT, 'ds', 'titration')
os.makedirs(os.path.join(ds, 'components'), exist_ok=True)
for rel in ['tokens.css', 'tokens.json', 'components/bundle.css']:
    shutil.copy(os.path.join(HERE, 'design-system', rel), os.path.join(ds, rel))
shutil.copytree(os.path.join(HERE, 'design-system', 'fonts'), os.path.join(ds, 'fonts'), dirs_exist_ok=True)
print('written', list(files))
