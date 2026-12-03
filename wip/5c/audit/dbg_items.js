// which items go into rig2Items and which come out, per size, from behind
window.toast = () => {}; blinking = false; const out = {};
const R0 = rig2Items; let rec = null;
rig2Items = function (items, v) { const r = R0(items, v); if (rec) rec.push({ v, in: items.map(it => it.slot.id + (it.side || '') + '/' + (it.slot.g || '') + (it.img ? '' : '(noimg)') + (it.lost ? '(lost)' : '') + (it.ed ? '(ed)' : '')), out: r.filter(Boolean).map(it => it.slot.id + (it.side || '') + ':' + (it.rig2 || '')) }); return r; };
for (const size of ['regular', 'child']) { puppet = defaultPuppet(); puppet.rig2 = 1; setSize(size, true); renderAll();
  rec = []; const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = 4; drawPuppet(c.getContext('2d')); VIEW_FORCE = null; out[size] = rec; rec = null; }
return out;
