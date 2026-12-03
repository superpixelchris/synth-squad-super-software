// the head item before and after viewItems, from behind, adult vs child
window.toast = () => {}; blinking = false; const out = {};
const rows = it => { if (!it || !it.img) return null; const P = viewPix(it); let a = 1e9, b = -1; for (let y = 0; y < P.h; y++) for (let x = 0; x < P.w; x++) if (P.d[(y * P.w + x) * 4 + 3] > 0) { a = Math.min(a, y); b = y; } return [it.x, it.y, P.w, P.h, 'opaque rows', P.y0 !== undefined ? P.y0 + a : it.y + a, P.y0 !== undefined ? P.y0 + b : it.y + b, it.clip ? JSON.stringify(it.clip) : '']; };
const V0 = viewItems; let rec = null;
viewItems = function (items, v) { const r = V0(items, v); if (rec) rec.push({ v, before: items.filter(it => ['head', 'hair', 'neck'].includes(it.slot.id)).map(it => it.slot.id + ' ' + JSON.stringify(rows(it))), after: r.filter(it => it && ['head', 'hair', 'neck'].includes(it.slot.id)).map(it => it.slot.id + ' ' + JSON.stringify(rows(it))) }); return r; };
for (const size of ['regular', 'child']) { puppet = defaultPuppet(); puppet.rig2 = 1; setSize(size, true); for (const id of ['hair', 'hairback', 'hat']) slotById(id).vis = false; renderAll();
  rec = []; const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = 4; drawPuppet(c.getContext('2d')); VIEW_FORCE = null; out[size] = rec; rec = null; }
return out;
