// Lauren, Sophia and a generated character in shorts, posed (bent knees, a lifted leg), new body, 3/4 and front, auto-blink off.
// Names posed_<who>_<q|f>.png.   bash wip/bare-shins/tools/r.sh OUT BUILD.html wip/bare-shins/tools/posed.js
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; const imgs = {}, errs = [];
const pose = { armL_u: 80, armL_f: 110, armR_u: -20, armR_f: -135, legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30 };
for (const n of ['Lauren', 'Sophia', 'gen', 'genthin']) {
  if (n.startsWith('gen')) { puppet = defaultPuppet(); setBody(n === 'gen' ? 'regular' : 'thin', true); setLowerStyle('trousers', { ...TRS_DEFAULT, len: 'shorts' }, true); } else { const pp = presetPuppet(n); await applyPuppet(pp.d); }
  puppet.rig2 = 1; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; renderAll(); await new Promise(q => setTimeout(q, 30));
  for (const [v, k] of [[0, 'q'], [1, 'f']]) { const c = document.createElement('canvas'); c.width = 110; c.height = 100; const g = c.getContext('2d'); POSE.on = true; POSE.angles = { ...pose }; VIEW_FORCE = v;
    try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 110, 100); g.save(); g.translate(15, -30); drawPuppet(g); g.restore(); } } catch (e) { errs.push(n + e.message); }
    VIEW_FORCE = null; POSE.on = false; imgs['posed_' + n + '_' + k + '.png'] = c.toDataURL(); } }
return { imgs, errs };
