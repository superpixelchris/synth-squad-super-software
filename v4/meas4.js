const { chromium } = require('playwright'); const fs = require('fs');
const REF = { collar: 0, jacket: 11, top: 22, usleeve: 2, lsleeve: 5, hips: 9, thighs: 9, calves: 9, feature: 9, head: 9, hair: 35, hairback: 0, beard: 11, brows: 10, nose: 12, skirt: 1, shoe: 10, neckwear: 12 };
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2]); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(4000);
  const r = await p.evaluate(REF => { blinking = false; const o = {};
    for (const [cat, i] of Object.entries(REF)) { const s = puppet.slots.find(s => s.cat === cat); s.a = i; s.vis = true; }
    puppet.mouths = 'standard'; puppet.expression = 'neutral'; drawPuppet(bctx);
    for (const [cat, i] of Object.entries(REF)) { const s = puppet.slots.find(s => s.cat === cat); const as = assetList(cat)[i];
      o[cat] = { slot: s.id, i, n: as.n, u: as.o, w: as.r[2], h: as.r[3], drawn: drawn.filter(d => d.id === s.id).map(d => ({ sd: d.sd, x: d.x, y: d.y, flip: d.flip, w: d.img && d.img.width, h: d.img && d.img.height })) }; }
    { const s = puppet.slots.find(s => s.id === 'mouth'); const c = mouthCat(s); const as = assetList(c)[s.a];
      o.mouth = { slot: 'mouth', cat: c, i: s.a, n: as.n, u: as.o, w: as.r[2], h: as.r[3], drawn: drawn.filter(d => d.id === 'mouth').map(d => ({ sd: d.sd, x: d.x, y: d.y, w: d.img && d.img.width, h: d.img && d.img.height })) }; }
    o._head = puppet.head; return o; }, REF);
  fs.writeFileSync(process.argv[3], JSON.stringify(r, null, 1)); await b.close(); })();
