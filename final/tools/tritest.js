// Answers every TRIQ table correctly and reports how each graded.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 1000 } });
  await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForTimeout(300);
  const texts = await p.evaluate(() => Object.keys(TRIQ));
  for (const t of texts) { let found = false;
    for (let i = 0; i < 60 && !found; i++) { const c = p.locator('.qc').filter({ hasText: t.slice(0, 40) }).first();
      if (await c.count()) { found = true;
        const res = await c.evaluate((el, t) => { const T = TRIQ[t], q = QS.find(x => x.text === t); const rows = [...el.querySelectorAll('.trirow, .tri .mrow, [data-row]')];
          return { rows: rows.length }; }, t);
        const sels = c.locator('select'); const n = await sels.count();
        const ans = await p.evaluate(t => { const T = TRIQ[t], q = QS.find(x => x.text === t); return q.match.map((m, i) => ({ row: m[0], c: T.cause ? T.cause[i] : null, d: m[1], p: T.photos ? T.photos[i] : null })); }, t);
        for (let k = 0; k < n; k++) { const s = sels.nth(k); const row = await s.evaluate(e => e.closest('[class*=row]')?.innerText.split('\n')[0] || ''); const a = ans.find(x => row.startsWith(x.row.split('\n')[0]));
          const opts = await s.evaluate(e => [...e.options].map(o => o.value)); const cls = await s.getAttribute('class') || '';
          const want = [a?.c, a?.d, a?.p].find(v => v != null && opts.includes(v)); if (a && want !== undefined) { const used = opts.includes(a.c) && cls.includes('trc') ? a.c : null; }
          // pick by column order
          const col = await s.evaluate(e => [...e.parentElement.querySelectorAll('select')].indexOf(e));
          const v = [a?.c, a?.d, a?.p].filter(v => v != null)[col]; if (v != null) await s.selectOption(v); }
        const btns = c.getByRole('button', { name: /^Check$/i }); for (let k = 0; k < await btns.count(); k++) await btns.nth(k).click();
        await p.waitForTimeout(150); console.log(JSON.stringify(t.slice(0, 50)), (await c.innerText()).match(/\d+ of \d+ [^.\n]*|Correct[^\n]*/gi)); }
      else { const n = p.getByRole('button', { name: /Next set/i }).first(); if (await n.isDisabled()) break; await n.click(); await p.waitForTimeout(150); } }
    if (!found) console.log('not found', t.slice(0, 40)); }
  await b.close(); })();
