// Renders for the pictures for Chris (children_sheet.png, shoes.png). __OUT__ filled by pic.sh. Uses LOOK/SHOT as audit.js.
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const OUT = '__OUT__', imgs = {}, errs = [], info = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const VW = { q: 0, f: 1, qb: 3, b: 4 };
const col = (link, c) => puppet.slots.forEach(s => { if (s.link === link) { s.color = c; delete s.shadeMid; delete s.shadeDark; delete s.shadeHi; } });
const idx = (cat, n) => typeof n === 'number' ? n : assetList(cat).findIndex(a => a && a.n === n);
function LOOK(sp) {
  puppet = defaultPuppet();
  for (const s of puppet.slots) if (['hat', 'glasses', 'mustache', 'beard', 'feature', 'neckwear', 'scar', 'tattoo', 'tattoo2', 'earring', 'nosering'].includes(s.id)) s.a = -1;
  const t = slotById('top'); t.a = idx('top', sp.top ?? 'Tee');
  if (sp.low) { const [k, a] = sp.low; if (k === 'skirt' || k === 'dress') setLowerStyle('skirt', idx('skirt', a), true); else setLowerStyle(k, { ...TRS_DEFAULT, ...a }, true); }
  slvApply(slotById('usleeve'), slotById('lsleeve'), { ...SLV_DEFAULT, ...(sp.slv || {}) });
  if (sp.tc) col('top', sp.tc); if (sp.lc) col('pants', sp.lc);
  if (sp.shoe !== undefined) { const s = slotById('shoe'); s.a = sp.shoe === null ? -1 : idx('shoe', sp.shoe); } if (sp.sc) { col('shoes', sp.sc); slotById('shoe').tint = 'smart'; }
  if (sp.hair !== undefined) { const h = slotById('hair'), hb = slotById('hairback'); h.a = idx('hair', sp.hair); const own = assetList(hb.cat).findIndex(a => a && a.n === sp.hair); hb.a = own; }
  if (sp.hc) col('hair', sp.hc);
  puppet.rig2 = 1; setBody(sp.body || 'regular', true); setSize(sp.size || 'regular', true);
  renderAll();
}
const CL = () => { for (const n of ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo']) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
function SHOT(name, v) { CL(); const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = VW[v];
  try { for (let i = 0; i < 2; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(name + ' ' + e.message); }
  VIEW_FORCE = null; imgs[OUT + '/' + name + '.png'] = c.toDataURL(); }
const wait = ms => new Promise(q => setTimeout(q, ms));
const L = {
 a_tee:   { top: 'Tee', slv: { len: 'short' }, tc: '#e83f41', low: ['trousers', { pocket: 'jeans' }], lc: '#284bbb', hair: 'Crew', hc: '#3b2a20', shoe: 'Sneakers', sc: '#f0ede4' },
 b_dress: { top: 'Scoop', slv: { len: 'short' }, tc: '#d8508c', low: ['dress', 'Sophia dress'], hair: 'Buns', hc: '#2b2b33', shoe: 'Flats', sc: '#e8b03f' },
 c_hood:  { top: 'Hoodie', slv: { len: 'long', fit: 'baggy', end: 'rib' }, tc: '#7a4fd0', low: ['trousers', { hem: 'joggers', fit: 'slim' }], lc: '#44474f', hair: 'Curly', hc: '#6f3d25', shoe: 'Sneakers', sc: '#3f7fe0' },
 d_tank:  { top: 'Camisole', slv: { len: 'none' }, tc: '#f2c14e', low: ['shorts', { len: 'shorts' }], lc: '#5c687a', hair: 'Ponytail', hc: '#c98a3c', shoe: 'Slipons', sc: '#2f8f83' },
 e_skirt: { top: 'Tee', slv: { len: 'elbow', print: 'stripes' }, tc: '#3e9e76', low: ['skirt', 'Mini'], lc: '#284bbb', hair: 'Bob', hc: '#2b2b33', shoe: 'Boots', sc: '#6a4a36' },
};
const SZ = [['child', 'regular'], ['child', 'thin'], ['small', 'regular'], ['small', 'thin'], ['teen', 'thin']];
for (const n of Object.keys(L)) for (const [size, body] of SZ) { LOOK({ ...L[n], size, body }); await wait(10); for (const v of ['q', 'f', 'qb', 'b']) SHOT('c_' + n + '__' + size + '_' + body + '__' + v, v); }
// shoes: bare legs, one shoe colour; the made child shoe and an adult's original drawing (Sneakers) in the same colour
for (const [size, shoe] of [['child', 'Sneakers'], ['small', 'Sneakers'], ['regular', 'Sneakers']]) { LOOK({ top: 'Tee', slv: { len: 'short' }, tc: '#f0ede4', low: ['shorts', { len: 'shorts' }], lc: '#5c687a', hair: 'Crew', shoe, sc: '#d8342c', size });
  await wait(10); info.push(size + ' shoe tint ' + slotById('shoe').tint + ' colour ' + slotById('shoe').color); for (const v of ['q', 'f', 'qb', 'b']) SHOT('s_' + size + '__' + v, v); }
return { errs, info, imgs };
