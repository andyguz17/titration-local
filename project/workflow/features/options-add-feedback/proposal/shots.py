# Stage the proposal boards for a plain browser, measure, and capture stills of the loop at given seconds.
import sys, shutil, re, json
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
M = Path("/home/andres/Helios/titration/docs/design/mockups")
tmp = Path(sys.argv[1]); out = Path(sys.argv[2]); times = [float(t) for t in sys.argv[3:]]
tmp.mkdir(parents=True, exist_ok=True); out.mkdir(parents=True, exist_ok=True)
for f in (HERE / "project").glob("*.dc.html"):
    h = f.read_text(encoding="utf8").replace("<x-dc>", "<style>x-dc,helmet{display:block}</style><x-dc>", 1)
    h = re.sub(r"/_blob/[0-9a-f]{32}", "logo.png", h)
    (tmp / (f.stem[:-3] + ".html")).write_text(h, encoding="utf8")
shutil.copyfile(HERE / "project" / "conversation-first.css", tmp / "conversation-first.css"); shutil.copyfile(HERE / "project" / "proposal.css", tmp / "proposal.css")
shutil.copytree(M / "design-system", tmp / "ds" / "titration", dirs_exist_ok=True)
shutil.copyfile("/home/andres/Helios/titration/packages/ui/src/logo.png", tmp / "logo.png")
(tmp / "support.js").write_text("")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=str(Path.home() / ".cache/ms-playwright/chromium_headless_shell-1259/chrome-headless-shell-linux64/chrome-headless-shell"))
    pg = b.new_page(viewport={"width": 1440, "height": 1080})
    for name in ["Add-Chosen"]:
        pg.goto((tmp / f"{name}.html").as_uri()); pg.wait_for_load_state("networkidle")
        seek = "t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=(t*1000)%(a.effect.getComputedTiming().duration||1e9)})"
        pg.evaluate(seek, 1.0)
        r=lambda sel:pg.evaluate("""s=>{const a=document.querySelector('.cv-app').getBoundingClientRect(),e=document.querySelector(s).getBoundingClientRect();return [e.left-a.left,e.top-a.top,e.width,e.height]}""",sel)
        m={"rects":{"t1":r(".oa-s1b .px-oc__thumb.is-ticked"),"c2":r(".oa-s1b .px-card.is-on:nth-of-type(3)"),"btn":r(".oa-s1 .cv-pill-btn--primary")}}
        pg.evaluate(seek, 10.0)
        m["rects"]["f1"]=r(".oa-f1 svg"); m["rects"]["f2"]=r(".oa-f2 svg")
        m["slotH"]=pg.evaluate("document.querySelector('.oa-slot').scrollHeight")
        m["final"]=pg.evaluate("[document.querySelector('.oa-scroll').scrollHeight, document.querySelector('.cv-artf__body').clientHeight, document.querySelector('.oa-slot').offsetTop]")
        print(name, json.dumps(m)); (HERE/"measure.new.json").write_text(json.dumps(m))
        for t in times:
            pg.evaluate(seek, t)
            pg.screenshot(path=str(out / f"{name}-{t:04.1f}.png"))
    b.close()
