"""Proposal boards for analysis-new-mark: what a changed part carries. Derived from A16 (Proposed-Kept-A)."""
import json, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = "/home/andres/Helios/titration/docs/design/mockups/conversation-first/project"
OUTP = os.path.join(HERE, "project")
base = open(os.path.join(SRC, "Proposed-Kept-A.dc.html"), encoding="utf8").read()

NOTE_OLD = "Added the table of tests most often pending<i>Today 09:14</i>"
NOTE_NEW = "Added the table of tests and put the services in order<i>Today 09:14</i>"
COUNT_OLD = '<span class="px-seen"><b></b>1 new in this version</span>'
CHART_OPEN = '<p class="cv-text"><strong>Oncology</strong> is the highest service'
CHART_CLOSE = '</figure>\n        <section class="px-new-a" aria-label="New in this version">'
for s in (NOTE_OLD, COUNT_OLD, CHART_OPEN, CHART_CLOSE):
    assert base.count(s) == 1, s

def board(count, chart_tag):
    h = base.replace(NOTE_OLD, NOTE_NEW).replace(COUNT_OLD, f'<span class="px-seen"><b></b>{count}</span>')
    if chart_tag:
        h = h.replace(CHART_OPEN, f'<section class="px-new-a" aria-label="{chart_tag}"><p class="px-new-a__tag">{chart_tag}</p>' + CHART_OPEN)
        h = h.replace(CHART_CLOSE, '</figure>\n        </section>\n        <section class="px-new-a" aria-label="New in this version">')
    return h

boards = [
 ("N1-Changed-Says-New.dc.html", "A · A part the version changed carries the same mark as one it added: New in version 2. The line counts both", board("2 new in this version", "New in version 2")),
 ("N2-Changed-Says-Changed.dc.html", "B · A changed part says Changed in version 2, an added one New in version 2. The line counts each: 1 new, 1 changed", board("1 new, 1 changed", "Changed in version 2")),
 ("N3-Only-Added.dc.html", "C · Only what the version added is marked. The chart it changed carries nothing", board("1 new in this version", None)),
]
canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-15T18:00:00Z"}, "title": "Analysis · proposal 2026-12-15 · the mark on a changed part",
          "launch": {"view": "canvas"}, "pages": [], "boards": {}, "order": []}
x = 0
for f, t, html in boards:
    open(os.path.join(OUTP, f), "w", encoding="utf8", newline="\n").write(html)
    canvas["boards"][f] = {"x": x, "y": 0, "w": 1440, "h": 1320, "title": t, "expand": "fill"}
    canvas["order"].append(f); x += 1520
json.dump(canvas, open(os.path.join(OUTP, "canvas.json"), "w"), indent=1)
shutil.copyfile(os.path.join(SRC, "conversation-first.css"), os.path.join(OUTP, "conversation-first.css"))
