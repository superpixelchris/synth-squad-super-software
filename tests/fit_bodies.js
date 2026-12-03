const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
 await p.goto('file://' + require('path').resolve(process.argv[2])); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1200);
 const r = await p.evaluate(async () => { const out = []; const pick = (id, i) => { const s = slotById(id); if (s) { s.a = i; s.vis = true; } };
  const hide = new Set(['uarm', 'larm', 'hand', 'usleeve', 'lsleeve', 'hair', 'hairback', 'beard', 'mustache', 'neckwear', 'earL', 'earR', 'glasses', 'hat']);
  ['neckwear', 'hair', 'hairback', 'beard', 'mustache', 'glasses', 'hat', 'skirt', 'cape', 'mantle', 'hood'].forEach(id => pick(id, -1));
  setLowerStyle && setLowerStyle('trousers', assetList('hips').findIndex(a => a && a.n === 'Regular'), true);
  const draw = () => { blinking = false; nextBlink = performance.now() + 1e9; const vis = puppet.slots.map(s => s.vis); puppet.slots.forEach(s => { if (hide.has(s.id)) s.vis = false; }); const cv = document.createElement('canvas'); cv.width = 100; cv.height = 116; const g = cv.getContext('2d'); g.translate(23, 2); drawPuppet(g); puppet.slots.forEach((s, i) => s.vis = vis[i]); return cv.toDataURL(); };
  const rows = [];
  assetList('top').forEach((a, i) => { if (a) rows.push(['top', i, a.n]); }); assetList('jacket').forEach((a, i) => { if (a) rows.push(['jacket', i, a.n]); });
  for (const [cat, i, n] of rows) { const row = { n: cat + ':' + n, im: [] };
    for (const body of ['regular', 'thin', 'big', 'pregnant']) { setBody(body, true); pick('top', cat === 'top' ? i : assetList('top').findIndex(a => a && a.n === 'Plain')); pick('jacket', cat === 'jacket' ? i : -1); renderAll(); await new Promise(r => setTimeout(r, 5));
      const ref = resolve(slotById(cat)); row.im.push(draw()); row[body] = ref ? ref.cat : null; }
    out.push(row); }
  return out; });
 fs.writeFileSync((process.argv[3] || '/tmp/fit_out') + '/bv.json', JSON.stringify(r.map(x => ({ n: x.n, cats: [x.regular, x.thin, x.big, x.pregnant] }))));
 r.forEach((x, i) => x.im.forEach((u, j) => fs.writeFileSync(`${process.argv[3] || '/tmp/fit_out'}/bv_${i}_${j}.png`, Buffer.from(u.split(',')[1], 'base64'))));
 console.log(r.length, errs); await b.close(); })();
