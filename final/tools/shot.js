// usage: node tools/shot.js <page.html> "<text>" <out.png>  : clicks Next set until a question with the text shows
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 1000 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForTimeout(400);
  for (let i = 0; i < 80; i++) { const l = p.locator('.qc, .card, .fc').filter({ hasText: process.argv[3] }).first();
    if (await l.count()) { if (process.argv[5]) { await l.click(); await p.waitForTimeout(300); } await l.screenshot({ path: process.argv[4] }); console.log('ok'); break; }
    const n = p.getByRole('button', { name: /Next set/i }).first(); if (!(await n.count()) || await n.isDisabled()) { const s = p.getByRole('button', { name: /Skip/i }).first(); if (await s.count()) { await s.click(); continue; } console.log('not found'); break; } await n.click(); await p.waitForTimeout(200); }
  await b.close(); })();
