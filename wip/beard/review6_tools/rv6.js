// review-6 shots. node drv.js HTML OUT PART rv6.js   (own seeds and samples; views 0 3/4 front, 1 front, 3 3/4 behind, 4 behind)
// 0 cast: 7 presets x today's/new body x Regular/Short/Teen x 4 views
// 1-8 random looks: seed 600011 + PART*104729, 30 each, every height, both bodies; every 4th forced neckwear (all 15), every 5th forced jacket, every 7th forced Full beard
// 9-16 outfit x neckwear x height: tops, jackets, skirts x [none, Bandana, Scarf, Muffler, Choker, Chain, Lanyard, Tie, Bowtie] x 5 heights, seeded hair/head/beard
// 17 posed on the plain canvas: cast + 12 random, poses tilt+, tilt-, nod (head+torso), arms up, walk .2/.7
// 18 memo order test: 24 looks, back views, each drawn cold, after 3 other looks, and again cold: written as _cold/_warm
// 19 skin invariance: 36 looks x 7 skins, back views
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const errs = []; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const MEMOS = ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo', 'napeHealMemo', 'napePoseMemo'];
const CL = () => { for (const n of MEMOS) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
const imgs = {}, info = [], OUT = window.__OUT, PART = window.__PART | 0;
let PZ = null, NOCLEAR = false;
const draw = (v) => { if (!NOCLEAR) CL(); if (PZ) { POSE.on = true; POSE.angles = { ...PZ }; } const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
  try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(v + ' ' + e.message); } VIEW_FORCE = null; if (PZ) { POSE.on = false; POSE.angles = {}; } return c; };
const shot = (nm, v) => { imgs[OUT + '/' + nm + '_' + v + '.png'] = draw(v).toDataURL(); };
const wait = ms => new Promise(q => setTimeout(q, ms)), idx = (cat, n) => assetList(cat).findIndex(a => a && a.n === n);
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
const desc = tag => tag + ' ' + pupSize() + ' ' + puppet.body + ' rig2=' + puppet.rig2 + ' head:' + nm('head') + ' hair:' + nm('hair') + ' beard:' + nm('beard') + ' neck:' + nm('neckwear') + ' top:' + nm('top') + ' jk:' + nm('jacket') + ' sk:' + nm('skirt') + ' hat:' + nm('hat') + ' hood:' + nm('hood');
const names = id => assetList(slotById(id).cat).map(a => a && a.n).filter(Boolean);
const HAIRS = names('hair'), HEADS = names('head'), HATS = names('hat'), NECKS = names('neckwear'), TOPS = names('top'), JACKETS = names('jacket'), SKIRTS = names('skirt'), BEARDS = names('beard');
const LONG = ['Sophia long', 'Lauren long', 'Ringlets', 'Pageboy', 'Bob', 'Tied', 'Ponytail', 'Feathered', 'Shaggy', 'Curly', 'Mullet', 'Rattail', 'Afro', 'Coils', 'Textured', 'Emo'];
const sizes = ['regular', 'short', 'teen', 'child', 'small'], bodies = ['regular', 'thin', 'big', 'pregnant'];
const rng = s => () => { s = (s * 48271) % 2147483647; return (s - 1) / 2147483646; };
const put = (id, n) => { const s = slotById(id); if (!s) return; if (n == null) { s.vis = false; return; } const i = idx(s.cat || id, n); if (i < 0) { errs.push('no ' + id + ' ' + n); return; } s.vis = true; s.a = i; };
const base = (sz, body, rig2) => { puppet = defaultPuppet(); puppet.rig2 = rig2; setSize(sz, true); setBody(body, true); if (!['child', 'small'].includes(sz)) puppet.rig2 = rig2; };
const fin = (rig2, sz) => { if (!['child', 'small'].includes(sz)) puppet.rig2 = rig2; renderAll(); };
const tg = a => a.join('_').replace(/[^A-Za-z0-9_]/g, '-');
const CAST = ['Roddy', 'Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick'];
const H = (g, s) => Math.imul(g + s, 2246822519) >>> 0;
if (PART === 0) { for (const n of CAST) { const pp = presetPuppet(n);
  for (const rig2 of [0, 1]) for (const h of ['regular', 'short', 'teen']) { await applyPuppet(pp.d); puppet.rig2 = rig2; setSize(h, true); puppet.rig2 = rig2; renderAll(); await wait(5); const t = tg(['cast', n, h, rig2 ? 'new' : 'old']); info.push(desc(t)); for (const v of [0, 1, 3, 4]) shot(t, v); } } }
else if (PART >= 1 && PART <= 8) { Math.random = rng(600011 + PART * 104729);
  for (let i = 0; i < 30; i++) { const sz = sizes[(i + 3 * PART) % 5], rig2 = ((i >> 2) + PART) % 2, b = ['child', 'small'].includes(sz) ? ['regular', 'thin'][(i + PART) % 2] : sz === 'teen' ? 'thin' : bodies[(i * 5 + PART) % 4];
    base(sz, b, rig2); try { randomizeLook(); } catch (e) { errs.push('rand ' + e.message); }
    if (i % 4 === 1) put('neckwear', NECKS[(i * 3 + PART) % NECKS.length]);
    if (i % 5 === 2) put('jacket', JACKETS[(i + PART * 2) % JACKETS.length]);
    if (i % 7 === 3) put('beard', BEARDS.includes('Full') ? 'Full' : BEARDS[0]);
    fin(rig2, sz); await wait(3); const t = 'r6_' + PART + '_' + String(i).padStart(2, '0'); info.push(desc(t)); for (const v of [0, 1, 3, 4]) shot(t, v); } }
else if (PART >= 9 && PART <= 16) { const P = PART - 9; let k = 0;
  const outfits = TOPS.map(n => ['top', n]).concat(JACKETS.map(n => ['jacket', n])).concat(SKIRTS.map(n => ['skirt', n]));
  for (const [sl, on] of outfits) for (const nw of [null, 'Bandana', 'Scarf', 'Muffler', 'Choker', 'Chain', 'Lanyard', 'Tie', 'Bowtie']) for (const sz of sizes) { const g = k++; if (g % 8 !== P) continue; const hh = H(g, 99991);
    const kid = ['child', 'small'].includes(sz); if (kid && /Busty/.test(on)) continue;
    const rig2 = kid ? 1 : (hh >>> 3) % 2, b = kid ? ['regular', 'thin'][(hh >>> 4) % 2] : sz === 'teen' ? 'thin' : /^Busty/.test(on) ? ['regular', 'pregnant', 'big', 'thin'][(hh >>> 4) % 4] : bodies[(hh >>> 4) % 4];
    const hn = (hh >>> 6) % 2 ? LONG[(hh >>> 7) % LONG.length] : HAIRS[(hh >>> 7) % HAIRS.length], hd = HEADS[(hh >>> 13) % HEADS.length], sk = (hh >>> 17) % 7, hc = (hh >>> 20) % 6;
    base(sz, b, rig2); for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood']) put(id, null); put('hair', hn); put('head', hd); put('neckwear', nw);
    if (sl === 'jacket') { put('top', ['Tee', 'Shirt', 'Hoodie', 'Mockneck'][(hh >>> 24) % 4]); put(sl, on); } else { put(sl, on); if (sl !== 'top') put('top', 'Tee'); }
    if (sl === 'top' && /Busty/.test(on)) put('collar', 'Female torso');
    if ((hh >>> 26) % 3 === 0 && !kid) put('beard', BEARDS[(hh >>> 28) % BEARDS.length]);
    const only = typeof LOOKS !== 'undefined' ? LOOKS : null, t0 = tg(['ox', sl, on, nw || '-', sz, b, 'r' + rig2, hn, hd, 's' + sk, 'h' + hc]); if (only && !only.tags.includes(t0)) continue;   // (LOOKS: {tags, sk}: re-render only these, on another skin)
    applyTone('skin', only ? only.sk : sk); applyTone('hair', hc); fin(rig2, sz);
    const t = only ? t0 + '_S' + only.sk : tg(['ox', sl, on, nw || '-', sz, b, 'r' + puppet.rig2, hn, hd, 's' + sk, 'h' + hc]); info.push(desc(t)); for (const v of (g % 9 === 0 ? [0, 1, 3, 4] : [3, 4])) shot(t, v); } }
else if (PART === 17) { Math.random = rng(424242);
  const POSES = { tiltP: { head: 10, torso: -3 }, tiltM: { head: -10 }, nod: { head: 5, torso: 4 }, up: { armL_u: 165, armR_u: -165 }, walk2: walkPose(0.2), walk7: walkPose(0.7), sit: { legR_t: -80, legR_c: 80, legL_t: -80, legL_c: 80 } };
  const looks = [];
  for (const n of CAST) looks.push(async () => { const pp = presetPuppet(n); await applyPuppet(pp.d); puppet.rig2 = 1; renderAll(); return 'pc_' + n; });
  looks.push(async () => { const pp = presetPuppet('Charles'); await applyPuppet(pp.d); puppet.rig2 = 1; setSize('short', true); puppet.rig2 = 1; put('neckwear', 'Bandana'); renderAll(); return 'pc_CharlesShortBand'; });
  for (let i = 0; i < 12; i++) looks.push(async () => { const sz = sizes[(i + 1) % 5], rig2 = (i >> 1) % 2, b = ['child', 'small'].includes(sz) ? 'thin' : sz === 'teen' ? 'thin' : bodies[(i + 2) % 4]; base(sz, b, rig2); try { randomizeLook(); } catch (e) { errs.push('rand ' + e.message); }
    if (i % 3 === 0) put('neckwear', NECKS[(i * 5) % NECKS.length]); if (i % 4 === 1) put('beard', 'Full'); if (i % 4 === 2) put('jacket', 'Longcoat'); fin(rig2, sz); return 'p6_' + String(i).padStart(2, '0'); });
  for (const L of looks) { const tag0 = await L(); await wait(3); info.push(desc(tag0)); for (const v of [3, 4]) shot(tag0 + '_rest', v); for (const pz of Object.keys(POSES)) { PZ = POSES[pz]; const t = tag0 + '_' + pz; for (const v of [0, 1, 3, 4]) shot(t, v); PZ = null; } } }
else if (PART === 18) { Math.random = rng(77777);
  const L = []; for (let i = 0; i < 24; i++) { const sz = sizes[i % 5], rig2 = (i >> 1) % 2, b = ['child', 'small'].includes(sz) || sz === 'teen' ? 'thin' : bodies[i % 4]; base(sz, b, rig2); try { randomizeLook(); } catch (e) {} if (i % 2) put('neckwear', ['Bandana', 'Scarf', 'Muffler', 'Chain'][i % 4]); if (i % 3 === 0) put('beard', 'Full'); fin(rig2, sz); L.push({ d: JSON.parse(JSON.stringify(puppet)), sz, rig2 }); }
  const load = async q => { puppet = JSON.parse(JSON.stringify(q.d)); renderAll(); await wait(2); };
  for (let i = 0; i < L.length; i++) { await load(L[i]); for (const v of [3, 4]) shot('mm_' + i + '_cold', v);
    NOCLEAR = true; for (const j of [1, 2, 3]) { await load(L[(i + j) % L.length]); for (const v of [3, 4]) draw(v); PZ = { head: 6 }; draw(4); PZ = null; }
    await load(L[i]); for (const v of [3, 4]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v; g.clearRect(0, 0, 80, 128); drawPuppet(g); VIEW_FORCE = null; imgs[OUT + '/mm_' + i + '_warm_' + v + '.png'] = c.toDataURL(); }
    NOCLEAR = false; } }
else if (PART === 19) { let k = 0;
  for (let i = 0; i < 36; i++) { const hh = H(i, 31415), sz = sizes[i % 5], rig2 = ['child', 'small'].includes(sz) ? 1 : (hh >>> 2) % 2, b = ['child', 'small'].includes(sz) || sz === 'teen' ? 'thin' : bodies[(hh >>> 3) % 4];
    const hn = HAIRS[(hh >>> 5) % HAIRS.length], hd = HEADS[(hh >>> 11) % HEADS.length], hc = (hh >>> 15) % 6, nw = (hh >>> 18) % 2 ? ['Bandana', 'Scarf', 'Muffler', 'Choker', 'Chain'][(hh >>> 19) % 5] : null, bd = (hh >>> 23) % 3 === 0 && !['child', 'small'].includes(sz);
    for (let sk = 0; sk < 7; sk++) { base(sz, b, rig2); for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood']) put(id, null); put('hair', hn); put('head', hd); put('neckwear', nw); if (bd) put('beard', 'Full'); applyTone('skin', sk); applyTone('hair', hc); fin(rig2, sz);
      const t = tg(['sk', i, sz, hn, hd, nw || '-', 'h' + hc, 's' + sk]); info.push(desc(t)); for (const v of [3, 4]) shot(t, v); } } }
else if (PART === 20) {   // children: one look with no neckwear and with each neckwear (and a jacket / a hat on some): back views must not change
  for (let i = 0; i < 48; i++) { const hh = H(i, 271), sz = i % 2 ? 'child' : 'small', b = (hh >>> 3) % 2 ? 'thin' : 'regular';
    const hn = (hh >>> 4) % 2 ? LONG[(hh >>> 5) % LONG.length] : HAIRS[(hh >>> 5) % HAIRS.length], hd = HEADS[(hh >>> 11) % HEADS.length], sk = (hh >>> 15) % 7, hc = (hh >>> 18) % 6;
    const top = TOPS.filter(n => !/Busty/.test(n))[(hh >>> 21) % 24], jk = i % 5 === 0 ? JACKETS[(hh >>> 26) % JACKETS.length] : null, hat = i % 7 === 0 ? HATS[(hh >>> 27) % HATS.length] : null;
    for (const nw of [null, ...NECKS]) { base(sz, b, 1); for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood']) put(id, null); put('hair', hn); put('head', hd); put('top', top); if (jk) put('jacket', jk); if (hat) put('hat', hat); put('neckwear', nw);
      applyTone('skin', sk); applyTone('hair', hc); fin(1, sz); const t = tg(['kn', i, sz, nw || 'NONE']); for (const v of [3, 4]) shot(t, v); } } }
else if (PART === 21) {   // Charles: as he is, without his beard, without his muffler, without both; and Roddy with a muffler
  for (const [n, vs] of [['Charles', ['as', 'nobeard', 'nomuff', 'none']], ['Roddy', ['as', 'muff']]]) for (const h of ['regular', 'short', 'teen']) for (const rig2 of [0, 1]) for (const k of vs) {
    await applyPuppet(presetPuppet(n).d); puppet.rig2 = rig2; setSize(h, true); puppet.rig2 = rig2;
    if (k === 'nobeard' || k === 'none') put('beard', null); if (k === 'nomuff' || k === 'none') put('neckwear', null); if (k === 'muff') put('neckwear', 'Muffler');
    renderAll(); await wait(3); const t = tg(['ch', n, h, rig2 ? 'new' : 'old', k]); info.push(desc(t)); for (const v of [3, 4]) shot(t, v); } }
else if (PART === 22) { Math.random = rng(13579);   // a walk cycle, 12 phases, behind and 3/4 behind, plain canvas: cast (new body) and 10 random looks with neckwear
  const looks = []; for (const n of CAST) looks.push(async () => { await applyPuppet(presetPuppet(n).d); puppet.rig2 = 1; renderAll(); return 'wk_' + n; });
  for (let i = 0; i < 10; i++) looks.push(async () => { const sz = sizes[i % 5], b = ['child', 'small', 'teen'].includes(sz) ? 'thin' : bodies[i % 4]; base(sz, b, 1); try { randomizeLook(); } catch (e) {} put('neckwear', ['Bandana', 'Scarf', 'Muffler', 'Chain', 'Choker'][i % 5]); if (i % 3 === 0) put('beard', 'Full'); fin(1, sz); return 'wk_r' + i; });
  for (const L of looks) { const t0 = await L(); await wait(3); info.push(desc(t0)); for (let f = 0; f < 12; f++) { PZ = walkPose(f / 12); for (const v of [3, 4]) shot(t0 + '_f' + String(f).padStart(2, '0'), v); PZ = null; } } }
return { errs: errs.slice(0, 30), info, imgs };
