import json, re, sys, shutil
src, out = sys.argv[1], sys.argv[2]
rd = lambda n: open(src + '/' + n + '.dc.html', encoding='utf-8').read()
def sub1(html, old, new):
    assert html.count(old) == 1, (html.count(old), old[:80])
    return html.replace(old, new)
def height(html, h):
    html, n = re.subn(r'min-height:\d+px', 'min-height:%dpx' % h, html, count=1); assert n
    html, n = re.subn(r'"height":\d+', '"height":%d' % h, html, count=1); assert n
    return html
def title(html, t): return re.sub(r'<title>.*?</title>', '<title>%s</title>' % t, html, count=1)
def thread(html, inner):
    html, n = re.subn(r'(<div class="cv-col cv-thread">).*?(\n      </div>\n      <div class="cv-col cv-dock">)', lambda m: m.group(1) + '\n        ' + inner + m.group(2), html, count=1, flags=re.S); assert n
    return html

WARN = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2.5 14 13H2zM8 6.5v3M8 11.3v.2"/></svg>'
OK = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5 6.5 11.5 12.5 4.5"/></svg>'
DOWN = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2.5v8M4.5 7.5 8 11l3.5-3.5M3 13.5h10"/></svg>'
BIN = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 4.5h10M6.5 4.5v-2h3v2M4.5 4.5l.6 9h5.8l.6-9M6.8 7v4M9.2 7v4"/></svg>'
TPL = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 2.5h4.5v4.5H2.5zM9 2.5h4.5v4.5H9zM2.5 9h4.5v4.5H2.5zM11.25 9v4.5M9 11.25h4.5"/></svg>'
SPARK = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2l1.5 4.5L14 8l-4.5 1.5L8 14l-1.5-4.5L2 8l4.5-1.5z"/></svg>'
BARS = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 13.5h11M4.5 11V7.5M8 11V4M11.5 11V8.5"/></svg>'
DOC = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5h5.5L12 5v8.5H4z"/><path d="M9 2.5V5.5h3M6 8.5h4M6 11h4"/></svg>'
CLOSE = '<button class="cv-round" aria-label="Close" title="Close">'
TRASH = '<button class="cv-round" aria-label="Discard this playbook" title="Discard this playbook">%s</button>' % BIN
PUB = '<button class="cv-pill-btn cv-pill-btn--primary">Publish</button>'
PUB_OFF = '<button class="cv-pill-btn cv-pill-btn--primary" disabled title="1 question for you is still open in the Guide">Publish</button>'
TRY = '<button class="tn-segmented__opt" aria-pressed="false">Try it</button>'
FINE = '<p class="cv-fine">You are making a playbook. Nothing is published until you choose Publish.</p>'
BODY_FORM = '<div class="cv-artf__body cv-page cv-page--form">'
DISCARD_WHAT = 'The Guide and the working notes are deleted. The analyses and reports stay in this conversation.'
def note(kind, head, body, link=''):
    return ('<div class="cv-req cv-req--note cv-req--%s" role="%s" style="border-top:0;max-width:none">%s<p><strong>%s</strong><span>%s</span></p>%s</div>'
            % (kind, 'alert' if kind == 'fail' else 'status', WARN, head, body, '<button class="cv-reqlink">%s</button>' % link if link else ''))
def common(html):
    html = sub1(html, TRY, TRY.replace('<button ', '<button disabled title="Comes with Try it" '))
    html = sub1(html, CLOSE, TRASH + CLOSE)
    return html

# ---- About, as decided: one Organization, no choice
about = common(rd('Studio-About'))
about = sub1(about, '<div class="cv-field"><p class="cv-field__l">Who can install it</p><div class="cv-field__b"><div class="tn-segmented" role="group" aria-label="Who can install it"><button class="tn-segmented__opt" aria-pressed="true">Only Northgate Health</button><button class="tn-segmented__opt" aria-pressed="false">Everyone on Titration</button></div></div></div>',
  '<div class="cv-field"><p class="cv-field__l">Who can install it<span>A playbook made here is for this Organization.</span></p><div class="cv-field__b"><p class="cv-line">Northgate Health</p></div></div>')
assert 'Everyone on Titration' not in about

B = {}
# 1 Publish off while a question is open
h = sub1(about, PUB, PUB_OFF)
h = sub1(h, BODY_FORM, BODY_FORM + '\n        ' + note('warn', 'Publish is off: 1 question for you is still open in the Guide', 'Answer it in the conversation, or tell the Assistant it does not apply.', 'Go to the Guide'))
B['Main'] = ('Publish off while a question is open', 'P1 · About with a question still open: Publish is off and says why; Who can install it is this Organization', height(h, 1180))
# 2 ready
B['About-Ready'] = ('About, ready to publish', 'P2 · Every question answered: Publish is on', about)
# 3 published
h = thread(about, '<p class="cv-sys">%s Making a playbook from Most common pending tests, Q3 2026</p>\n        <p class="cv-text">One question left: from what share of send-outs should I call it high?</p>\n        <div class="cv-said"><p>Do not call it high or low, just give the share</p></div>\n        <p class="cv-text">Done. The Guide has no open questions.</p>\n        <p class="cv-sys">%s Published for Northgate Health and installed · version 1.0.0</p>\n        <p class="cv-text"><strong>Most Common Pending Tests</strong> is published and installed. From now on I use it whenever a question fits, and its questions are on Start. <a href="#">See it in Playbooks</a></p>' % (OK, OK))
h = sub1(h, '\n        ' + FINE, '')
h = sub1(h, 'placeholder="Say what the playbook should show or let people choose"', 'placeholder="Ask anything about your laboratory"')
h = sub1(h, '<span>Playbook · draft, not published</span>', '<span>Playbook · version 1.0.0 · published for Northgate Health</span>')
h = sub1(h, PUB, '<span class="tag tag--ok">Installed</span>')
h = sub1(h, TRASH, '')
B['Published'] = ('Published and installed', 'P3 · After Publish: published and installed in one step; the conversation leaves the studio (no line under the composer)', h)
# 4 publish failed
h = sub1(about, BODY_FORM, BODY_FORM + '\n        ' + note('fail', 'Could not publish', 'Nothing was published. The draft is as you left it.', 'Try again'))
B['Publish-Failed'] = ('Publish failed', 'P4 · Publish fails: nothing is published, the draft stays, Try again', height(h, 1180))
# 5 a piece no longer runs
st = common(rd('Studio'))
m = re.search(r'<div class="cv-files cv-pieces".*?</div>', st, re.S); STRIP = m.group(0)
h = sub1(st, STRIP, STRIP + '\n        ' + note('fail', 'This analysis no longer runs', 'The data it reads has changed since the draft was made. Ask the Assistant to fix it. Publish stays off until every piece runs.'))
h = sub1(h, PUB, PUB_OFF.replace('1 question for you is still open in the Guide', '1 piece does not run'))
B['Piece-Broken'] = ('A piece no longer runs', 'P5 · A piece that no longer runs: said on the piece, Publish off until it is fixed by asking', height(h, 1080))
# 6 drafts in Playbooks
pb = rd('Playbooks')
h = sub1(pb, '<button class="cv-pill-btn" disabled>', '<button class="cv-pill-btn">')
h = sub1(h, 'aria-pressed="true">All<span class="tn-segmented__count">6</span>', 'aria-pressed="true">All<span class="tn-segmented__count">7</span>')
h = sub1(h, 'Available<span class="tn-segmented__count">4</span></button>', 'Available<span class="tn-segmented__count">4</span></button><button class="tn-segmented__opt" aria-pressed="false">Drafts<span class="tn-segmented__count">1</span></button>')
h = sub1(h, '<button class="cv-list__item is-on" aria-current="true">', '<button class="cv-list__item">')
h = sub1(h, '<div class="cv-list">', '<div class="cv-list">\n            <button class="cv-list__item is-on" aria-current="true"><span><strong>Most Common Pending Tests</strong><small>Patient safety · 1 analysis · 1 report</small></span><span class="tag tag--accent">Draft</span></button>')
DETAIL = ('<div class="cv-ld__detail">\n          <div class="cv-detailhead">\n            <span class="cv-piece__ic">%s</span>\n            <div><h2>Most Common Pending Tests</h2><p>Draft, not published · made at Northgate Health · last changed today 09:20</p></div>\n            <button class="cv-pill-btn cv-pill-btn--primary">Continue</button>\n          </div>\n'
  '          <p class="cv-text">Shows which lab tests are most often still without a result when the patient leaves, and how many of them are sent to outside labs.</p>\n          %s\n'
  '          <section class="cv-sect"><h3 class="cv-sect__label">Questions it answers</h3>\n            <p class="cv-line">Which tests are most often still pending at discharge?</p>\n            <p class="cv-line">How many pending tests are sent out?</p>\n            <p class="cv-line">Which pending tests come from Oncology?</p>\n          </section>\n'
  '          <section class="cv-sect"><h3 class="cv-sect__label">What is inside</h3>\n            <p class="cv-line cv-line--piece">%s <span><strong>Most common pending tests</strong><small>Analysis</small></span></p>\n            <p class="cv-line cv-line--piece">%s <span><strong>Pending tests briefing</strong><small>Report · filled from the analysis</small></span></p>\n            <p class="cv-line cv-line--piece">%s <span><strong>Guide for the Assistant</strong><small>1 question for you still open</small></span></p>\n          </section>\n        </div>'
  % (TPL, note('warn', 'Not published yet', 'Continue opens its conversation, where it is made and published.').replace('border-top:0;', ''), BARS, DOC, SPARK))
h, n = re.subn(r'<div class="cv-ld__detail">.*?\n        </div>(?=\n      </div>\n    </div>\n  </main>)', lambda m: DETAIL, h, count=1, flags=re.S); assert n
B['Playbooks-Draft'] = ('Playbooks with a draft', 'D1 · Playbooks: the draft in the same list, marked Draft; Continue opens its conversation; New playbook is on', h)
# 7 new playbook, nothing yet
h = st.replace('Most Common Pending Tests', 'New playbook')
h = thread(h, '<p class="cv-sys">%s Making a new playbook</p>\n        <p class="cv-text">Start by asking for an analysis, as you would in any conversation. It becomes the first piece of the playbook. I write the Guide once there is something to write it from.</p>\n        <div class="cv-next" role="group" aria-label="You could ask next"><button class="cv-q">%s Which tests are most often still pending at discharge?</button><button class="cv-q">%s How long do critical results take to be called?</button></div>' % (OK, SPARK, SPARK))
h, n = re.subn(r'\n      <div class="cv-artf__bar".*?</div>(?=\n)', '', h, count=1, flags=re.S); assert n
EMPTY_STRIP = '<div class="cv-files cv-pieces" role="group" aria-label="What is inside this playbook"><button class="cv-file">%s Guide for the Assistant<small>Always</small></button><button class="cv-file cv-file--add"><svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 3v10M3 8h10"/></svg> Add an analysis or a report</button></div>' % SPARK
h, n = re.subn(r'<div class="cv-files cv-pieces".*?(?=\n      </div>\n    </section>)', lambda m: EMPTY_STRIP + '\n        <div class="cv-state" style="border-top:0"><h2>No pieces yet</h2><p>Ask for an analysis in the conversation. It shows here as the first piece.</p></div>', h, count=1, flags=re.S); assert n
h = sub1(h, PUB, PUB_OFF.replace('1 question for you is still open in the Guide', 'Nothing to publish yet'))
B['Studio-Empty'] = ('New playbook, nothing yet', 'D2 · New playbook: a new conversation in the studio with only the Guide; the first analysis asked for becomes the first piece', h)
# 8-11 discard
CONFIRM = '<div class="cv-selfoot" role="group" aria-label="Discard this playbook" style="border-top:0;border-bottom:1px solid var(--surface-border);padding:12px 28px"><p><strong>Discard this playbook?</strong><span>%s</span></p><button class="cv-pill-btn">Cancel</button><button class="cv-pill-btn cv-pill-btn--danger">%s Discard</button></div>' % (DISCARD_WHAT, BIN)
B['Discard'] = ('Discard, a bin at the top right', 'X1 · Discard is the bin at the top right of the studio, beside Close, in every view', about)
B['Discard-Confirm'] = ('Discard, confirming', 'X2 · Pressed: the confirmation in place, under the header', sub1(about, '</header>', '</header>\n      ' + CONFIRM))
# 12 download
so = common(rd('Studio-Source'))
h = sub1(so, '<button class="cv-file">Report layout</button></div>', '<button class="cv-file">Report layout</button><button class="cv-quietbtn" style="margin-left:auto">%s Download</button></div>' % DOWN)
B['Source-Download'] = ('Source with Download', 'S1 · Source: Download gives the playbook as one file, with the same files a playbook in the repository has', h)

ROWS = [('Publish · for this Organization only, off while a question is open, published and installed in one step', ['Main', 'About-Ready', 'Published', 'Publish-Failed', 'Piece-Broken']),
        ('Drafts · where a draft is found again, and a playbook started from nothing', ['Playbooks-Draft', 'Studio-Empty']),
        ('Discard · a bin at the top right, confirmed in place', ['Discard', 'Discard-Confirm']),
        ('Source · Download, the way a playbook reaches the repository for now', ['Source-Download'])]
boards, order, notes, y = {}, [], {}, 0
for r, (rt, keys) in enumerate(ROWS):
    notes['r%d' % r] = {'x': 0, 'y': y - 150, 'text': rt, 'kind': 'title1', 'maxW': 4400}
    hmax = 0
    for i, k in enumerate(keys):
        t, frame, html = B[k]
        html = title(html, t).replace('/_blob/40a787114512d738234260d1987d682e', '/_blob/a329fba1ba72ff60fe5a24f6fff053cf')
        assert 'Template' not in html and 'template' not in html, k
        hh = int(re.search(r'"height":(\d+)', html).group(1)); hmax = max(hmax, hh)
        name = k + '.dc.html'
        open(out + '/project/' + name, 'w', encoding='utf-8').write(html)
        boards[name] = {'x': i * 1520, 'y': y, 'w': 1440, 'h': hh, 'title': frame, 'expand': 'fill'}
        order.append(name)
    y += hmax + 420
real = json.load(open(src + '/canvas.json', encoding='utf-8'))
canvas = {'v': 3, 'createdOnFiles': {'v': 1, 'at': '2026-12-09T12:00:00Z'}, 'title': 'Playbooks · proposal 2026-12-09', 'launch': {'view': 'canvas'}, 'pages': [], 'attachments': {},
          'boards': boards, 'order': order, 'notes': notes, 'designSystems': real['designSystems']}
json.dump(canvas, open(out + '/project/canvas.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
shutil.copy(src + '/conversation-first.css', out + '/project/conversation-first.css')
print('ok', order)
