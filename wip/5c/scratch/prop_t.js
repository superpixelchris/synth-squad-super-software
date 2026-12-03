const out = {};
for (const rig of [1, 0]) for (const size of ['regular', 'short']) for (const body of ['regular','thin']) for (const pi of [0, 3, 7]) { LOOK({ ...{ top: 'Tee', slv: { len: 'short' }, low: ['trousers', {}], hair: 'Bob', shoe: 'Sneakers' }, body, rig2: rig }); puppet.height = size; puppet.rig2 = rig; const pr = slotById('prop'); pr.a = pi; pr.vis = true; try { heightCache.clear(); } catch (e) {} renderAll(); await wait(30);
  for (const v of ['q', 'f', 'b']) { const n = 'prop_' + rig + '_' + size + '_' + body + '_' + pi + '_' + v; SHOT(n, v, null, 120, 140, 20, 6); out[n] = imgs[OUT + '/' + n + '.png']; delete imgs[OUT + '/' + n + '.png']; } }
return JSON.stringify({ errs, out });
