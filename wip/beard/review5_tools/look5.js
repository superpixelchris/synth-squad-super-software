// look5.js: render the looks in LOOKS (LOOKS=file.json node drv.js HTML OUT 0 look5.js). A look: {t: tag, sz, b, rig2, hair, head, neck, beard, hat, hood, top, jacket, skirt, sk, hc, rand: seed (a random look, then the fields given override), cast: name, views, pose}
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const errs = []; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const CL = () => { for (const n of ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo']) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
const imgs = {}, info = [], OUT = window.__OUT;
let PZ = null;
const shot = (nm, v) => { CL(); if (PZ) { POSE.on = true; POSE.angles = { ...PZ }; } const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
  try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(nm + ' ' + e.message); } VIEW_FORCE = null; if (PZ) { POSE.on = false; POSE.angles = {}; } imgs[OUT + '/' + nm + '_' + v + '.png'] = c.toDataURL(); };
const idx = (cat, n) => assetList(cat).findIndex(a => a && a.n === n);
const put = (id, n) => { const s = slotById(id); if (!s) return; if (n == null || n === '-') { s.vis = false; return; } const i = idx(s.cat || id, n); if (i < 0) { errs.push('no ' + id + ' ' + n); return; } s.vis = true; s.a = i; };
const rng = s => () => { s = (s * 48271) % 2147483647; return (s - 1) / 2147483646; };
for (const L of LOOKS) {
  if (L.cast) { await applyPuppet(presetPuppet(L.cast).d); puppet.rig2 = L.rig2 == null ? 1 : L.rig2; if (L.sz) setSize(L.sz, true); if (L.b) setBody(L.b, true); puppet.rig2 = L.rig2 == null ? 1 : L.rig2; }
  else { puppet = defaultPuppet(); puppet.rig2 = L.rig2 | 0; setSize(L.sz || 'regular', true); setBody(L.b || 'regular', true);
    if (L.rand) { Math.random = rng(L.rand); randomizeLook(); } else for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood', 'neckwear']) put(id, null); }
  for (const id of ['hair', 'head', 'neckwear', 'beard', 'hat', 'top', 'jacket', 'skirt', 'collar']) { const k = id === 'neckwear' ? 'neck' : id; if (k in L) put(id, L[k]); }
  if ('hood' in L) { const s = slotById('hood'); s.vis = !!L.hood; s.a = 0; }
  if (L.sk != null) applyTone('skin', L.sk); if (L.hc != null) applyTone('hair', L.hc);
  if (!['child', 'small'].includes(L.sz)) puppet.rig2 = L.rig2 == null ? (L.cast ? 1 : 0) : L.rig2; renderAll();
  PZ = L.pose || null; info.push(L.t + ' ' + pupSize() + ' ' + puppet.body + ' rig2=' + puppet.rig2); for (const v of (L.views || [3, 4])) shot(L.t, v); PZ = null; }
return { errs: errs.slice(0, 30), info, imgs };
