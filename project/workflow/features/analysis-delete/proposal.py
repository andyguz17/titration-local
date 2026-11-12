# Proposal canvas "Analysis · proposal 2026-11-10 · delete" (issue #167): Delete in the library row menu, its disabled
# reasons, and the confirmation box in place, drawn with the real Analysis generator so every part is the product's
# own markup and stylesheet. Usage: python3 -I proposal.py <analysis-scratch-root> <out-root>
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
ic, page, pane, sidebar, seg, L, lib_head, pocket_list = (g(n) for n in ['ic', 'page', 'pane', 'sidebar', 'seg', 'L', 'lib_head', 'pocket_list'])

# ---------- styles of the proposal, injected into every page (the loaded generator's CSS is a copy) ----------
PP_CSS = """
.pp-lib .table-wrap{overflow:visible}
.pp-lib th.pp-act,.pp-lib td.pp-act{width:44px;padding-right:0;text-align:right}
.pp-menu{position:relative;display:inline-flex}
.pp-menu .tn-menu{position:absolute;right:0;top:calc(100% + 6px);z-index:5;width:252px;text-align:left;white-space:normal}
.pp-menu .tn-menu__item--danger,.pp-menu .tn-menu__item--danger > .icon{color:var(--danger)}
.pp-menu .pp-off,.pp-menu .pp-off > .icon{color:var(--muted);opacity:.6;cursor:not-allowed}
.pp-menu .pp-off:hover{background:none}
.pp-menu .tn-menu__note{padding:0 10px 8px 36px;font-size:12px;line-height:17px}
.pp-box{max-width:560px;margin:0 0 24px;padding:16px 18px;border:1px solid var(--danger);border-radius:var(--radius-input);background:var(--surface-top);white-space:normal}
.pp-box__t{margin:0 0 4px;font-size:14px;font-weight:600;color:var(--text-strong)}
.pp-box__m{margin:0 0 14px;font-size:13px;line-height:19px;color:var(--muted)}
.pp-box__a{display:flex;justify-content:flex-end;align-items:center;gap:8px}
.pp-box .btn--primary{background:var(--danger);border-color:var(--danger)}
.pp-box__l{margin:0 0 6px;font-size:11px;font-weight:600;letter-spacing:.6px;text-transform:uppercase;color:var(--muted)}
.pp-used{list-style:none;margin:0 0 14px;padding:0;border-top:1px solid var(--surface-border)}
.pp-used li{display:flex;justify-content:space-between;gap:16px;padding:8px 0;border-bottom:1px solid var(--surface-border);font-size:13px}
.pp-used li span{color:var(--muted);font-size:12px}
.pp-err{display:flex;align-items:center;gap:8px;margin:0 auto 0 0;font-size:13px;color:var(--danger)}
.pp-err > .icon{color:var(--danger)}
.pp-lib tr.pp-in > td{padding:4px 0 0;border-bottom:1px solid var(--surface-border)}
.pp-lib tr.pp-in .pp-box{margin:0 0 16px}
"""

def finish(html):
    assert '</style>' in html
    html = html.replace('</style>', PP_CSS + '</style>', 1)
    return re.sub(r'<img class="brand__logo" src="[^"]*" alt="">', '<span class="brand__logo" style="display:inline-block;border-radius:50%;background:var(--accent)"></span>', html)

# ---------- sample data: the folders of the canvas, with the three lifecycle states of pending row 107 ----------
DRAFTED = f'<span class="an-agent">{ic("spark")} Drafted by the assistant</span> · '
PENDING = [  # key, name, sub, status, owner, updated
 ('tpad', 'Tests Pending at Discharge', 'Which discharges leave with tests still pending', L('published', 'Published'), 'Maya Okafor', '2 h ago'),
 ('river', 'Pending Tests · Riverside', 'The same question for Riverside Community Hospital only', L('published', 'Published'), 'Daniel Reyes', '1 week ago'),
 ('sendout', 'Send-out Results After Discharge', 'Send-out tests that come back after the patient left, by reference lab', L('draft', 'Draft'), 'Maya Okafor', '4 days ago'),
 ('weekday', 'Pending by Weekday', 'Does the pending rate change with the day of discharge', L('draft', 'Draft'), 'Daniel Reyes', 'Yesterday'),
 ('ed', 'ED Prolonged TAT Orders', DRAFTED + 'orders from the ED with long turnaround', L('draft', 'Draft'), 'Maya Okafor', '1 day ago'),
]
UTIL = [
 ('bench', 'Physician Benchmarking', 'Pending and repeat rates by ordering provider', L('draft', 'Draft'), 'Daniel Reyes', 'Yesterday'),
 ('mix', 'Test Category Mix', 'Share of orders by test category and service line', L('deprecated', 'Deprecated'), 'Maya Okafor', '5 weeks ago'),
]

MORE = '<button class="icon-button" aria-label="Actions for {n}" aria-haspopup="menu"{x}>' + ic('more') + '</button>'
def row_menu(name, delete):
    """delete: 'on' or the reason it is not available."""
    move = f'<button class="tn-menu__item" role="menuitem">{ic("folder")} Move to…<span class="tn-menu__meta">{ic("chev")}</span></button>'
    if delete == 'on':
        d = f'<button class="tn-menu__item tn-menu__item--danger" role="menuitem">{ic("x")} Delete</button>'
    else:
        d = f'<button class="tn-menu__item pp-off" role="menuitem" aria-disabled="true">{ic("x")} Delete</button><p class="tn-menu__note">{delete}</p>'
    return (f'<span class="pp-menu">{MORE.format(n=name, x=" aria-expanded=\"true\"")}'
            f'<div class="tn-menu" role="menu" aria-label="Actions for {name}">{move}<div class="tn-menu__sep"></div>{d}</div></span>')

def box(name, counts, used=None, error=''):
    u = ''
    if used:
        lis = ''.join(f'<li><a href="#">{t}</a><span>{k}</span></li>' for t, k in used)
        u = f'''            <p class="pp-box__l">Used by</p>
            <ul class="pp-used">{lis}</ul>
            <p class="pp-box__m">They will say that their source was deleted.</p>
'''
    e = f'<p class="pp-err" role="alert">{ic("warn")} {error}</p>' if error else ''
    return f'''          <div class="pp-box" role="group" aria-label="Delete {name}?">
            <p class="pp-box__t">Delete “{name}”?</p>
            <p class="pp-box__m">{counts} This cannot be undone.</p>
{u}            <div class="pp-box__a">{e}<button class="btn">Cancel</button><button class="btn btn--primary">Delete</button></div>
          </div>
'''

def table(items, menu=None, inrow=None):
    """menu: (key, delete state) opens that row's menu; inrow: (key, box html) draws the box under that row."""
    trs = []
    for k, n, s, st, who, upd in items:
        act = row_menu(n, menu[1]) if menu and menu[0] == k else ('' if inrow and inrow[0] == k else MORE.format(n=n, x=''))
        trs.append(f'            <tr><td>{n}<span class="data-table__sub">{s}</span></td><td>{st}</td><td>{who}</td><td>{upd}</td><td class="pp-act">{act}</td></tr>')
        if inrow and inrow[0] == k:
            trs.append(f'            <tr class="pp-in"><td colspan="5">\n{inrow[1]}            </td></tr>')
    n = len(items)
    return f'''          <div class="table-wrap">
            <table class="data-table an-lib">
              <thead><tr><th>Analysis</th><th>Status</th><th>Owner</th><th>Updated</th><th class="pp-act"><span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)">Actions</span></th></tr></thead>
              <tbody>
{chr(10).join(trs)}
              </tbody>
            </table>
          </div>
          <div class="an-foot"><span>{n} analyses in this folder</span><span>Version and the data cut of the last run are in each analysis</span></div>'''

def library(title, folder='pending', menu=None, top='', inrow=None):
    items, name, counts = (PENDING, 'Pending at discharge', [('All', '5'), ('Draft', '3'), ('Published', '2'), ('Deprecated', '')]) if folder == 'pending' \
        else (UTIL, 'Utilization', [('All', '2'), ('Draft', '1'), ('Published', ''), ('Deprecated', '1')])
    open_box = bool(top)
    actions = '' if open_box else f'<div class="an-actions"><button class="btn">Rename</button><button class="btn">{ic("spark")} Ask about this folder</button></div>'
    detail = f'''        <div class="an-detail an-edd">
          <div class="an-edhead">
            <div><p class="an-label" style="margin:0 0 4px">Folder</p><h2 class="an-detail__t">{name}</h2>
              <p class="an-detail__m" style="margin-bottom:0">{len(items)} analyses · kept by Maya Okafor</p></div>
            {actions}
          </div>
{top}          <div class="an-tools">
            {seg(counts, 0, 'Status')}
            <label class="an-search">{ic('search')}<input type="text" placeholder="Search this folder" aria-label="Search this folder"></label>
          </div>
{table(items, menu, inrow)}
        </div>'''
    main = '\n'.join([lib_head(), '      <div class="an-new an-ed v2-lib pp-lib">', pocket_list(folder), detail, '      </div>'])
    return page(title, '\n'.join([sidebar(), pane(main)]), height=1000)

ED_COUNTS = '1 version, 6 runs and 2 documents are deleted with it.'
MIX_COUNTS = '4 versions, 38 runs and 1 document are deleted with it.'
USED = [('Laboratory Stewardship: Q3 2026 Executive Briefing', 'Report'), ('Discharge pending-results reminder', 'Hook')]

files = {
 'Main.dc.html': library('Row menu · Delete on your own draft', menu=('ed', 'on')),
 'Menu-Published.dc.html': library('Row menu · a published analysis', menu=('tpad', 'Deprecate it first.')),
 'Menu-Not-Owner.dc.html': library('Row menu · a draft of someone else', menu=('weekday', 'Only Daniel Reyes can delete this draft.')),
 'Menu-Deprecated.dc.html': library('Row menu · a deprecated analysis', folder='util', menu=('mix', 'on')),
 'Box-In-Row.dc.html': library('Delete · confirmed under the row', inrow=('ed', box('ED Prolonged TAT Orders', ED_COUNTS))),
 'Box-Run.dc.html': library('Delete · a run is in progress', inrow=('ed', box('ED Prolonged TAT Orders', ED_COUNTS, error='A run is in progress. Try again when it finishes.'))),
 'Box-Used-By.dc.html': library('Delete · used by a report and a hook', folder='util', inrow=('mix', box('Test Category Mix', MIX_COUNTS, used=USED))),
}
files = {k: finish(v) for k, v in files.items()}
for k, v in files.items():
    assert 'pp-lib' in v and '.pp-box{' in v, k

os.makedirs(OUT, exist_ok=True)
for n, s in files.items():
    open(os.path.join(OUT, n), 'w', encoding='utf-8').write(s)

now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def bd(x, y, title, h=1000): return {'x': x, 'y': y, 'w': 1440, 'h': h, 'title': title, 'expand': 'fill'}
boards = {
 'Main.dc.html': bd(0, 0, 'M1 · Your own draft: the row’s ⋯ menu holds Move to… and Delete (danger)'),
 'Menu-Published.dc.html': bd(1520, 0, 'M2 · Published: Delete is not available, with the reason under it'),
 'Menu-Not-Owner.dc.html': bd(3040, 0, 'M3 · A draft owned by someone else: Delete is not available, the reason names the owner'),
 'Menu-Deprecated.dc.html': bd(4560, 0, 'M4 · Deprecated: anyone can delete it'),
 'Box-In-Row.dc.html': bd(0, 1500, 'C1 · Decided 2026-11-10: the box opens under the row being deleted; the row’s ⋯ is hidden while it is open'),
 'Box-Run.dc.html': bd(1520, 1500, 'C2 · A run is in progress: the box stays open with the reason, nothing is deleted'),
 'Box-Used-By.dc.html': bd(0, 3000, 'U1 · Used by: every report and hook that uses the analysis, each one a link (drawn now, built with Reports and Measured by)'),
}
notes = {
 't1': {'x': 0, 'y': -300, 'text': 'Delete in the row menu: who can delete what, and why not', 'kind': 'title1', 'maxW': 6000},
 't2': {'x': 0, 'y': 1200, 'text': 'The confirmation box: what is deleted, where it opens, when it is refused', 'kind': 'title1', 'maxW': 4480},
 't3': {'x': 0, 'y': 2700, 'text': 'Used by: where the analysis is used, before deleting', 'kind': 'title1', 'maxW': 1440},
}
cj = {'v': 3, 'createdOnFiles': {'v': 1, 'at': now}, 'title': 'Analysis · proposal 2026-11-10 · delete', 'launch': {'view': 'canvas'}, 'pages': [],
      'boards': boards, 'order': list(boards), 'notes': notes, 'attachments': {},
      'designSystems': [{'artifact': 'https://claude.ai/artifact/19o4VfMviVLUmAhnMyovqj', 'copiedAt': now, 'namespace': 'titration', 'title': 'Titration Design System', 'version': None}]}
json.dump(cj, open(os.path.join(OUT, 'canvas.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

ds = os.path.join(OUT, 'ds', 'titration')
os.makedirs(os.path.join(ds, 'components'), exist_ok=True)
for rel in ['tokens.css', 'tokens.json', 'components/bundle.css']:
    shutil.copy(os.path.join(HERE, 'design-system', rel), os.path.join(ds, rel))
shutil.copytree(os.path.join(HERE, 'design-system', 'fonts'), os.path.join(ds, 'fonts'), dirs_exist_ok=True)
print('written', list(files))
