import { createRequire } from "node:module";
const { chromium } = createRequire(process.cwd() + "/apps/web/")("@playwright/test");
const [c, a] = process.argv.slice(2);
const b = await chromium.launch();
for (const [w, h] of [[1440, 900], [1024, 800]]) {
  const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.goto(`http://localhost:5974/conversations/${c}?analysis=${a}`); await p.waitForTimeout(9000);
  for (const f of p.frames()) {
    const o = f.locator("[data-slot=options-offer]");
    if (await o.count()) {
      await o.first().scrollIntoViewIfNeeded(); await p.waitForTimeout(1500);
      console.log(w, JSON.stringify(await f.evaluate(() => [...document.querySelectorAll("[data-slot=option-choice-drawing]")].map((x) => { const i = x.firstElementChild.getBoundingClientRect(), r = x.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height), "inner", Math.round(i.width), Math.round(i.height), i.right <= r.right + 1 && i.bottom <= r.bottom + 1]; }))));
      await o.first().screenshot({ path: `.claude/bench/options-${w}.png` });
    }
  }
}
await b.close();
