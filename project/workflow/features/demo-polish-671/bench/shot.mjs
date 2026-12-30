// node shot.mjs <path> <out.png> <width> <height> [js that prepares]: a picture of this stack's web as the sample person sees it
import { createRequire } from "node:module";
const { chromium } = createRequire(process.cwd() + "/apps/web/")("@playwright/test");
const [path, out, w = 1440, h = 900, prepare] = process.argv.slice(2);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +w, height: +h } });
await p.goto("http://localhost:5974" + path); await p.waitForTimeout(5000);
if (prepare) console.log(JSON.stringify(await p.evaluate(prepare)));
await p.screenshot({ path: out }); await b.close();
