// Roddy from behind and 3/4 behind with both arms lifted out to the side, today's body and the new body: what the tee strip beside the jacket does when the arm leaves it.
// From an output folder: HTML=file:///.../build.html node <repo>/tests/browser/lg/run.js <repo>/wip/cast-small/tools/armup.js   ->  up_<o|n>_<b|qb|f|q>.png (110x128, figure moved 15 px right)
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; const imgs = {}, errs = [];
const pose = { armL_u: 60, armL_f: 20, armR_u: -60, armR_f: -20 };
for (const [r, t] of [[0, 'o'], [1, 'n']]) {
  await applyPuppet(presetPuppet('Roddy').d); puppet.rig2 = r; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; renderAll(); await new Promise(q => setTimeout(q, 40));
  for (const [v, k] of [[4, 'b'], [3, 'qb'], [1, 'f'], [0, 'q']]) { const c = document.createElement('canvas'); c.width = 110; c.height = 128; const g = c.getContext('2d'); POSE.on = true; POSE.angles = { ...pose }; VIEW_FORCE = v;
    try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 110, 128); g.save(); g.translate(15, 0); drawPuppet(g); g.restore(); } } catch (e) { errs.push(k + e.message); }
    VIEW_FORCE = null; POSE.on = false; POSE.angles = {}; imgs['up_' + t + '_' + k + '.png'] = c.toDataURL(); } }
return { imgs, errs };
