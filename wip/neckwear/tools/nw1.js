window.toast = () => {}; $('autoBlink').checked = false; blinking = false; const out = {}, imgs = {}, errs = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const VIEWS = [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']];
const snap = (tag) => { for (const [v, k] of VIEWS) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; viewMemo.clear(); drawPuppet(c.getContext('2d')); c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); VIEW_FORCE = null; imgs[tag + '_' + k + '.png'] = c.toDataURL();
    let L = null; try { L = vdLayout(v); } catch (e) { errs.push(tag + k + e.message); }
    if (L) out[tag + '_' + k] = L.filter(it => ['neckwear', 'neck', 'head', 'collar', 'jacket', 'top', 'torso', 'hair', 'beard'].includes(it.slot.id)).map(it => [it.slot.id, it.side || '', it.x, it.y, it.img.width, it.img.height, it.flip ? 'flip' : '', it.va ? 'va' : '']); } };
const setNW = (name, x, y) => { const s = slotById('neckwear'); if (name === null) { s.vis = false; return; } s.vis = true; s.a = assetList(s.cat).findIndex(a => a && a.n === name); if (x !== undefined) { s.x = x; s.y = y; } };
const load = async (n, r2) => { const pp = presetPuppet(n); await applyPuppet(pp.d); puppet.rig2 = r2; renderAll(); await new Promise(q => setTimeout(q, 30)); };
out.list = assetList('neckwear').map(a => a && a.n);
for (const r2 of [0, 1]) {
  for (const n of ['Charles', 'Roddy']) {
    await load(n, r2); const s = slotById('neckwear'); out[n + '_slot'] = [s.a, s.x, s.y, (assetList(s.cat)[s.a] || {}).n];
    snap(n + r2 + '_own'); setNW(null); snap(n + r2 + '_none');
    for (const nm of ['Muffler', 'Scarf', '3D glasses']) { await load(n, r2); setNW(nm); snap(n + r2 + '_' + nm.replace(/ /g, '') + '_keepoff'); setNW(nm, 0, 0); snap(n + r2 + '_' + nm.replace(/ /g, '') + '_zero'); }
  }
  // Charles without beard, hat, jacket: is his muffler placed the same?
  await load('Charles', r2); slotById('beard').vis = false; snap('CharlesNoBeard' + r2 + '_own'); setNW(null); snap('CharlesNoBeard' + r2 + '_none');
  await load('Charles', r2); slotById('jacket').vis = false; for (const id of ['usleeve', 'lsleeve']) { const q = slotById(id); if (q) q.vis = false; } snap('CharlesNoCoat' + r2 + '_own'); setNW(null); snap('CharlesNoCoat' + r2 + '_none');
  // plain default character
  puppet = defaultPuppet(); puppet.rig2 = r2; for (const id of ['hair', 'hairback', 'hat', 'glasses', 'beard', 'mustache', 'jacket']) { const q = slotById(id); if (q && id !== 'hair') q.vis = false; }
  renderAll(); await new Promise(q => setTimeout(q, 30));
  setNW(null); snap('Plain' + r2 + '_none');
  for (const nm of ['Muffler', 'Scarf', '3D glasses']) { setNW(nm, 0, 0); snap('Plain' + r2 + '_' + nm.replace(/ /g, '')); }
}
return { imgs, out, errs };
