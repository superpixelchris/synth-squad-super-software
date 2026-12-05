window.toast = () => {}; $('autoBlink').checked = false; blinking = false; const out = {}, imgs = {}, errs = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const VIEWS = [[1, 'f'], [3, 'qb'], [4, 'b']];
const cols = img => { const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.drawImage(img, 0, 0); const d = g.getImageData(0, 0, c.width, c.height).data, s = new Set(); for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 200) s.add(d[i] + ',' + d[i + 1] + ',' + d[i + 2]); return [...s]; };
const snap = (tag) => { for (const [v, k] of VIEWS) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; viewMemo.clear(); drawPuppet(c.getContext('2d')); c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); VIEW_FORCE = null; imgs[tag + '_' + k + '.png'] = c.toDataURL();
    let L = null; try { L = vdLayout(v); } catch (e) { errs.push(tag + k + e.message); }
    if (L) { out[tag + '_' + k] = L.filter(it => ['neckwear', 'neck'].includes(it.slot.id)).map(it => [it.slot.id, it.x, it.y, it.img.width, it.img.height]); const nk = L.find(it => it.slot.id === 'neck'), hd = L.filter(it => it.slot.id === 'head' || it.slot.id === 'neck'); out[tag + '_' + k + '_skin'] = [...new Set(hd.flatMap(it => cols(it.img)))]; } } };
const D = DEFAULT_SLOT.neckwear; out.defaultSlot = [D.x, D.y, D.tint];
const pick = (name) => { const s = slotById('neckwear'); if (name === null) { s.vis = false; return; } s.vis = true; s.a = assetList(s.cat).findIndex(a => a && a.n === name); };
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
const load = async (n, r2) => { const pp = presetPuppet(n); await applyPuppet(pp.d); puppet.rig2 = r2; renderAll(); await new Promise(q => setTimeout(q, 30)); };
// A) random looks, neckwear forced, the slot at its default place
let seed = 4242; const R0 = Math.random; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const bodies = ['regular', 'thin', 'big', 'pregnant']; out.info = [];
for (let i = 0; i < 16; i++) { puppet = defaultPuppet(); setBody(bodies[i % 4], true); puppet.height = 'regular'; try { randomizeLook(); } catch (e) { errs.push('rand ' + e.message); }
  for (const r2 of [0, 1]) { puppet.rig2 = r2; const s = slotById('neckwear'); s.x = D.x; s.y = D.y; s.tint = 'smart'; s.color = '#faf9f4'; s.shadeMid = '#dee1e8'; s.shadeDark = '#c0cbdc';
    if (r2 === 0) out.info.push(i + ' ' + bodies[i % 4] + ' head:' + nm('head') + ' hair:' + nm('hair') + ' beard:' + nm('beard') + ' hat:' + nm('hat') + ' top:' + nm('top') + ' jacket:' + nm('jacket'));
    pick(null); renderAll(); snap('rnd' + i + '_' + r2 + '_none'); for (const n of ['Muffler', 'Scarf']) { pick(n); renderAll(); snap('rnd' + i + '_' + r2 + '_' + n); } } }
Math.random = R0;
// B) the cast, each with a Muffler and a Scarf picked as the tool's picker does (the slot keeps its place and colours), and with the slot put back to its default place
for (const r2 of [0, 1]) for (const n of ['Roddy', 'Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick']) {
  await load(n, r2); const s = slotById('neckwear'); out[n + '_slot'] = [nm('neckwear'), s.x - D.x, s.y - D.y, s.tint];
  pick(null); renderAll(); snap(n + r2 + '_none');
  for (const w of ['Muffler', 'Scarf']) { await load(n, r2); pick(w); renderAll(); snap(n + r2 + '_' + w + '_picked');
    const q = slotById('neckwear'); q.x = D.x; q.y = D.y; q.tint = 'smart'; q.color = '#faf9f4'; q.shadeMid = '#dee1e8'; q.shadeDark = '#c0cbdc'; renderAll(); snap(n + r2 + '_' + w + '_reset'); } }
return { imgs, out, errs };
