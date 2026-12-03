window.toast = () => {}; blinking = false; const imgs = {};
for (const r of [0, 1]) { puppet = defaultPuppet(); for (const s of puppet.slots) if (['hat', 'hair', 'hairback', 'glasses', 'mustache', 'beard', 'feature', 'neckwear', 'top', 'usleeve', 'lsleeve', 'jacket', 'hips', 'thighs', 'calves', 'shoe'].includes(s.id)) s.vis = false; setBody('regular', true);
  puppet.rig2 = r; renderAll(); await new Promise(q => setTimeout(q, 30));
  for (const [v, k] of [[0, 'q'], [1, 'f'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; drawPuppet(c.getContext('2d')); c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); VIEW_FORCE = null; imgs['bare_' + r + '_' + k + '.png'] = c.toDataURL(); } }
return { imgs };
