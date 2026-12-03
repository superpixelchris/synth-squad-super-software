// Kid audit renders (run with: cd tests/browser/lg && HTML=file://... node run.js <filled copy>). __OUT__ and __MODE__ are filled in by audit.sh.
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const OUT = '__OUT__', MODE = '__MODE__', imgs = {}, errs = [], info = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const VW = { q: 0, f: 1, qb: 3, b: 4 };
const col = (link, c) => puppet.slots.forEach(s => { if (s.link === link) { s.color = c; delete s.shadeMid; delete s.shadeDark; delete s.shadeHi; } });
const idx = (cat, n) => typeof n === 'number' ? n : assetList(cat).findIndex(a => a && a.n === n);
function LOOK(sp) {
  puppet = defaultPuppet();
  for (const s of puppet.slots) if (['hat', 'glasses', 'mustache', 'beard', 'feature', 'neckwear', 'scar', 'tattoo', 'tattoo2', 'earring', 'nosering'].includes(s.id)) s.a = -1;
  const t = slotById('top'); t.a = idx('top', sp.top ?? 'Tee'); if (sp.mod) t.mod = sp.mod;
  if (sp.low) { const [k, a] = sp.low; if (k === 'skirt' || k === 'dress') setLowerStyle('skirt', idx('skirt', a), true); else setLowerStyle(k, { ...TRS_DEFAULT, ...a }, true); }
  slvApply(slotById('usleeve'), slotById('lsleeve'), { ...SLV_DEFAULT, ...(sp.slv || {}) });
  if (sp.tc) col('top', sp.tc); if (sp.lc) col('pants', sp.lc);
  if (sp.shoe !== undefined) { const s = slotById('shoe'); s.a = sp.shoe === null ? -1 : idx('shoe', sp.shoe); } if (sp.sc) { col('shoes', sp.sc); slotById('shoe').tint = 'smart'; }
  if (sp.hair !== undefined) { const h = slotById('hair'), hb = slotById('hairback'); h.a = idx('hair', sp.hair); const own = assetList(hb.cat).findIndex(a => a && a.n === sp.hair); if (own >= 0) hb.a = own; }
  if (sp.hc) col('hair', sp.hc);
  for (const [id, n] of Object.entries(sp.on || {})) { const s = slotById(id); s.a = idx(s.cat, n); s.vis = true; afterPick(s); }
  puppet.rig2 = 1; setBody(sp.body || 'regular', true); setSize(sp.size || 'regular', true);
  renderAll();
}
const CL = () => { for (const n of ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo']) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
function SHOT(name, v, pose, W = 80, H = 128, ox = 0, oy = 0) { CL(); const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'); POSE.on = !!pose; POSE.angles = pose ? { ...pose } : {}; VIEW_FORCE = VW[v];
  try { for (let i = 0; i < 2; i++) { g.clearRect(0, 0, W, H); g.save(); g.translate(ox, oy); drawPuppet(g); g.restore(); } } catch (e) { errs.push(name + ' ' + e.message); }
  VIEW_FORCE = null; POSE.on = false; POSE.angles = {}; imgs[OUT + '/' + name + '.png'] = c.toDataURL(); }
const wait = ms => new Promise(q => setTimeout(q, ms));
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
 mock:  { top: 'Mockneck', slv: { len: 'long' }, tc: '#f0ede4', low: ['trousers', {}], lc: '#58606e', hair: 'Bob', shoe: 'Sneakers' },
 midi:  { top: 'Scoop', slv: { len: 'none' }, tc: '#b43b3b', low: ['skirt', 'Midi'], lc: '#3b3f52', hair: 'Long', shoe: 'Flats', sc: '#3b3f52' },
 jack:  { top: 'Tee', slv: { len: 'short' }, tc: '#f0ede4', low: ['trousers', {}], lc: '#58606e', hair: 'Bob', shoe: 'Boots', on: { jacket: 0 } },
 bare:  { top: 'Tee', slv: { len: 'short' }, tc: '#e8b03f', low: ['shorts', { len: 'shorts' }], lc: '#3e9e76', hair: 'Crew', shoe: null },
};
const SZ = [['child', 'regular'], ['child', 'thin'], ['small', 'regular'], ['small', 'thin'], ['teen', 'thin'], ['regular', 'regular']];
const P = allPoses(), A = n => P[n].pose.angles;
if (MODE === 'grid') {
  for (const n of Object.keys(L)) for (const [size, body] of SZ) { LOOK({ ...L[n], size, body }); await wait(10);
    info.push(n + ' ' + size + '/' + body + ' -> ' + rig2Body() + ' h=' + puppet.height + ' rig2=' + puppet.rig2 + ' jacket vis=' + slotById('jacket').vis + ' a=' + slotById('jacket').a + ' usleeve.link=' + slotById('usleeve').link);
    for (const v of ['q', 'f', 'qb', 'b']) SHOT('g_' + n + '_' + size + '_' + body + '_' + v, v); }
} else if (MODE === 'pose') {
  const poses = [['walk', walkPose(0.7)], ['up', A('Arms up')], ['sit', A('Sit')], ['kick', { armL_u: 80, armL_f: 110, armR_u: -20, armR_f: -135, legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30 }]];
  for (const n of ['tee', 'dress', 'hood', 'tank', 'knit', 'shorts']) for (const [size, body] of SZ.slice(0, 5)) { LOOK({ ...L[n], size, body }); await wait(10);
    for (const v of ['q', 'f']) for (const [pn, ang] of poses) SHOT('p_' + n + '_' + size + '_' + body + '_' + pn + '_' + v, v, ang, 110, 140, 15, 6); }
}
return { errs, info, imgs };
