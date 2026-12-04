// timings: node drv.js HTML OUT 0 time6.js   (run alone, nothing else on the machine)
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const MEMOS = ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo', 'napeHealMemo', 'napePoseMemo'];
const CL = () => { for (const n of MEMOS) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
const wait = ms => new Promise(q => setTimeout(q, ms));
const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d');
const CAST = ['Roddy', 'Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick'], info = [];
const T = f => { const t = performance.now(); f(); return performance.now() - t; };
// 1) cast render: each preset, new body, 4 views; cold (memos cleared) and warm (second draw)
let cold = 0, warm = 0;
for (let rep = 0; rep < 3; rep++) for (const n of CAST) { await applyPuppet(presetPuppet(n).d); puppet.rig2 = 1; renderAll(); await wait(2);
  for (const v of [0, 1, 3, 4]) { VIEW_FORCE = v; CL(); cold += T(() => drawPuppet(g)); warm += T(() => { for (let i = 0; i < 5; i++) drawPuppet(g); }) / 5; VIEW_FORCE = null; } }
info.push('cast cold ms/picture ' + (cold / 84).toFixed(2) + '  warm ' + (warm / 84).toFixed(2));
// 2) animated walk, 96 frames at 24 fps (4 s), each preset, views behind / 3/4 behind / front; memos not cleared between frames (as playback)
for (const v of [4, 3, 1]) { let tot = 0, nf = 0;
  for (const n of CAST) { await applyPuppet(presetPuppet(n).d); puppet.rig2 = 1; renderAll(); await wait(2); VIEW_FORCE = v; POSE.on = true; CL();
    for (let f = 0; f < 96; f++) { POSE.angles = walkPose(f / 24 / 1.1); tot += T(() => drawPuppet(g)); nf++; }
    POSE.on = false; POSE.angles = {}; VIEW_FORCE = null; }
  info.push('walk view ' + v + ' ms/frame ' + (tot / nf).toFixed(2)); }
// 3) a static scene loop (the same pose, 96 frames): memo hits
{ let tot = 0, nf = 0; for (const n of CAST) { await applyPuppet(presetPuppet(n).d); puppet.rig2 = 1; renderAll(); VIEW_FORCE = 4; POSE.on = true; POSE.angles = { head: 6 }; CL();
  for (let f = 0; f < 48; f++) { tot += T(() => drawPuppet(g)); nf++; } POSE.on = false; POSE.angles = {}; VIEW_FORCE = null; }
  info.push('held tilt behind ms/frame ' + (tot / nf).toFixed(2)); }
return { info };
