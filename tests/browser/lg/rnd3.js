window.toast = () => {}; blinking = false; const imgs = {}, errs = [], info = [];
const re = window.reportError; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
let seed = 7; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const bodies = ['regular', 'thin', 'big', 'pregnant'];
for (let i = 0; i < 16; i++) { puppet = defaultPuppet(); setBody(bodies[i % 4], true); puppet.height = i % 8 >= 4 ? 'short' : 'regular'; try { randomizeLook(); } catch (e) { errs.push('rand ' + e.message); }
  puppet.rig2 = 1; renderAll(); await new Promise(q => setTimeout(q, 30));
  const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; }; const h = slotById('hips');
  info.push(i + ' ' + bodies[i % 4] + '/' + puppet.height + ' top:' + nm('top') + ' jacket:' + nm('jacket') + ' skirt:' + nm('skirt') + ' trs:' + (h && h.tmod ? [h.tmod.len, h.tmod.fit, h.tmod.detail].join('/') : nm('hips')));
  for (const [v, k] of [[0, 'q'], [1, 'f'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; try { drawPuppet(c.getContext('2d')); c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); } catch (e) { errs.push(i + k + e.message); } VIEW_FORCE = null; imgs['rn_' + i + '_' + k + '.png'] = c.toDataURL(); } }
return { imgs, errs, info };
