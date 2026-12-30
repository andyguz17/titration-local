import json, re, sys
src, out = sys.argv[1], sys.argv[2]
base = open(src + '/Library.dc.html', encoding='utf-8').read()
base = base.replace('/_blob/40a787114512d738234260d1987d682e', '/_blob/af51a1022c903a255a4f436832433903')
head, rest = base.split('<div class="cv-content">', 1)
_, tail = rest.split('    </div>\n  </main>', 1)
tail = '    </div>\n  </main>' + tail

PAGEHEAD = '<div class="cv-pagehead"><div><h1 class="page-head__title">Library</h1><p class="page-head__lede">Everything you and your team have saved: analyses and reports.</p></div><button class="cv-pill-btn cv-pill-btn--primary"><svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 3v10M3 8h10"/></svg> New conversation</button></div>'
CHEV = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg>'
ORDER_CLOSED = '<button class="cv-tool">Updated, newest first ' + CHEV + '</button>'
CHECK = '<span class="tn-menu__check"><svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5 6.5 11.5 12.5 4.5"/></svg></span>'
ORDER_OPEN = ('<span class="cv-pop"><button class="cv-tool" aria-expanded="true">Updated, newest first ' + CHEV + '</button>'
  '<div class="tn-menu cv-pop__menu" role="menu" aria-label="Order">'
  '<button class="tn-menu__item" role="menuitemradio" aria-checked="true">Updated, newest first' + CHECK + '</button>'
  '<button class="tn-menu__item" role="menuitemradio" aria-checked="false">Updated, oldest first</button>'
  '<button class="tn-menu__item" role="menuitemradio" aria-checked="false">Name, A to Z</button>'
  '</div></span>')

def filters(counts, search='', order=ORDER_CLOSED):
    def c(n): return '' if n is None else '<span class="tn-segmented__count">%s</span>' % n
    a, an = counts
    inp = ('value="%s"' % search) if search else 'placeholder="Search by name, playbook or person"'
    return ('<div class="cv-filters">\n        <div class="tn-segmented" role="group" aria-label="Show">'
      '<button class="tn-segmented__opt" aria-pressed="true">All%s</button>'
      '<button class="tn-segmented__opt" aria-pressed="false">Analyses%s</button>'
      '<button class="tn-segmented__opt" aria-pressed="false" disabled>Reports</button></div>\n'
      '        <label class="cv-search"><svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="4.5"/><path d="M10.5 10.5 14 14"/></svg><span class="cv-sr">Search the Library</span><input type="search" %s></label>\n'
      '        %s\n      </div>') % (c(a), c(an), inp, order)

IC = '<span class="cv-piece__ic cv-kind--a"><svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 13.5h11M4.5 11V7.5M8 11V4M11.5 11V8.5"/></svg></span>'
ROWS = [
 ('Tests pending at discharge, Q3 2026', 'Analysis · from the playbook Tests Pending at Discharge · version 2', 'As of 2026-10-06 04:12', 'Maya Okafor', 'Today 09:14'),
 ('Most common pending tests, Q3 2026', 'Analysis · made by the Assistant, no playbook · version 1', 'As of 2026-10-06 04:12', 'Maya Okafor', 'Today 08:51'),
 ('Minimum retest interval, Q3 2026', 'Analysis · from the playbook Minimum Retest Interval · version 3', 'As of 2026-10-06 04:12', 'Maya Okafor', '2026-10-05'),
 ('Physician benchmarking', 'Analysis · made by the Assistant, no playbook · version 4', 'As of 2026-10-05 04:10', 'Maya Okafor', '2026-10-05'),
]
def table(status):
    th = '<th>Name</th>' + ('<th>Status</th>' if status else '') + '<th>Data</th><th>Owner</th><th>Updated</th>'
    trs = []
    for n, s, d, o, u in ROWS:
        st = ('<td>%s</td>' % status) if status else ''
        trs.append('          <tr><td><span class="cv-lib__name">%s<span><a href="#">%s</a><small>%s</small></span></span></td>%s<td>%s</td><td>%s</td><td class="cv-lib__when">%s</td></tr>' % (IC, n, s, st, d, o, u))
    return '<div class="table-wrap">\n      <table class="cv-lib">\n        <thead><tr>%s</tr></thead>\n        <tbody>\n%s\n        </tbody>\n      </table>\n      </div>' % (th, '\n'.join(trs))

def skel():
    ws = [(260,340),(240,300),(280,360),(200,280),(250,330),(230,310)]
    trs = ''.join('<tr class="cv-lib__skel"><td><span class="cv-lib__name"><span class="cv-skel" style="width:28px;height:28px;flex:none"></span><span><span class="cv-skel" style="width:%dpx"></span><span class="cv-skel" style="width:%dpx;margin-top:8px"></span></span></span></td><td><span class="cv-skel" style="width:130px"></span></td><td><span class="cv-skel" style="width:90px"></span></td><td class="cv-lib__when"><span class="cv-skel" style="width:64px"></span></td></tr>' % w for w in ws)
    return '<div class="table-wrap">\n      <table class="cv-lib" aria-busy="true">\n        <thead><tr><th>Name</th><th>Data</th><th>Owner</th><th>Updated</th></tr></thead>\n        <tbody>\n          %s\n        </tbody>\n      </table>\n      </div>' % trs

def state(h, p, btn=None):
    b = ('<button class="cv-pill-btn">%s</button>' % btn) if btn else ''
    return '<div class="cv-state"><h2>%s</h2><p>%s</p>%s</div>' % (h, p, b)

DASH = '<span aria-label="No status">—</span>'
BOARDS = [
 ('Status-A', 'Library', 'Status A (recommended): no Status column until reports are rows', filters((4,4)) , table(None)),
 ('Status-B', 'Library, Status kept', 'Status B: the column stays for reports; an analysis shows a dash', filters((4,4)), table(DASH)),
 ('Empty', 'Nothing saved yet', 'Empty: nothing saved yet', filters((0,0)), state('Nothing saved yet', 'An analysis is listed here once you save it to the Library from its conversation.')),
 ('No-Result', 'No result', 'No result: a search that matches nothing', filters((0,0), search='hba1c'), state('Nothing in the Library matches this search', 'Nothing saved has “hba1c” in its name, its playbook or its owner.', 'Clear search')),
 ('Loading', 'Library loading', 'Loading: the first read of the list', filters((None,None)), skel()),
 ('Error', 'Library not loaded', 'Error: the list could not be read', filters((None,None)), state('The Library could not be loaded', 'Something went wrong while reading the list.', 'Try again')),
 ('Order-A', 'Library, no order control', 'Order A (recommended): no order control; the list is always newest update first', filters((4,4), order=''), table(None)),
 ('Order-B', 'Library, order menu', 'Order B: the control works and offers three orders', filters((4,4), order=ORDER_OPEN), table(None)),
]
boards, order = {}, []
pos = {'Status-A':(0,0),'Status-B':(1520,0),'Empty':(0,1420),'No-Result':(1520,1420),'Loading':(3040,1420),'Error':(4560,1420),'Order-A':(0,2840),'Order-B':(1520,2840)}
for key, title, frame, f, body in BOARDS:
    html = head + '<div class="cv-content">\n      ' + PAGEHEAD + '\n      ' + f + '\n      ' + body + '\n' + tail
    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, html, count=1)
    name = 'Library-%s.dc.html' % key
    open(out + '/project/' + name, 'w', encoding='utf-8').write(html)
    x, y = pos[key]
    boards[name] = {'x': x, 'y': y, 'w': 1440, 'h': 900, 'title': frame, 'expand': 'fill'}
    order.append(name)
canvas = {'v': 3, 'createdOnFiles': {'v': 1, 'at': '2026-12-07T15:00:00Z'}, 'title': 'Library · proposal 2026-12-07', 'launch': {'view': 'canvas'}, 'pages': [], 'attachments': {},
  'boards': boards, 'order': order,
  'notes': {
    'q1': {'x': 0, 'y': -300, 'text': '1 · Status column', 'kind': 'title1', 'maxW': 2960},
    'q2': {'x': 0, 'y': 1120, 'text': '2 · States not drawn', 'kind': 'title1', 'maxW': 6000},
    'q3': {'x': 0, 'y': 2540, 'text': '3 · Order control', 'kind': 'title1', 'maxW': 2960}},
  'designSystems': [{'artifact': 'https://claude.ai/artifact/19o4VfMviVLUmAhnMyovqj', 'copiedAt': '2026-12-07T15:00:00Z', 'namespace': 'titration', 'title': 'Titration Design System', 'version': '1791485698-1fc9'}]}
json.dump(canvas, open(out + '/project/canvas.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('ok', len(order))
