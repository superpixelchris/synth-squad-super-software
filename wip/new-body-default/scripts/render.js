// node render.js <html> <outdir>
// Cast (7) in 4 views: body forced old (o), forced new (n), and as the preset opens (d); 12 seeded random looks (old / new / as opened); a new character.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const [html, out] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
  const r = await p.evaluate(async () => {
    window.toast = () => {}; $('autoBlink').checked = false; blinking = false; const imgs = {}, info = {};
    const shoot = (tag) => { for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; drawPuppet(c.getContext('2d')); c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); VIEW_FORCE = null; imgs[tag + '_' + k + '.png'] = c.toDataURL(); } };
    for (const n of ['Roddy', 'Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick']) {
      const pp = presetPuppet(n); await applyPuppet(pp.d); renderAll(); await new Promise(q => setTimeout(q, 30));
      info[n] = { opened: puppet.rig2, btn: $('body2Btn').textContent };
      shoot('d_' + n); puppet.rig2 = 0; renderAll(); shoot('o_' + n); puppet.rig2 = 1; renderAll(); shoot('n_' + n); }
    for (let i = 0; i < 12; i++) { const nm = 'Seed Person ' + i; const keep = lookFromName(nm); renderAll(); info['rnd' + i] = { opened: puppet.rig2, body: puppet.body, h: puppet.height };
      const snap = JSON.parse(JSON.stringify(puppet)); shoot('d_rnd' + i); puppet.rig2 = 0; renderAll(); shoot('o_rnd' + i); puppet.rig2 = 1; renderAll(); shoot('n_rnd' + i); }
    await applyPuppet(defaultPuppet()); renderAll(); info.newChar = { opened: puppet.rig2, btn: $('body2Btn').textContent }; shoot('d_new');
    return { imgs, info };
  });
  for (const [n, d] of Object.entries(r.imgs)) fs.writeFileSync(path.join(out, n), Buffer.from(d.split(',')[1], 'base64'));
  console.log(JSON.stringify({ info: r.info, errs }, null, 0)); await b.close(); })();
