import json, re, sys, shutil
src, out = sys.argv[1], sys.argv[2]
rd = lambda n: open(src + '/' + n + '.dc.html', encoding='utf-8').read()
def sub1(html, old, new):
    assert html.count(old) == 1, (html.count(old), old[:90])
    return html.replace(old, new)
def height(html, h):
    html, n = re.subn(r'min-height:\d+px', 'min-height:%dpx' % h, html, count=1); assert n
    html, n = re.subn(r'"height":\d+', '"height":%d' % h, html, count=1); assert n
    return html
def title(html, t): return re.sub(r'<title>.*?</title>', '<title>%s</title>' % t, html, count=1)
def thread(html, inner):
    html, n = re.subn(r'(<div class="cv-col cv-thread">).*?(\n      </div>\n      <div class="cv-col cv-dock">)', lambda m: m.group(1) + '\n        ' + inner + m.group(2), html, count=1, flags=re.S); assert n
    return html

OK = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5 6.5 11.5 12.5 4.5"/></svg>'
SPARK = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2l1.5 4.5L14 8l-4.5 1.5L8 14l-1.5-4.5L2 8l4.5-1.5z"/></svg>'
BARS = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 13.5h11M4.5 11V7.5M8 11V4M11.5 11V8.5"/></svg>'
DOC = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5h5.5L12 5v8.5H4z"/><path d="M9 2.5V5.5h3M6 8.5h4M6 11h4"/></svg>'
IMG = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 3.5h11v9h-11z"/><path d="M2.5 10.5 6 7.5l3 2.5 2-1.5 2.500 2"/><circle cx="10.5" cy="6.2" r="1"/></svg>'
CLIP = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M12.5 7.5 8 12a3 3 0 0 1-4.2-4.2l5-5a2 2 0 0 1 2.800 2.800l-5 5a1 1 0 0 1-1.400-1.400L9.500 5"/></svg>'
WORK = '<p class="cv-work"><button aria-expanded="false"><img src="/_blob/40a787114512d738234260d1987d682e" alt=""> Worked for %s <svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 4l4 4-4 4"/></svg></button></p>'
PUB = '<button class="cv-pill-btn cv-pill-btn--primary">Publish</button>'
FINE = '<p class="cv-fine">You are making a playbook. Nothing is published until you choose Publish.</p>'
DRAFT = '<span>Playbook · draft, not published</span>'
PIECE = 'Most common pending tests<small>Analysis</small></button>'
PREVIEW = '<span class="cv-composer__data">Preview with Northgate Health data</span>'

# New styles of the proposal, every colour from the tokens.
CSS = '''
.pp-changed{margin-left:6px;padding:1px 7px;border-radius:4px;background:var(--accent-soft);font-size:10px;font-weight:600;letter-spacing:.3px;color:var(--accent-text)}
.pp-what{max-width:560px;margin:56px auto 0;text-align:left}
.pp-what h2{margin:0 0 6px;font-size:17px;line-height:24px;font-weight:600;color:var(--text-strong)}
.pp-what>p{margin:0 0 18px;font-size:14px;line-height:21px;color:var(--muted-text)}
.pp-what .cv-line--piece{border-top:1px solid var(--surface-border);padding:12px 0;margin:0}
.pp-what .cv-line--piece:last-of-type{border-bottom:1px solid var(--surface-border)}
.pp-step{display:grid;grid-template-columns:28px 1fr;gap:0 10px;padding:12px 0;border-top:1px solid var(--surface-border);margin:0}
.pp-step:last-of-type{border-bottom:1px solid var(--surface-border)}
.pp-step i{grid-row:1/3;font-style:normal;font-family:var(--font-mono);font-size:12px;line-height:21px;color:var(--accent-text)}
.pp-step strong{font-size:14px;line-height:21px;font-weight:600;color:var(--text-strong)}
.pp-step span{font-size:13px;line-height:19px;color:var(--muted-text)}
.pp-what .pp-next{margin:18px 0 0;font-size:13px;line-height:19px;color:var(--muted-text)}
.pp-drop{border-style:dashed !important;border-color:var(--accent) !important;background:var(--accent-soft) !important}
.pp-drop__say{display:flex;align-items:center;justify-content:center;gap:8px;min-height:74px;margin:0;font-size:14px;font-weight:600;color:var(--accent-text)}
.pp-drop__say small{font-weight:400;color:var(--muted-text)}
.pp-drop__say .icon{width:16px;height:16px}
.pp-dropcol{position:relative}
.pp-dropcol::after{content:"";position:absolute;inset:8px;border:1.5px dashed var(--accent);border-radius:14px;background:var(--accent-soft);opacity:.55;pointer-events:none}
.pp-dropcol__say{position:absolute;left:0;right:0;top:44%;z-index:2;display:flex;flex-direction:column;align-items:center;gap:4px;margin:0;font-size:15px;font-weight:600;color:var(--accent-text)}
.pp-dropcol__say small{font-size:13px;font-weight:400;color:var(--muted-text)}
.pp-what--wide{max-width:720px;margin-top:36px}
.pp-row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 24px;border-top:1px solid var(--surface-border);border-bottom:1px solid var(--surface-border)}
.pp-row .pp-step{border:0 !important}
.pp-step em{grid-column:2;margin-top:6px;justify-self:start;padding:5px 11px;border-radius:12px;background:var(--accent-soft);font-style:normal;font-size:12px;line-height:18px;color:var(--text)}
.pp-eg__label{margin:26px 0 8px !important;font-size:12px !important;line-height:17px !important;color:var(--muted) !important}
.pp-eg__label strong{margin-right:6px;font-size:10px;font-weight:600;letter-spacing:.6px;text-transform:uppercase;color:var(--accent-text)}
.pp-eg{padding:14px 18px 6px;border:1px dashed var(--outline);border-radius:12px;opacity:.55;pointer-events:none}
.pp-eg .cv-pieces{margin:0 0 14px;padding:0;border:0}
.pp-eg .cv-page__h{margin-top:0;font-size:17px}
.pp-eyebrow{display:flex;align-items:baseline;gap:12px;margin:0 0 10px}
.pp-eyebrow span{font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.pp-eyebrow span:first-child{color:var(--accent-text)}
.pp-eyebrow i{flex:1;height:1px;background:var(--surface-border)}
.pp-what--wide h2{font-size:22px;line-height:28px;letter-spacing:-.01em}
.pp-journey{display:block;width:100%;height:auto;margin:14px 0 18px}
.pp-j__base{stroke:var(--outline);stroke-width:2}
.pp-j__go{stroke-width:2.5;stroke-linecap:round;stroke-dasharray:165;stroke-dashoffset:0;animation:9s linear infinite}
.pp-j__stop{stroke-width:2;animation:9s linear infinite}
.pp-j__go--1{stroke:var(--series-1);animation-name:pp-g1}
@keyframes pp-g1{0%,0%{stroke-dashoffset:165}16%,94%{stroke-dashoffset:0}100%{stroke-dashoffset:165}}
.pp-j__go--2{stroke:var(--series-2);animation-name:pp-g2}
@keyframes pp-g2{0%,16%{stroke-dashoffset:165}32%,94%{stroke-dashoffset:0}100%{stroke-dashoffset:165}}
.pp-j__go--3{stroke:var(--series-3);animation-name:pp-g3}
@keyframes pp-g3{0%,32%{stroke-dashoffset:165}48%,94%{stroke-dashoffset:0}100%{stroke-dashoffset:165}}
.pp-j__go--4{stroke:var(--series-5);animation-name:pp-g4}
@keyframes pp-g4{0%,48%{stroke-dashoffset:165}64%,94%{stroke-dashoffset:0}100%{stroke-dashoffset:165}}
.pp-j__stop--1{fill:var(--series-1);stroke:var(--series-1);animation-name:pp-s1}
@keyframes pp-s1{0%,0%{fill:var(--bg-content)}1%,94%{fill:var(--series-1)}100%{fill:var(--bg-content)}}
.pp-j__stop--2{fill:var(--series-2);stroke:var(--series-2);animation-name:pp-s2}
@keyframes pp-s2{0%,15%{fill:var(--bg-content)}17%,94%{fill:var(--series-2)}100%{fill:var(--bg-content)}}
.pp-j__stop--3{fill:var(--series-3);stroke:var(--series-3);animation-name:pp-s3}
@keyframes pp-s3{0%,31%{fill:var(--bg-content)}33%,94%{fill:var(--series-3)}100%{fill:var(--bg-content)}}
.pp-j__stop--4{fill:var(--series-5);stroke:var(--series-5);animation-name:pp-s4}
@keyframes pp-s4{0%,47%{fill:var(--bg-content)}49%,94%{fill:var(--series-5)}100%{fill:var(--bg-content)}}
.pp-j__stop--5{fill:var(--ok);stroke:var(--ok);animation-name:pp-s5}
@keyframes pp-s5{0%,63%{fill:var(--bg-content)}65%,94%{fill:var(--ok)}100%{fill:var(--bg-content)}}
.pp-j__dot{fill:var(--text-strong);animation:pp-dot 9s linear infinite}
.pp-j__l{fill:var(--text-strong);font-size:13px;font-weight:600}
.pp-j__n{fill:var(--muted-text);font-size:11.5px}
@keyframes pp-dot{0%{transform:translateX(0);opacity:1}64%{transform:translateX(660px);opacity:1}70%,100%{transform:translateX(660px);opacity:0}}
.pp-step--01 i{color:var(--series-1)}.pp-step--01 em{background:color-mix(in srgb,var(--series-1) 14%,transparent)}
.pp-step--02 i{color:var(--series-3)}.pp-step--02 em{background:color-mix(in srgb,var(--series-3) 14%,transparent)}
.pp-step--03 i{color:var(--series-5)}.pp-step--03 em{background:color-mix(in srgb,var(--series-5) 14%,transparent)}
'''
def styled(html): return sub1(html, '</style>\n</helmet>', CSS + '</style>\n</helmet>')

B = {}
st = styled(rd('Studio'))

# ---- A · a published playbook, changed again
ASK = ('<p class="cv-sys">%s Published for Northgate Health and installed · version 1.0.0</p>\n'
       '        <p class="cv-text"><strong>Most Common Pending Tests</strong> is published and installed. From now on I use it whenever a question fits. <a href="#">See it in Playbooks</a></p>\n'
       '        <div class="cv-said" style="margin-top:22px"><p>Show the share of send-outs per test too</p></div>\n'
       '        ' + WORK % '11 s' + '\n') % OK
h = thread(st, ASK + '        <p class="cv-text">Added a <strong>Sent out</strong> column to the table. This change is in the draft only: people asking today still get version 1.0.0, until you choose <strong>Publish changes</strong>.</p>')
h = sub1(h, FINE, '<p class="cv-fine">You are changing a published playbook. People keep version 1.0.0 until you choose Publish changes.</p>')
h = sub1(h, DRAFT, '<span>Playbook · version 1.0.0 published · 1 change not published</span>')
h = sub1(h, PUB, '<button class="cv-pill-btn cv-pill-btn--primary">Publish changes</button>')
h = sub1(h, PIECE, 'Most common pending tests<small>Analysis · version 3</small><span class="pp-changed">Changed</span></button>')
h = sub1(h, '<span class="cv-new-tag" style="margin-left:0">New</span>', '')
h = sub1(h, PREVIEW, '<span class="cv-composer__data">Version 3 · published with version 2 · preview with Northgate Health data</span>')
h = sub1(h, '<thead><tr><th>Test</th><th></th><th class="n">Pending</th></tr></thead>', '<thead><tr><th>Test</th><th></th><th class="n">Pending</th><th class="n">Sent out</th></tr></thead>')
vals = iter(['0%', '100%', '0%', '0%', '0%', '100%', '100%', '0%', '0%', '0%'])
h, n = re.subn(r'(<td class="n">\d+</td>)(</tr>)', lambda m: m.group(1) + '<td class="n">%s</td>' % next(vals) + m.group(2), h); assert n == 10
B['Main'] = ('A published playbook, changed', 'A1 · After Publish the conversation stays the studio. A change asked for later is in the draft only: the header says so, the piece is marked Changed and Publish becomes Publish changes', h)

h2 = thread(h, ASK + '        <p class="cv-text">Added a <strong>Sent out</strong> column to the table.</p>\n        <p class="cv-sys">%s Published for Northgate Health and installed · version 1.1.0</p>\n        <p class="cv-text">Version 1.1.0 is what people get from now on. Analyses saved from version 1.0.0 stay as they are.</p>' % OK)
h2 = sub1(h2, '<p class="cv-fine">You are changing a published playbook. People keep version 1.0.0 until you choose Publish changes.</p>', '')
h2 = sub1(h2, '<span>Playbook · version 1.0.0 published · 1 change not published</span>', '<span>Playbook · version 1.1.0 · published for Northgate Health</span>')
h2 = sub1(h2, '<button class="cv-pill-btn cv-pill-btn--primary">Publish changes</button>', '')
h2 = sub1(h2, '<span class="pp-changed">Changed</span>', '')
h2 = sub1(h2, 'Version 3 · published with version 2 · preview', 'Version 3 · published · preview')
B['Republished'] = ('The changes, published', 'A2 · Publish changes: version 1.1.0, installed for the Organization in the same step; what was saved from 1.0.0 stays as it is', h2)

# ---- B · versions while it is a draft
h = sub1(st, DRAFT, '<span>Playbook · draft, not published · will be version 1.0.0</span>')
h = sub1(h, PIECE, 'Most common pending tests<small>Analysis · version 2</small></button>')
h = sub1(h, PREVIEW, '<span class="cv-composer__data">Version 2 · preview with Northgate Health data</span>')
B['Draft-Versions'] = ('Versions in a draft', 'B1 · A draft always says what it is and each piece says its own version, in the strip and beside the preview line', h)

# ---- C · a published playbook on the Playbooks page
pb = rd('Playbooks-Installed')
h = sub1(pb, 'Made with clinical experts · v1.1.0 · Test utilisation', 'Made at Northgate Health · v1.1.0 · Test utilisation')
h = sub1(h, '<span class="cv-saved">%s Installed just now</span>' % OK, '<span class="cv-saved">%s Installed</span><button class="cv-pill-btn cv-pill-btn--primary">Open in the studio</button>' % OK)
B['Playbooks-Open'] = ('A playbook made here, on Playbooks', 'C1 · A playbook this Organization made has Open in the studio: its conversation opens with the pieces, About and Source, and it can be changed and published again', h)

# ---- D · a report as a piece, with its figure
rp = rd('Studio-Report')
fig = re.search(r'<figure class="cv-fig">.*?</figure>', st, re.S).group(0)
fig = sub1(fig, '</table>\n        </figure>', '</table>\n          <p class="cv-doc__src">From the analysis <a href="#">Most common pending tests</a> · preview with Northgate Health data</p></figure>')
h = sub1(rp, '<p class="cv-doc__todo">The table from the analysis <strong>Most common pending tests</strong>, with its data date.</p>', fig)
B['Report-Figure'] = ('A report as a piece, with its figure', 'D1 · A figure of a report is drawn in the studio as its reader will see it, with the Organization data; the parts written later stay as marked slots', height(h, 1240))

# ---- A (more) · publishing by asking, and the versions of a playbook
ha = thread(B['Main'][2], ASK + '        <p class="cv-text">Added a <strong>Sent out</strong> column to the table. This change is in the draft only until it is published.</p>\n        <div class="cv-said"><p>Publish it</p></div>\n        <p class="cv-sys">%s Published for Northgate Health and installed · version 1.1.0</p>\n        <p class="cv-text">Published. Version 1.1.0 is what people get from now on; version 1.0.0 is kept and you can go back to it from the version menu.</p>' % OK)
ha = sub1(ha, '<p class="cv-fine">You are changing a published playbook. People keep version 1.0.0 until you choose Publish changes.</p>', '')
ha = sub1(ha, '<span>Playbook · version 1.0.0 published · 1 change not published</span>', '<span>Playbook · version 1.1.0 · published for Northgate Health</span>')
ha = sub1(ha, '<button class="cv-pill-btn cv-pill-btn--primary">Publish changes</button>', '')
ha = sub1(ha, '<span class="pp-changed">Changed</span>', '')
ha = sub1(ha, 'Version 3 · published with version 2 · preview', 'Version 3 · published · preview')
B['Publish-Asking'] = ('Publishing by asking', 'A3 · The Assistant can publish when asked, the same as the button, and says which version people get', ha)

LAYERS = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2.5 13.5 5.5 8 8.5 2.5 5.5zM2.5 8.5 8 11.5l5.5-3"/></svg>'
DOWNC = '<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg>'
vrow = lambda v, tag, when, what, on: '<button class="cv-vrow%s" role="menuitemradio" aria-checked="%s"><span class="cv-vrow__dot"></span><span class="cv-vrow__b"><span class="cv-vrow__h"><strong>Version %s</strong>%s<time>%s</time></span><span class="cv-vrow__what">%s</span></span></button>' % (' is-on' if on else '', 'true' if on else 'false', v, tag, when, what)
MENU = ('<div class="cv-runline" role="group" aria-label="Version"><span>Published for Northgate Health</span><span class="cv-runline__sp"></span><span class="cv-vsw"><button class="cv-vpill" aria-haspopup="menu" aria-expanded="true">%s <strong>Version 1.1.0</strong> %s</button><span class="cv-vmenu" role="menu" aria-label="Versions"><span class="cv-vmenu__label">Versions</span>%s%s</span></span><span class="cv-vnote">Added the share of send-outs per test<i>Today 10:05</i></span></div>'
        % (LAYERS, DOWNC, vrow('1.1.0', '<span class="tag tag--ok">Installed</span>', 'Today 10:05', 'Added the share of send-outs per test', True), vrow('1.0.0', '', 'Today 09:40', 'First published', False)))
h = sub1(B['Republished'][2], '</header>', '</header>\n      ' + MENU)
B['Version-Menu'] = ('The versions of a playbook', 'A4 · A published playbook has the version menu an analysis has: every version published, what changed in each, and which one is installed', h)

EARLIER = ('<div class="cv-runline" role="group" aria-label="Version"><span>Not what people get today</span><span class="cv-runline__sp"></span><span class="cv-vsw cv-vsw--earlier"><button class="cv-vpill cv-vpill--on" aria-haspopup="menu" aria-expanded="false">%s <strong>Version 1.0.0 of 2</strong> %s</button></span><span class="cv-vnote">First published<i>Today 09:40</i></span><button class="cv-quietbtn cv-vback">Back to version 1.1.0</button><button class="cv-pill-btn">Go back to this version</button></div>' % (LAYERS, DOWNC))
h = thread(st, ASK.replace('version 1.0.0', 'version 1.1.0').split('<div class="cv-said"')[0].rstrip())
h = sub1(h, '\n        ' + FINE, '')
h = sub1(h, DRAFT, '<span>Playbook · looking at version 1.0.0 · people get version 1.1.0</span>')
h = sub1(h, PUB, '<span class="tag tag--ok">Installed</span>')
h = sub1(h, '<span class="cv-new-tag" style="margin-left:0">New</span>', '')
h = sub1(h, PIECE, 'Most common pending tests<small>Analysis · version 2</small></button>')
h = sub1(h, '</header>', '</header>\n      ' + EARLIER)
B['Version-Earlier'] = ('An earlier version of a playbook', 'A5 · Looking at an earlier version: Go back to this version publishes it again as the next one (1.2.0), so nothing published is ever lost', h)

# ---- E · a new playbook: how one is made, drawn as a path that moves
em = styled(rd('Studio-Empty'))
STATE = '<div class="cv-state" style="border-top:0"><h2>No pieces yet</h2><p>Ask for an analysis in the conversation. It shows here as the first piece.</p></div>'
step = lambda n, a, b, eg='': '<p class="pp-step pp-step--%s"><i>%s</i><strong>%s</strong><span>%s</span>%s</p>' % (n, n, a, b, '<em>%s</em>' % eg if eg else '')
STOPS = [(70, 'You ask', 'an analysis, a report'), (235, 'It becomes a piece', 'previewed with your data'), (400, 'You answer', 'what only you know'), (565, 'You publish', 'one version, installed'), (730, 'Everyone asks', 'and gets your answer')]
JOURNEY = ('<svg class="pp-journey" viewBox="0 0 800 150" role="img" aria-label="How a playbook is made: you ask, it becomes a piece, you answer what only you know, you publish, and everyone who asks gets your answer">'
  '<line class="pp-j__base" x1="70" y1="52" x2="730" y2="52"/>' + ''.join('<line class="pp-j__go pp-j__go--%d" x1="%d" y1="52" x2="%d" y2="52"/>' % (i + 1, 70 + 165 * i, 235 + 165 * i) for i in range(4))
  + ''.join('<circle class="pp-j__stop pp-j__stop--%d" cx="%d" cy="52" r="%d"/><text class="pp-j__l" x="%d" y="112" text-anchor="middle">%s</text><text class="pp-j__n" x="%d" y="130" text-anchor="middle">%s</text>' % (i + 1, x, 9 if i == 4 else 7, x, l, x, n) for i, (x, l, n) in enumerate(STOPS))
  + '<circle class="pp-j__dot" cx="70" cy="52" r="4"/></svg>')
h = sub1(em, STATE, '<div class="pp-what pp-what--wide"><div class="pp-eyebrow"><span>New playbook</span><i></i><span>How one is made</span></div>'
  '<h2>What you know about a topic, ready for everyone to use</h2><p>A playbook is a reusable answer to a kind of question. You make it by asking, and the Assistant uses it for anyone at Northgate Health who asks.</p>'
  + JOURNEY
  + step('01', 'Ask for an analysis', 'As in any conversation. It becomes the first piece; reports are added the same way.', 'Which tests are most often still pending at discharge?')
  + step('02', 'Answer what only you know', 'The Assistant writes the Guide from the pieces and asks you what it cannot work out.', 'From what share of send-outs should I call it high?')
  + step('03', 'Publish', 'From then on the Assistant uses it whenever someone asks a question it answers.', 'Anyone asking about pending tests gets your analysis, read your way')
  + '</div>')
B['Empty-Journey'] = ('New playbook · how one is made', 'E1 · New playbook: the path of a playbook drawn as a line that fills stop by stop on a loop, then the three steps with a real example each. It goes away with the first piece', height(h, 1080))

# ---- G · Add an analysis or a report, pressed
ADDBTN = '<button class="cv-file cv-file--add">'
h = thread(st, '<p class="cv-sys">%s Making a playbook from Most common pending tests, Q3 2026</p>\n        <p class="cv-text">What should I add? Say it in your own words, or start from one of these.</p>\n        <div class="cv-next" role="group" aria-label="You could ask next"><button class="cv-q">%s Add an analysis of how long pending results take to arrive</button><button class="cv-q">%s Add a report people can make from Most common pending tests</button></div>' % (OK, SPARK, SPARK))
h = sub1(h, ADDBTN, '<button class="cv-file cv-file--add is-on" aria-pressed="true">')
h = sub1(h, 'placeholder="Say what the playbook should show or let people choose"', 'placeholder="Describe the analysis or the report to add"')
h = sub1(h, '<span class="cv-new-tag" style="margin-left:0">New</span>', '')
B['Add-Pressed'] = ('Add an analysis or a report, pressed', 'G1 · The Add button takes you to the composer with two ways to start, instead of only moving the cursor there', h)

# ---- F · a file dropped or pasted, as simple as it gets
at = styled(rd('Attach-Uploading'))
FILES = re.search(r'<div class="cv-composer__files">.*?</div>', at, re.S).group(0)
h = sub1(at, FILES, '')
h = sub1(h, '<main class="cv-main">', '<main class="cv-main pp-dropcol">\n      <p class="pp-dropcol__say">Drop files here<small>to add them to this conversation</small></p>')
B['Drop-Column'] = ('Dropping a file', 'F1 · A file dragged anywhere over the conversation: one plain message, and dropping attaches it', h)
h = sub1(at, '<span class="cv-spin" role="img" aria-label="Uploading"></span><span><strong>Discharge policy 2026.pdf</strong><small>Uploading…</small></span><button aria-label="Remove Discharge policy 2026.pdf">', IMG + '<span><strong>Pasted image 14.32.png</strong><small>Image · 212 KB</small></span><button aria-label="Remove Pasted image 14.32.png">')
h = sub1(h, 'Does our rate of tests pending at discharge meet the target in this policy?', 'Why does this chart show a drop in week 9?')
h = sub1(h, '<button class="cv-send" aria-label="Send" disabled>', '<button class="cv-send" aria-label="Send">')
B['Paste-Image'] = ('A pasted screenshot', 'F2 · Ctrl+V with an image copied: it shows as a chip, like any attachment', h)

# ---- A, joined: one version selector says what is installed, and any version can be published
def runline(left, version, tag, note, when, menu='', earlier=False, back=''):
    return ('<div class="cv-runline" role="group" aria-label="Version"><span>%s</span><span class="cv-runline__sp"></span><span class="cv-vsw%s"><button class="cv-vpill%s" aria-haspopup="menu" aria-expanded="%s">%s <strong>Version %s</strong> %s</button>%s</span>%s<span class="cv-vnote">%s<i>%s</i></span>%s</div>'
            % (left, ' cv-vsw--earlier' if earlier else '', ' cv-vpill--on' if earlier else '', 'true' if menu else 'false', LAYERS, version, DOWNC, menu, tag, note, when, back))
NOTPUB = '<span class="tag tag--muted">Not published</span>'
INST = '<span class="tag tag--ok">Installed</span>'
CH = 'Added the share of send-outs per test'
main = B['Main'][2]
B['Main'] = ('A published playbook, changed', 'A1 · A change asked for after Publish makes the next version, not published yet: the selector says which version you see and which one people get, and Publish changes publishes it', sub1(main, '</header>', '</header>\n      ' + runline('People get version 1.0.0', '1.1.0', NOTPUB, CH, 'Today 10:05')))
VMENU = '<span class="cv-vmenu" role="menu" aria-label="Versions"><span class="cv-vmenu__label">Versions</span>%s%s</span>' % (vrow('1.1.0', NOTPUB, 'Today 10:05', CH, True), vrow('1.0.0', INST, 'Today 09:40', 'First published', False))
B['Version-Menu'] = ('The versions of a playbook', 'A2 · The selector open: every version, what changed in each and which one is installed. Only one is published at a time', sub1(main, '</header>', '</header>\n      ' + runline('People get version 1.0.0', '1.1.0', NOTPUB, CH, 'Today 10:05', menu=VMENU)))
for k, t in (('Republished', 'A3 · After Publish changes: version 1.1.0 is the one installed; 1.0.0 stays in the selector'), ('Publish-Asking', 'A4 · The Assistant can publish when asked, the same as the button, and says which version people get')):
    B[k] = (B[k][0], t, sub1(B[k][2], '</header>', '</header>\n      ' + runline('People get this version', '1.1.0', INST, CH, 'Today 10:05')))
del B['Version-Earlier']
B['Version-Menu'] = (B['Version-Menu'][0], 'A2 · The selector open: every version, what changed in each and which one is installed. Only one is published at a time; choosing another version and publishing it is how you go back', B['Version-Menu'][2])

ROWS = [('A · Versions of a playbook: one selector says what is installed, and you publish the version you want', ['Main', 'Version-Menu', 'Republished', 'Publish-Asking']),
        ('B · A draft says its versions too', ['Draft-Versions']),
        ('C · Getting back into a playbook made here, from Playbooks', ['Playbooks-Open']),
        ('D · A report as a piece draws its figures', ['Report-Figure']),
        ('E · New playbook: how one is made', ['Empty-Journey']),
        ('F · Files without Attach: drop anywhere, paste a screenshot', ['Drop-Column', 'Paste-Image']),
        ('G · The Add button of the strip', ['Add-Pressed'])]
boards, order, notes, y = {}, [], {}, 0
for r, (rt, keys) in enumerate(ROWS):
    notes['r%d' % r] = {'x': 0, 'y': y - 150, 'text': rt, 'kind': 'title1', 'maxW': 4400}
    hmax = 0
    for i, k in enumerate(keys):
        t, frame, html = B[k]
        html = title(html, t).replace('/_blob/40a787114512d738234260d1987d682e', '/_blob/a4661b092cfe33e06afb1efa000979d6')
        hh = int(re.search(r'"height":(\d+)', html).group(1)); hmax = max(hmax, hh)
        name = k + '.dc.html'
        open(out + '/project/' + name, 'w', encoding='utf-8').write(html)
        boards[name] = {'x': i * 1520, 'y': y, 'w': 1440, 'h': hh, 'title': frame, 'expand': 'fill'}
        order.append(name)
    y += hmax + 420
real = json.load(open(src + '/canvas.json', encoding='utf-8'))
canvas = {'v': 3, 'createdOnFiles': {'v': 1, 'at': '2026-12-09T21:00:00Z'}, 'title': 'Playbooks and files · proposal 2026-12-09', 'launch': {'view': 'canvas'}, 'pages': [], 'attachments': {},
          'boards': boards, 'order': order, 'notes': notes, 'designSystems': real['designSystems']}
json.dump(canvas, open(out + '/project/canvas.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
shutil.copy(src + '/conversation-first.css', out + '/project/conversation-first.css')
print('ok', order)
