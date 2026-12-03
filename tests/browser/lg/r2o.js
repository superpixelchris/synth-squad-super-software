window.toast = () => {}; blinking = false; const out = {}, imgs = {};
for (const n of ['Roddy', 'Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick']) { const pp = presetPuppet(n); if (!pp) { out[n] = 'none'; continue; } await applyPuppet(pp.d); puppet.rig2 = 0; renderAll(); await new Promise(q => setTimeout(q, 30));
  for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; drawPuppet(c.getContext('2d')); c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); VIEW_FORCE = null; imgs['r2o_' + n + '_' + k + '.png'] = c.toDataURL(); }
  out[n] = puppet.body; }
return { imgs, out };
