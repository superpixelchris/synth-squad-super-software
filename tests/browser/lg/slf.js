window.toast = () => {}; blinking = false; const imgs = {}, errs = [];
for (const fit of ['regular', 'fitted', 'tailored', 'baggy']) for (const pr of [null, 'stripes']) for (const r of [0, 1]) { puppet = defaultPuppet(); for (const s of puppet.slots) if (['hat', 'hair', 'hairback', 'glasses', 'mustache', 'beard', 'feature', 'neckwear'].includes(s.id)) s.vis = false; setBody('regular', true);
  try { slvApply(slotById('usleeve'), slotById('lsleeve'), { fit, len: 'long', end: null, print: pr }); } catch (e) { errs.push('apply ' + e.message); }
  puppet.rig2 = r; renderAll(); await new Promise(q => setTimeout(q, 30));
  for (const [v, k] of [[0, 'q'], [1, 'f'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; try { drawPuppet(c.getContext('2d')); c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); } catch (e) { errs.push(e.message); } VIEW_FORCE = null; imgs['sf_' + fit + '_' + (pr || 'plain') + '_' + r + '_' + k + '.png'] = c.toDataURL(); } }
return { imgs, errs, sm: slotById('usleeve').smod };
