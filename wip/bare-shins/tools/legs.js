// Generated characters with bare legs: shorts (no shoes), shorts with the default shoes, a skirt with shoes; every build and height;
// today's body (o, adults) and the new body (n); 4 views, at rest, auto-blink off.
// Names gen_<outfit>_<body>_<height>_<o|n>_<q|f|qb|b>.png.   bash wip/bare-shins/tools/r.sh OUT BUILD.html wip/bare-shins/tools/legs.js
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; const imgs = {}, info = [], errs = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const wait = ms => new Promise(q => setTimeout(q, ms));
const OUTFITS = (window.__OUTFITS || 'shorts,shortsshoe,skirt,knee').split(',');
for (const o of OUTFITS) for (const b of ['regular', 'thin', 'big', 'pregnant']) for (const h of ['regular', 'short', 'child', 'small']) { const kid = h === 'child' || h === 'small'; if (kid && (b === 'big' || b === 'pregnant')) continue;
  for (const [r, t] of [[0, 'o'], [1, 'n']]) { if (kid && !r) continue; puppet = defaultPuppet(); setBody(b, true); puppet.height = h;
    if (o === 'skirt') setLowerStyle('skirt', 0, true); else setLowerStyle('trousers', { ...TRS_DEFAULT, len: o === 'knee' ? 'knee' : 'shorts' }, true);
    if (o === 'shorts') slotById('shoe').vis = false;
    puppet.rig2 = r; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; renderAll(); await wait(30);
    for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
      try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); await wait(5); } } catch (e) { errs.push([o, b, h, t, k, e.message].join(' ')); } VIEW_FORCE = null; imgs['gen_' + o + '_' + b + '_' + h + '_' + t + '_' + k + '.png'] = c.toDataURL(); } } }
return { imgs, errs, n: Object.keys(imgs).length };
