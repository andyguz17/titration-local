# Proposal canvas "Analysis · proposal 2026-12-22" (issue #778): what the person sees between
# "Add the N chosen" and the new version, and where the page of the analysis ends.
# Two boards with CSS-only motion on a loop, composed from the real generator (block6).
# Usage: python3 -I build.py [<orb url>] [<scroll px>] [<pointer x> <pointer y>]
import sys, os, re, json, shutil
G = "/home/andres/Helios/titration/docs/design/mockups/conversation-first/gen/after_demo"
sys.path.insert(0, G)
from block6 import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUTP = os.path.join(HERE, "project")
ORB_URL = sys.argv[1] if len(sys.argv) > 1 else ORB
SCROLL = int(sys.argv[2]) if len(sys.argv) > 2 else 480
PX, PY = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (330, 800)

H = 1080
L = 14.0          # the loop, in seconds
PRESS = 2.0       # the click
OPEN = 2.4        # the page goes to the place and the space opens
FLY1, FLY2 = 3.0, 3.4   # each chosen option leaves the box
FLIGHT = 0.9
GONE = 4.6        # the box goes, the line of work takes over
DRAWN = 8.6       # the new version is drawn
END = 13.6
M = json.load(open(os.path.join(HERE, "measure.json"))) if os.path.exists(os.path.join(HERE, "measure.json")) else {}
SLOT_H = M.get("slotH", 560)
R = M.get("rects", {"t1": [150, 820, 70, 46], "c2": [112, 574, 368, 232], "f1": [566, 240, 842, 250], "f2": [566, 510, 842, 250]})
pc = lambda t: f"{t / L * 100:.2f}%"


def shown(name, a, b):
    """Keyframes: visible from a to b seconds, cut in and out."""
    f = 0.12
    steps = []
    if a > 0:
        steps += [f"0%,{pc(a)}{{opacity:0;visibility:hidden}}"]
        steps += [f"{pc(a + f)}{{opacity:1;visibility:visible}}"]
    else:
        steps += ["0%{opacity:1;visibility:visible}"]
    steps += [f"{pc(b)}{{opacity:1;visibility:visible}}", f"{pc(b + f)},100%{{opacity:0;visibility:hidden}}"]
    return f"@keyframes {name}{{{''.join(steps)}}}"


def kf(name, steps):
    return "@keyframes " + name + "{" + "".join(f"{pc(t)}{{{v}}}" for t, v in steps) + ("" if steps[-1][0] >= L else "100%{" + steps[-1][1] + "}") + "}"


FOLD = "left:-1px;width:4px;top:-6px;bottom:9px"
FULL = "left:-12px;width:calc(100% + 24px);top:-14px;bottom:0"
_D = "#000 0 5px,#0000 5px 9px"
MASK = (f"repeating-linear-gradient(90deg,{_D}) 0 0/100% 1.5px no-repeat,repeating-linear-gradient(90deg,{_D}) 0 100%/100% 1.5px no-repeat,"
        f"repeating-linear-gradient(180deg,{_D}) 0 0/1.5px 100% no-repeat,repeating-linear-gradient(180deg,{_D}) 100% 0/1.5px 100% no-repeat")


def box_(r):
    return f"left:{r[0]:.0f}px;top:{r[1]:.0f}px;width:{r[2]:.0f}px;height:{r[3]:.0f}px"


def flight(name, src, dst, t):
    """One chosen option leaves the box, crosses to its place, drops and settles (the motion of board A15)."""
    d2 = [dst[0], dst[1] + 5, dst[2], dst[3]]
    return (f"@keyframes {name}{{0%,{pc(t - .25)}{{{box_(src)};opacity:0;transform:none;animation-timing-function:ease-out}}"
            f"{pc(t)}{{{box_(src)};opacity:1;transform:scale(1.04) rotate(-1deg);animation-timing-function:cubic-bezier(.5,0,.2,1)}}"
            f"{pc(t + FLIGHT * .78)}{{{box_([dst[0], dst[1] - 10, dst[2], dst[3]])};opacity:1;transform:scale(1.02) rotate(0deg);animation-timing-function:ease-in}}"
            f"{pc(t + FLIGHT * .9)}{{{box_(d2)};opacity:1;transform:scale(.995);animation-timing-function:ease-out}}"
            f"{pc(t + FLIGHT)}{{{box_(dst)};opacity:1;transform:none}}"
            f"{pc(t + FLIGHT + .3)},100%{{{box_(dst)};opacity:0;transform:none}}}}")


def landed(name, t):
    return f"@keyframes {name}{{0%,{pc(t + FLIGHT)}{{opacity:0}}{pc(t + FLIGHT + .3)},{pc(END)}{{opacity:1}}{pc(END + .1)},100%{{opacity:0}}}}"


def css(variant):
    k = [shown("oa-s1", 0, PRESS), shown("oa-s1b", PRESS, GONE), shown("oa-s2", GONE, DRAWN), shown("oa-s3", DRAWN, END),
         shown("oa-r1", 0, DRAWN), shown("oa-r2", DRAWN, END),
         flight("oa-g1", R["t1"], R["f1"], FLY1), flight("oa-g2", R["c2"], R["f2"], FLY2), landed("oa-f1", FLY1), landed("oa-f2", FLY2),
         f"@keyframes oa-left1{{0%,{pc(FLY1)}{{opacity:1}}{pc(FLY1 + .1)},100%{{opacity:.25}}}}",
         f"@keyframes oa-left2{{0%,{pc(FLY2)}{{opacity:1}}{pc(FLY2 + .1)},100%{{opacity:.25}}}}",
         kf("oa-slot", [(0, "max-height:0"), (OPEN, "max-height:0;animation-timing-function:cubic-bezier(.3,0,.2,1)"), (OPEN + .6, f"max-height:{SLOT_H}px"), (END, f"max-height:{SLOT_H}px"), (END + .1, "max-height:0")]),
         kf("sp", [(0, "opacity:0"), (OPEN, "opacity:0"), (OPEN + .25, "opacity:1"), (DRAWN, "opacity:1"), (DRAWN + .3, "opacity:0")]),
         kf("ln", [(0, "opacity:0;" + FULL), (DRAWN - .1, "opacity:0;" + FULL), (DRAWN, "opacity:1;" + FULL + ";animation-timing-function:ease-in-out"),
                   (DRAWN + .3, "opacity:1;" + FULL + ";animation-timing-function:cubic-bezier(.6,0,.35,1)"), (DRAWN + .85, "opacity:1;" + FOLD),
                   (DRAWN + .9, "opacity:0;" + FOLD), (END, "opacity:0;" + FOLD), (L, "opacity:0;" + FULL)]),
         kf("fb", [(0, "opacity:0"), (DRAWN + .84, "opacity:0"), (DRAWN + .9, "opacity:1;animation-timing-function:ease-out"), (DRAWN + 1.8, "opacity:0")]),
         kf("rl", [(0, "opacity:0"), (DRAWN + .85, "opacity:0"), (DRAWN + .9, "opacity:1"), (END, "opacity:1"), (END + .1, "opacity:0")]),
         kf("tg", [(0, "opacity:0;transform:scale(.5)"), (DRAWN + .9, "opacity:0;transform:scale(.5)"), (DRAWN + 1.05, "opacity:1;transform:scale(1.12)"),
                   (DRAWN + 1.15, "opacity:1;transform:scale(.97)"), (DRAWN + 1.25, "opacity:1;transform:none"), (END, "opacity:1;transform:none"), (END + .1, "opacity:0;transform:none")]),
         "@keyframes spin{to{transform:rotate(360deg)}}", "@keyframes tgflow{from{background-position:0 0}to{background-position:200% 0}}", "@keyframes flow{from{transform:translateY(-50%)}to{transform:none}}",
         f"@keyframes oa-scroll{{0%,{pc(OPEN)}{{transform:none;animation-timing-function:cubic-bezier(.3,0,.2,1)}}{pc(OPEN + .6)},{pc(END)}{{transform:translateY(-{SCROLL}px)}}{pc(END + .1)},100%{{transform:none}}}}",
         f"@keyframes oa-ptr{{0%,{pc(.6)}{{transform:translate({PX - 150}px,{PY - 260}px);opacity:0}}{pc(.9)}{{transform:translate({PX - 150}px,{PY - 260}px);opacity:1;animation-timing-function:cubic-bezier(.4,0,.2,1)}}{pc(PRESS - .2)}{{transform:translate({PX}px,{PY}px) scale(1);opacity:1}}{pc(PRESS)}{{transform:translate({PX}px,{PY}px) scale(.82);opacity:1}}{pc(PRESS + .2)},{pc(PRESS + .9)}{{transform:translate({PX}px,{PY}px) scale(1);opacity:1}}{pc(PRESS + 1.3)},100%{{transform:translate({PX + 40}px,{PY + 30}px);opacity:0}}}}"]
    A = f"{L}s linear infinite"
    return "\n".join(k) + f"""
.cv-app.oa{{position:relative;height:{H}px;min-height:0;overflow:hidden}}
.oa .cv-split,.oa .cv-rail{{height:{H}px;box-sizing:border-box}}
.oa .cv-artf,.oa .cv-main{{min-height:0}}
.oa .cv-artf__body{{min-height:0;overflow:hidden}}
.oa-stack{{position:relative;flex:1;min-height:0}}
.oa-stack > .cv-thread{{position:absolute;top:0;left:0;right:0;margin:0 auto;opacity:0;visibility:hidden;animation-duration:{L}s;animation-timing-function:linear;animation-iteration-count:infinite}}
.oa-stack > .oa-s1{{animation-name:oa-s1}}.oa-stack > .oa-s1b{{animation-name:oa-s1b}}.oa-stack > .oa-s2{{animation-name:oa-s2}}
.oa-stack > .oa-s3{{opacity:1;visibility:visible;animation-name:oa-s3}}
.oa-rl{{display:grid}}.oa-rl > *{{grid-area:1/1}}
.oa-r1{{opacity:0;visibility:hidden;animation:oa-r1 {A}}}.oa-r2{{animation:oa-r2 {A}}}
.oa-scroll{{transform:translateY(-{SCROLL}px);animation:oa-scroll {A}}}
.oa-slot{{overflow:hidden;margin:0 -14px 22px;padding:0 14px;animation:oa-slot {A}}}
.st{{position:relative;margin:46px 0 0;padding:22px 18px 26px}}.st *{{box-sizing:border-box}}
.st .cv-fig{{margin:0}}.st .cv-fig + .cv-fig{{margin-top:22px}}
.lb,.tg{{position:absolute;margin:0;font-size:11px;font-weight:600;color:var(--accent-text);white-space:nowrap}}
.lb{{left:4px;top:-24px;padding:0 8px;line-height:18px;display:inline-flex;gap:6px;align-items:center;background:var(--cv-sheet);opacity:0;animation:sp {A}}}
.lb img{{width:12px;height:12px;animation:cv-breathe 1.6s ease-in-out infinite}}
.tg{{left:18px;top:-6px;padding:2px 8px;line-height:16px;border-radius:4px;color:var(--text-strong);background:linear-gradient(90deg,color-mix(in srgb,#7c6cff 20%,var(--cv-sheet)),color-mix(in srgb,#e35d8a 20%,var(--cv-sheet)),color-mix(in srgb,#f39c2d 20%,var(--cv-sheet)),color-mix(in srgb,#e35d8a 20%,var(--cv-sheet)),color-mix(in srgb,#7c6cff 20%,var(--cv-sheet)));background-size:200% 100%;transform-origin:0 50%;animation:tg {A},tgflow 14s linear infinite}}
.rl{{position:absolute;left:0;top:-6px;bottom:10px;width:2.5px;border-radius:2px;overflow:hidden;animation:rl {A}}}
.flow{{position:absolute;left:0;right:0;top:0;height:400%;background:linear-gradient(#7c6cff,#e35d8a,#f39c2d,#e35d8a,#7c6cff,#e35d8a,#f39c2d,#e35d8a,#7c6cff);animation:flow 14s linear infinite}}
.sp{{position:absolute;inset:-14px -12px 0;overflow:hidden;border-radius:4px;opacity:0;-webkit-mask:{MASK};mask:{MASK};animation:sp {A}}}
.spin{{position:absolute;left:50%;top:50%;width:1400px;height:1400px;margin:-700px 0 0 -700px;border-radius:50%;background:conic-gradient(from 300deg,#7c6cff,#e35d8a,#f39c2d,#e35d8a,#7c6cff);animation:spin 14s linear infinite}}
.ln{{position:absolute;{FOLD};opacity:0;pointer-events:none;animation:ln {A}}}
.ln svg{{position:absolute;inset:0;width:100%;height:100%;overflow:visible;fill:none}}.ln rect{{width:calc(100% - 3px);height:calc(100% - 3px);stroke:url(#gP);stroke-width:2}}
.fb{{position:absolute;left:-1.5px;top:-6px;bottom:10px;width:5px;border-radius:3px;background:linear-gradient(#7c6cff,#e35d8a,#f39c2d);box-shadow:0 0 12px #7c6cff88;opacity:0;animation:fb {A}}}
.oa-f1{{animation:oa-f1 {A}}}.oa-f2{{animation:oa-f2 {A}}}
.oa-g{{position:absolute;z-index:80;box-sizing:border-box;padding:7.5px 9.5px;border:2.5px solid;border-image:linear-gradient(120deg,#7c6cff,#e35d8a 55%,#f39c2d) 1;background:var(--cv-sheet);box-shadow:var(--cv-float);overflow:hidden;opacity:0;pointer-events:none}}
.oa-g svg{{display:block;width:100%;height:100%}}
.oa-g1{{animation:oa-g1 {A}}}.oa-g2{{animation:oa-g2 {A}}}
.oa-ptr{{position:absolute;z-index:90;left:0;top:0;width:22px;height:22px;opacity:0;transform-origin:4px 3px;pointer-events:none;fill:var(--text-strong);stroke:var(--cv-sheet);stroke-width:1.2;animation:oa-ptr {A}}}
.oa-busy .px-card.is-on{{animation:oa-left2 {A}}}
.oa-busy .px-oc__thumb.is-ticked:first-child{{animation:oa-left1 {A}}}
.oa-busy .cv-pill-btn--primary .cv-spin{{width:12px;height:12px;border-color:color-mix(in srgb,var(--on-accent) 35%,transparent);border-top-color:var(--on-accent)}}
@media (prefers-reduced-motion:reduce){{.oa-stack > .cv-thread,.oa-r1,.oa-r2,.oa-scroll,.oa-slot,.lb,.lb img,.tg,.rl,.flow,.sp,.spin,.ln,.fb,.oa-f1,.oa-f2,.oa-g,.oa-ptr,.oa-busy .px-card.is-on,.oa-busy .px-oc__thumb{{animation:none}}}}
"""


# The two charts at the size the page of an analysis draws a chart (the trend above them), not the small drawing of the box.
def page_hbar():
    o = ""
    for i, (n, v) in enumerate(SVC):
        y = 4 + i * 24
        w = v * 17
        o += f'<text x="0" y="{y + 11}">{n}</text><rect x="150" y="{y}" width="{w:.0f}" height="14" rx="2" {S1}/><text class="v" x="{150 + w + 8:.0f}" y="{y + 11}">{v}%</text>'
    return f'<svg class="cv-chart oa-chart" viewBox="0 0 708 174" role="img" aria-label="Bars by service, Oncology highest at 24.8%">{o}</svg>'


def page_div():
    avg, cx = 18.6, 420
    o = f'<path class="g" d="M{cx} 0V172"/><text x="{cx}" y="190" text-anchor="middle">18.6% hospital</text>'
    for i, (n, v) in enumerate(SVC):
        y = 4 + i * 24
        d = v - avg
        w = abs(d) * 17
        x = cx if d >= 0 else cx - w
        tx = x + w + 8 if d >= 0 else x - 8
        o += f'<text x="0" y="{y + 11}">{n}</text><rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="14" rx="2" {S2 if d >= 0 else S1}/><text class="v" x="{tx:.0f}" y="{y + 11}" text-anchor="{"start" if d >= 0 else "end"}">{d:+.1f}</text>'
    return f'<svg class="cv-chart oa-chart" viewBox="0 0 708 194" role="img" aria-label="Each service against the hospital share of 18.6%">{o}</svg>'


TICKED = options_box(FIRST, view=2, ticked=(0, 2))
FOOT = box_foot(2, 4)
assert FOOT in TICKED
OFF = ('<button class="cv-pill-btn" disabled>Cancel</button><button class="cv-pill-btn" disabled>Add all 4</button>'
       '<button class="cv-pill-btn cv-pill-btn--primary" disabled><i class="cv-spin"></i> Add the 2 chosen</button>')
WORDS = "Adding the 2 chosen to the analysis"
SENDING = TICKED.replace(FOOT, "<span></span>" + OFF).replace('class="px-askq px-oc"', 'class="px-askq px-oc oa-busy"')
CHOSE = acted("You chose Bars, highest first, and Against the hospital share")
AFTER = [CHOSE, worked(9), text("Added both after the trend. <strong>Oncology</strong> is 6.2 points above the hospital share."),
         done("Tests pending at discharge, Q3 2026 · Version 2")]


def layer(cls, parts):
    return f'<div class="cv-col cv-thread {cls}">\n' + "\n".join(CHOICE_ASKED + parts) + "\n</div>"


CAP1 = "Share of discharges with a pending test, by service, highest first"
CAP2 = "Each service against the hospital share of 18.6%, in points"
NEW = ('<div class="oa-slot"><section class="st" aria-label="The parts on the page">'
       f'<figure class="cv-fig oa-f1"><figcaption class="cv-fig__label">{CAP1}</figcaption>{page_hbar()}</figure>'
       f'<figure class="cv-fig oa-f2"><figcaption class="cv-fig__label">{CAP2}</figcaption>{page_div()}</figure>'
       '<div class="sp"><i class="spin"></i></div><div class="rl"><i class="flow"></i></div>'
       '<div class="ln"><svg aria-hidden="true"><defs><linearGradient id="gP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c6cff"/><stop offset=".55" stop-color="#e35d8a"/><stop offset="1" stop-color="#f39c2d"/></linearGradient></defs><rect x="1.5" y="1.5" rx="4"/></svg></div><i class="fb"></i>'
       f'<p class="lb"><img src="{ORB}" alt=""> Being added to the analysis</p><p class="tg">New in version 2</p></section></div>')
RUN2 = a_run("Version 2", "Added two ways to compare the services", "Today 09:05", extra='<span class="px-seen"><b></b>1 new in this version</span>')
RUNS = ('<div class="oa-rl">' + RUN1.replace('class="cv-runline"', 'class="cv-runline oa-r1"', 1)
        + RUN2.replace('class="cv-runline"', 'class="cv-runline oa-r2"', 1) + '</div>')
PTR = (f'<div class="oa-g oa-g1" aria-hidden="true">{page_hbar()}</div><div class="oa-g oa-g2" aria-hidden="true">{page_div()}</div>'
       '<svg class="oa-ptr" viewBox="0 0 22 22" aria-hidden="true"><path d="M4 3l13 6.2-5.4 1.9L9.6 16.6z"/></svg>')


def board(variant, title):
    layers = [layer("oa-s1", [TICKED]), layer("oa-s1b", [SENDING]), layer("oa-s2", [CHOSE, live(WORDS)]), layer("oa-s3", AFTER)]
    html = frame(AB, doc_title=title, bar_title="Tests pending at discharge", thread="@@THREAD@@",
                 artifact=a_art(OPT_HEAD, RUNS, '<div class="oa-scroll">' + INTRO + NUMS + TREND + NEW + TABLE + '</div>'),
                 placeholder=PH, fine="&nbsp;", height=H)
    html, n = re.subn(r'<div class="cv-col cv-thread">\s*@@THREAD@@\s*</div>', lambda m: '<div class="oa-stack">\n' + "\n".join(layers) + "\n</div>", html)
    assert n == 1
    assert html.count('<div class="cv-app"') == 1
    html = html.replace('<div class="cv-app"', '<div class="cv-app oa"', 1)
    i = html.rindex("</div>\n</x-dc>")
    html = html[:i] + PTR + "\n" + html[i:]
    link = '<link rel="stylesheet" href="conversation-first.css">'
    assert html.count(link) == 1
    html = html.replace(link, link + '\n<link rel="stylesheet" href="proposal.css">', 1)
    open(os.path.join(OUTP, "proposal.css"), "w", encoding="utf8", newline="\n").write(css(variant))
    return html.replace(ORB, ORB_URL)


for old in ("Box-Held.dc.html",):
    if os.path.exists(os.path.join(OUTP, old)):
        os.remove(os.path.join(OUTP, old))
STILL = options_board("Before: two options ticked", CHOICE_ASKED + [TICKED], height=H).replace(ORB, ORB_URL)
boards = [
    ("Main.dc.html", "Before, still: two options ticked, the page of the analysis at its top", STILL),
    ("Add-Chosen.dc.html", "Add the 2 chosen, as a preview is added: the page goes to the place, the frame opens, each chosen option travels from the box and settles; the frame keeps turning while the Assistant adds them and folds into the mark when version 2 is drawn (motion, on a loop)", board("a", "Adding the chosen · they travel to their place")),
]
canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-22T15:00:00Z"}, "title": "Analysis · proposal 2026-12-22",
          "launch": {"view": "canvas"}, "pages": [], "boards": {}, "order": [],
          "notes": {"t1": {"x": 0, "y": -300, "kind": "title1", "maxW": 2960,
                           "text": "Issue 778 · adding the chosen options: what is seen while it works, and where the page ends"}},
          "designSystems": []}
x = 0
for f, t, html in boards:
    assert "cv-app" in html
    open(os.path.join(OUTP, f), "w", encoding="utf8", newline="\n").write(html)
    canvas["boards"][f] = {"x": x, "y": 0, "w": 1440, "h": H, "title": t}
    canvas["order"].append(f)
    x += 1520
json.dump(canvas, open(os.path.join(OUTP, "canvas.json"), "w"), indent=1)
shutil.copyfile("/home/andres/Helios/titration/docs/design/mockups/conversation-first/project/conversation-first.css", os.path.join(OUTP, "conversation-first.css"))
print("ok", [len(h) for _, _, h in boards])
