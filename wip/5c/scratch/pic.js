const PO = OUT.replace(/\/r$/, '/pic'); const shot = (n, v, pose, W, H, ox, oy) => { SHOT('@' + n, v, pose, W, H, ox, oy); imgs[PO + '/' + n + '.png'] = imgs[OUT + '/@' + n + '.png']; delete imgs[OUT + '/@' + n + '.png']; };
const L = {
 tee:   { top: 'Tee', slv: { len: 'short' }, tc: '#e83f41', low: ['trousers', { pocket: 'jeans' }], lc: '#284bbb', hair: 'Crew', hc: '#3b2a20', shoe: 'Sneakers' },
 long:  { top: 'Plain', slv: { len: 'long', end: 'cuff' }, tc: '#3e9e76', low: ['trousers', { fit: 'slim', hem: 'turnup' }], lc: '#58606e', hair: 'Tousled', hc: '#c98a3c', shoe: 'Hightops', sc: '#c0392b' },
 tank:  { top: 'Camisole', slv: { len: 'none' }, tc: '#f2c14e', low: ['shorts', { len: 'shorts' }], lc: '#5c687a', hair: 'Ponytail', hc: '#6f3d25', shoe: 'Slipons', sc: '#2f8f83' },
 dress: { top: 'Scoop', slv: { len: 'short' }, tc: '#d8508c', low: ['dress', 'Sophia dress'], lc: '#d8508c', hair: 'Buns', hc: '#2b2b33', shoe: 'Flats', sc: '#f0ede4' },
 skirt: { top: 'Tee', slv: { len: 'elbow', print: 'stripes' }, tc: '#e86a3f', low: ['skirt', 'Mini'], lc: '#284bbb', hair: 'Bob', hc: '#6f3d25', shoe: 'Sneakers' },
 shorts:{ top: 'Pocket', slv: { len: 'short' }, tc: '#2f8f83', low: ['shorts', { len: 'knee', pocket: 'cargo' }], lc: '#b89b6a', hair: 'Curly', hc: '#3b2a20', shoe: 'Skate', sc: '#44474f' },
 hood:  { top: 'Hoodie', slv: { len: 'long', fit: 'baggy', end: 'rib' }, tc: '#7a4fd0', low: ['trousers', { hem: 'joggers', fit: 'slim' }], lc: '#44474f', hair: 'Afro', hc: '#2b2b33', shoe: 'Sneakers' },
 knit:  { top: 'Knit', slv: { len: 'long', end: 'rib' }, tc: '#c7a13f', low: ['skirt', 'Maxi'], lc: '#6b4fa0', hair: 'Pageboy', hc: '#c98a3c', shoe: 'Boots', sc: '#6a4a36' },
 shirt: { top: 'Casual shirt', slv: { len: 'long', end: 'shirt' }, tc: '#8fc1e3', low: ['trousers', { fit: 'tailored', waist: 'belt' }], lc: '#3b3f52', hair: 'Sidepart', hc: '#6f3d25', shoe: 'Oxfords', sc: '#3a2a22' },
 plaid: { top: 'Athletic', slv: { len: 'none' }, tc: '#3f7fe0', low: ['trousers', { fit: 'wide', detail: 'plaid' }], lc: '#7c8a5a', hair: 'Spiky', hc: '#d8342c', shoe: 'Sneakers' },
 pull:  { top: 'Pullover', slv: { len: 'long', end: 'rib' }, tc: '#9c3f3f', low: ['trousers', {}], lc: '#58606e', hair: 'Bob', shoe: 'Sneakers' },
 mock:  { top: 'Mockneck', slv: { len: 'long' }, tc: '#f0ede4', low: ['trousers', {}], lc: '#58606e', hair: 'Bob', shoe: 'Sneakers' },
 sweet: { top: 'Busty sweetheart', slv: { len: 'none' }, tc: '#b43b3b', low: ['skirt', 'Midi'], lc: '#3b3f52', hair: 'Bob', shoe: 'Flats', sc: '#3b3f52' },
 scoop: { top: 'Scoop', slv: { len: 'short' }, tc: '#3f7fe0', low: ['trousers', {}], hair: 'Bob', shoe: 'Sneakers' },
 jack:  { top: 'Tee', slv: { len: 'short' }, tc: '#f0ede4', low: ['trousers', {}], hair: 'Bob', shoe: 'Boots', on: { jacket: 0, neckwear: 0, cape: 0 } },
 point: { top: 'Tee', slv: { len: 'short' }, low: ['trousers', {}], hair: 'Bob', shoe: 'Sneakers', on: { hand: 'Pointing' } },
};
const P = allPoses(), A = n => P[n].pose.angles, mode = ARGS.mode;
if (mode === 'main') {
  for (const n of ['tee', 'long', 'tank', 'dress', 'skirt', 'shorts', 'hood', 'knit', 'shirt', 'plaid']) for (const size of ['child', 'small']) for (const body of ['regular', 'thin']) { LOOK({ ...L[n], size, body }); await wait(20); for (const v of ['f', 'q', 'b']) shot('m_' + n + '_' + size + '_' + body + '_' + v, v); }
  for (const size of ['child', 'small']) for (const [n, v] of [['tee', 'q'], ['dress', 'f'], ['hood', 'q']]) { LOOK({ ...L[n], size }); await wait(20);
    for (const [pn, ang] of [['walk', walkPose(0.7)], ['up', A('Arms up')], ['sit', A('Sit')]]) shot('p_' + n + '_' + size + '_' + pn, v, ang, 110, 140, 15, 12); }
  for (const size of ['regular', 'short', 'teen', 'child', 'small']) { LOOK({ ...L.tee, size }); if (size === 'teen') info.push('teen = ' + puppet.height + ' + ' + puppet.body + ' ' + rig2Body()); await wait(20); for (const v of ['f', 'q']) shot('s_' + size + '_' + v, v); }
  LOOK({ ...L.tee, size: 'child' }); const pr = slotById('prop'); pr.a = 0; pr.vis = true; renderAll(); await wait(30); shot('f_prop_child', 'q'); setSize('short', true); renderAll(); await wait(30); shot('f_prop_short', 'q');
  LOOK({ ...L.tee, size: 'child', body: 'big' }); info.push('big child shows ' + rig2Body() + ', stored body ' + puppet.body); 
}
for (const [n, sizes] of mode === 'old' ? [['pull', ['regular']], ['shirt', ['regular']]] : [['pull', ['regular', 'child']], ['shirt', ['regular', 'child', 'small']], ['hood', ['regular', 'child', 'small']], ['mock', ['regular', 'child', 'small']], ['sweet', ['regular', 'child']], ['scoop', ['regular', 'child']], ['jack', ['regular', 'child', 'small']], ['point', ['regular', 'child']]])
  for (const size of sizes) { LOOK({ ...L[n], size, body: n === 'sweet' && size === 'regular' ? 'regular' : 'regular' }); if (n === 'sweet') { const c = slotById('collar'); c.a = 1; c.vis = true; renderAll(); } await wait(20); shot('f_' + mode + '_' + n + '_' + size, 'f'); if (n === 'jack' || n === 'hood') shot('f_' + mode + '_' + n + '_' + size + '_q', 'q'); }
if (mode === 'old') { LOOK({ ...L.tee, size: 'short' }); const pr = slotById('prop'); pr.a = 0; pr.vis = true; renderAll(); await wait(30); shot('f_old_prop_short', 'q'); }
return { imgs, errs, info };
