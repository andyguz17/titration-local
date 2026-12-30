import sys, os, json
G = "/home/andres/Helios/titration/docs/design/mockups/conversation-first/gen/after_demo"
sys.path.insert(0, G)
from block6 import *
OUTP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "project")

CSS = """
.pf-choose{margin-top:4px;margin-bottom:30px}
.pf-leave{color:var(--text-strong);font-weight:600}
"""

def inject(html):
    assert "</style>\n</helmet>" in html
    return html.replace("</style>\n</helmet>", CSS + "</style>\n</helmet>", 1)

def block(hospital, foot_line, primary):
    return f'''<section class="px-choose pf-choose" aria-label="A choice for you">
        <p class="px-proposed__h">{I_STAR} The Assistant is waiting for your choice · the page is unchanged until you choose</p>
        <h3 class="px-optsh">Which choices should the page have?</h3>
        <p class="px-optsl">Each one becomes a control at the top of the analysis, and every figure follows it. Tick the ones you want.</p>
        <div class="px-opts" role="group" aria-label="Options">
          {fcard("Period", "On the page today · a quarter, a month or your own dates", True)}
          {fcard("Hospital", "On the page today · Northgate Main, Northgate East or both", hospital)}
          {fcard("Service", "On the page today · 7 services", True)}
          {fcard("Sent out or in house", "New · 27% of pending tests are sent out", True)}
          {fcard("Day of discharge", "New · weekdays or weekends")}
          {fcard("Ordering clinician", "", off="Your data does not say who ordered each test.")}
        </div>
        <div class="px-optsfoot"><span>{foot_line}</span><button class="cv-pill-btn">Cancel</button><button class="cv-pill-btn cv-pill-btn--primary">{primary}</button></div>
        <div class="px-more"><input type="text" aria-label="What other options to show" placeholder="None of these? Say what you want to filter by"><button class="cv-pill-btn">{I_STAR} More options</button></div>
      </section>'''

ASKED = [first_turn(), said("I want to be able to filter this", top=True), worked(7),
    text("The page already lets you choose the period, the hospital and the service. Your data allows <strong>two more</strong>, and one I cannot offer. They are at the top of the analysis, where the controls are: tick the ones you want.")]

def waiting(title, choose):
    return frame(AB, doc_title=title, bar_title="Tests pending at discharge", thread="\n".join(ASKED),
        artifact=a_art(OPT_HEAD, RUN1, choose + INTRO + NUMS + TREND + TABLE),
        placeholder="Or say what to filter by in your own words", fine="An open question gets options to choose from. A precise one is done as asked.", height=1480)

f1 = waiting("Options · the same choice for filters, inside the analysis",
    block(True, "3 on the page today, 1 new chosen.", "Use the 4 chosen"))
f2 = waiting("Options · a choice of the page unticked",
    block(False, '2 on the page today, 1 new chosen. <span class="pf-leave">Hospital leaves the page.</span>', "Use the 3 chosen"))

tool = lambda t: f'<button class="cv-tool"><strong>{t}</strong> <svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 6l4 4 4-4"/></svg></button>'
assert A_BAR.endswith("</div>")
BAR4 = A_BAR[:-6] + tool("Sent out and in house") + "</div>"
f3 = frame(AB, doc_title="Chosen: the page has the four controls", bar_title="Tests pending at discharge",
    thread="\n".join(ASKED + [acted("You chose Period, Hospital, Service, and Sent out or in house"), worked(9),
        text("The page has a fourth choice, <strong>Sent out or in house</strong>, and every figure follows it."),
        done("Tests pending at discharge, Q3 2026 · Version 2")]),
    artifact=a_art(OPT_HEAD, a_run("Version 2", "Added the choice Sent out or in house", "Today 09:05"), INTRO + NUMS + TREND + TABLE, bar=BAR4),
    placeholder=PH, fine=FINE, height=1000)

boards = [("F1-Filters-In-Place.dc.html", "1 · The choices of the page as options, inside the analysis under its controls. The ones on the page arrive ticked; Cancel leaves the page as it was", 1480, f1),
          ("F2-Filters-Unticked.dc.html", "2 · Hospital unticked: the foot says it leaves the page and the button counts what stays", 1480, f2),
          ("F3-Filters-Chosen.dc.html", "3 · After Use the 4 chosen: a fourth control at the top, Version 2", 1000, f3)]
canvas = {"boards": {}, "order": []}
x = 0
for f, t, h, html in boards:
    out = inject(html)
    assert "pf-choose" in out
    open(os.path.join(OUTP, f), "w", encoding="utf8", newline="\n").write(out)
    canvas["boards"][f] = {"x": x, "y": 0, "w": 1440, "h": h, "title": t, "expand": "fill"}
    canvas["order"].append(f); x += 1520
json.dump(canvas, open(os.path.join(OUTP, "boards.json"), "w"), indent=1)
