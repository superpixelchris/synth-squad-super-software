window.toast = () => {}; blinking = false; const imgs = {}, errs = [], names = [];
const T = assetList('top'); const re = window.reportError;
for (let i = 0; i < T.length; i++) { if (!T[i]) continue; for (const r of [0, 1]) { puppet = defaultPuppet(); for (const s of puppet.slots) if (['hat', 'hair', 'hairback', 'glasses', 'mustache', 'beard', 'feature', 'neckwear'].includes(s.id)) s.vis = false; setBody('regular', true);
  const t = puppet.slots.find(s => s.id === 'top'); t.a = i; if (/Busty/.test(T[i].n)) { const c = puppet.slots.find(s => s.id === 'collar'); c.a = 1; c.vis = true; }
  puppet.rig2 = r; renderAll(); await new Promise(q => setTimeout(q, 20));
  for (const [v, k] of [[0, 'q'], [1, 'f'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; try { drawPuppet(c.getContext('2d')); c.getContext('2d').clearRect(0, 0, 80, 128); let cap; VIEW_CAPTURE = its => { cap = its; }; drawPuppet(c.getContext('2d')); VIEW_CAPTURE = null; if (r && !cap.some(it => it.rig2)) errs.push(T[i].n + ' fell back'); } catch (e) { errs.push(T[i].n + ': ' + e.message); } VIEW_FORCE = null; imgs['tp_' + i + '_' + r + '_' + k + '.png'] = c.toDataURL(); } } names.push(i + ':' + T[i].n); }
return { imgs, errs, names: names.join('|') };
