const { chromium } = require('playwright'); const fs = require('fs');
const OUT = process.argv[3] || '/tmp/fit_out'; const N0 = +(process.argv[4] || 300); fs.mkdirSync(OUT, { recursive: true });
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
 await p.goto('file://' + require('path').resolve(process.argv[2])); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.evaluate((SEEDARG) => { let s = 12345; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; window.RNG_SEED = v => { s = v >>> 0; }; window.SEED0 = SEEDARG;   // (each character from its own seed: a timer that draws a random number in between can't shift the ones after it)
   window.GROUPS = ['head', 'neck', 'collar', 'uarm', 'larm', 'hand', 'usleeve', 'lsleeve', 'top', 'jacket', 'hips', 'thighs', 'calves', 'skirt', 'shoe', 'hair', 'hairback', 'cape', 'mantle', 'neckwear', 'hood', 'beard', 'ears'];
   window.W = 100; window.H = 116;
   window.rend = hide => { const vis = puppet.slots.map(s => s.vis); if (hide) puppet.slots.forEach(s => { if (hide(s)) s.vis = false; });
     blinking = false; nextBlink = performance.now() + 1e9; const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d'); g.translate(23, 2); drawPuppet(g);   /* (eyes held open: a blink between two renders would read as a moved piece) */ puppet.slots.forEach((s, i) => s.vis = vis[i]); return [cv, g.getImageData(0, 0, W, H).data]; };
   window.grpOf = s => s.id === 'earL' || s.id === 'earR' ? 'ears' : s.id; }, +(process.argv[5] || 12345));   // (argv 5: a different seed, for a fresh 300)
 const N = N0, meta = [];
 for (let k = 0; k < N; k++) {
  const r = await p.evaluate(async k => {
   RNG_SEED(SEED0 + k * 7919); randomizeLook(); puppet.height = Math.random() < 0.2 ? 'short' : 'regular'; renderAll(); await new Promise(r => setTimeout(r, 0));
   const [cv, full] = rend(null); const lab = new Uint8Array(W * H);
   GROUPS.forEach((gname, gi) => { const [, d] = rend(s => grpOf(s) === gname); for (let i = 0; i < W * H; i++) { const o = i * 4; if (full[o + 3] && (d[o] !== full[o] || d[o + 1] !== full[o + 1] || d[o + 2] !== full[o + 2] || d[o + 3] !== full[o + 3])) lab[i] = gi + 1; } });
   for (let i = 0; i < W * H; i++) if (full[i * 4 + 3] && !lab[i]) lab[i] = 255;   // owned by something else (face parts, props...)
   const lc = document.createElement('canvas'); lc.width = W; lc.height = H; const lx = lc.getContext('2d'), id = lx.createImageData(W, H);
   for (let i = 0; i < W * H; i++) { id.data[i * 4] = lab[i]; id.data[i * 4 + 3] = 255; } lx.putImageData(id, 0, 0);
   const v = id => { const s = slotById(id); return s && s.a >= 0 && s.vis !== false ? variantName(s.cat, s.a) + (resolve(s) && resolve(s).cat !== s.cat ? ' [' + resolve(s).cat + ']' : '') : null; };
   const m = { k, body: puppet.body, height: puppet.height, tank: isTankTop() };
   for (const id of ['top', 'jacket', 'usleeve', 'lsleeve', 'uarm', 'larm', 'hand', 'hips', 'thighs', 'calves', 'skirt', 'shoe', 'head', 'neck', 'collar', 'hair', 'cape', 'mantle', 'hood']) m[id] = v(id);
   m.snap = JSON.stringify(snapshotPuppet(puppet));
   return { png: cv.toDataURL(), lab: lc.toDataURL(), m };
  }, k);
  fs.writeFileSync(`${OUT}/c${String(k).padStart(3, '0')}.png`, Buffer.from(r.png.split(',')[1], 'base64'));
  fs.writeFileSync(`${OUT}/l${String(k).padStart(3, '0')}.png`, Buffer.from(r.lab.split(',')[1], 'base64'));
  meta.push(r.m); if (k % 100 === 99) console.log(k + 1);
 }
 fs.writeFileSync(`${OUT}/meta.json`, JSON.stringify({ groups: await p.evaluate(() => GROUPS), meta }));
 console.log('errors', errs); await b.close(); })();
