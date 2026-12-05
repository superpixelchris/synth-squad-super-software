// Every prop, on every size and view (new body, at rest and posed): does the seam rule (rig2Close) add a pixel to the prop, or fill a hole the
// prop's own drawing has? Prints the pieces that got pixels, counted by slot, and every case where the prop got one.
const keep = rig2Close, bySlot = {}, propHits = []; let tag = '', calls = 0;
const mask = it => { const P = itemPix(it), m = new Set(); for (let y = 0; y < P.h; y++) for (let x = 0; x < P.w; x++) if (P.d[(y * P.w + x) * 4 + 3] > 127) m.add((P.x0 + x) + ',' + (P.y0 + y)); return m; };
window.rig2Close = (n, v) => { const r = keep(n, v); calls++; r.forEach((it, i) => { if (it === n[i]) return; const a = mask(n[i]), b = mask(it), add = [...b].filter(k => !a.has(k)); const id = it.slot.id;
  bySlot[id] = (bySlot[id] || 0) + add.length; if (id === 'prop') propHits.push(tag + ' ' + v + ' +' + add.join(' ')); }); return r; };
const pose = { armL_u: 80, armL_f: 110, armR_u: -20, armR_f: -135, legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30 };
const props = assetList('prop').map(a => a && a.n).filter(Boolean), SIZES = ['regular', 'short', 'teen', 'child', 'small'];
for (const who of ARGS.who || ['Charles', 'Timi']) for (const size of SIZES) for (const pn of props) for (const sock of [null, 'handL']) {
  const pp = presetPuppet(who); await applyPuppet(pp.d); puppet.rig2 = 1; setSize(size, true); const s = slotById('prop'); s.vis = true; s.a = assetList('prop').findIndex(a => a && a.n === pn); if (sock) s.socket = sock; else delete s.socket;
  renderAll(); await new Promise(q => setTimeout(q, 10)); tag = [who, size, pn, sock || ''].join('_');
  for (const v of ['q', 'f', 'qb', 'b']) { HH.draw(v, null); HH.draw(v, pose); } }
window.rig2Close = keep;
return JSON.stringify({ props, calls, bySlot, propHits: [...new Set(propHits)] }, null, 1);
