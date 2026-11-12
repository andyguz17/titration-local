// Generic Playwright driver: node ui.mjs steps.json. 'playwright' resolves through the node_modules
// symlink beside this file (packages/ui of the worktree). Used while the Playwright MCP is unavailable.
import { chromium } from 'playwright';
import { readFileSync } from 'node:fs';
const steps = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
page.setDefaultTimeout(30000);
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
const loc = (s) => s.role ? page.getByRole(s.role, { name: s.name, exact: s.exact ?? false }) : page.locator(s.selector);
try {
  for (const s of steps) {
    try {
      switch (s.do) {
        case 'goto': await page.goto(s.url, { waitUntil: 'domcontentloaded', timeout: 60000 }); log('goto', s.url); break;
        case 'click': await loc(s).nth(s.nth ?? 0).click(); log('click', s.name ?? s.selector); break;
        case 'fill': await loc(s).nth(s.nth ?? 0).fill(s.text); log('fill', JSON.stringify(s.text)); break;
        case 'press': await loc(s).nth(s.nth ?? 0).press(s.key); log('press', s.key); break;
        case 'waitText': await page.getByText(s.text, { exact: false }).first().waitFor({ timeout: s.timeout ?? 120000 }); log('saw', JSON.stringify(s.text)); break;
        case 'waitGone': await page.getByText(s.text, { exact: false }).first().waitFor({ state: 'hidden', timeout: s.timeout ?? 120000 }); log('gone', JSON.stringify(s.text)); break;
        case 'wait': await page.waitForTimeout(s.ms); break;
        case 'text': { const t = await page.locator(s.selector).allInnerTexts(); log(`TEXT ${s.label ?? s.selector}:\n` + t.join('\n---\n').slice(0, s.max ?? 4000)); break; }
        case 'count': log(`COUNT ${s.label ?? s.selector}: ${await page.locator(s.selector).count()}`); break;
        case 'body': { const t = await page.locator('body').innerText(); const i = s.find ? t.indexOf(s.find) : -1; log(`BODY${s.find ? ' ' + JSON.stringify(s.find) + (i < 0 ? ' NOT FOUND' : ' found') : ''}:`, (i >= 0 ? t.slice(Math.max(0, i - 200), i + (s.after ?? 400)) : t.slice(0, s.max ?? 1500))); break; }
        case 'clickAny': { let done=false; const end=Date.now()+(s.timeout??180000); while(!done && Date.now()<end){ for(const n of s.names){ const l=page.getByRole('button',{name:n,exact:true}); if(await l.count()>0){ await l.first().click(); log('clicked',n); done=true; break; } } if(!done) await page.waitForTimeout(1000);} if(!done) throw new Error('none of '+s.names.join('/')+' appeared'); break; }
        case 'waitAny': { const end=Date.now()+(s.timeout??1200000); let hit=null; while(!hit && Date.now()<end){ const t=await page.locator('body').innerText(); for(const p of s.patterns){ if(new RegExp(p).test(t)){ hit=p; break; } } if(!hit) await page.waitForTimeout(s.every??10000);} log(hit?'waitAny hit: '+hit:'waitAny TIMEOUT'); break; }
        case 'drive': { const end=Date.now()+(s.timeout??1500000); let continues=0, hit=null; while(!hit && Date.now()<end){ const t=await page.locator('body').innerText(); const m=t.match(/(\d+) of (\d+) done/); if(m && m[1]===m[2]){ hit='all done '+m[0]; break; } if(/Waiting for your answer/.test(t)){ hit='question asked'; break; } const c=page.getByRole('button',{name:'Continue the plan',exact:true}); if(await c.count()>0){ await page.waitForTimeout(5000); if(await c.count()>0){ await c.first().click(); continues++; log('clicked Continue the plan #'+continues+' at '+(m?m[0]:'?')); } } await page.waitForTimeout(s.every??10000);} log(hit?'drive: '+hit:'drive TIMEOUT', 'continues='+continues); break; }
        case 'snapshot': { const t = await page.locator(s.selector ?? 'body').ariaSnapshot(); log(`SNAPSHOT ${s.label ?? ''}:\n` + t.slice(0, s.max ?? 6000)); break; }
        case 'attr': log(`ATTR ${s.label ?? s.selector ?? s.name} ${s.attr}: ${await loc(s).nth(s.nth ?? 0).getAttribute(s.attr)}`); break;
        case 'reload': await page.reload({ waitUntil: 'domcontentloaded' }); log('reload'); break;
        case 'waitSend': await page.getByRole('button', { name: 'Send', exact: true }).first().waitFor({ timeout: s.timeout ?? 180000 }); log('composer shows Send'); break;
        case 'url': log('URL', page.url()); break;
        case 'eval': case 'evaluate': log('EVAL', JSON.stringify(await page.evaluate(s.js))); break;
        case 'resize': await page.setViewportSize({ width: s.width, height: s.height }); log('resize', s.width, s.height); break;
      }
    } catch (e) { log('STEP FAILED', JSON.stringify(s).slice(0, 120), '->', e.message.split('\n')[0]); if (s.stopOnFail) break; }
  }
} finally { await browser.close(); }
