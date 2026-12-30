"""Proposal boards: the bar of a block on text (report-studio-page briefing, 2026-12-15)."""
import re, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
MOCK = Path("/home/andres/Helios/titration/docs/design/mockups")
PROJECT = MOCK / "conversation-first" / "project"
src = (PROJECT / "Report-Text.dc.html").read_text(encoding="utf8")
parts = (PROJECT / "Report-Parts.dc.html").read_text(encoding="utf8")
m = re.search(r'<div class="px-blk__tools".*?</div>', parts, re.S)
TOOLS = m.group(0)
CUR = '<svg class="pp-cur" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 2l11 9-5 .6 2.8 5.6-2 1-2.8-5.6L4 16z"/></svg>'
CSS = """
.pp-cur{position:absolute;right:120px;top:22px;width:20px;height:20px;fill:var(--text-strong);stroke:var(--cv-sheet);stroke-width:1;z-index:5}
.px-typed .px-blk__tools{right:-1px;top:-44px}
.px-typed.is-on{cursor:text}
.pp-wrap{padding:56px 48px 40px;background:var(--bg-content)}
.pp-wrap .cv-doc{margin:0 auto}
.px-blk.pp-text{margin-top:46px}
"""
def tools(label):
    return TOOLS.replace("<span>From the analysis</span>", f"<span>{label}</span>" if label else "").replace('class="px-blk__tools"', 'class="px-blk__tools' + ('' if label else ' pp-nolabel') + '"')
CSS += ".px-blk__tools.pp-nolabel{padding-left:2px}\n"

art = re.search(r'<article class="cv-doc px-doc1">.*?</article>', src, re.S).group(0)
TYPED_OPEN = '<div class="px-typed"><span class="px-typed__by">Typed by you</span>'
FD = re.search(r'<h4>For decision</h4><p>.*?</p>', art, re.S).group(0)
# keep only what surrounds the two texts: title, typed, the summary, the table, For decision, Source
def trim(a):
    a = re.sub(r'<div class="cv-nums.*?(?=<figure class="cv-fig")', '', a, count=1, flags=re.S)
    a = re.sub(r'<figure class="cv-fig">.*?</figure>', '', a, count=1, flags=re.S)  # the trend chart
    return a
def board(typed_on=None, fd_label=None, fd_on=False):
    a = trim(art)
    if typed_on is not None:
        a = a.replace(TYPED_OPEN, '<div class="px-typed is-on">' + tools(typed_on) + CUR + '<span class="px-typed__by">Typed by you</span>')
    if fd_on:
        a = a.replace(FD, f'<div class="px-blk is-on pp-text">{tools(fd_label)}{CUR}{FD}</div>')
    return a
BOARDS = {
    "Text-A-Typed": ("A · your text under the pointer", board(typed_on="")),
    "Text-A-Assistant": ("A · the Assistant's text under the pointer", board(fd_on=True, fd_label="Written by the Assistant")),
    "Text-B-Assistant": ("B · the Assistant's text, no label", board(fd_on=True, fd_label="")),
    "Text-C-None": ("C · text has no bar", board()),
}
head = src[:src.index('<div class="cv-app"')].replace("</style>\n</helmet>", CSS + "</style>\n</helmet>")
tail = src[src.index("</x-dc>"):]
out = HERE / "project"; out.mkdir(exist_ok=True)
for name, (title, a) in BOARDS.items():
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head)
    t = re.sub(r'"width":1440,"height":\d+', '"width":900,"height":780', tail)
    (out / f"{name}.dc.html").write_text(h + f'<div class="pp-wrap">{a}</div>\n' + t, encoding="utf8")
shutil.copyfile(PROJECT / "conversation-first.css", out / "conversation-first.css")
print(list(BOARDS))
