// Pictures for the pixel compare of two builds (run with tests/browser/lg/run.js in an empty folder, once per build; then ident.py).
// The cast on today's body and on the new body, and seeded random looks on every body and height, both bodies, four views; auto-blink off.
window.toast = () => {}; blinking = false; nextBlink = performance.now() + 1e9; { const ab = $('autoBlink'); if (ab) ab.checked = false; }
const imgs = {}, errs = []; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const shots = async tag => { renderAll(); await new Promise(q => setTimeout(q, 30));
  for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; blinking = false;
    try { for (let n = 0; n < 3; n++) { c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); await new Promise(q => setTimeout(q, 5)); } } catch (e) { errs.push(tag + k + ': ' + e.message); }
    VIEW_FORCE = null; imgs[tag + '_' + k + '.png'] = c.toDataURL(); } };
for (const n of ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi']) for (const r of [0, 1]) { const pp = presetPuppet(n); await applyPuppet(pp.d); puppet.rig2 = r; await shots('cast_' + n + '_' + r); }
let seed = 11; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const bodies = ['regular', 'thin', 'big', 'pregnant'];
for (let i = 0; i < 32; i++) { const b = bodies[i % 4], h = i % 8 >= 4 ? 'short' : 'regular'; puppet = defaultPuppet(); setBody(b, true); puppet.height = h; try { randomizeLook(); } catch (e) { errs.push('rand ' + e.message); }
  setBody(b, true); puppet.height = h; const keep = JSON.stringify(puppet.slots);
  for (const r of [0, 1]) { puppet.slots = JSON.parse(keep); puppet.rig2 = r; heightCache.clear(); await shots('rnd_' + i + '_' + b + '_' + h + '_' + r); } }
for (const kid of ['child', 'small']) for (const b of ['regular', 'thin']) { puppet = defaultPuppet(); setSize(kid, true); setBody(b, true); await shots('kid_' + kid + '_' + b + '_1'); }
return { imgs, errs };
