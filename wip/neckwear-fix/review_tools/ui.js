// node rvt/ui.js <html> <outdir>: drive the real interface (clicks, select, buttons, file save/load) and record slot states + renders
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [html, outdir] = process.argv.slice(2); fs.mkdirSync(outdir, { recursive: true });
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1600, height: 1000 } }); const p = await ctx.newPage(); const errs = [], log = {};
  p.on('pageerror', e => errs.push('PAGEERR ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('CERR ' + m.text()); });
  p.on('dialog', d => d.accept());
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(2000);
  await p.evaluate(() => { window.toast = () => {}; blinking = false; const ab = $('autoBlink'); if (ab) { ab.checked = false; ab.dispatchEvent(new Event('change')); }
    window.ST = ids => Object.fromEntries(ids.map(id => { const s = slotById(id); return [id, s ? { a: s.a, n: s.a >= 0 && assetList(s.cat)[s.a] ? assetList(s.cat)[s.a].n : '-', vis: s.vis, x: s.x, y: s.y, spread: s.spread, tint: s.tint, color: s.color } : null]; }));
    window.SHOT = () => { const o = []; for (const v of [0, 1, 3, 4]) { const c = document.createElement('canvas'); c.width = 110; c.height = 150; const g = c.getContext('2d'); VIEW_FORCE = v; for (let i = 0; i < 2; i++) { g.clearRect(0, 0, 110, 150); g.save(); g.translate(15, 10); drawPuppet(g); g.restore(); } VIEW_FORCE = null; o.push(c.toDataURL()); } return o; }; });
  const shot = async n => { const o = await p.evaluate(() => SHOT()); o.forEach((d, i) => fs.writeFileSync(path.join(outdir, `${n}_v${[0, 1, 3, 4][i]}.png`), Buffer.from(d.split(',')[1], 'base64'))); };
  const st = async (k, ids = ['neckwear']) => { log[k] = await p.evaluate(ids => ST(ids), ids); };
  const pickChar = async name => { const v = await p.evaluate(n => [...$('charPick').options].find(o => o.textContent.includes(n)).value, name); await p.selectOption('#charPick', v); await p.waitForTimeout(400); };
  const tabFor = async sec => { const i = await p.evaluate(sec => CREATE_TABS.findIndex(t => t[2].some(s => crKey(s) === sec)), sec); await p.locator('#crTabs button').nth(i).click(); await p.waitForTimeout(200); };
  const clickTile = async (sec, name) => { await tabFor(sec); const t = p.locator(`.crsec[data-sec="${sec}"] button.tile[title^="${name}"]`).first(); await t.scrollIntoViewIfNeeded(); await t.click(); await p.waitForTimeout(250); };
  const NWIDS = ['neckwear'], FACE = ['whites', 'pupils', 'lids', 'brows', 'mouth', 'nose', 'neckwear'];
  // 1. Roddy: his own nudged 3D glasses
  await pickChar('Roddy'); await st('roddy0', FACE); await shot('roddy0');
  await clickTile('neckwear', 'Muffler'); await st('roddy_muffler', FACE); await shot('roddy_muffler');
  await p.click('#undoBtn'); await p.waitForTimeout(300); await st('roddy_undo', FACE); await shot('roddy_undo');
  await p.click('#redoBtn'); await p.waitForTimeout(300); await st('roddy_redo', FACE);
  await p.click('#undoBtn'); await p.waitForTimeout(300); await st('roddy_undo2', FACE);
  // re-clicking the worn piece: nothing changes
  await clickTile('neckwear', '3D glasses'); await st('roddy_same', FACE);
  // a user colour is kept across a swap
  await p.evaluate(() => { const s = slotById('neckwear'); s.color = '#2266cc'; s.tint = 'smart'; renderAll(); commitHistory(); });
  await clickTile('neckwear', 'Scarf'); await st('roddy_colour_scarf');
  // jacket and hat swaps on Roddy
  await clickTile('jacket', 'Denim'); await st('roddy_denim', ['jacket']);
  // save the character file and load it back
  await pickChar('Roddy'); await st('roddy_reload0', FACE); await shot('roddy_reload0');
  const [dl] = await Promise.all([p.waitForEvent('download'), p.evaluate(() => $('saveFile').click())]); const fp = path.join(outdir, 'roddy.character'); await dl.saveAs(fp);
  await p.evaluate(async () => { await applyPuppet(defaultPuppet()); renderAll(); });
  await p.setInputFiles('#loadFile', fp); await p.waitForTimeout(800); await st('roddy_fromfile', FACE); await shot('roddy_fromfile');
  // look code round trip
  log.code = await p.evaluate(async () => { const c = await lookCode(); await applyPuppet(defaultPuppet()); await applyLookCode(c); renderAll(); return c.length; }); await st('roddy_fromcode', FACE); await shot('roddy_fromcode');
  // 2. Timi: lanyard keeps own colours; swap to Chain; eye whites swap must keep the face's nudge
  await pickChar('Timi'); await st('timi0', FACE); await shot('timi0');
  await clickTile('neckwear', 'Chain'); await st('timi_chain', FACE); await shot('timi_chain');
  const eyesSec = await p.evaluate(() => { const k = CREATE_TABS.flatMap(t => t[2]).map(crKey).filter(k => /white|eye|pupil|lids|brow/.test(k)); return k; }); log.eyesSec = eyesSec;
  // 3. Lauren: lanyard -> Pendant; then Undo
  await pickChar('Lauren'); await clickTile('neckwear', 'Pendant'); await st('lauren_pendant', FACE); await p.click('#undoBtn'); await p.waitForTimeout(300); await st('lauren_undo', FACE); await shot('lauren_undo');
  // 4. Frank: hat, glasses, shoes, top swaps
  await pickChar('Frank'); await st('frank0', ['hat', 'glasses', 'shoe', 'top', 'jacket']);
  for (const [sec, nm] of [['hat', null], ['glasses', null], ['shoe', null]]) { await tabFor(sec).catch(() => {}); const t = p.locator(`.crsec[data-sec="${sec}"] button.tile:not([data-none])`); const c = await t.count(); log['frank_tiles_' + sec] = c; if (c > 2) { await t.nth(2).click(); await p.waitForTimeout(250); } }
  await st('frank_after', ['hat', 'glasses', 'shoe', 'top', 'jacket']); await shot('frank_after');
  // 5. presets load exactly after all that (compare renders with the cast set)
  for (const n of ['Roddy', 'Timi', 'Lauren', 'Frank', 'Charles', 'Darrick', 'Sophia']) { await pickChar(n); await shot('preset_' + n); }
  // 6. random looks (seeded) and an outfit
  log.rand = await p.evaluate(() => { let x = 99; Math.random = () => { x = (x * 16807) % 2147483647; return (x - 1) / 2147483646; }; const o = []; for (let i = 0; i < 5; i++) { $('randomBtn').click(); o.push(JSON.stringify(puppetForSave(puppet).slots.map(s => [s.id, s.a, s.x, s.y, s.tint, s.color]))); } return o; });
  await shot('rand_last');
  await pickChar('Roddy'); log.outfit = await p.evaluate(() => { saveOutfit('rv'); const id = outfits[outfits.length - 1].id; return id; });
  await p.evaluate(async () => { await applyPuppet(defaultPuppet()); renderAll(); }); await p.evaluate(id => wearOutfit(id), log.outfit); await st('outfit_on_default', FACE); await shot('outfit_on_default');
  // 7. reroll one part, catalogue card
  await pickChar('Roddy'); log.reroll = await p.evaluate(() => { let x = 5; Math.random = () => { x = (x * 16807) % 2147483647; return (x - 1) / 2147483646; }; rerollPart('neckwear'); return ST(['neckwear']); });
  await pickChar('Roddy'); log.ovOpen = await p.evaluate(() => { ovOpen('neckwear', assetList('neckwear').findIndex(a => a && a.n === 'Bandana')); return ST(['neckwear']); });
  log.errs = errs; fs.writeFileSync(path.join(outdir, 'ui.json'), JSON.stringify(log, null, 1)); console.log('errs', errs.length, errs.slice(0, 5)); await b.close();
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
