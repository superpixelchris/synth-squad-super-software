// 20 random looks (own seed 52025), new body (and today's body for reference), 4 views, at rest, auto-blink off.
// Bodies cycle regular, thin, big, pregnant; every third look is Short height. Names rn_<i>_<o|n>_<q|f|qb|b>.png
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const imgs = {}, errs = [], info = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
let seed = 71203; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const bodies = ['regular', 'thin', 'big', 'pregnant'], wait = ms => new Promise(q => setTimeout(q, ms));
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
for (let i = 0; i < 100; i++) {
  puppet = defaultPuppet(); setBody(bodies[i % 4], true); puppet.height = i % 3 === 2 ? 'short' : 'regular';
  try { randomizeLook(); } catch (e) { errs.push('rand ' + e.message); }
  const saved = JSON.stringify(puppet);
  for (const [r, t] of [[1, 'n'], [0, 'o']]) {
    puppet = JSON.parse(saved); puppet.rig2 = r; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; renderAll(); await wait(30);
    if (r) info.push(i + ' ' + puppet.body + '/' + puppet.height + ' hair:' + nm('hair') + ' top:' + nm('top') + ' jacket:' + nm('jacket') + ' skirt:' + nm('skirt') + ' neck:' + nm('neckwear') + ' hat:' + nm('hat') + ' shoes:' + nm('shoes'));
    for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) {
      const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
      try { for (let j = 0; j < 3; j++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(i + k + e.message); }
      VIEW_FORCE = null; imgs['rn_' + i + '_' + t + '_' + k + '.png'] = c.toDataURL(); } } }
return { imgs, errs, info };
