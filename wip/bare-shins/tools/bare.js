// Bare generated characters: every build and height, today's body (o, adults only) and the new body (n), 4 views, at rest, auto-blink off.
// Names bare_<body>_<height>_<o|n>_<q|f|qb|b>.png. From the output folder: HTML=file:///... node tests/browser/lg/run.js wip/bare-shins/tools/bare.js
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; const imgs = {}, info = [];
const wait = ms => new Promise(q => setTimeout(q, ms));
const OFF = ['hat', 'hair', 'hairback', 'glasses', 'mustache', 'beard', 'feature', 'neckwear', 'top', 'usleeve', 'lsleeve', 'jacket', 'hips', 'thighs', 'calves', 'shoe', 'skirt'];
for (const b of ['regular', 'thin', 'big', 'pregnant']) for (const h of ['regular', 'short', 'child', 'small']) { if ((h === 'child' || h === 'small') && (b === 'big' || b === 'pregnant')) continue;
  for (const [r, t] of [[0, 'o'], [1, 'n']]) { puppet = defaultPuppet(); for (const s of puppet.slots) if (OFF.includes(s.id)) s.vis = false; setBody(b, true); puppet.height = h;
    puppet.rig2 = r; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; renderAll(); await wait(30);
    for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
      for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); await wait(5); } VIEW_FORCE = null; imgs['bare_' + b + '_' + h + '_' + t + '_' + k + '.png'] = c.toDataURL(); }
    info.push([b, h, r, rig2On() ? rig2Body() : '-', pupSize()].join(' ')); } }
return { imgs, info };
