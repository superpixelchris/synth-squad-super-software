// Identity set (run by idrun.sh; __OUT__, __PART__ and __TAG__ are filled in). Every picture drawn from empty caches, auto-blink off.
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const OUT = '__OUT__', TAG = '__TAG__', PART = __PART__, imgs = {}, errs = [], info = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const CL = () => { for (const n of ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo']) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
const VW = [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']];
const POSEA = { armL_u: 80, armL_f: 110, armR_u: -20, armR_f: -135, legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30 };
const shot = (name, v, posed) => { CL(); const W = posed ? 110 : 80, H = posed ? 140 : 128, c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
  POSE.on = !!posed; POSE.angles = posed ? { ...POSEA } : {}; VIEW_FORCE = v;
  try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, W, H); g.save(); if (posed) g.translate(15, 6); drawPuppet(g); g.restore(); } } catch (e) { errs.push(name + ' ' + e.message); }
  VIEW_FORCE = null; POSE.on = false; POSE.angles = {}; imgs[OUT + '/' + TAG + '_' + name + '.png'] = c.toDataURL(); };
const wait = ms => new Promise(q => setTimeout(q, ms));
if (PART === 0) {
  for (const n of ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi', 'Shed']) { const pp = presetPuppet(n); if (!pp) { info.push(n + ' MISSING'); continue; }
    for (const rig2 of [0, 1]) for (const h of ['regular', 'short']) { await applyPuppet(pp.d); puppet.rig2 = rig2; puppet.height = h; renderAll(); await wait(15);
      if (rig2 === 0 && h === 'regular') info.push(n + ' loaded ' + puppet.body + '/' + puppet.height);
      for (const posed of [0, 1]) for (const [v, k] of VW) shot('cast_' + n + '_' + (rig2 ? 'new' : 'today') + '_' + h + '_' + (posed ? 'pose' : 'rest') + '_' + k, v, posed); } }
} else {
  let seed = 7; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  const bodies = ['regular', 'thin', 'big', 'pregnant'];
  for (let i = 0; i < 80; i++) { puppet = defaultPuppet(); setBody(bodies[i % 4], true); puppet.height = i % 8 >= 4 ? 'short' : 'regular'; try { randomizeLook(); } catch (e) { errs.push('rand ' + e.message); }
    if (Math.floor(i / 20) + 1 !== PART) continue;      // (every look is made in every part, so the random sequence is the same; each part draws its quarter)
    puppet.rig2 = 1; renderAll(); await wait(15);
    const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; }; const hs = slotById('hips');
    info.push(i + ' ' + puppet.body + '/' + puppet.height + ' top:' + nm('top') + ' jacket:' + nm('jacket') + ' skirt:' + nm('skirt') + ' shoe:' + nm('shoe') + ' trs:' + (hs && hs.tmod ? [hs.tmod.len, hs.tmod.fit, hs.tmod.detail].join('/') : nm('hips')));
    for (const [v, k] of VW) shot('rnd_' + String(i).padStart(2, '0') + '_' + k, v, 0);
    if (i % 4 === 0) shot('rnd_' + String(i).padStart(2, '0') + '_pose_q', 0, 1);
    puppet.rig2 = 0; renderAll(); await wait(10); for (const [v, k] of [[0, 'q'], [1, 'f']]) shot('rnd_' + String(i).padStart(2, '0') + '_today_' + k, v, 0); }
}
return { errs, info, imgs };
