// Harness: ARGS='<json>' node h.js <script.js> [html]   The script body runs in the page (async), with helpers on window.HH and ARGS.
// The script returns {imgs:{name:dataURL}, json:{name:obj}, ...}; files go to $OUT (default ../scratch).
const path = require('path'); const fs = require('fs');
const { chromium } = require('playwright');
const HTML = process.argv[3] || process.env.HTML || path.resolve(__dirname, '../../../tests/browser/new_test.html'); const OUT = process.env.OUT || path.resolve(__dirname, '../scratch'); fs.mkdirSync(OUT, { recursive: true });
(async () => { const b = await chromium.launch(); const p = await b.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto(HTML.startsWith('file:') ? HTML : 'file://' + HTML); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const src = fs.readFileSync(process.argv[2] === '-' ? 0 : process.argv[2], 'utf8');
 const r = await p.evaluate(async ([src, ARGS]) => {
   window.toast = () => {}; blinking = false; nextBlink = performance.now() + 1e9; if ($('autoBlink')) $('autoBlink').checked = false;
   const HH = window.HH = { W: 150, H: 150, OX: 35, OY: 12, errs: [] };
   window.reportError = (e, w) => { HH.errs.push(String(w) + ':' + (e && e.message)); };
   HH.rng = seed => { let s = seed >>> 0; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; };
   HH.cast = async (n, o = {}) => { const pp = presetPuppet(n); await applyPuppet(pp.d); if (o.body) setBody(o.body, true); if (o.height) puppet.height = o.height; puppet.rig2 = o.rig2 === undefined ? 1 : o.rig2; renderAll(); await new Promise(q => setTimeout(q, 30)); };
   HH.random = async (seed, o = {}) => { HH.rng(seed); puppet = defaultPuppet(); if (o.body) setBody(o.body, true); randomizeLook(); if (o.height) puppet.height = o.height; puppet.rig2 = o.rig2 === undefined ? 1 : o.rig2; renderAll(); await new Promise(q => setTimeout(q, 30)); };
   HH.who = async (w, o) => { await (typeof w === 'string' ? HH.cast(w, o || {}) : HH.random(w, o || {})); if (o && o.set) { for (const [id, n] of Object.entries(o.set)) { const s = slotById(id); s.vis = n !== null; if (n !== null) s.a = assetList(s.cat).findIndex(a => a && a.n === n); } renderAll(); await new Promise(q => setTimeout(q, 30)); } };
   const VN = { q: 0, f: 1, qb: 3, b: 4 };
   HH.draw = (view, pose, filter) => { const c = document.createElement('canvas'); c.width = HH.W; c.height = HH.H; const g = c.getContext('2d'); POSE.on = !!pose; POSE.angles = pose ? { ...pose } : {}; VIEW_FORCE = VN[view]; RENDER_FILTER = filter || null;
     try { for (let i = 0; i < 2; i++) { g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, HH.W, HH.H); g.translate(HH.OX, HH.OY); drawPuppet(g); } } catch (e) { HH.errs.push('draw ' + e.message); }
     VIEW_FORCE = null; POSE.on = false; POSE.angles = {}; RENDER_FILTER = null; g.setTransform(1, 0, 0, 1, 0, 0); return c; };
   HH.png = (view, pose) => HH.draw(view, pose).toDataURL();
   // owner map: for each pixel, the index of the topmost item that draws it (alpha > 127); names lists the items
   HH.owners = (view, pose) => { let names = null; const nameOf = x => (x.rig2 || x.slot.id + (x.side || '')) + (x.toe ? '.toe' : '');
     let last = null; HH.draw(view, pose, (it, items) => { if (last !== items) { last = items; names = items.map(nameOf); } return true; }); const N = names.length, own = new Uint8Array(HH.W * HH.H).fill(255);
     for (let i = 0; i < N; i++) { const c = HH.draw(view, pose, (it, items) => { if (items.length !== N && !HH.errs.includes('owner count changed')) HH.errs.push('owner count changed'); return items.indexOf(it) === i; }), d = c.getContext('2d').getImageData(0, 0, HH.W, HH.H).data; for (let k = 0; k < HH.W * HH.H; k++) if (d[k * 4 + 3] > 127) own[k] = i; }
     const c = document.createElement('canvas'); c.width = HH.W; c.height = HH.H; const g = c.getContext('2d'), id = g.createImageData(HH.W, HH.H); for (let k = 0; k < HH.W * HH.H; k++) { id.data[k * 4] = own[k]; id.data[k * 4 + 3] = 255; } g.putImageData(id, 0, 0); return { names, png: c.toDataURL(), own }; };
   // text picture of who owns each pixel in a box (figure coordinates)
   HH.dump = (view, pose, box) => { const o = HH.owners(view, pose), d = HH.draw(view, pose).getContext('2d').getImageData(0, 0, HH.W, HH.H).data, [x0, y0, x1, y1] = box, used = new Map(), sym = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
     let txt = '     ' + Array.from({ length: x1 - x0 + 1 }, (_, i) => (((x0 + i) % 10) + 10) % 10).join('') + '\n';
     for (let y = y0; y <= y1; y++) { let r = String(y).padStart(4) + ' '; for (let x = x0; x <= x1; x++) { const k = (y + HH.OY) * HH.W + x + HH.OX, i = o.own[k], a = d[k * 4 + 3]; if (a < 128 || i === 255) { r += a > 0 ? '~' : '.'; continue; } if (!used.has(i)) used.set(i, sym[used.size % sym.length]); r += used.get(i); } txt += r + '\n'; }
     return txt + [...used].map(([i, s]) => s + '=' + i + ':' + o.names[i]).join('  ') + '\n'; };
   const out = await (new Function('HH', 'ARGS', 'return (async () => {' + src + '})()'))(HH, ARGS); if (out && typeof out === 'object') out.errs = HH.errs; return out; }, [src, JSON.parse(process.env.ARGSF ? fs.readFileSync(process.env.ARGSF, 'utf8') : process.env.ARGS || 'null')]);
 if (r && r.imgs) { for (const [n, d] of Object.entries(r.imgs)) fs.writeFileSync(path.join(OUT, n), Buffer.from(d.split(',')[1], 'base64')); delete r.imgs; }
 if (r && r.json) { for (const [n, d] of Object.entries(r.json)) fs.writeFileSync(path.join(OUT, n), JSON.stringify(d)); delete r.json; }
 console.log(typeof r === 'string' ? r : JSON.stringify(r)); await b.close(); })();
