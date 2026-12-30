import re, shutil, sys, tempfile, glob, os
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
REPO = Path("/home/andres/Helios/titration")
DS = REPO / "docs/design/mockups/design-system"
BLOB = re.compile(r"/_blob/[0-9a-f]{32}")
SHIM = "<style>x-dc,helmet{display:block}</style>"
exe = glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-1248/*/chrome-headless-shell"))[0]
with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
    tmp = Path(d)
    for f in (HERE / "project").glob("*.dc.html"):
        html = BLOB.sub("orb.svg", f.read_text(encoding="utf8")).replace("<x-dc>", SHIM + "<x-dc>", 1)
        (tmp / (f.stem[:-3] + ".html")).write_text(html, encoding="utf8")
    shutil.copyfile(HERE / "project/conversation-first.css", tmp / "conversation-first.css")
    shutil.copytree(DS, tmp / "ds" / "titration", dirs_exist_ok=True)
    shutil.copyfile(REPO / "apps/web/public/orb.svg", tmp / "orb.svg")
    (tmp / "support.js").write_text("")
    b = p.chromium.launch(executable_path=exe)
    page = b.new_page(viewport={"width": 1440, "height": 1320}, device_scale_factor=2, reduced_motion="reduce")
    for f in sorted(tmp.glob("N*.html")):
        page.goto(f.as_uri()); page.wait_for_load_state("networkidle")
        page.locator(".cv-app").first.screenshot(path=str(HERE / f"{f.stem}-full.png"))
        loc = page.locator(sys.argv[1]).first
        loc.screenshot(path=str(HERE / f"{f.stem}.png"))
        print(f.stem, loc.bounding_box())
    b.close()
