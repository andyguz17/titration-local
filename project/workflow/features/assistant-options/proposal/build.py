import sys, os, json
G = "/home/andres/Helios/titration/docs/design/mockups/conversation-first/gen/after_demo"
sys.path.insert(0, G)
from block6 import *
OUTP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "project")

CSS = """
.pp-choose{position:relative;margin:34px 0 30px;padding:22px 18px 14px;border:1.5px dashed var(--accent);border-radius:var(--radius-input)}
.pp-choose .px-proposed__h{position:absolute;left:14px;top:-10px}
.pp-choose .px-optsh{font-size:16px;line-height:22px}
.pp-choose .px-optsfoot{padding-top:12px;border-top:1px solid var(--surface-border)}
.pp-fig > .px-mini{display:block;width:520px;max-width:100%;height:auto}
"""

def inject(html):
    assert "</style>\n</helmet>" in html
    return html.replace("</style>\n</helmet>", CSS + "</style>\n</helmet>", 1)

cards = (card("Bars, highest first", "Best to rank the services", ch_hbar(), True)
         + card("Columns", "Best on a slide", ch_cols())
         + card("Against the hospital share", "Best to see who is above 18.6%", ch_div(), True)
         + card("Table with bars", "Best when the exact numbers matter", ch_table()))

choose = f'''<section class="pp-choose" aria-label="A choice for you">
        <p class="px-proposed__h">{I_STAR} The Assistant is waiting for your choice · not in the analysis yet</p>
        <h3 class="px-optsh">How should the analysis show the services?</h3>
        <p class="px-optsl">Four ways to show the share of discharges with a pending test, by service. Tick the ones you want: they go here.</p>
        <div class="px-opts" role="group" aria-label="Options">{cards}</div>
        <div class="px-optsfoot"><span>Drawn with your data, Q3 2026. Hover a chart to read its values.</span><button class="cv-pill-btn">Cancel</button><button class="cv-pill-btn">Add all</button><button class="cv-pill-btn cv-pill-btn--primary">Add the 2 chosen</button></div>
        <div class="px-more"><input type="text" aria-label="What other options to show" placeholder="None of these? Say what to try: other kinds of chart, other colours, another grouping"><button class="cv-pill-btn">{I_STAR} More options</button></div>
      </section>'''

OPEN_Q = [first_turn(), said("Show me how the services compare", top=True)]
p1 = frame(AB, doc_title="Options inside the analysis, where they will go",
    bar_title="Tests pending at discharge",
    thread="\n".join(OPEN_Q + [worked(11),
        text("<strong>Oncology is highest</strong> at 24.8%, and Obstetrics lowest at 6.4%. There are four good ways to show it, drawn in the analysis where they would go, with your data. <strong>Choose one or more</strong> and I add them.")]),
    artifact=a_art(OPT_HEAD, RUN1, INTRO + NUMS + TREND + choose + TABLE),
    placeholder="Or say which one you want in your own words", fine="An open question gets options to choose from. A precise one is done as asked.", height=1560)

def fig(cap, chart):
    return f'<figure class="cv-fig pp-fig"><figcaption class="cv-fig__label">{cap}</figcaption>{chart}</figure>'

added = ('<p class="cv-text"><strong>Oncology</strong> has the highest share, 24.8%, and is 6.2 points above the hospital; Obstetrics is 12.2 below.</p>'
         + fig("Share of discharges with a pending test, by service, highest first", ch_hbar())
         + fig("Each service against the hospital share of 18.6%, in points", ch_div()))
p2 = frame(AB, doc_title="Chosen: the two are in the analysis, in that place",
    bar_title="Tests pending at discharge",
    thread="\n".join(OPEN_Q + [worked(11),
        text("<strong>Oncology is highest</strong> at 24.8%, and Obstetrics lowest at 6.4%. There are four good ways to show it, drawn in the analysis where they would go, with your data. <strong>Choose one or more</strong> and I add them."),
        acted("You chose Bars, highest first, and Against the hospital share"), worked(9),
        text("Added both after the trend. <strong>Oncology</strong> is 6.2 points above the hospital share."),
        done('Tests pending at discharge, Q3 2026 · Version 2')]),
    artifact=a_art(OPT_HEAD, a_run("Version 2", "Added two ways to compare the services", "Today 09:05"), INTRO + NUMS + TREND + added + TABLE),
    placeholder=PH, fine=FINE, height=1480)

p3 = frame(AB, doc_title="Cancel: the analysis as it was",
    bar_title="Tests pending at discharge",
    thread="\n".join(OPEN_Q + [worked(11),
        text("<strong>Oncology is highest</strong> at 24.8%, and Obstetrics lowest at 6.4%. There are four good ways to show it, drawn in the analysis where they would go, with your data. <strong>Choose one or more</strong> and I add them."),
        acted("You cancelled the options"),
        text("Nothing was added. The analysis is as it was.")]),
    artifact=a_art(OPT_HEAD, RUN1, INTRO + NUMS + TREND + TABLE),
    placeholder=PH, fine=FINE, height=1000)

boards = [("P1-Options-In-Place.dc.html", "P1 Options inside the analysis, in the place where they will go. No Back to the analysis; Cancel instead", 1560, p1),
          ("P2-Chosen.dc.html", "P2 After Add the 2 chosen: both are in that place, as version 2", 1480, p2),
          ("P3-Cancelled.dc.html", "P3 After Cancel: the analysis as it was, still version 1", 1000, p3)]
canvas = {"boards": {}, "order": []}
x = 0
for f, t, h, html in boards:
    open(os.path.join(OUTP, f), "w", encoding="utf8", newline="\n").write(inject(html))
    canvas["boards"][f] = {"x": x, "y": 0, "w": 1440, "h": h, "title": t, "expand": "fill"}
    canvas["order"].append(f); x += 1520
json.dump(canvas, open(os.path.join(OUTP, "boards.json"), "w"), indent=1)
print(len(TABLE), TABLE[:200].replace("\n"," "), "...", TABLE[-200:].replace("\n"," "))
