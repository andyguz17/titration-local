# Proposal canvas "Shell · proposal 2026-11-11" (issue #100): where the visible control that collapses and expands
# the sidebar sits. Drawn with the real Shell generator so every part is the product's own markup and stylesheet.
# Usage: python3 -I proposal.py <shell-scratch-root> <out-root>
import os, re, sys, json, shutil, datetime
HERE = '/home/andres/Helios/titration/docs/design/mockups'
SH_ROOT, OUT_ROOT = sys.argv[1], sys.argv[2]
OUT = os.path.join(OUT_ROOT, 'project')

_src = open(os.path.join(HERE, 'shell', 'build_shell.py'), encoding='utf-8').read()
_src = _src[:_src.rindex('\nfiles = {')]
SH = {'__name__': 'build_shell', '__file__': os.path.join(HERE, 'shell', 'build_shell.py')}
sys.argv = [sys.argv[0], SH_ROOT]
os.makedirs(os.path.join(SH_ROOT, 'project'), exist_ok=True)
exec(compile(_src, 'build_shell.py', 'exec'), SH)
page, pane, sidebar, topbar, library = (SH[n] for n in ['page', 'pane', 'sidebar', 'topbar', 'library'])

PANEL = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><rect x="2" y="3" width="12" height="10" rx="1.5"/><path d="M6 3v10"/></svg>'

# ---------- styles of the proposal, injected into every page (the loaded generator's CSS is a copy) ----------
PP_CSS = """
.pp-toggle{display:flex;align-items:center;gap:12px;width:100%;height:44px;padding:0 16px;border:1px solid transparent;border-radius:var(--radius-card);background:none;font:inherit;font-weight:500;color:var(--muted);cursor:pointer;white-space:nowrap}
.pp-toggle:hover{color:var(--text-strong);background:var(--accent-soft)}
.pp-toggle .icon{flex:none}
.pp-toggle .kbd{margin-left:auto}
.sidebar--rail .pp-toggle{width:48px;padding:0;justify-content:center}
.pp-toggle--icon{width:48px;padding:0;justify-content:center}
.pp-toggle--on{color:var(--text-strong);background:var(--accent-soft)}
.pp-brandrow{display:flex;align-items:flex-start;gap:8px}
.pp-brandrow .brand{flex:1;min-width:0}
.pp-brandrow .pp-icon{margin-top:2px}
.sidebar--rail .pp-brandrow{flex-direction:column;align-items:center;gap:10px}
.sidebar--rail .pp-brandrow .brand{flex:none}
.pp-icon{display:inline-flex;align-items:center;justify-content:center;flex:none;width:32px;height:32px;padding:0;border:0;border-radius:8px;background:none;color:var(--muted);cursor:pointer}
.pp-icon:hover,.pp-icon--on{color:var(--text-strong);background:var(--accent-soft)}
.pp-tip{position:absolute;z-index:50;display:inline-flex;align-items:center;gap:8px;height:28px;padding:0 10px;border-radius:8px;background:var(--text-strong);color:var(--bg);font-size:12px;font-weight:500;white-space:nowrap}
.pp-tip span{font-family:var(--font-mono);font-size:11px;opacity:.7}
"""

def finish(html):
    assert '</style>' in html
    html = html.replace('</style>', PP_CSS + '</style>', 1)
    return re.sub(r'<img class="brand__logo" src="[^"]*" alt="">', '<span class="brand__logo" style="display:inline-block;border-radius:50%;background:var(--accent)"></span>', html)

def tip(text, pos, left=84):
    return f'  <div class="pp-tip" role="tooltip" style="left:{left}px;{pos}">{text} <span>⌘B</span></div>'

def side_foot(rail, variant='label'):  # decided 2026-11-11: 'label' expanded (A1b), the icon under the same line collapsed (A2)
    """Option A: the control is the last row of the sidebar, at its foot, in both widths."""
    s = sidebar(rail=rail)
    if rail:
        b = f'<hr class="divider" style="width:100%;margin:0 0 12px"><button class="pp-toggle pp-toggle--on" aria-label="Expand menu" aria-expanded="false">{PANEL}</button>'
    else:
        if variant == 'icon':
            b = f'<button class="pp-toggle pp-toggle--icon pp-toggle--on" aria-label="Collapse menu" aria-expanded="true">{PANEL}</button>'
        else:
            b = f'<hr class="divider" style="width:100%;margin:0 0 12px"><button class="pp-toggle" aria-expanded="true">{PANEL}<span>Collapse menu</span></button>'
    assert s.rstrip().endswith('</aside>')
    return s[:s.rindex('  </aside>')] + f'    <div class="sidebar__foot">{b}</div>\n  </aside>'

def side_brand(rail):
    """Option B: the control sits with the brand, at the top of the sidebar."""
    s = sidebar(rail=rail)
    m = re.search(r'<a class="brand".*?</a>', s, re.S)
    lab, on, exp = ('Expand menu', ' pp-icon--on', 'false') if rail else ('Collapse menu', '', 'true')
    b = f'<button class="pp-icon{on}" aria-label="{lab}" aria-expanded="{exp}">{PANEL}</button>'
    return s[:m.start()] + f'<div class="pp-brandrow">{m.group(0)}{b}</div>' + s[m.end():]

def light(title, side, tooltip=''):
    return page(title, '\n'.join([side, pane(library()), tooltip]))

def dark(title, side, tooltip):
    inner = '\n'.join([side, pane(library()), tooltip]).replace(topbar(), topbar(dark=True))
    return page(title, inner, theme='dark')

files = {
 'Main.dc.html': light('Expanded · icon only at the foot', side_foot(False, 'icon'), tip('Collapse menu', 'bottom:28px', 80)),
 'A-Label.dc.html': light('Expanded · a quiet row under a line', side_foot(False, 'label')),
 'A-Rail.dc.html': dark('Collapsed · control at the foot', side_foot(True), tip('Expand menu', 'bottom:28px')),
}
files = {k: finish(v) for k, v in files.items()}
for k, v in files.items():
    assert '.pp-tip{' in v and ('pp-toggle' in v.split('</helmet>')[1] or 'pp-icon' in v.split('</helmet>')[1]), k

os.makedirs(OUT, exist_ok=True)
for n, s in files.items():
    open(os.path.join(OUT, n), 'w', encoding='utf-8').write(s)

now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def bd(x, y, title, h=900): return {'x': x, 'y': y, 'w': 1440, 'h': h, 'title': title, 'expand': 'fill'}
boards = {
 'Main.dc.html': bd(0, 0, 'A1a · Expanded: only the icon in the bottom corner, its name and shortcut as a tooltip (drawn on hover)'),
 'A-Label.dc.html': bd(1520, 0, 'A1b · Expanded: a line, then one quiet row “Collapse menu”, no shortcut in view'),
 'A-Rail.dc.html': bd(3040, 0, 'A2 · Collapsed (chosen): the icon in the same corner, its name as a tooltip'),
}
notes = {
 't1': {'x': 0, 'y': -300, 'text': 'The control at the foot of the menu: two ways to draw it expanded', 'kind': 'title1', 'maxW': 4480},
}
cj = {'v': 3, 'createdOnFiles': {'v': 1, 'at': now}, 'title': 'Shell · proposal 2026-11-11', 'launch': {'view': 'canvas'}, 'pages': [],
      'boards': boards, 'order': list(boards), 'notes': notes, 'attachments': {},
      'designSystems': [{'artifact': 'https://claude.ai/artifact/19o4VfMviVLUmAhnMyovqj', 'copiedAt': now, 'namespace': 'titration', 'title': 'Titration Design System', 'version': None}]}
json.dump(cj, open(os.path.join(OUT, 'canvas.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

ds = os.path.join(OUT, 'ds', 'titration')
os.makedirs(os.path.join(ds, 'components'), exist_ok=True)
for rel in ['tokens.css', 'tokens.json', 'components/bundle.css']:
    shutil.copy(os.path.join(HERE, 'design-system', rel), os.path.join(ds, rel))
shutil.copytree(os.path.join(HERE, 'design-system', 'fonts'), os.path.join(ds, 'fonts'), dirs_exist_ok=True)
print('written', list(files))
