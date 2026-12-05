// Renders the comparison set as PNG files into the current folder. Run the same script on two builds, then compare with cmp.py.
//   bash wip/teen-props/run.sh render.js <build.html> <output dir>
// Names: <who>_<body new|old>_<size>_<prop>_<rest|pose>_<view>.png   (120 x 150, the figure drawn at +20,+16)
window.toast = () => {}; blinking = false; if ($('autoBlink')) $('autoBlink').checked = false;
const imgs = {}, errs = []; const re0 = window.reportError; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const pose = { armL_u: 80, armL_f: 110, armR_u: -20, armR_f: -135, legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30 };
const VIEWS = [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']];
const shot = (name) => { for (const posed of [0, 1]) for (const [v, k] of VIEWS) { const c = document.createElement('canvas'); c.width = 120; c.height = 150; const g = c.getContext('2d');
  POSE.on = !!posed; POSE.angles = posed ? { ...pose } : {}; VIEW_FORCE = v;
  try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 120, 150); g.save(); g.translate(20, 16); drawPuppet(g); g.restore(); } } catch (e) { errs.push(name + ' ' + e.message); }
  VIEW_FORCE = null; POSE.on = false; POSE.angles = {}; imgs[name + '_' + (posed ? 'pose' : 'rest') + '_' + k + '.png'] = c.toDataURL(); } };
const setProp = (pn, socket) => { const s = slotById('prop'); if (pn === 'none') { s.vis = false; return; } s.vis = true; s.a = assetList('prop').findIndex(a => a && a.n === pn); if (socket) s.socket = socket; else delete s.socket; };
const SIZES = ['regular', 'short', 'teen', 'child', 'small'], PROPS = ['none', 'Mug', 'Coffee', 'Phone', 'Book', 'Briefcase', 'Shopping bag', 'Keys', 'MugL'];
const cast = Object.keys(PRESETS);
for (const who of cast) for (const rig of [1, 0]) for (const size of SIZES) {
  if (!rig && (size === 'child' || size === 'small')) continue;
  for (const pn of PROPS) {
    if (who !== 'Charles' && who !== 'Frank' && who !== 'Timi' && !['none', 'Mug', 'Shopping bag'].includes(pn)) continue;   // every prop on three of the cast; three on the rest
    const pp = presetPuppet(who); await applyPuppet(pp.d); puppet.rig2 = rig; setSize(size, true); if (!rig && !kidSize()) puppet.rig2 = 0;
    if (pn === 'MugL') setProp('Mug', 'handL'); else setProp(pn);
    renderAll(); await new Promise(q => setTimeout(q, 15));
    shot([who, rig ? 'new' : 'old', size, pn.replace(' ', '')].join('_')); } }
// the plain bodies too (big, pregnant), with a mug and with the keys on the hip
for (const body of ['regular', 'thin', 'big', 'pregnant']) for (const rig of [1, 0]) for (const size of ['regular', 'short']) for (const pn of ['none', 'Mug', 'Keys']) {
  puppet = defaultPuppet(); puppet.rig2 = rig; setBody(body, true); puppet.height = size; setProp(pn); renderAll(); await new Promise(q => setTimeout(q, 15));
  shot(['plain-' + body, rig ? 'new' : 'old', size, pn].join('_')); }
window.reportError = re0;
return { imgs, errs, n: Object.keys(imgs).length };
