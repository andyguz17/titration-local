# Stage the proposal boards for a plain browser (a small stand-in for the canvas runtime) and capture stills.
# Usage: uv run --with playwright python shots.py <stage dir> <out dir>
import sys, shutil, re, glob
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
tmp = Path(sys.argv[1]); out = Path(sys.argv[2])
tmp.mkdir(parents=True, exist_ok=True); out.mkdir(parents=True, exist_ok=True)
SHIM = r"""
window.addEventListener('DOMContentLoaded', () => {
  class DCLogic { constructor() { this.state = {}; this.props = {}; } setState() {} }
  const src = document.querySelector('script[data-dc-script]').textContent;
  const vals = new Function('DCLogic', src + '; return new Component().renderVals();')(DCLogic);
  const look = (scope, path) => { path = path.trim(); if (path === 'true') return true; if (path === 'false') return false; let v = scope; for (const k of path.split('.')) { if (v == null) return undefined; v = v[k]; } return v; };
  const fill = (s, scope) => s.replace(/\{\{(.*?)\}\}/g, (m, p) => { const v = look(scope, p); return v == null || typeof v === 'function' ? '' : v; });
  const walk = (node, scope) => {
    if (node.nodeType === 3) { node.nodeValue = fill(node.nodeValue, scope); return; }
    if (node.nodeType !== 1) return;
    const tag = node.localName;
    if (tag === 'sc-for') {
      const list = look(scope, node.getAttribute('list').replace(/[{}]/g, '')) || []; const as = node.getAttribute('as');
      const made = [];
      for (const item of list) for (const ch of [...node.childNodes]) { const c = ch.cloneNode(true); node.parentNode.insertBefore(c, node); made.push([c, Object.assign(Object.create(scope), { [as]: item })]); }
      node.remove(); made.forEach(([c, s]) => walk(c, s)); return;
    }
    if (tag === 'sc-if') {
      const on = look(scope, node.getAttribute('value').replace(/[{}]/g, ''));
      const kids = on ? [...node.childNodes] : [];
      kids.forEach((c) => node.parentNode.insertBefore(c, node)); node.remove(); kids.forEach((c) => walk(c, scope)); return;
    }
    for (const a of [...node.attributes]) if (a.value.includes('{{')) { if (/^on/i.test(a.name)) node.removeAttribute(a.name); else node.setAttribute(a.name, fill(a.value, scope)); }
    [...node.childNodes].forEach((c) => walk(c, scope));
  };
  walk(document.querySelector('x-dc'), vals);
  document.body.dataset.ready = '1';
});
"""
for f in (HERE / "project").glob("*.dc.html"):
    h = f.read_text(encoding="utf8").replace("<x-dc>", "<style>x-dc,helmet{display:block}</style><x-dc>", 1)
    (tmp / (f.stem[:-3] + ".html")).write_text(h, encoding="utf8")
shutil.copyfile(HERE / "project" / "conversation-first.css", tmp / "conversation-first.css")
shutil.copytree(HERE / "project" / "ds", tmp / "ds", dirs_exist_ok=True)
(tmp / "support.js").write_text(SHIM)
shell = sorted(glob.glob(str(Path.home() / ".cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell")))[-1]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=shell)
    for name, h in (("Main", 1560), ("Study-Question", 1010), ("Study-Question-Flagging", 1470), ("Study", 1620)):
        pg = b.new_page(viewport={"width": 1440, "height": h})
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto((tmp / f"{name}.html").as_uri()); pg.wait_for_selector("body[data-ready]", timeout=8000)
        pg.evaluate("document.getAnimations().forEach(a=>{try{a.finish()}catch(e){a.pause()}})")
        pg.screenshot(path=str(out / f"{name}.png"), full_page=True)
        print(name, pg.evaluate("[document.documentElement.scrollHeight, document.body.innerText.includes('{{')]"), errors)
    b.close()
