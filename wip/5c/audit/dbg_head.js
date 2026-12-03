// the back of the head, layer by layer, adult vs child (OUT filled by sed)
window.toast = () => {}; blinking = false; const imgs = {}, info = [];
const OUT = '__OUT__';
for (const size of ['regular', 'short', 'child', 'small']) for (const [tag, off] of [['all', []], ['nohair', ['hair']], ['nohb', ['hairback']], ['none', ['hair', 'hairback', 'hat']]]) {
  puppet = defaultPuppet(); puppet.rig2 = 1; setSize(size, true); for (const id of off) slotById(id).vis = false; renderAll();
  for (const [v, k] of [[4, 'b'], [3, 'qb']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; heightCache.clear(); cache.clear(); drawPuppet(c.getContext('2d')); c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); VIEW_FORCE = null; imgs[OUT + '/h_' + size + '_' + tag + '_' + k + '.png'] = c.toDataURL(); }
  info.push(size + ' hair=' + slotById('hair').a + ' hb=' + slotById('hairback').a); }
return { imgs, info };
