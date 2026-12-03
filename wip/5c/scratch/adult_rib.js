LOOK({ top: 'Pullover', slv: { len: 'long', end: 'rib' }, tc: '#9c3f3f', low: ['trousers', {}], lc: '#58606e', hair: 'Bob', shoe: 'Sneakers' }); puppet.rig2 = 1; renderAll(); await wait(20);
for (const v of ['f', 'q']) SHOT('ad_rib_' + v, v);
LOOK({ top: 'Pullover', slv: { len: 'short' }, tc: '#9c3f3f', low: ['trousers', {}], lc: '#58606e', hair: 'Bob', shoe: 'Sneakers' }); await wait(20); SHOT('ad_rib2_f', 'f');
return { imgs, errs };
