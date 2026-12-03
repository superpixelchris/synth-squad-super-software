const st = () => [puppet.height, puppet.body, puppet.rig2, pupHeight(), pupSize(), rig2Body()].join('/');
puppet = defaultPuppet(); puppet.rig2 = 0; renderAll(); info.push('start ' + st());
setSize('child'); info.push('child from off -> ' + st());
$('body2Btn').click(); info.push('new body off on child -> ' + st()); $('body2Btn').click(); info.push('on again -> ' + st());
setSize('small'); setBody('thin'); info.push('small thin ' + st()); puppet.body = 'big'; info.push('small big(stored) ' + st());
setSize('teen'); info.push('teen ' + st()); setSize('short'); info.push('short from teen ' + st()); setSize('regular'); info.push('regular ' + st());
setBody('pregnant'); setSize('child'); info.push('child from pregnant ' + st());
puppet.height = 'child'; puppet.rig2 = 0; info.push('stored child, rig2 0 -> ' + st());
info.push('buttons: ' + [...(($('bodySeg') || $('bodySegWs') || document.createElement('div')).querySelectorAll('button'))].map(b => b.textContent + (b.disabled ? '(off)' : '') + (b.classList.contains('on') ? '*' : '')).join(' | '));
puppet.rig2 = 1; renderBodySeg(); info.push('buttons child: ' + [...(($('bodySeg') || $('bodySegWs') || document.createElement('div')).querySelectorAll('button'))].map(b => b.textContent + (b.disabled ? '(off)' : '') + (b.classList.contains('on') ? '*' : '')).join(' | '));
// every top, every lower, on both sizes, all views: no errors, and nothing drawn for an adult left on the figure
const T = assetList('top'); let n = 0; const left = new Set();
for (const size of ['child', 'small']) for (let i = 0; i < T.length; i++) { if (!T[i]) continue; LOOK({ top: i, size, low: i % 3 === 0 ? ['skirt', i % 4] : ['trousers', { len: ['full', '34', 'knee', 'shorts'][i % 4], fit: ['regular', 'slim', 'wide', 'tailored'][i % 4], pocket: [null, 'jeans', 'cargo'][i % 3], hem: [null, 'turnup', 'joggers'][i % 3], waist: i % 2 ? 'belt' : null }], slv: { len: ['none', 'short', 'elbow', '34', 'long'][i % 5], fit: i % 2 ? 'baggy' : 'regular', end: [null, 'cuff', 'rib', 'roll', 'shirt', 'buttons'][i % 6] }, shoe: i % 16, on: { jacket: i % 4, neckwear: i % 3, cape: 0, hat: i % 5 } });
  for (const v of ['q', 'f', 'qb', 'b']) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = VW[v]; let cap; VIEW_CAPTURE = its => { cap = its; }; try { drawPuppet(c.getContext('2d')); drawPuppet(c.getContext('2d')); } catch (e) { errs.push(T[i].n + ' ' + e.message); } VIEW_CAPTURE = null; VIEW_FORCE = null; n++;
    for (const it of cap || []) if (it.img && !it.lost && !it.rig2 && it.slot.g !== 'head' && it.slot.id !== 'prop') left.add(it.slot.id); if (!(cap || []).some(it => it.rig2)) errs.push('fell back ' + T[i].n + v); } }
info.push(n + ' child figures drawn; adult drawings left on a child: ' + ([...left].join(',') || 'none'));
// a prop in the hand
LOOK({ size: 'child' }); const pr = slotById('prop'); pr.a = 0; pr.vis = true; renderAll(); await wait(30); for (const v of ['q', 'f']) SHOT('prop_child_' + v, v); info.push('prop ' + (assetList('prop')[0] || {}).n + ' socket ' + JSON.stringify(socketRest('handR')) + ' wrist ' + jointRest('armR_h'));
setSize('short', true); renderAll(); await wait(30); SHOT('prop_short_q', 'q'); info.push('short: socket ' + JSON.stringify(socketRest('handR')) + ' wrist ' + jointRest('armR_h'));
setSize('regular', true); renderAll(); await wait(30); SHOT('prop_reg_q', 'q'); info.push('regular: socket ' + JSON.stringify(socketRest('handR')) + ' wrist ' + jointRest('armR_h'));
return { imgs, errs, info };
