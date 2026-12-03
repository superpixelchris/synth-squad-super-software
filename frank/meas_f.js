const { chromium } = require('playwright'); const fs = require('fs');
const REF = { hat: 3, glasses: 0, hairback: 0, hair: 1, beard: 1, head: 0, nose: 0, brows: 6, feature: 0, whites: 0, pupils: 0, lids: 0, lsleeve: 0, jacket: 0, uarm: 1, larm: 1, neckwear: 0, usleeve: 0, shoe: 3, top: 0, hips: 0, thighs: 0, calves: 0 };
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file:///tmp/claude-0/sp/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(900);
  const r = await p.evaluate(REF => { blinking = false; const o = {}; puppet = defaultPuppet(); SETTINGS.charOnly = {};
    for (const [cat, i] of Object.entries(REF)) { const s = puppet.slots.find(s => s.cat === cat); s.a = i; s.vis = true; }
    const ms = puppet.slots.find(s => s.id === 'mouth'); ms.set = 'neutral'; ms.vis = true; mouthFrame = 0; mouthState = 'closed';
    drawPuppet(bctx);
    for (const [cat, i] of Object.entries(REF)) { const s = puppet.slots.find(s => s.cat === cat); const as = assetList(cat)[i];
      o[cat] = { slot: s.id, u: as.o, w: as.r[2], h: as.r[3], drawn: drawn.filter(d => d.id === s.id).map(d => ({ sd: d.sd, x: d.x, y: d.y, flip: d.flip, w: d.img.width, h: d.img.height })) }; }
    { const d = drawn.find(d => d.id === 'mouth'), ref = resolve(ms), as = assetList(ref.cat)[ref.idx]; o.mouth = { slot: 'mouth', cat: ref.cat, idx: ref.idx, u: as.o, w: as.r[2], h: as.r[3], drawn: [{ sd: null, x: d.x, y: d.y, flip: d.flip }] }; }
    o._head = puppet.head; return o; }, REF);
  fs.writeFileSync('/home/claude/rig/frank/meas.json', JSON.stringify(r, null, 1)); console.log(JSON.stringify(r.mouth), JSON.stringify(r.thighs.drawn), JSON.stringify(r.shoe.drawn), JSON.stringify(r.usleeve.drawn)); await b.close(); })();
