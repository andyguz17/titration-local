import shutil, tempfile, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
MOCK = Path("/home/andres/Helios/titration/docs/design/mockups")
from playwright.sync_api import sync_playwright
exe = next(Path.home().glob(".cache/ms-playwright/chromium_headless_shell-1248/*/chrome-headless-shell"))
with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
    tmp = Path(d)
    for f in (HERE/"project").glob("*.dc.html"):
        (tmp/(f.stem[:-3]+".html")).write_text(f.read_text(encoding="utf8").replace("<x-dc>", "<style>x-dc,helmet{display:block}</style><x-dc>", 1), encoding="utf8")
    shutil.copyfile(HERE/"project"/"conversation-first.css", tmp/"conversation-first.css")
    shutil.copytree(MOCK/"design-system", tmp/"ds"/"titration")
    (tmp/"support.js").write_text("")
    b = p.chromium.launch(executable_path=str(exe))
    pg = b.new_page(viewport={"width": 900, "height": 620}, device_scale_factor=2, reduced_motion="reduce")
    for f in sorted(tmp.glob("Text-*.html")):
        pg.goto(f.as_uri()); pg.wait_for_load_state("networkidle")
        pg.locator(".pp-wrap").screenshot(path=str(HERE/(f.stem+".png")))
        print(f.stem)
    b.close()
