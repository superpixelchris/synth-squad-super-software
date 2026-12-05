// Cast renders: 7 presets x today's (rig2=0) / new (rig2=1) x 4 views, at rest, auto-blink off, each view drawn 3 times.
// From the output folder: HTML=file:///.../new_test.html node <repo>/tests/browser/lg/run.js <repo>/wip/cast-5g/tools/cast.js
// Names: cast_<Name>_<o|n>_<q|f|qb|b>.png  (o = today's body, n = new body)
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const out = {}, imgs = {};
const wait = ms => new Promise(q => setTimeout(q, ms));
for (const n of ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi']) {
  for (const [r, t] of [[0, 'o'], [1, 'n']]) {
    const pp = presetPuppet(n); if (!pp) { out[n] = 'none'; continue; }
    await applyPuppet(pp.d); puppet.rig2 = r; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; renderAll(); await wait(40);
    for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) {
      const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
      for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); await wait(5); }
      VIEW_FORCE = null; imgs['cast_' + n + '_' + t + '_' + k + '.png'] = c.toDataURL(); }
    out[n + '_' + t] = [puppet.body, (typeof pupSize === 'function') ? pupSize() : '?', puppet.rig2];
  } }
return { imgs, out };
