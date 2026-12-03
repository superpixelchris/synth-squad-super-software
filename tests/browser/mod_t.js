const SP = require('path').resolve(__dirname, '.');
require('fs').mkdirSync(SP + '/mod', { recursive: true });   // output folder for this test's pictures
// node mod_t.js : modular tops — exactness, pieces, body types, UI
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader'] }); const p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
 const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('dialog', d => d.accept());
 await p.goto('file://' + (process.argv[2] || SP + '/new_test.html')); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(2000);
 const r = await p.evaluate(async () => {
   const M = modTops(), W = 80, H = 128, out = { details: Object.entries(M.details).map(([id, d]) => [id, d.paint.length, d.cut.length]), presets: Object.fromEntries(Object.entries(M.presets).map(([i, p]) => [assetList('top')[i].n, p])) };
   // exactness on the regular body: each converted top vs its sheet drawing (raw), outside the dropped drift
   const slot = slotById('top'); TPL_RAW = new Set(['top']);
   out.exact = {}; for (const i of Object.keys(M.presets)) { const a = modRaw('top', +i), m = modCompose(M.presets[i], 'top'); const c = makeCanvas(W, H); c.getContext('2d').drawImage(m.c, m.x0, m.y0); const d = c.getContext('2d').getImageData(0, 0, W, H).data; let n = 0; for (let k = 0; k < d.length; k += 4) if (d[k + 3] !== a.d[k + 3] || (d[k + 3] && (d[k] !== a.d[k] || d[k + 1] !== a.d[k + 1] || d[k + 2] !== a.d[k + 2]))) n++; out.exact[assetList('top')[i].n] = n; }
   TPL_RAW = null;
   // a picture: every piece on the plain torso, regular / thin / big / pregnant, coloured
   const pieces = [null, ...Object.keys(M.details)], bodies = ['regular', 'thin', 'big', 'pregnant'], S = makeCanvas(W * pieces.length, 70 * bodies.length), g = S.getContext('2d');
   for (const id of ['hair', 'hairback', 'neckwear', 'beard', 'mustache']) { const q = slotById(id); if (q) q.vis = false; } const keepA = slot.a, keepM = slot.mod, keepB = puppet.body, pl = assetList('top').findIndex(a => a && a.n === 'Plain');
   bodies.forEach((bd, row) => { setBody(bd, true); pieces.forEach((pid, col) => { slot.a = pl; delete slot.mod; if (pid) { modSet(slot, M.details[pid].kind, pid); }
     const c = makeCanvas(W, H), kp = POSE.on; POSE.on = false; drawPuppet(c.getContext('2d')); POSE.on = kp; g.drawImage(c, 0, 28, W, 70, col * W, row * 70, W, 70); }); });
   setBody(keepB, true); slot.a = keepA; if (keepM) slot.mod = keepM; else delete slot.mod; out.pic = S.toDataURL(); out.names = pieces.map(p => p ? M.details[p].name : 'plain');
   // the Create tab shows the pieces
   setMode('create'); view.crTab = 'outfit'; renderCreate(); await new Promise(r => setTimeout(r, 200));
   const sec = [...document.querySelectorAll('.crsec')].find(x => x.dataset.sec === 'topbits'); out.ui = sec ? [...sec.querySelectorAll('b')].map(x => x.textContent).join(',') + ' tiles:' + sec.querySelectorAll('.tile').length : 'missing';
   // pick a pocket on a Tee through the UI: it becomes the Pocket top if that's the same combination, else a custom one
   slot.a = assetList('top').findIndex(a => a && a.n === 'Plain'); delete slot.mod; renderCreate();
   const tile = [...document.querySelectorAll('.crsec[data-sec=topbits] .tile')].find(t => /Chest pocket/.test(t.textContent)); tile && tile.click(); await new Promise(r => setTimeout(r, 100));
   out.afterClick = { top: assetList('top')[slot.a].n, mod: slot.mod || null };
   return out; });
 fs.writeFileSync(SP + '/mod/pieces.png', Buffer.from(r.pic.split(',')[1], 'base64')); delete r.pic;
 console.log(JSON.stringify(r, null, 0)); console.log('errors', JSON.stringify(errs.slice(0, 4))); await b.close(); })();
