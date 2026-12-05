// The colours that go through the far-side step (farShade) for each cast member on the new body at 3/4 front and behind:
// colour, strength (OKLCH chroma), hue, and what the step turns it into. Low-strength colours only (C < 0.04).
// HTML=file:///.../new_test.html node tests/browser/lg/run.js wip/far-colour/tools/farcols.js
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const out = {}, wait = ms => new Promise(q => setTimeout(q, ms));
for (const n of ['Frank', 'Roddy', 'Lauren', 'Darrick', 'Sophia', 'Charles', 'Timi']) {
  const pp = presetPuppet(n); await applyPuppet(pp.d); puppet.rig2 = 1; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; renderAll(); await wait(40);
  FAR_SHADE_RGB.clear();
  for (const v of [0, 3]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; drawPuppet(c.getContext('2d')); VIEW_FORCE = null; }
  const rows = [];
  for (const [key, o] of FAR_SHADE_RGB) { const c = [key >> 16, (key >> 8) & 255, key & 255], [L, C, h] = rgbToOklch(c);
    if (C < 0.04) rows.push(c.join(',') + ' C=' + C.toFixed(4) + ' h=' + Math.round(h * 180 / Math.PI) + ' -> ' + o.join(',')); }
  out[n] = rows; }
return out;
