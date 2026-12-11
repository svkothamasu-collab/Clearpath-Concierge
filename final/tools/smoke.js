// usage: node tools/smoke.js out/u05  -> loads both pages, reports errors and counts, screenshots first screen
const { chromium } = require('playwright'); const path = require('path');
(async () => { const dir = path.resolve(process.argv[2]); const b = await chromium.launch();
  for (const f of ['index.html', 'cards.html']) { const p = await b.newPage({ viewport: { width: 1100, height: 1300 } }); const e = [];
    p.on('pageerror', x => e.push(x.message)); p.on('console', m => m.type() === 'error' && e.push(m.text()));
    await p.goto('file://' + dir + '/' + f); await p.waitForTimeout(600);
    const n = await p.evaluate(() => ({ qs: QS.length, ordered: ORDERED.length }));
    await p.screenshot({ path: dir + '/' + f + '.png' }); console.log(f, JSON.stringify(n), 'errors', JSON.stringify(e)); }
  await b.close(); })();
