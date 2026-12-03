// round-6 sweeps (review-5 driver: node wip/beard/review5_tools/drv.js HTML OUT PART wip/beard/tools/sweep6.js)
// PART 0-3 outfit sweep, no neckwear: every top, jacket, dress x Short/Short-thin/Teen/Short-pregnant/Regular/Regular-thin x Feathered/Bob x both bodies (views 1, 3, 4)
// PART 4-7 jackets x 3 tops x 5 neckwear states x Regular/Short/Teen (views 3, 4)
// PART 8-9 long hair x busty/low tops x neckwear x builds x Regular/Short (views 3, 4)
// PART 10 Roddy preset x every neckwear x Regular/Short/Teen, both bodies; the cast with Muffler; Sophia long pregnant busty with each round neckwear (views 0, 1, 3, 4)
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const errs = []; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const CL = () => { for (const n of ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo', 'napeHealMemo']) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
const imgs = {}, info = [], OUT = window.__OUT, PART = window.__PART | 0;
const shot = (nm, v) => { CL(); const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
  try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(nm + ' ' + e.message); } VIEW_FORCE = null; imgs[OUT + '/' + nm + '_' + v + '.png'] = c.toDataURL(); };
const wait = ms => new Promise(q => setTimeout(q, ms)), idx = (cat, n) => assetList(cat).findIndex(a => a && a.n === n);
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
const desc = tag => tag + ' ' + pupSize() + ' ' + puppet.body + ' rig2=' + puppet.rig2 + ' hair:' + nm('hair') + ' neck:' + nm('neckwear') + ' top:' + nm('top') + ' jk:' + nm('jacket') + ' sk:' + nm('skirt');
const names = id => assetList(slotById(id).cat).map(a => a && a.n).filter(Boolean);
const HAIRS = names('hair'), HEADS = names('head'), TOPS = names('top'), JACKETS = names('jacket'), NECKS = names('neckwear');
const put = (id, n) => { const s = slotById(id); if (!s) return; if (n == null) { s.vis = false; return; } const i = idx(s.cat || id, n); if (i < 0) { errs.push('no ' + id + ' ' + n); return; } s.vis = true; s.a = i; };
const base = (sz, body, rig2) => { puppet = defaultPuppet(); puppet.rig2 = rig2; setSize(sz, true); setBody(body, true); puppet.rig2 = rig2; for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood', 'neckwear']) put(id, null); };
const fin = rig2 => { puppet.rig2 = rig2; renderAll(); };
const tg = a => a.join('_').replace(/[^A-Za-z0-9_]/g, '-');
const dress = (sl, on) => { if (sl === 'jacket') { put('top', 'Tee'); put('jacket', on); } else if (sl === 'skirt') { put('top', 'Tee'); put('skirt', on); } else { put('top', on); if (/Busty/.test(on)) put('collar', 'Female torso'); } };
if (PART <= 3) { let k = 0; const outfits = TOPS.map(n => ['top', n]).concat(JACKETS.map(n => ['jacket', n])).concat([['skirt', 'Sophia dress'], ['skirt', 'Maxi']]);
  const cfg = [['short', 'regular'], ['short', 'thin'], ['teen', 'thin'], ['short', 'pregnant'], ['regular', 'regular'], ['regular', 'thin']];
  for (const [sl, on] of outfits) for (const [sz, b] of cfg) for (const hn of ['Feathered', 'Bob']) for (const rig2 of [0, 1]) { const g = k++; if (g % 4 !== PART) continue;
    base(sz, b, rig2); put('hair', hn); put('head', 'Oval'); dress(sl, on); fin(rig2);
    const t = tg(['of', on, sz, b, hn, 'r' + rig2]); info.push(desc(t)); for (const v of [1, 3, 4]) shot(t, v); } }
else if (PART <= 7) { const P = PART - 4; let k = 0;
  for (const jk of JACKETS) for (const tp of ['Tee', 'Shirt', 'Busty scoop']) for (const nw of [null, 'Bandana', 'Scarf', 'Muffler', 'Chain']) for (const sz of ['regular', 'short', 'teen']) { const g = k++; if (g % 4 !== P) continue; const hh = Math.imul(g + 911, 2246822519) >>> 0;
    const rig2 = (hh >>> 3) % 2, b = sz === 'teen' ? 'thin' : ['regular', 'thin', 'big', 'pregnant'][(hh >>> 4) % 4], hn = HAIRS[(hh >>> 7) % HAIRS.length], hd = HEADS[(hh >>> 13) % HEADS.length];
    base(sz, b, rig2); put('hair', hn); put('head', hd); put('top', tp); if (/Busty/.test(tp)) put('collar', 'Female torso'); put('jacket', jk); put('neckwear', nw); fin(rig2);
    const t = tg(['jn', jk, tp, nw || '-', sz, b, 'r' + rig2, hn, hd]); info.push(desc(t)); for (const v of [3, 4]) shot(t, v); } }
else if (PART <= 9) { const P = PART - 8; let k = 0;
  for (const hn of ['Sophia long', 'Lauren long', 'Ringlets', 'Pageboy', 'Tied', 'Ponytail']) for (const tp of ['Busty crew', 'Busty scoop', 'Busty v-neck', 'Busty square', 'Scoop', 'Camisole']) for (const nw of [null, 'Bandana', 'Scarf', 'Muffler', 'Chain'])
    for (const [sz, b] of [['regular', 'pregnant'], ['regular', 'regular'], ['regular', 'big'], ['short', 'pregnant'], ['short', 'regular']]) { const g = k++; if (g % 2 !== P) continue; const rig2 = (g >> 1) % 2, hd = ['Oval', 'Aged', 'Sophia', 'Heart'][(g >> 2) % 4];
      base(sz, b, rig2); put('hair', hn); put('head', hd); put('top', tp); if (/Busty/.test(tp)) put('collar', 'Female torso'); put('neckwear', nw); fin(rig2);
      const t = tg(['lh', hn, tp, nw || '-', sz, b, 'r' + rig2, hd]); info.push(desc(t)); for (const v of [3, 4]) shot(t, v); } }
else if (PART === 10) {
  for (const nw of NECKS) for (const h of ['regular', 'short', 'teen']) for (const rig2 of [0, 1]) { await applyPuppet(presetPuppet('Roddy').d); puppet.rig2 = rig2; setSize(h, true); puppet.rig2 = rig2; put('neckwear', nw); renderAll(); const t = tg(['rod', nw, h, 'r' + rig2]); info.push(desc(t)); for (const v of [0, 1, 3, 4]) shot(t, v); }
  for (const n of ['Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick']) for (const h of ['regular', 'short']) for (const rig2 of [0, 1]) { await applyPuppet(presetPuppet(n).d); puppet.rig2 = rig2; setSize(h, true); puppet.rig2 = rig2; put('neckwear', 'Muffler'); renderAll(); const t = tg(['cmf', n, h, 'r' + rig2]); info.push(desc(t)); for (const v of [3, 4]) shot(t, v); }
  for (const tp of ['Busty scoop', 'Busty v-neck']) for (const nw of [null, 'Bandana', 'Scarf', 'Muffler', 'Chain']) for (const hd of ['Oval', 'Aged']) for (const rig2 of [0, 1]) { base('regular', 'pregnant', rig2); put('hair', 'Sophia long'); put('head', hd); put('top', tp); put('collar', 'Female torso'); put('neckwear', nw); fin(rig2);
    const t = tg(['d2', tp, nw || '-', hd, 'r' + rig2]); info.push(desc(t)); for (const v of [0, 1, 3, 4]) shot(t, v); } }
return { errs: errs.slice(0, 30), info, imgs };
