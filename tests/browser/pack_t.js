const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1500, height: 950 } }); const p = await ctx.newPage();
 p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error' || /missing/.test(m.text())) console.log('C', m.text().slice(0, 200)); });
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const pk = fs.readFileSync(SP + '/out/Synth Squad sets.sspack').toString('base64');
 console.log(await p.evaluate(async b64 => { setMode('scene'); await new Promise(r => setTimeout(r, 600)); const u8 = Uint8Array.from(atob(b64), c => c.charCodeAt(0)); await packImport(new File([u8], 'Synth Squad sets.sspack'), true); const idx = await setLibIndex(); return [idx.length, idx.slice(0, 3).map(e => e.name)]; }, pk));
 // use one in a scene with Frank, give Frank own art, add a custom prop, then export a scene package
 console.log(await p.evaluate(async () => { const idx = await setLibIndex(), e = idx.find(x => /Roddy bedroom/.test(x.name)); await setUseRecord(await anGet('set:' + e.id), { fromFile: true });
   const fr = cast.find(c => c.name === 'Frank'); const snap = JSON.parse(JSON.stringify(fr.puppet)); snap.artOwner = 'Frank'; CHART.owners.Frank = { body: { '0,0,4,4': { tile: charTileAdd((() => { const c = makeCanvas(4, 4); c.getContext('2d').fillStyle = '#f0f'; c.getContext('2d').fillRect(0, 0, 4, 4); return c; })(), 0, 0, 4, 4), base: 'x' } } }; await charArtSave();
   setMode('animate'); await new Promise(r => setTimeout(r, 800)); await anAddActor('Frank', snap, true);
   const S = SC.scene.set; return [S.name, setProps().length, S.libId, SC.scene.actors.length]; }));
 const dl = p.waitForEvent('download'); await p.evaluate(() => packExport({ scene: true })); const d = await dl; await d.saveAs(SP + '/scene_test.sspack'); console.log('package', fs.statSync(SP + '/scene_test.sspack').size);
 const dl2 = p.waitForEvent('download'); await p.evaluate(() => anSaveFile()); const d2 = await dl2; await d2.saveAs(SP + '/scene_test.scene'); console.log('scene file', fs.statSync(SP + '/scene_test.scene').size, d2.suggestedFilename());
 // a fresh browser: open the package (sets + scene arrive together)
 const p2 = await (await b.newContext({ viewport: { width: 1500, height: 950 } })).newPage(); p2.on('pageerror', e => console.log('ERR2', e.message));
 await p2.goto('file://' + SP + '/new_test.html'); await p2.waitForTimeout(1500); const b64 = fs.readFileSync(SP + '/scene_test.sspack').toString('base64');
 console.log(await p2.evaluate(async b64 => { setMode('animate'); await new Promise(r => setTimeout(r, 800)); const u8 = Uint8Array.from(atob(b64), c => c.charCodeAt(0)); await packImport(new File([u8], 'scene_test.sspack')); await new Promise(r => setTimeout(r, 2500));
   return [SC.scene.name, SC.scene.set && SC.scene.set.name, SC.scene.actors.length, Object.keys(CHART.owners), setOn() && setProps().length]; }, b64));
 await b.close(); })();
