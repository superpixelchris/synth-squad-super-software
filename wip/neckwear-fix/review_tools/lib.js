window.toast = () => {}; blinking = false; { const ab = $('autoBlink'); if (ab) { ab.checked = false; ab.dispatchEvent(new Event('change')); } }
const errs = [], info = []; let n = 0;
const re0 = window.reportError; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const seedR = s => { let x = s >>> 0 || 1; Math.random = () => { x = (x * 16807) % 2147483647; return (x - 1) / 2147483646; }; };
const W = 110, H = 150;
const POSES = [null, { armL_u: 80, armL_f: 110, armR_u: -20, armR_f: -135, legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30 },
  { armL_u: -150, armL_f: -30, armR_u: 150, armR_f: 40, legL_t: -20, legL_c: 60, legR_t: 35, legR_c: -70 }];
async function shot(name, views = [0, 1, 3, 4], pose = null) {
  if (window.ONLY) { if (!ONLY[name]) return; views = views.filter(v => ONLY[name].includes(v)); }
  renderAll(); await new Promise(q => setTimeout(q, 5));
  for (const v of views) { const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'); VIEW_FORCE = v; POSE.on = !!pose; POSE.angles = pose ? { ...pose } : {};
    try { for (let i = 0; i < 2; i++) { g.clearRect(0, 0, W, H); g.save(); g.translate(15, 10); drawPuppet(g); g.restore(); } } catch (e) { errs.push(name + ' v' + v + ' ' + e.message); }
    VIEW_FORCE = null; POSE.on = false; POSE.angles = {}; await saveImg(name + '_v' + v, c.toDataURL()); }
}
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
const setByName = (id, name) => { const s = slotById(id); if (!s) return false; if (name == null) { s.vis = false; return true; } const i = assetList(s.cat).findIndex(a => a && a.n === name); if (i < 0) return false; s.a = i; s.vis = true; return true; };
const CAST = Object.keys(PRESETS); const NW = assetList('neckwear').map(a => a && a.n).filter(Boolean);
async function preset(nme, rig, size) { const pp = presetPuppet(nme); await applyPuppet(pp.d); puppet.rig2 = rig; setSize(size, true); if (DRAWN_SIZES.includes(size)) puppet.rig2 = 1; }
let k = -1; const want = () => { k++; return k >= FROM && k < TO; };
if (SUITE === 'cast') {
  for (const c of CAST) for (const rig of [0, 1]) for (const size of ['regular', 'short', 'teen']) { if (!want()) continue; await preset(c, rig, size); await shot(`cast_${c}_${rig}_${size}`); n++; }
} else if (SUITE === 'castnw') {   // each cast member wearing every neckwear (set directly: the slot keeps the preset's own nudge)
  for (const c of CAST) for (const w of NW) for (const rig of [0, 1]) for (const size of ['regular', 'short', 'teen']) { if (!want()) continue; await preset(c, rig, size); setByName('neckwear', w); await shot(`cnw_${c}_${w.replace(/ /g, '')}_${rig}_${size}`); n++; }
} else if (SUITE === 'rand') {
  const B = ['regular', 'thin', 'big', 'pregnant'], S = ['regular', 'regular', 'short', 'teen', 'child', 'small'];
  for (let i = 0; i < 300; i++) { if (!want()) continue; seedR(424242 + i * 7919); puppet = defaultPuppet(); applyPuppet && 0; let size = S[i % 6];
    if (i >= 260) { const pp = presetPuppet(CAST[i % CAST.length]); await applyPuppet(pp.d); size = 'regular'; }
    setSize(size, true); if (!DRAWN_SIZES.includes(size)) setBody(B[(i >> 1) % 4], true);
    try { randomizeLook(); } catch (e) { errs.push('rand ' + i + e.message); }
    if (!DRAWN_SIZES.includes(pupHeight())) puppet.rig2 = (i % 2); else puppet.rig2 = 1;
    info.push([i, puppet.body, pupHeight(), puppet.rig2, nm('neckwear'), nm('top'), nm('jacket'), nm('hair'), nm('hat')].join(' '));
    await shot(`rand_${i}`); n++; }
} else if (SUITE === 'nw') {   // generic figure: every neckwear x tops x jackets x sizes x bodies x both bodies
  const TOPS = ['Tee', 'Shirt', 'Mockneck', 'Hoodie', 'Busty v-neck', 'Camisole', 'Charles shirt', 'Scoop'], JK = [null, 'Suit', 'Longcoat', 'Denim', 'Zipup', 'Charles suit'];
  const HAIRS = assetList('hair').map((a, i) => a ? i : -1).filter(i => i >= 0);
  const combos = [['regular', 'regular', 0], ['regular', 'regular', 1], ['regular', 'big', 1], ['regular', 'pregnant', 1], ['regular', 'thin', 0], ['short', 'regular', 1], ['short', 'big', 0], ['teen', 'thin', 1], ['teen', 'thin', 0], ['child', 'regular', 1], ['child', 'thin', 1], ['small', 'regular', 1], ['small', 'thin', 1]];
  let j = 0;
  for (const w of NW) for (const t of TOPS) for (const jk of JK) for (const [size, body, rig] of combos) { j++;
    const full = size === 'regular' && body === 'regular' && rig === 1; if (!full && (j % 4)) continue;   // every combo at regular; a quarter of the rest
    if (!want()) continue; puppet = defaultPuppet(); setSize(size, true); setBody(body, true); puppet.rig2 = rig; if (DRAWN_SIZES.includes(size)) puppet.rig2 = 1;
    setByName('top', t); if (jk) setByName('jacket', jk); else setByName('jacket', null); jacketSleeves(!!jk); setByName('neckwear', w); const h = slotById('hair'); h.a = HAIRS[j % HAIRS.length]; h.vis = true; sizeFit();
    await shot(`nw_${j}`, full || j % 8 === 0 ? [0, 1, 3, 4] : [3, 4]); info.push([j, w, t, jk, size, body, rig, nm('hair')].join('|')); n++; }
} else if (SUITE === 'posed') {
  for (const c of CAST) for (const rig of [0, 1]) for (const pi of [1, 2]) { if (!want()) continue; await preset(c, rig, 'regular'); await shot(`pc_${c}_${rig}_${pi}`, [0, 1, 3, 4], POSES[pi]); n++; }
  for (let i = 0; i < 30; i++) for (const pi of [1, 2]) { if (!want()) continue; seedR(777 + i * 131); puppet = defaultPuppet(); randomizeLook(); const w = ['Scarf', 'Muffler', 'Bandana', 'Lanyard', 'Chain'][i % 5]; setByName('neckwear', w); puppet.rig2 = i % 2; if (DRAWN_SIZES.includes(pupHeight())) puppet.rig2 = 1;
    info.push([i, w, nm('top'), nm('jacket'), pupHeight(), puppet.rig2].join('|')); await shot(`pr_${i}_${pi}`, [0, 1, 3, 4], POSES[pi]); n++; }
}
return { n, errs, info };
