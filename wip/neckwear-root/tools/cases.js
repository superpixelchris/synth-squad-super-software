// ARG: { part: 'cast'|'rnd'|'mat'|'kids'|'pose'|'pick', n?: number }
const part = ARG.part, errs = [], info = {}; let count = 0;
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const VIEWS = { q: 0, f: 1, qb: 3, b: 4 };
const snap = async (tag, views, W = 80, H = 128, tx = 0, ty = 0) => { for (const k of views) { const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'); VIEW_FORCE = VIEWS[k]; viewMemo.clear();
    try { for (let i = 0; i < 2; i++) { g.clearRect(0, 0, W, H); g.save(); g.translate(tx, ty); drawPuppet(g); g.restore(); } } catch (e) { errs.push(tag + k + ':' + e.message); }
    VIEW_FORCE = null; await SAVE(tag + '_' + k + '.png', c.toDataURL()); count++; } };
const idx = (cat, n) => assetList(cat).findIndex(a => a && a.n === n);
const put = (id, n) => { const s = slotById(id); if (n === null) { s.vis = false; return; } s.a = idx(s.cat, n); s.vis = true; if (typeof afterPick === 'function') afterPick(s); };
const settle = async () => { renderAll(); await new Promise(q => setTimeout(q, 15)); };
const loadP = async (n) => { const pp = presetPuppet(n); await applyPuppet(pp.d); };
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
const ALL = ['q', 'f', 'qb', 'b'], BACK = ['qb', 'b'];
let seed = 1; const R0 = Math.random, seeded = s => { seed = s; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; };
const CAST = ['Roddy', 'Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick'];
if (part === 'cast') {
  for (const n of CAST) for (const r2 of [0, 1]) for (const z of ['regular', 'short', 'teen']) { await loadP(n); setSize(z, true); puppet.rig2 = r2; await settle(); await snap(`cast_${n}_${r2}_${z}`, ALL); }
}
if (part === 'rnd') {
  const bodies = ['regular', 'thin', 'big', 'pregnant'], N = ARG.n || 240;
  for (let i = 0; i < N; i++) { seeded(1000 + i * 7); puppet = defaultPuppet(); setBody(bodies[i % 4], true); puppet.height = 'regular'; try { randomizeLook(); } catch (e) { errs.push('rand' + i + e.message); }
    const z = ['regular', 'regular', 'short'][i % 3]; if (z === 'short') setSize(bodies[i % 4] === 'thin' ? 'teen' : 'short', true);
    Math.random = R0; info[i] = nm('neckwear') + '|' + nm('top') + '|' + nm('jacket');
    for (const r2 of [0, 1]) { puppet.rig2 = r2; await settle(); await snap(`rnd_${i}_${r2}`, ALL); } }
}
if (part === 'mat') {
  const NW = ARG.nw || ['Bandana', 'Scarf', 'Muffler', 'Chain', 'Lanyard'], TOPS = ['Tee', 'Mockneck', 'Busty crew', 'Busty v-neck'], JK = [null, 'Longcoat', 'Suit', 'Zipup', 'Denim'];
  for (const w of NW) for (const t of TOPS) for (const j of JK) for (const z of ['regular', 'short', 'teen']) for (const b of ['regular', 'pregnant']) {
    if (z === 'teen' && b === 'pregnant') continue;
    puppet = defaultPuppet(); setBody(b, true); if (z !== 'regular') setSize(z, true); put('top', t); if (j) put('jacket', j); put('neckwear', w);
    for (const r2 of [0, 1]) { puppet.rig2 = r2; await settle(); await snap(`mat_${w}_${t}_${j || 'none'}_${z}_${b}_${r2}`.replace(/ /g, ''), BACK); } }
}
if (part === 'mat2') {   // the cast's heads (low backs of the head, beards, long hair) with every round-the-neck band on several collars and jackets
  const NW = ['Bandana', 'Scarf', 'Muffler'], JK = [null, 'Longcoat', 'Suit', 'Zipup', 'Denim'];
  for (const n of CAST) for (const w of NW) for (const j of JK) for (const [z, b] of [['regular', null], ['regular', 'pregnant'], ['short', null], ['teen', null]]) {
    await loadP(n); if (b) setBody(b, true); if (z !== 'regular') setSize(z, true);
    if (j) put('jacket', j); else { put('jacket', null); jacketSleeves && jacketSleeves(false); }
    const s = slotById('neckwear'), D = DEFAULT_SLOT.neckwear; s.x = D.x; s.y = D.y; s.tint = 'smart'; s.color = '#faf9f4'; delete s.shadeMid; delete s.shadeDark; put('neckwear', w);
    for (const r2 of [0, 1]) { puppet.rig2 = r2; await settle(); await snap(`m2_${n}_${w}_${j || 'none'}_${z}_${b || 'body'}_${r2}`, BACK); } }
}
if (part === 'mat3') {   // the cast's heads on tops whose collar is tall or open (no collar rise from behind), every round-the-neck band
  for (const n of CAST) for (const w of ['Bandana', 'Scarf', 'Muffler']) for (const t of ['Mockneck', 'Busty v-neck', 'Busty crew', 'Camisole', 'Hoodie']) for (const z of ['regular', 'short']) {
    await loadP(n); if (z !== 'regular') setSize(z, true); put('jacket', null); jacketSleeves(false); put('top', t);
    const s = slotById('neckwear'), D = DEFAULT_SLOT.neckwear; s.x = D.x; s.y = D.y; s.tint = 'smart'; s.color = '#faf9f4'; delete s.shadeMid; delete s.shadeDark; put('neckwear', w);
    for (const r2 of [0, 1]) { puppet.rig2 = r2; await settle(); await snap(`m3_${n}_${w}_${t}_${z}_${r2}`.replace(/ /g, ''), BACK); } }
}
if (part === 'nk') {   // every neckwear piece on a few collars and jackets, Regular and Short, both bodies, with hair and bald: back views (front too with ARG.all)
  const NW = ARG.nw || assetList('neckwear').map(a => a && a.n).filter(Boolean), TOPS = ARG.tops || ['Tee', 'Mockneck', 'Shirt', 'Busty v-neck'], JK = [null, 'Longcoat', 'Denim'];
  for (const w of NW) for (const t of TOPS) for (const j of JK) for (const z of ['regular', 'short']) for (const bald of [0, 1]) {
    puppet = defaultPuppet(); if (z !== 'regular') setSize(z, true); put('top', t); if (j) put('jacket', j); put('neckwear', w); if (bald) { put('hair', null); slotById('hairback').vis = false; }
    for (const r2 of [0, 1]) { puppet.rig2 = r2; await settle(); await snap(`nk_${w}_${t}_${j || 'none'}_${z}_${bald ? 'bald' : 'hair'}_${r2}`.replace(/ /g, ''), ARG.all ? ALL : BACK); } }
}
if (part === 'show') {   // the looks on the before-and-after sheet: every neckwear kind on a plain figure (tee, and a turtle neck), and the cast cases
  const pickIt = (id, n) => { const s = slotById(id), i = idx(s.cat, n); if (typeof pickPiece === 'function') pickPiece(s, i); else { s.a = i; s.vis = true; } afterPick(s); };
  for (const w of ['Scarf', 'Muffler', 'Bandana', 'Chain', 'Necklace', 'Pendant', 'Choker', 'Lanyard', 'Stethoscope', 'Tie', 'Braces']) for (const t of ['Tee', 'Mockneck']) {
    puppet = defaultPuppet(); put('top', t); put('neckwear', w); put('hair', null); slotById('hairback').vis = false; put('hat', null); puppet.rig2 = 1; await settle(); await snap(`show_${w}_${t}`, ALL); }
  for (const [who, w] of [['Charles', null], ['Timi', null], ['Sophia', 'Necklace'], ['Sophia', 'Lanyard'], ['Roddy', 'Muffler'], ['Roddy', null]]) { await loadP(who); if (w) pickIt('neckwear', w); puppet.rig2 = 0; await settle(); await snap(`show_${who}_${w || 'own'}`, ALL); }
}
if (part === 'kids') {
  for (const z of ['child', 'small']) for (let i = 0; i < 12; i++) { seeded(5000 + i * 13); puppet = defaultPuppet(); setSize(z, true); setBody(i % 2 ? 'thin' : 'regular', true); try { randomizeLook(); } catch (e) { errs.push('kid' + e.message); } Math.random = R0;
    put('neckwear', ['Muffler', 'Scarf', 'Bandana', 'Chain'][i % 4]); puppet.rig2 = 1; await settle(); await snap(`kid_${z}_${i}`, ALL); }
}
if (part === 'pose') {
  const pose = { armL_u: 80, armL_f: 110, armR_u: -20, armR_f: -135, legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30, head: 10 };
  const looks = [...CAST.map(n => async () => loadP(n)), ...[0, 1, 2, 3].map(i => async () => { puppet = defaultPuppet(); put('top', 'Tee'); put('jacket', ['Longcoat', 'Suit', null, 'Zipup'][i]); put('neckwear', ['Muffler', 'Scarf', 'Bandana', 'Muffler'][i]); })];
  for (let k = 0; k < looks.length; k++) for (const r2 of [0, 1]) { await looks[k](); puppet.rig2 = r2; await settle(); POSE.on = true; POSE.angles = { ...pose }; await snap(`pose_${k}_${r2}`, ALL, 110, 100, 15, -30); POSE.on = false; POSE.angles = {}; }
}
if (part === 'pick') {   // a piece picked through the picker path: Roddy with a Muffler (pickPiece when the build has it), and a few others
  const pickIt = (id, n) => { const s = slotById(id), i = idx(s.cat, n); if (typeof pickPiece === 'function') pickPiece(s, i); else { s.a = i; s.vis = true; } afterPick(s); };
  for (const [who, id, n] of [['Roddy', 'neckwear', 'Muffler'], ['Roddy', 'neckwear', 'Scarf'], ['Roddy', 'neckwear', '3D glasses'], ['Charles', 'neckwear', 'Scarf'], ['Frank', 'neckwear', 'Muffler'], ['Timi', 'whites', 'Round'], ['Roddy', 'nose', 'Round'], ['Frank', 'shoe', 'Tall']]) for (const r2 of [0, 1]) {
    await loadP(who); pickIt(id, n); const s = slotById(id); info[`${who}_${id}_${n}_${r2}`] = [s.x, s.y, s.spread, s.tint, s.a]; puppet.rig2 = r2; await settle(); await snap(`pick_${who}_${n}_${r2}`.replace(/ /g, ''), ALL); }
}
return { part, count, errs: errs.slice(0, 30), nerr: errs.length, info };
