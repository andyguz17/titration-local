# Reference for epic 01: the generator of the proposal canvas (deleted once folded).
# Proposal canvas "Analysis · proposal 2026-11-05": a stand-alone Question of the Assistant, answered, folds into the
# Conversation (issue #113, option 1). Composes four artboards from the real Analysis generator so every part is the
# product's own markup and stylesheet. Usage: python -I proposal.py <analysis-scratch-root> <out-root> [<orb url>]
import os, sys, json, shutil, datetime
HERE = '/home/andres/Helios/titration/docs/design/mockups'
AN_ROOT, OUT_ROOT = sys.argv[1], sys.argv[2]
ORB = sys.argv[3] if len(sys.argv) > 3 else None
OUT = os.path.join(OUT_ROOT, 'project')

_src = open(os.path.join(HERE, 'analysis', 'build_analysis.py'), encoding='utf-8').read()
_src = _src[:_src.rindex('\nfiles = {')]
AN = {'__name__': 'build_analysis', '__file__': os.path.join(HERE, 'analysis', 'build_analysis.py')}
sys.argv = [sys.argv[0], AN_ROOT]
exec(compile(_src, 'build_analysis.py', 'exec'), AN)
g = lambda n: AN[n]
SH = g('SH')
if ORB:
    SH['ORB'] = ORB

ic, page, dock, editor, an_head, an_bar, an_bar2, ed_detail, ed_items, pane, sidebar = (g(n) for n in ['ic', 'page', 'dock', 'editor', 'an_head', 'an_bar', 'an_bar2', 'ed_detail', 'ed_items', 'pane', 'sidebar'])
plan_card, plan_items, plan_comp, plan_running_detail, plan_foot_progress = (g(n) for n in ['plan_card', 'plan_items', 'plan_comp', 'plan_running_detail', 'plan_foot_progress'])
PLAN_Q, PLAN_INTRO, PLAN_LEDE, PLAN_NAME, PLAN_FOOT_APPROVE = (g(n) for n in ['PLAN_Q', 'PLAN_INTRO', 'PLAN_LEDE', 'PLAN_NAME', 'PLAN_FOOT_APPROVE'])
D_, R_, P_ = g('D_'), g('R_'), g('P_')
tr_done, tr_working, ABOUT, comp_token = SH['tr_done'], SH['tr_working'], SH['ABOUT'], SH['comp_token']

# ---------- the question the Assistant puts to the person before it proposes the Plan ----------
QUESTION = ('Your data can’t split send-out results by service line: lab orders carry the ordering unit, not a service line. '
            'Go ahead without service line, or group by ordering unit instead?')
CHOICES = [('Group by ordering unit', False), ('Go ahead without service line', True)]
ANSWER = 'Go ahead without service line'

def choices():
    return '<div class="tn-btns">' + ''.join(f'<button class="btn{" btn--primary" if p else ""}">{t}</button>' for t, p in CHOICES) + '</div>'

def question_card():
    """Today's stand-alone Question card while it waits: the Proposal frame, head "Question", the question with its choices."""
    return f"""<div class="tn-proposal">
          <div class="tn-proposal__head">{ic('spark')}<span><strong>Question</strong><br>The Assistant needs your answer before it goes on.</span></div>
          <div class="tn-proposal__preview"><div class="tn-plan__ask" style="margin:4px 0 6px">{QUESTION}{choices()}</div></div>
        </div>"""

def exchange():
    """The same Question once answered: a settled exchange in the thread, the question as Assistant text, the answer as the person's line."""
    return f"""<div class="as-a"><p>{QUESTION}</p></div>
        <p class="as-q">{ANSWER}</p>"""

def turn(inner):
    return f"""      <div class="as-turn">
        <p class="as-q">{PLAN_Q}</p>
        {inner}
      </div>"""

def blank_main(title_):
    kinds = ''.join(f'<button class="btn">{ic("plus")} {k}</button>' for k in ['Commentary', 'Query', 'Compute', 'Chart', 'Measure'])
    empty = f"""      <div class="an-wb" style="max-width:880px">
        <div class="an-empty">
          <p class="an-blank__t">This analysis has no blocks yet</p>
          <p class="an-blank__m">When you approve the Plan, the Assistant adds each block here as its step is done. You can also add blocks yourself.</p>
          <div class="an-actions" style="flex-wrap:wrap;margin-top:14px">{kinds}</div>
        </div>
      </div>"""
    return '\n'.join([an_head('draft', ask_on=True, title=title_, lede=PLAN_LEDE), an_bar(0, counts=('0', '0'), asof='No run yet'), empty])

def waiting_comp(token):
    return comp_token(token).replace('placeholder="Ask, / for commands, @ to add context"', 'placeholder="Waiting for your answer"')

def b_waiting():
    """Q1 · the Assistant worked, found it cannot do it as asked and asks: the Question card is the last thing in the turn."""
    inner = tr_done('Waiting for your answer') + '\n        ' + question_card()
    body = '\n'.join([ABOUT('a new analysis', 'just now'), turn(inner)])
    return page('A question before the Plan, waiting', '\n'.join([sidebar(rail=True), pane(blank_main('Untitled analysis')), dock(['New analysis'], 0, body, waiting_comp('Untitled analysis'))]), height=1000)

def b_answered_plan():
    """Q2 · answered: the exchange folds into the thread where it happened; the Plan card follows as the newest card."""
    inner = '\n        '.join([tr_done('Worked for 21 s · 5 steps'), exchange(), f'<div class="as-a"><p>{PLAN_INTRO}</p></div>',
                              plan_card([P_] * 5, [PLAN_FOOT_APPROVE], decided=False)])
    body = '\n'.join([ABOUT('a new analysis', 'just now'), turn(inner)])
    return page('Answered, then the Plan waits for approval', '\n'.join([sidebar(rail=True), pane(blank_main('Untitled analysis')), dock(['New analysis'], 0, body, comp_token('Untitled analysis'))]), height=1000)

def b_answered_running():
    """Q3 · Plan approved: the exchange stays above the card; the card and its trace line close the turn, nothing settled under them."""
    inner = '\n        '.join([tr_done('Worked for 21 s · 5 steps'), exchange(), f'<div class="as-a"><p>{PLAN_INTRO}</p></div>',
                              plan_card([D_, R_, P_, P_, P_], [plan_foot_progress(1)], decided=True),
                              tr_working('Block author · matching each result to the discharge time of its encounter…')])
    body = '\n'.join([ABOUT('a new analysis', 'today 13:01 · now on ' + PLAN_NAME), turn(inner)])
    head = an_head('draft', ask_on=True, title=PLAN_NAME, lede=PLAN_LEDE)
    bar = an_bar(0, counts=('0', '0'), asof='No run yet')
    html = editor(head, 'p2', plan_running_detail(1), plan_items(['done', 'running']), dock(['New analysis'], 0, body, plan_comp(True)), counts=('2', '6'), bar=bar)
    return page('Answered, the Plan runs', html, height=1000)

SIMPLE_Q = 'Which service lines drive the September rise?'
SIMPLE_QUESTION = ('Two service lines were renamed in September: Hospital Medicine now also holds what was Internal Medicine. '
                   'Count them as one line for the whole quarter, or keep both names as the data has them?')
SIMPLE_ANSWER = 'Count them as one'
STOPPED_Q = 'Compare Oncology with Surgery'
STOPPED_QUESTION = 'Surgery has two cost centers in the data, inpatient and day surgery. Compare both together, or only inpatient Surgery?'

def b_answered_answer():
    """Q4 · the same rule without a Plan: a simple turn folds its answered Question the same way; a turn closed without an answer says so."""
    answered = SH['turn_answer'](3).replace(f'<p class="as-q">{SIMPLE_Q}</p>',
        f'<p class="as-q">{SIMPLE_Q}</p>\n        ' + tr_done('Worked for 9 s · 3 steps') + f'\n        <div class="as-a"><p>{SIMPLE_QUESTION}</p></div>\n        <p class="as-q">{SIMPLE_ANSWER}</p>', 1)
    assert 'Worked for 9 s' in answered
    stopped = f"""      <div class="as-turn">
        <p class="as-q">{STOPPED_Q}</p>
        {tr_done('Worked for 4 s · 1 step')}
        <div class="as-a"><p>{STOPPED_QUESTION}</p></div>
        <p class="ts">Stopped · not answered</p>
      </div>"""
    body = '\n'.join([ABOUT('Weekly pending rate', 'today 09:42'), answered, stopped])
    html = editor(an_head(ask_on=True), 'chart', ed_detail('chart'), ed_items(), dock(['September rise', 'Weekly trend'], 0, body, comp_token('Weekly pending rate')))
    return page('A question answered in a simple turn, and one never answered', html, height=1100)


# ---------- scroll (#37): the same running Plan in a longer Conversation, at the end and scrolled up ----------
SCROLL_CSS = ('.as-body--end{justify-content:flex-end;overflow:hidden}'
              '.as-new{position:sticky;bottom:4px;display:flex;justify-content:center;flex:none;margin-top:-18px;pointer-events:none}'
              '.as-new .btn{pointer-events:auto;gap:4px;padding:4px 10px;font-size:12px;line-height:16px;color:var(--text-strong);background:var(--surface);box-shadow:0 1px 3px var(--divider),0 0 0 1px var(--divider-glint)}'
              '.as-new .btn .icon{width:12px;height:12px}')

def earlier_turn():
    return f"""      <div class="as-turn">
        <p class="as-q">{SH['WK_Q']}</p>
        {tr_done('Thought for 4 s')}
        <div class="as-a">{SH['WK_A']}</div>
      </div>"""

def running_turn():
    inner = '\n        '.join([tr_done('Worked for 21 s · 5 steps'), exchange(), f'<div class="as-a"><p>{PLAN_INTRO}</p></div>',
                              plan_card([D_, R_, P_, P_, P_], [plan_foot_progress(1)], decided=True),
                              tr_working('Block author · matching each result to the discharge time of its encounter…')])
    return turn(inner)

NEW_LINE = f'<div class="as-new"><button class="btn">{ic("down")} New in the conversation</button></div>'

def scroll_screen(title_, body, at_end=False):
    head = an_head('draft', ask_on=True, title=PLAN_NAME, lede=PLAN_LEDE)
    bar = an_bar(0, counts=('0', '0'), asof='No run yet')
    html = editor(head, 'p2', plan_running_detail(1), plan_items(['done', 'running']), dock(['New analysis'], 0, body, plan_comp(True)), counts=('2', '6'), bar=bar)
    if at_end:
        html = html.replace('<div class="as-body">', '<div class="as-body as-body--end">', 1)
    out = page(title_, html, height=1000).replace('</style>', SCROLL_CSS + '</style>', 1)
    assert '.as-new{' in out and '.as-body--end{' in out
    return out

def b_scroll_follow():
    """S1 · at the end: the body is pinned to the newest line while the Plan runs; the start of the Conversation is above, out of view."""
    body = '\n'.join([ABOUT('a new analysis', 'today 13:01 · now on ' + PLAN_NAME), earlier_turn(), running_turn()])
    return scroll_screen('Scroll · following the newest line', body, at_end=True)

def b_scroll_up_new():
    """S2 · option 1: the person scrolled up to reread; the Conversation stays put and a line at the foot of the body says there is something new."""
    body = '\n'.join([ABOUT('a new analysis', 'today 13:01 · now on ' + PLAN_NAME), earlier_turn(), running_turn(), NEW_LINE])
    return scroll_screen('Scroll · scrolled up, with the New line', body)

def b_scroll_up_quiet():
    """S3 · option 3: scrolled up, the Conversation stays put and nothing says that something new arrived."""
    body = '\n'.join([ABOUT('a new analysis', 'today 13:01 · now on ' + PLAN_NAME), earlier_turn(), running_turn()])
    return scroll_screen('Scroll · scrolled up, no notice', body)

files = {
 'Main.dc.html': b_waiting(),
 'Question-Answered-Plan.dc.html': b_answered_plan(),
 'Question-Answered-Running.dc.html': b_answered_running(),
 'Question-Answered-Answer.dc.html': b_answered_answer(),
 'Scroll-Follow.dc.html': b_scroll_follow(),
 'Scroll-Up-New.dc.html': b_scroll_up_new(),
 'Scroll-Up-Quiet.dc.html': b_scroll_up_quiet(),
}
os.makedirs(OUT, exist_ok=True)
for n, s in files.items():
    open(os.path.join(OUT, n), 'w', encoding='utf-8').write(s)

now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def bd(x, y, title, h): return {'x': x, 'y': y, 'w': 1440, 'h': h, 'title': title, 'expand': 'fill'}
boards = {
 'Main.dc.html': bd(0, 0, 'Q1 · Before the Plan: the Assistant asks; the Question card is the last thing in the turn, the trace line says Waiting for your answer', 1000),
 'Question-Answered-Plan.dc.html': bd(1520, 0, 'Q2 · Answered: the Question folds into the thread where it happened (Assistant text, the person’s line); the Plan card follows, newest, waiting for Approve plan', 1000),
 'Question-Answered-Running.dc.html': bd(0, 1420, 'Q3 · Plan approved: the exchange stays above the card; the card and its trace line close the turn, nothing settled under them', 1000),
 'Scroll-Follow.dc.html': bd(0, 2940, 'S1 \u00b7 At the end: the Conversation follows the newest line while the Plan runs; the start of the thread is above, out of view (every option)', 1000),
 'Scroll-Up-New.dc.html': bd(1520, 2940, 'S2 \u00b7 Option 1: scrolled up to reread, the Conversation stays put; the line at the foot says something new arrived and takes you there', 1000),
 'Scroll-Up-Quiet.dc.html': bd(3040, 2940, 'S3 \u00b7 Option 3: scrolled up, the Conversation stays put and nothing tells you something new arrived; option 2 has no such state, it always drags you to the end', 1000),
 'Question-Answered-Answer.dc.html': bd(1520, 1420, 'Q4 · The same rule without a Plan: a simple turn folds its answered Question the same way; a turn closed before the answer reads Stopped · not answered', 1100),
}
notes = {
 't1': {'x': 0, 'y': -300, 'text': 'A stand-alone Question: while it waits, and once answered (issue #113, option 1)', 'kind': 'title1', 'maxW': 2960},
 't3': {'x': 0, 'y': 2640, 'text': 'Scroll (issue #37): the Conversation follows the newest line; what happens when you scrolled up', 'kind': 'title1', 'maxW': 4480},
 't2': {'x': 0, 'y': 1120, 'text': 'After Approve plan, and the same rule in a turn without a Plan', 'kind': 'title1', 'maxW': 2960},
}
cj = {'v': 3, 'createdOnFiles': {'v': 1, 'at': now}, 'title': 'Analysis · proposal 2026-11-05', 'launch': {'view': 'canvas'}, 'pages': [],
      'boards': boards, 'order': list(boards), 'notes': notes, 'attachments': {},
      'designSystems': [{'artifact': 'https://claude.ai/artifact/19o4VfMviVLUmAhnMyovqj', 'copiedAt': now, 'namespace': 'titration', 'title': 'Titration Design System', 'version': '1791485698-1fc9'}]}
json.dump(cj, open(os.path.join(OUT, 'canvas.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

ds = os.path.join(OUT, 'ds', 'titration')
os.makedirs(os.path.join(ds, 'components'), exist_ok=True)
for rel in ['tokens.css', 'tokens.json', 'components/bundle.css']:
    shutil.copy(os.path.join(HERE, 'design-system', rel), os.path.join(ds, rel))
shutil.copytree(os.path.join(HERE, 'design-system', 'fonts'), os.path.join(ds, 'fonts'), dirs_exist_ok=True)
print('written', list(files))
