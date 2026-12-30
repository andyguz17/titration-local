import json, re, sys
src, out = sys.argv[1], sys.argv[2]
ORB_OLD, ORB = '/_blob/40a787114512d738234260d1987d682e', '/_blob/d6c36f810a0a882071fb58e9dcc8847b'
base = open(src + '/Report.dc.html', encoding='utf-8').read().replace(ORB_OLD, ORB)

CSS = '''
.cv-doc a.cv-val{color:inherit;text-decoration:none;cursor:pointer}
.cv-doc a.cv-val:hover{background:var(--accent-soft)}
.cv-doc__srcs{margin:30px 0 0;padding-top:14px;border-top:1px solid var(--surface-border)}
.cv-doc .cv-doc__srcs p{margin:0;font-size:11px;line-height:16px;color:var(--muted)}
.cv-doc .cv-doc__srcs p:first-child{margin-bottom:3px;font-size:10px;line-height:14px;font-weight:600;letter-spacing:.6px;text-transform:uppercase}
.cv-doc__gone{padding:1px 6px;border:1px dashed var(--outline);border-radius:4px;font-size:12px;color:var(--muted)}
.cv-doc__nofig{display:flex;align-items:center;justify-content:center;height:120px;border:1px dashed var(--outline);border-radius:var(--radius-small);font-size:13px;color:var(--muted)}
.cv-doc__wait{display:block;height:12px;margin:0 0 12px;border-radius:6px;background:var(--muted-soft)}
.cv-code .r{color:var(--accent-text)}
'''
base = base.replace('</style>\n</helmet>', CSS + '</style>\n</helmet>')
assert '.cv-doc__srcs' in base

CHECK = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5 6.5 11.5 12.5 4.5"/></svg>'
LAYERS = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2.5 13.5 5.5 8 8.5 2.5 5.5zM2.5 8.5 8 11.5l5.5-3"/></svg>'
CHEV = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg>'
GO = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 4l4 4-4 4"/></svg>'
DOC = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5h5.5L12 5v8.5H4z"/><path d="M9 2.5V5.5h3M6 8.5h4M6 11h4"/></svg>'
AN = 'Tests pending at discharge, Q3 2026'
TITLE = 'Laboratory Stewardship: Q3 2026 Executive Briefing'
DATA = '<span>Data as of 2026-10-06 04:12</span><span class="cv-runline__sp"></span>'

# split the base
thread_a = base.index('<div class="cv-col cv-thread">')
thread_b = base.index('<div class="cv-col cv-dock">')
THREAD = base[thread_a:thread_b]
h2 = re.search(r'<h2 class="cv-artf__t">.*?</h2>', base).group(0)
SAVE = '<button class="cv-pill-btn cv-pill-btn--primary">Save to Library</button>'
SEG = '<div class="tn-segmented" role="group" aria-label="Show as"><button class="tn-segmented__opt" aria-pressed="true">Visual</button><button class="tn-segmented__opt" aria-pressed="false">Source</button></div>'
SEG_SRC = SEG.replace('aria-pressed="true"', 'aria-pressed="X"').replace('aria-pressed="false"', 'aria-pressed="true"').replace('aria-pressed="X"', 'aria-pressed="false"')
assert SAVE in base and SEG in base
body_a = base.index('<div class="cv-artf__body cv-page cv-page--doc">')
body_b = base.index('    </section>')
BODY = base[body_a:body_b]
HEADEND = '</header>\n      \n'
assert HEADEND in base

# the page as decided: every linked number is a link, the page ends with its sources
DOCBODY = re.sub(r'<span class="cv-val">(.*?)</span>', r'<a class="cv-val" href="#" title="From %s, version 1">\1</a>' % AN, BODY)
SRCS = ('<div class="cv-doc__srcs"><p>Sources</p><p>Every underlined number and the figure come from the analysis <a href="#">%s</a>, version 1 · data as of 2026-10-06 04:12</p></div>\n        </article>' % AN)
DOCBODY = DOCBODY.replace('</article>', SRCS)
assert 'cv-doc__srcs' in DOCBODY and 'a class="cv-val"' in DOCBODY

def sub(text):
    return '<h2 class="cv-artf__t">%s<span>%s · from the playbook <a href="#">Tests Pending at Discharge</a></span></h2>' % (TITLE, text)

def vpill(label, open_=False, on=False):
    return '<button class="cv-vpill%s" aria-haspopup="menu" aria-expanded="%s">%s <strong>%s</strong> %s</button>' % (' cv-vpill--on' if on else '', 'true' if open_ else 'false', LAYERS, label, CHEV)

def vrow(v, when, what, on=False, latest=False):
    tag = '<span class="tag tag--accent">Latest</span>' if latest else ''
    return ('<button class="cv-vrow%s" role="menuitemradio" aria-checked="%s"><span class="cv-vrow__dot"></span><span class="cv-vrow__b"><span class="cv-vrow__h"><strong>Version %s</strong>%s<time>%s</time></span><span class="cv-vrow__what">%s</span></span></button>'
            % (' is-on' if on else '', 'true' if on else 'false', v, tag, when, what))

def note(what, when):
    return '<span class="cv-vnote">%s<i>%s</i></span>' % (what, when)

def runline(inner):
    return '      <div class="cv-runline" role="group" aria-label="Data">' + DATA + inner + '</div>\n'

W1 = 'Drafted from the analysis ' + AN
W2 = 'The summary is shorter'
VMENU = ('<span class="cv-vmenu" role="menu" aria-label="Versions"><span class="cv-vmenu__label">Versions</span>'
         + vrow('1.1.0', 'Today 09:41', W2, on=True, latest=True) + vrow('1.0.0', 'Today 09:20', W1) + '</span>')

SYS = lambda t: '<p class="cv-sys">%s %s</p>' % (CHECK, t)
WORK = lambda s: '<p class="cv-work"><button aria-expanded="false"><img src="%s" alt=""> Worked for %s s %s</button></p>' % (ORB, s, GO)
CHANGE = ('        <div class="cv-said" style="margin-top:22px"><p>Shorten the summary to two sentences</p></div>\n        ' + WORK(8)
          + '\n        <p class="cv-text">The summary is now two sentences. The rest of the report is as it was.</p>\n        ' + SYS('Version 1.1.0') + '\n')
def thread(extra='', row='Report · open on the right'):
    t = THREAD.replace('Report · open on the right', row)
    i = t.rindex('</div>')
    return t[:i] + extra + '      </div>\n      '

SHORT = ('In Q3 2026, <a class="cv-val" href="#">18.6%</a> of discharges left the hospital with at least one lab test still pending. '
         'The share rose from <a class="cv-val" href="#">17.2%</a> to <a class="cv-val" href="#">19.9%</a> over the quarter.')
def short(body):
    return re.sub(r'(<h4>Summary</h4>\s*<p>).*?(</p>)', lambda m: m.group(1) + SHORT + m.group(2), body, count=1, flags=re.S)

def board(sub_text, run, body, th, save=True, seg=SEG):
    h = base.replace(THREAD, th).replace(h2, sub(sub_text)).replace(HEADEND, '</header>\n' + run).replace(BODY, body)
    if not save: h = h.replace(SAVE, '')
    if seg != SEG: h = h.replace(SEG, seg)
    return h

# making: the page while it is being drafted
i = DOCBODY.index('<h4>Findings</h4>')
MAKING = (DOCBODY[:i].replace('<p>In Q3', '<p class="cv-born">In Q3') +
          '<h4>Findings</h4>\n          <span class="cv-doc__wait" style="width:92%"></span><span class="cv-doc__wait" style="width:64%"></span>\n        </article>\n        </div>\n      </div>\n')
t0 = THREAD[:THREAD.index('<p class="cv-work"', THREAD.index('Turn this into a report'))]
MAKING_T = (t0 + '<ul class="cv-steps" aria-label="Done so far"><li>' + CHECK + ' Read version 1 of the analysis</li><li>' + CHECK + ' Wrote the summary</li></ul>\n'
            '        <p class="cv-work cv-work--live" role="status"><img src="' + ORB + '" alt=""> <span class="cv-shine">Writing the findings</span></p>\n      </div>\n      ')
UPD_T = thread('        <div class="cv-said" style="margin-top:22px"><p>Shorten the summary to two sentences</p></div>\n'
               '        <p class="cv-work cv-work--live" role="status"><img src="' + ORB + '" alt=""> <span class="cv-shine">Rewriting the summary</span></p>\n',
               row='Report · open on the right · updating')

# the analysis is gone
GONE = re.sub(r'<a class="cv-val"[^>]*>.*?</a>', '<span class="cv-doc__gone">source deleted</span>', DOCBODY)
GONE = re.sub(r'<svg class="cv-chart".*?</svg>', '<div class="cv-doc__nofig">The analysis this figure came from was deleted.</div>', GONE, flags=re.S)
GONE = GONE.replace('From the analysis <a href="#">%s</a>, version 1 · data as of 2026-10-06 04:12</p></figure>' % AN, 'From the analysis %s, version 1 · deleted</p></figure>' % AN)
GONE = re.sub(r'<p>Every underlined number.*?</p>', '<p>The analysis %s was deleted. Its numbers and its figure are no longer shown.</p>' % AN, GONE)
assert 'cv-doc__nofig' in GONE and 'deleted</p></figure>' in GONE

def ln(n, s): return '<span class="ln">%d</span>%s\n' % (n, s)
R = lambda s: '<span class="r">{<span></span>{%s}<span></span>}</span>' % s
SRC_LINES = [
 '<span class="k">#</span> ' + TITLE,
 '<span class="k">analysis</span> <span class="s">"%s"</span> · version 1 · data as of 2026-10-06 04:12' % AN,
 '',
 '<span class="k">##</span> Summary',
 'In Q3 2026, %s of discharges left the hospital with at least one lab test still pending.' % R('pending_totals.rate'),
 'The share rose from %s to %s over the quarter.' % (R('pending_by_week.first'), R('pending_by_week.last')),
 '',
 '<span class="k">##</span> Findings',
 'Oncology (%s) and Hospital Medicine (%s) have the highest share of discharges with a pending test.' % (R('pending_by_service.oncology'), R('pending_by_service.hospital_medicine')),
 '',
 '<span class="k">::figure</span> <span class="s">"Share of discharges with a pending test, by week"</span> · from the analysis, version 1',
 '',
 '%s pending tests (%s) never got a result. Follow-up was documented for %s of pending tests.' % (R('pending_totals.never_resulted'), R('pending_totals.never_resulted_rate'), R('pending_totals.follow_up_rate')),
 '',
 '<span class="k">##</span> For discussion',
 '<span class="k">::to-write</span> <span class="s">"Points for the committee, still to be written."</span>',
]
SOURCE = ('<div class="cv-artf__body cv-page cv-page--code">\n        <pre class="cv-code" aria-label="Report source" style="white-space:pre-wrap">'
          + ''.join(ln(i + 1, s) for i, s in enumerate(SRC_LINES)) + '</pre>\n      </div>\n')

SAVED_T = thread(CHANGE.replace(SYS('Version 1.1.0'), SYS('Version 1.1.0') + '\n        ' + SYS('Saved to the Library')))
R_BOARDS = [
 ('Report', 'A report drafted from an analysis', 'R1 · The report as drafted: its version on the line under the header, every number a link, sources at the end',
   board('Report · draft, not saved yet', runline('<span class="cv-vsw">' + vpill('Version 1.0.0') + '</span>' + note(W1, 'Today 09:20')), DOCBODY, thread()), 1260),
 ('Report-Making', 'A report being drafted', 'The report while it is being drafted',
   board('Report · draft', runline(''), MAKING, MAKING_T), 1000),
 ('Report-Updating', 'A report being changed', 'A change asked for: the conversation says what is being done, the page stays',
   board('Report · draft, not saved yet', runline('<span class="cv-vsw">' + vpill('Version 1.0.0') + '</span>' + note(W1, 'Today 09:20')), DOCBODY, UPD_T), 1260),
 ('Report-Version-Menu', 'The versions of a report', 'Saved and changed: the change is version 1.1.0 by itself; the list of versions open',
   board('Report · in the Library', runline('<span class="cv-vsw">' + vpill('Version 1.1.0', open_=True) + VMENU + '</span>' + note(W2, 'Today 09:41')), short(DOCBODY), SAVED_T, save=False), 1260),
 ('Report-Version-Earlier', 'An earlier version of a report', 'An earlier version open, with the way back',
   board('Report · in the Library', runline('<span class="cv-vsw cv-vsw--earlier">' + vpill('Version 1.0.0 of 2', on=True) + '</span>' + note(W1, 'Today 09:20') + '<button class="cv-quietbtn cv-vback">Back to version 1.1.0</button>'), DOCBODY, SAVED_T, save=False), 1260),
 ('Report-Save-Failed', 'Saving a report did not work', 'Saving to the Library did not work',
   board('Report · draft, not saved yet', runline('<span class="cv-vsw">' + vpill('Version 1.0.0') + '</span>' + note(W1, 'Today 09:20') + '<span class="cv-valert" role="alert"><span class="cv-selfoot__fail">It could not be saved to the Library.</span> Its versions are still here; save again.</span>'), DOCBODY, thread()), 1260),
 ('Report-Source', 'Source of a report', 'Source: the text of the report with its references in view, read only',
   board('Report · draft, not saved yet', runline('<span class="cv-vsw">' + vpill('Version 1.0.0') + '</span>' + note(W1, 'Today 09:20')), SOURCE, thread(), seg=SEG_SRC), 1000),
 ('Report-Source-Deleted', 'A report whose analysis was deleted', 'The analysis was deleted: the report says so in place and shows no number',
   board('Report · in the Library', runline('<span class="cv-vsw">' + vpill('Version 1.1.0') + '</span>' + note(W2, 'Today 09:41')), GONE, SAVED_T, save=False), 1260),
]

canvas = json.load(open(out + '/project/canvas.json', encoding='utf-8'))
import os
for k in ['Used-B.dc.html', 'Used-C.dc.html']:
    canvas['boards'].pop(k); canvas['order'].remove(k); os.remove(out + '/project/' + k)
canvas['notes']['q1']['text'] = 'Used in · the analysis lists the reports that use it, beside its version'
Y0 = 1740
for i, (key, title, frame, html, h) in enumerate(R_BOARDS):
    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, html, count=1)
    html = html.replace('min-height:1180px', 'min-height:%dpx' % h).replace('"height":1180', '"height":%d' % h)
    assert '{{' not in html
    name = key + '.dc.html'
    open(out + '/project/' + name, 'w', encoding='utf-8').write(html)
    canvas['boards'][name] = {'x': (i % 4) * 1520, 'y': Y0 + (i // 4) * 1380, 'w': 1440, 'h': h, 'title': frame, 'expand': 'fill'}
    canvas['order'].append(name)

# Library with a report row
lib = open(src + '/Library.dc.html', encoding='utf-8').read().replace(ORB_OLD, ORB)
n0 = len(lib)
lib = re.sub(r'<button class="tn-segmented__opt" aria-pressed="false" disabled>Reports</button>', '<button class="tn-segmented__opt" aria-pressed="false">Reports<span class="tn-segmented__count">1</span></button>', lib)
assert len(lib) != n0, 'reports filter not found'
lib, k = re.subn(r'(>All<span class="tn-segmented__count">)\d+', r'\g<1>5', lib)
assert k == 1
row = ('<tr><td><span class="cv-lib__name"><span class="cv-piece__ic cv-kind--r">' + DOC + '</span><span><a href="#">' + TITLE + '</a><small>Report · from the playbook Tests Pending at Discharge · version 1.1.0</small></span></span></td><td>As of 2026-10-06 04:12</td><td>Maya Okafor</td><td class="cv-lib__when">Today 09:41</td></tr>\n          ')
lib = lib.replace('<tbody>\n          ', '<tbody>\n          ' + row, 1)
assert 'cv-kind--r' in lib
lib = re.sub(r'<title>.*?</title>', '<title>Library with a report</title>', lib, count=1)
open(out + '/project/Library-Report.dc.html', 'w', encoding='utf-8').write(lib)
canvas['boards']['Library-Report.dc.html'] = {'x': 0, 'y': Y0 + 2 * 1380, 'w': 1440, 'h': 900, 'title': 'Library: a report is a row, the Reports filter works', 'expand': 'fill'}
canvas['order'].append('Library-Report.dc.html')
canvas['notes']['q2'] = {'x': 0, 'y': Y0 - 300, 'text': 'The report · what changes against R1 and what was not drawn', 'kind': 'title1', 'maxW': 6000}
json.dump(canvas, open(out + '/project/canvas.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('ok', len(canvas['order']))
