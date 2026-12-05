// Renders the sheet's tiles: node ../../tests/browser/lg/run.js render.js   (HTML=file:///... for another build; BODY via window.PB_BODY, default pregnant)
// outfits x heights x 4 views x (today's body, new body). Writes t_<outfit>_<height>_<view>_<rig2>.png into the current directory.
window.toast = () => {}; blinking = false; nextBlink = performance.now() + 1e9; { const ab = $('autoBlink'); if (ab) ab.checked = false; }
const imgs = {}, errs = []; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const BODY = window.PB_BODY || 'pregnant', idx = (cat, n) => assetList(cat).findIndex(a => a && a.n === n);
const pick = (id, n) => { const s = slotById(id); if (!s) return; if (n === null) { s.a = -1; return; } s.a = typeof n === 'number' ? n : idx(s.cat || id, n); s.vis = true; };
const OUT = {
  bare: () => { for (const id of ['top', 'usleeve', 'lsleeve', 'jacket', 'hips', 'thighs', 'calves', 'shoe', 'collar']) slotById(id).vis = false; },
  tee: () => { pick('top', 'Plain'); setLowerStyle('trousers', idx('hips', 'Regular'), true); },
  dress: () => { pick('top', 'Plain'); setLowerStyle('skirt', idx('skirt', 'Midi'), true); const sk = slotById('skirt'); sk.a = idx('skirt', 'Sophia dress'); },
  jacket: () => { pick('top', 'Plain'); setLowerStyle('trousers', idx('hips', 'Regular'), true); pick('jacket', 'Denim'); },
  suit: () => { pick('top', 'Plain'); setLowerStyle('trousers', idx('hips', 'Regular'), true); pick('jacket', 'Suit'); },
  skirt: () => { pick('top', 'Plain'); setLowerStyle('skirt', idx('skirt', 'Midi'), true); },
  long: () => { pick('top', 'Pullover'); setLowerStyle('trousers', idx('hips', 'Wide'), true); },
};
const which = (window.PB_OUT || 'bare,tee,dress,jacket').split(',');
for (const o of which) for (const h of ['regular', 'short']) for (const r of [0, 1]) {
  puppet = defaultPuppet(); for (const s of puppet.slots) if (['hat', 'hairback', 'glasses', 'mustache', 'beard', 'feature', 'neckwear'].includes(s.id)) s.vis = false;
  pick('hair', 'Updo'); setBody(BODY, true); puppet.height = h; OUT[o](); puppet.rig2 = r; heightCache.clear(); renderAll(); await new Promise(q => setTimeout(q, 30));
  for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v;
    try { for (let n = 0; n < 3; n++) { c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); } } catch (e) { errs.push(o + h + k + r + ': ' + e.message); }
    VIEW_FORCE = null; imgs['t_' + o + '_' + h + '_' + k + '_' + r + '.png'] = c.toDataURL(); } }
return { imgs, errs };
