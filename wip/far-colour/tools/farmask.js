// The cast on the new body at 3/4 front and behind with the far-side step switched off (to find which pixels are far-side pixels).
// From the output folder: HTML=file:///.../new_test.html node <repo>/tests/browser/lg/run.js <repo>/wip/far-colour/tools/farmask.js   -> far0_<Name>_<q|qb>.png
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; window.rig2Far = items => items;
const imgs = {}, wait = ms => new Promise(q => setTimeout(q, ms));
for (const n of ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi']) {
  await applyPuppet(presetPuppet(n).d); puppet.rig2 = 1; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; renderAll(); await wait(40);
  for (const [v, k] of [[0, 'q'], [3, 'qb']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
    for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); await wait(5); } VIEW_FORCE = null; imgs['far0_' + n + '_' + k + '.png'] = c.toDataURL(); } }
return { imgs };
