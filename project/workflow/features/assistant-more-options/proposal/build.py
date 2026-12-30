import sys, os, json
G = "/home/andres/Helios/titration/.claude/worktrees/assistant-more-options/docs/design/mockups/conversation-first/gen/after_demo"
sys.path.insert(0, G)
from block6 import *
OUTP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "project")

CSS = """
.pm-eyebrow{margin:0 0 6px;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--accent-text)}
.pm-eyebrow span{font-weight:400;letter-spacing:0;text-transform:none;color:var(--muted-text)}
.pm-dots{display:flex;align-items:center;justify-content:center;gap:7px;margin:16px 0 2px}
.pm-dots button{width:8px;height:8px;padding:0;border:0;border-radius:4px;background:color-mix(in srgb,var(--muted) 50%,transparent);cursor:pointer;transition:width .28s cubic-bezier(.3,.7,.3,1),background-color .28s}
.pm-dots button:hover{background:var(--muted)}
.pm-dots button.is-on{width:26px;background:var(--accent-strong)}
.pm-tray{display:flex;align-items:center;flex-wrap:wrap;gap:6px;margin-top:16px;padding:9px 10px;border-radius:var(--radius-small);background:var(--muted-soft);font-size:12px;color:var(--muted-text)}
.pm-tray strong{font-weight:600;color:var(--text-strong);margin-right:2px}
.pm-chip{display:inline-flex;align-items:center;gap:5px;height:22px;padding:0 8px;border-radius:11px;border:1px solid var(--surface-border);background:var(--bg-content);font-size:12px;color:var(--text)}
.pm-chip .icon{width:10px;height:10px;color:var(--muted)}
.pm-tray + .px-optsfoot{margin-top:10px;border-top:0;padding-top:0}
.pm-set{display:flex;align-items:baseline;gap:8px;margin:22px 0 10px;font-size:12px;color:var(--muted-text)}
.pm-set:first-of-type{margin-top:0}
.pm-set strong{font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--text-strong)}
"""

def inject(html):
    assert "</style>\n</helmet>" in html
    return html.replace("</style>\n</helmet>", CSS + "</style>\n</helmet>", 1)

SENT = "show how it changes over the weeks"
TAG = f'<p class="px-proposed__h">{I_STAR} The Assistant is waiting for your choice · not in the analysis yet</p>'
FIRST = (card("Bars, highest first", "Best to rank the services", ch_hbar(), True)
         + card("Columns", "Best on a slide", ch_cols())
         + card("Against the hospital share", "Best to see who is above 18.6%", ch_div(), True)
         + card("Table with bars", "Best when the exact numbers matter", ch_table()))
MORE = (card("Heat map by week", "Best to spot a bad week in one service", ch_heat(), True)
        + card("A small trend per service", "Best to compare the direction of each", ch_multi())
        + card("The three highest as numbers", "Best at the top of a report", ch_top3())
        + offcard("By ordering clinician", "Your data does not say who ordered each test. It can be added in Data by your integration engineer."))

def chip(name):
    return f'<span class="pm-chip">{name} {I_CLOSE}</span>'
TRAY = ('<p class="pm-tray"><strong>3 chosen</strong>' + chip("Bars, highest first") + chip("Against the hospital share") + chip("Heat map by week") + '</p>')
FIELD = f'<div class="px-more"><input type="text" aria-label="What other options to show" placeholder="None of these? Say what to try: other kinds of chart, other colours, another grouping" value="{SENT}"><button class="cv-pill-btn">{I_STAR} More options</button></div>'

def foot(all_label):
    return (TRAY + f'<div class="px-optsfoot"><span>Drawn with your data. Hover a chart to read its values.</span><button class="cv-pill-btn">Cancel</button><button class="cv-pill-btn">{all_label}</button><button class="cv-pill-btn cv-pill-btn--primary">Add the 3 chosen</button></div>' + FIELD)

def eyebrow(n, what):
    return f'<p class="pm-eyebrow">Options {n} of 2 <span>· {what}</span></p>'

def car(n, cards, label):
    on = lambda i: ' class="is-on" aria-current="true"' if i == n else ""
    return (f'<div class="px-opts" role="group" aria-label="{label}">{cards}</div>'
            f'<p class="pm-dots"><button aria-label="First options"{on(1)}></button><button aria-label="More options, over the weeks"{on(2)}></button></p>')

def block(inner):
    return f'<section class="px-choose" aria-label="A choice for you">{TAG}{inner}</section>'

c2 = block(eyebrow(2, f"you asked “{SENT}”")
    + '<h3 class="px-optsh">More ways to show the services</h3><p class="px-optsl">Three new ones, over the weeks of the quarter. What you chose before is kept.</p>'
    + car(2, MORE, "More options") + foot("Add these 3"))
c1 = block(eyebrow(1, "the first ones")
    + '<h3 class="px-optsh">How should the analysis show the services?</h3><p class="px-optsl">Four ways to show the share of discharges with a pending test, by service. Tick the ones you want: they go here.</p>'
    + car(1, FIRST, "First options") + foot("Add these 4"))
st = block('<h3 class="px-optsh">How should the analysis show the services?</h3><p class="px-optsl">Seven ways so far. Tick the ones you want: they go here.</p>'
    + '<p class="pm-set"><strong>First options</strong></p>' + f'<div class="px-opts" role="group" aria-label="First options">{FIRST}</div>'
    + f'<p class="pm-set"><strong>More options</strong> You asked: “{SENT}”</p>' + f'<div class="px-opts" role="group" aria-label="More options">{MORE}</div>'
    + foot("Add all 7"))

THREAD = "\n".join([first_turn(), said("Show me how the services compare", top=True), worked(11),
    text("<strong>Oncology is highest</strong> at 24.8%, and Obstetrics lowest at 6.4%. There are four good ways to show it, drawn in the analysis where they would go, with your data. <strong>Choose one or more</strong> and I add them."),
    sysline(f"More options asked: “{SENT}”"), worked(13),
    text("Three more, all showing the weeks, and none repeats the first four. The fourth I cannot draw: your data does not say <strong>who ordered each test</strong>, so I did not make it up.")])

def board(title, choose, h):
    return frame(AB, doc_title=title, bar_title="Tests pending at discharge", thread=THREAD,
        artifact=a_art(OPT_HEAD, RUN1, INTRO + NUMS + TREND + choose + TABLE),
        placeholder="Or say which one you want in your own words", fine="An open question gets options to choose from. A precise one is done as asked.", height=h)

boards = [("M1-Pages-New.dc.html", "A · One set at a time. After asking for more: the new ones, page 2 of 2. What is chosen is always named above the buttons", 1700, board("More options, one set at a time", c2, 1700)),
          ("M2-Pages-First.dc.html", "A · The arrow goes back to the first four: the two ticks are still there and can be changed", 1700, board("Back to the first options", c1, 1700)),
          ("M3-One-List.dc.html", "B · Everything in one list: the first four, then the new ones under them. Nothing hidden, more scrolling", 2260, board("More options, in one list", st, 2260))]
canvas = {"boards": {}, "order": []}
x = 0
for f, t, h, html in boards:
    open(os.path.join(OUTP, f), "w", encoding="utf8", newline="\n").write(inject(html))
    canvas["boards"][f] = {"x": x, "y": 0, "w": 1440, "h": h, "title": t, "expand": "fill"}
    canvas["order"].append(f); x += 1520
json.dump(canvas, open(os.path.join(OUTP, "boards.json"), "w"), indent=1)
