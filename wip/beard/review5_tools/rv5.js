// review-5 shots. node drv.js HTML OUT PART rv5.js
// PART 0 cast (both bodies, Regular/Short/Teen, 4 views); 1 cast x every neckwear (new body, Regular/Short/Teen; back views)
// 2-9 random looks (own seeds; every third with a forced neckwear that goes round the neck); 10-13 every neckwear x every height x every build x both bodies
// 14-15 round neckwear x every hat and the hood x every height; 16-17 tops, jackets, dresses, busty and pregnant x neckwear x every height
// 18-19 children in every outfit (tops x skirts x neckwear, both builds); 20 posed
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const errs = []; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const CL = () => { for (const n of ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo']) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
const imgs = {}, info = [], OUT = window.__OUT, PART = window.__PART | 0;
let PZ = null;
const shot = (nm, v) => { CL(); if (PZ) { POSE.on = true; POSE.angles = { ...PZ }; } const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
  try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(nm + ' ' + e.message); } VIEW_FORCE = null; if (PZ) { POSE.on = false; POSE.angles = {}; } imgs[OUT + '/' + nm + '_' + v + '.png'] = c.toDataURL(); };
const wait = ms => new Promise(q => setTimeout(q, ms)), idx = (cat, n) => assetList(cat).findIndex(a => a && a.n === n);
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
const desc = tag => tag + ' ' + pupSize() + ' ' + puppet.body + ' rig2=' + puppet.rig2 + ' head:' + nm('head') + ' hair:' + nm('hair') + ' beard:' + nm('beard') + ' neck:' + nm('neckwear') + ' top:' + nm('top') + ' jk:' + nm('jacket') + ' sk:' + nm('skirt') + ' hat:' + nm('hat') + ' hood:' + nm('hood');
const names = id => assetList(slotById(id).cat).map(a => a && a.n).filter(Boolean);
const HAIRS = names('hair'), HEADS = names('head'), HATS = names('hat'), NECKS = names('neckwear'), TOPS = names('top'), JACKETS = names('jacket'), SKIRTS = names('skirt'), BEARDS = names('beard');
const ROUND = ['Bandana', 'Scarf', 'Muffler', 'Chain', 'Necklace', 'Pendant', 'Choker', 'Lanyard', 'Stethoscope'];
const sizes = ['regular', 'short', 'teen', 'child', 'small'], bodies = ['regular', 'thin', 'big', 'pregnant'];
const rng = s => () => { s = (s * 48271) % 2147483647; return (s - 1) / 2147483646; };
const put = (id, n) => { const s = slotById(id); if (!s) return; if (n == null) { s.vis = false; return; } const i = idx(s.cat || id, n); if (i < 0) { errs.push('no ' + id + ' ' + n); return; } s.vis = true; s.a = i; };
const base = (sz, body, rig2) => { puppet = defaultPuppet(); puppet.rig2 = rig2; setSize(sz, true); setBody(body, true); if (!['child', 'small'].includes(sz)) puppet.rig2 = rig2; };
const fin = (rig2, sz) => { if (!['child', 'small'].includes(sz)) puppet.rig2 = rig2; renderAll(); };
const tg = a => a.join('_').replace(/[^A-Za-z0-9_]/g, '-');
const CAST = ['Roddy', 'Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick'];
if (PART === 0) { for (const n of CAST) { const pp = presetPuppet(n);
  for (const rig2 of [0, 1]) for (const h of ['regular', 'short', 'teen']) { await applyPuppet(pp.d); puppet.rig2 = rig2; setSize(h, true); puppet.rig2 = rig2; renderAll(); await wait(5); const t = tg(['cast', n, h, rig2 ? 'new' : 'old']); info.push(desc(t)); for (const v of [0, 1, 3, 4]) shot(t, v); } } }
else if (PART === 1) { for (const n of CAST) { const pp = presetPuppet(n);
  for (const nw of NECKS) for (const h of ['regular', 'short', 'teen']) { await applyPuppet(pp.d); puppet.rig2 = 1; setSize(h, true); puppet.rig2 = 1; put('neckwear', nw); renderAll(); const t = tg(['cnw', n, nw, h]); info.push(desc(t)); for (const v of (nw === 'Bandana' ? [0, 1, 3, 4] : [3, 4])) shot(t, v); } } }
else if (PART >= 2 && PART <= 9) { Math.random = rng(31337 + PART * 7919);
  for (let i = 0; i < 30; i++) { const sz = sizes[(i + 2 * PART) % 5], rig2 = ((i >> 1) + PART) % 2, b = ['child', 'small'].includes(sz) ? ['regular', 'thin'][i % 2] : bodies[(i * 3 + PART) % 4];
    base(sz, b, rig2); try { randomizeLook(); } catch (e) { errs.push('rand ' + e.message); }
    if (i % 3 === 0) put('neckwear', ROUND[(i + PART) % ROUND.length]);
    fin(rig2, sz); await wait(3); const t = 'r5_' + PART + '_' + String(i).padStart(2, '0'); info.push(desc(t)); for (const v of [0, 1, 3, 4]) shot(t, v); } }
else if (PART >= 10 && PART <= 13) { const P = PART - 10; let k = 0;
  const cfg = []; for (const sz of sizes) for (const b of (['child', 'small'].includes(sz) ? ['regular', 'thin'] : sz === 'teen' ? ['thin'] : bodies)) for (const rig2 of (['child', 'small'].includes(sz) ? [1] : [0, 1])) cfg.push([sz, b, rig2]);
  for (const nw of NECKS) for (const [sz, b, rig2] of cfg) for (let j = 0; j < 2; j++) { const g = k++; if (g % 4 !== P) continue; const hh = Math.imul(g + 7177, 2246822519) >>> 0;
    const hn = HAIRS[hh % HAIRS.length], hd = HEADS[(hh >>> 6) % HEADS.length], sk = (hh >>> 11) % 7, hc = (hh >>> 14) % 6, bd = (hh >>> 17) % 4 === 0 ? BEARDS[(hh >>> 19) % BEARDS.length] : null;
    base(sz, b, rig2); for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood']) put(id, null); put('hair', j === 1 && (hh >>> 22) % 3 === 0 ? null : hn); put('head', hd); put('neckwear', nw); if (bd) put('beard', bd);
    applyTone('skin', sk); applyTone('hair', hc); fin(rig2, sz);
    const t = tg(['nw', nw, sz, b, 'r' + puppet.rig2, nm('hair'), hd, bd || '-', 's' + sk, 'h' + hc]); info.push(desc(t)); for (const v of (g % 5 === 0 ? [0, 1, 3, 4] : [3, 4])) shot(t, v); } }
else if (PART >= 14 && PART <= 15) { const P = PART - 14; let k = 0;
  for (const nw of ROUND) for (const cv of HATS.concat(['Hood'])) for (const sz of sizes) { const g = k++; if (g % 2 !== P) continue; const hh = Math.imul(g + 4049, 2654435761) >>> 0;
    const rig2 = (hh >>> 3) % 2, b = ['child', 'small'].includes(sz) ? ['regular', 'thin'][(hh >>> 4) % 2] : sz === 'teen' ? 'thin' : bodies[(hh >>> 4) % 4];
    const hn = HAIRS[(hh >>> 7) % HAIRS.length], hd = HEADS[(hh >>> 13) % HEADS.length], sk = (hh >>> 17) % 7, hc = (hh >>> 20) % 6;
    base(sz, b, rig2); for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood']) put(id, null); put('hair', hn); put('head', hd); put('neckwear', nw);
    if (cv === 'Hood') { const s = slotById('hood'); s.vis = true; s.a = 0; if ((hh >>> 24) % 2) put('top', 'Hoodie'); } else put('hat', cv);
    applyTone('skin', sk); applyTone('hair', hc); fin(rig2, sz);
    const t = tg(['hc', nw, cv, sz, b, 'r' + puppet.rig2, hn, hd, 's' + sk, 'h' + hc]); info.push(desc(t)); for (const v of [3, 4]) shot(t, v); } }
else if (PART >= 16 && PART <= 17) { const P = PART - 16; let k = 0;
  const outfits = TOPS.map(n => ['top', n]).concat(JACKETS.map(n => ['jacket', n])).concat(SKIRTS.map(n => ['skirt', n])).concat([['mantle', 'Fur shoulders'], ['cape', 'Red cape']]);
  for (const [sl, on] of outfits) for (const nw of [null, 'Bandana', 'Scarf', 'Muffler', 'Chain', 'Choker']) for (const sz of ['regular', 'short', 'teen']) { const g = k++; if (g % 2 !== P) continue; const hh = Math.imul(g + 1913, 2246822519) >>> 0;
    const rig2 = (hh >>> 3) % 2, b = sz === 'teen' ? 'thin' : /^Busty/.test(on) ? ['regular', 'pregnant', 'big'][(hh >>> 4) % 3] : bodies[(hh >>> 4) % 4];
    const hn = HAIRS[(hh >>> 7) % HAIRS.length], hd = HEADS[(hh >>> 13) % HEADS.length], sk = (hh >>> 17) % 7, hc = (hh >>> 20) % 6;
    base(sz, b, rig2); for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood']) put(id, null); put('hair', hn); put('head', hd); put('neckwear', nw);
    if (sl === 'jacket') { put('top', 'Tee'); put('jacket', on); } else { put(sl, on); if (sl !== 'top') put('top', 'Tee'); }
    if (sl === 'top' && /Busty/.test(on)) put('collar', 'Female torso');
    if ((hh >>> 23) % 4 === 0) put('beard', 'Full');
    applyTone('skin', sk); applyTone('hair', hc); fin(rig2, sz);
    const t = tg(['of', sl, on, nw || '-', sz, b, 'r' + puppet.rig2, hn, hd, 's' + sk, 'h' + hc]); info.push(desc(t)); for (const v of (g % 6 === 0 ? [0, 1, 3, 4] : [3, 4])) shot(t, v); } }
else if (PART >= 18 && PART <= 19) { const P = PART - 18; let k = 0;
  const outfits = TOPS.filter(n => !/Busty/.test(n)).map(n => ['top', n]).concat(SKIRTS.map(n => ['skirt', n])).concat(JACKETS.slice(0, 4).map(n => ['jacket', n]));
  for (const [sl, on] of outfits) for (const nw of [null, 'Bandana', 'Scarf', 'Muffler', 'Chain', 'Choker', 'Lanyard']) for (const sz of ['child', 'small']) { const g = k++; if (g % 2 !== P) continue; const hh = Math.imul(g + 3301, 2654435761) >>> 0;
    const b = ['regular', 'thin'][(hh >>> 4) % 2], hn = HAIRS[(hh >>> 7) % HAIRS.length], hd = HEADS[(hh >>> 13) % HEADS.length], sk = (hh >>> 17) % 7, hc = (hh >>> 20) % 6;
    base(sz, b, 1); for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood']) put(id, null); put('hair', hn); put('head', hd); put('neckwear', nw);
    if (sl === 'jacket') { put('top', 'Tee'); put('jacket', on); } else { put(sl, on); if (sl !== 'top') put('top', 'Tee'); }
    if ((hh >>> 23) % 3 === 0) put('hat', HATS[(hh >>> 25) % HATS.length]);
    applyTone('skin', sk); applyTone('hair', hc); fin(1, sz);
    const t = tg(['kid', sl, on, nw || '-', sz, b, hn, hd, 's' + sk, 'h' + hc]); info.push(desc(t)); for (const v of [3, 4]) shot(t, v); } }
else if (PART === 20) { Math.random = rng(271828183);
  const POSES = { up: { armL_u: 160, armR_u: -160 }, tilt: { head: -8, armL_u: 40, armR_u: -10 }, side: { armL_u: 80, armL_f: 60, armR_u: -30, legL_t: -15 } };
  const looks = [];
  for (const n of CAST) looks.push(async () => { const pp = presetPuppet(n); await applyPuppet(pp.d); puppet.rig2 = 1; put('neckwear', 'Scarf'); renderAll(); return 'pcast_' + n; });
  for (let i = 0; i < 12; i++) looks.push(async () => { const sz = sizes[i % 5], rig2 = (i >> 1) % 2, b = ['child', 'small'].includes(sz) ? 'regular' : bodies[i % 4]; base(sz, b, rig2); try { randomizeLook(); } catch (e) { errs.push('rand ' + e.message); }
    if (i % 2 === 0) put('neckwear', ROUND[i % ROUND.length]); fin(rig2, sz); return 'p5_' + String(i).padStart(2, '0'); });
  for (const L of looks) { const tag0 = await L(); await wait(3); for (const pz of Object.keys(POSES)) { PZ = POSES[pz]; const t = tag0 + '_' + pz; info.push(desc(t)); for (const v of [0, 1, 3, 4]) shot(t, v); PZ = null; } } }
return { errs: errs.slice(0, 30), info, imgs };
