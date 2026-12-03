window.toast = () => {}; blinking = false; const imgs = {}, errs = [];
const pose = { armL_u: 80, armL_f: 110, armR_u: -20, armR_f: -135, legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30 };
for (const n of ['Roddy', 'Charles', 'Darrick', 'Timi']) for (const body of ['regular', 'big']) for (const posed of [0, 1]) {
  const pp = presetPuppet(n); await applyPuppet(pp.d); setBody(body, true); puppet.rig2 = 1; renderAll(); await new Promise(q => setTimeout(q, 20));
  for (const [v, k] of [[0, 'q'], [1, 'f']]) { const c = document.createElement('canvas'); c.width = 110; c.height = 100; const g = c.getContext('2d'); POSE.on = !!posed; POSE.angles = posed ? { ...pose } : {}; VIEW_FORCE = v;
    try { for (let i = 0; i < 2; i++) { g.clearRect(0, 0, 110, 100); g.save(); g.translate(15, -30); drawPuppet(g); g.restore(); } } catch (e) { errs.push(n + e.message); }
    VIEW_FORCE = null; POSE.on = false; imgs['jp_' + n + '_' + body + '_' + posed + '_' + k + '.png'] = c.toDataURL(); } }
return { imgs, errs };
