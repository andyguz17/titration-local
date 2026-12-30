import json, re, sys
src, out = sys.argv[1], sys.argv[2]
base = open(src + '/Artifact-Version-Menu.dc.html', encoding='utf-8').read()
base = base.replace('/_blob/40a787114512d738234260d1987d682e', '/_blob/d6c36f810a0a882071fb58e9dcc8847b')

CSS = '''
.cv-upill .icon:first-child{color:var(--series-2)}
.cv-umenu{width:440px}
.cv-urow{display:flex;gap:12px;align-items:flex-start;padding:10px 12px 10px 10px;border-radius:8px;text-decoration:none;color:inherit}
.cv-urow:hover{background:var(--muted-soft)}
.cv-urow__b{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.cv-urow__n{font-size:13px;line-height:18px;font-weight:600;color:var(--accent-text);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
.cv-urow__s{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:12px;line-height:17px;color:var(--muted-text);font-variant-numeric:tabular-nums}
.cv-urow__s .tag{height:18px;padding:0 6px;font-size:10px}
.cv-urow__go{flex:none;margin-top:6px;width:14px;height:14px;color:var(--muted)}
.cv-vused{display:flex;flex-direction:column;gap:4px;margin:-2px 0 8px 35px;padding:0 12px 0 0}
.cv-vused__l{font-size:10px;line-height:14px;font-weight:600;letter-spacing:.6px;text-transform:uppercase;color:var(--muted)}
.cv-vused a{display:inline-flex;align-items:center;gap:6px;font-size:12px;line-height:17px;color:var(--accent-text);text-underline-offset:3px}
.cv-vused a .icon{width:13px;height:13px;flex:none;color:var(--series-2)}
.cv-vrow.is-last::after{display:none}
.cv-ulink{order:-2;display:inline-flex;align-items:center;gap:7px;min-width:0;font-size:12px;line-height:16px;color:var(--muted-text);white-space:nowrap}
.cv-ulink .icon{width:14px;height:14px;flex:none;color:var(--series-2)}
.cv-ulink a{color:var(--accent-text);text-underline-offset:3px;overflow:hidden;text-overflow:ellipsis}
'''
base = base.replace('</style>\n</helmet>', CSS + '</style>\n</helmet>')
assert '.cv-urow' in base

# the analysis is saved: no Save button, subtitle says so
base = base.replace('Analysis · draft, not saved yet · from', 'Analysis · in the Library · from')
base = base.replace('<button class="cv-pill-btn cv-pill-btn--primary">Save to Library</button>', '')
assert 'Save to Library' not in base

m = re.search(r'<div class="cv-runline".*?</div>', base, re.S)
RUN_OLD = m.group(0)

DOC = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5h5.5L12 5v8.5H4z"/><path d="M9 2.5V5.5h3M6 8.5h4M6 11h4"/></svg>'
LAYERS = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2.5 13.5 5.5 8 8.5 2.5 5.5zM2.5 8.5 8 11.5l5.5-3"/></svg>'
CHEV = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg>'
GO = '<svg class="icon cv-urow__go" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 4l4 4-4 4"/></svg>'
DATA = '<span>Data as of 2026-10-06 04:12</span><span class="cv-runline__sp"></span>'
NOTE = '<span class="cv-vnote">The chart by service shows the top five<i>Today 09:20</i></span>'
R1 = 'Laboratory Stewardship: Q3 2026 Executive Briefing'
R2 = 'Oncology service review, October'

def vpill(open_):
    return '<button class="cv-vpill" aria-haspopup="menu" aria-expanded="%s">%s <strong>Version 3</strong> %s</button>' % ('true' if open_ else 'false', LAYERS, CHEV)

def vrow(n, when, what, on=False, last=False, latest=False):
    cls = 'cv-vrow' + (' is-on' if on else '') + (' is-last' if last else '')
    tag = '<span class="tag tag--accent">Latest</span>' if latest else ''
    return ('<button class="%s" role="menuitemradio" aria-checked="%s"><span class="cv-vrow__dot"></span><span class="cv-vrow__b"><span class="cv-vrow__h"><strong>Version %d</strong>%s<time>%s</time></span><span class="cv-vrow__what">%s</span></span></button>'
            % (cls, 'true' if on else 'false', n, tag, when, what))

def urow(name, sub):
    return ('<a class="cv-urow" href="#"><span class="cv-piece__ic cv-kind--r">%s</span><span class="cv-urow__b"><span class="cv-urow__n">%s</span><span class="cv-urow__s">%s</span></span>%s</a>' % (DOC, name, sub, GO))

UROWS = (urow(R1, 'Report · version 1.1.0 · in the Library · uses <strong>version 3</strong> of this analysis')
       + urow(R2, 'Report · version 1.0.0 · draft, not saved yet · uses <strong>version 1</strong> <span class="tag tag--muted">Earlier version</span>'))

def upill(open_):
    menu = ('<span class="cv-vmenu cv-umenu" role="menu" aria-label="Used in">'
            '<span class="cv-vmenu__label">Used in 2 reports</span>' + UROWS + '</span>') if open_ else ''
    return ('<span class="cv-vsw"><button class="cv-vpill cv-upill" aria-haspopup="menu" aria-expanded="%s">%s Used in <strong>2 reports</strong> %s</button>%s</span>'
            % ('true' if open_ else 'false', DOC, CHEV, menu))

def used(names):
    return ('<span class="cv-vused"><span class="cv-vused__l">Used in</span>' +
            ''.join('<a href="#">%s %s</a>' % (DOC, n) for n in names) + '</span>')

VMENU_B = ('<span class="cv-vmenu" role="menu" aria-label="Versions"><span class="cv-vmenu__label">Versions</span>'
  + vrow(3, 'Today 09:20', 'The chart by service shows the top five', on=True, latest=True)
  + used([R1])
  + vrow(2, 'Today 09:14', 'Added the table of tests most often pending')
  + vrow(1, 'Today 09:02', 'Made from the playbook Tests Pending at Discharge', last=True)
  + used([R2]) + '</span>')

def runline(inner):
    return '<div class="cv-runline" role="group" aria-label="Data">' + DATA + inner + '</div>'

BOARDS = [
 ('Used-A-Closed', 'Used in, a list beside the versions', 'A · Its own list beside the versions, closed',
   runline('<span class="cv-vsw">' + vpill(False) + '</span>' + upill(False) + NOTE)),
 ('Used-A-Open', 'Used in, the list open', 'A · The list open: each report is a link, with the version it uses',
   runline('<span class="cv-vsw">' + vpill(False) + '</span>' + upill(True) + NOTE)),
 ('Used-B', 'Used in, inside the list of versions', 'B · Inside the list of versions: each version names the reports that use it',
   runline('<span class="cv-vsw">' + vpill(True) + VMENU_B + '</span>' + NOTE)),
 ('Used-C', 'Used in, one report as a link', 'C · One report only: its name is the link, no list (with two or more, A or B)',
   runline('<span class="cv-vsw">' + vpill(False) + '</span><span class="cv-ulink">' + DOC + ' Used in <a href="#">' + R1 + '</a></span>')),
]
boards, order = {}, []
for i, (key, title, frame, run) in enumerate(BOARDS):
    html = base.replace(RUN_OLD, run)
    assert html != base
    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, html, count=1)
    name = ('Main' if i == 0 else key) + '.dc.html'
    open(out + '/project/' + name, 'w', encoding='utf-8').write(html)
    boards[name] = {'x': (i % 2) * 1520, 'y': (i // 2) * 1360, 'w': 1440, 'h': 1240, 'title': frame, 'expand': 'fill'}
    order.append(name)
canvas = {'v': 3, 'createdOnFiles': {'v': 1, 'at': '2026-12-07T22:45:00Z'}, 'title': 'Report · proposal 2026-12-07', 'launch': {'view': 'canvas'}, 'pages': [], 'attachments': {},
  'boards': boards, 'order': order,
  'notes': {'q1': {'x': 0, 'y': -300, 'text': 'Used in · where an analysis lists the reports that use it', 'kind': 'title1', 'maxW': 2960}},
  'designSystems': [{'artifact': 'https://claude.ai/artifact/19o4VfMviVLUmAhnMyovqj', 'copiedAt': '2026-12-07T22:45:00Z', 'namespace': 'titration', 'title': 'Titration Design System', 'version': '1791485698-1fc9'}]}
json.dump(canvas, open(out + '/project/canvas.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('ok', order)
