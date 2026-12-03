const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CERR', m.text().slice(0, 200)); });
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const txt = fs.readFileSync(SP + '/croc/roxeno.crocotile', 'utf8'), ms = fs.readFileSync(SP + '/croc/all/mocktails_bar.crocotile', 'utf8');
 // an old-style library (no signatures): Roxeno props added by the previous version
 console.log(await p.evaluate(async t => { const list = await propExtract(t, 'The Roxeno.crocotile'); for (const q of list) { delete q.sig; delete q.prefabId; } list[0].variants = [{ id: 'x', name: 'Mine', map: {} }]; await anPut('propLib', { props: list }); PROPS.lib = null; PROPS.libP = null;
   const t0 = performance.now(), L = await propLib(); return ['lib', L.props.length, L.props.filter(p => p.builtin).length, Math.round(performance.now() - t0) + 'ms', L.props.filter(p => (p.variants || []).some(v => v.name === 'Mine')).map(p => p.name + (p.builtin ? ' [builtin]' : ''))]; }, txt));
 console.log(await p.evaluate(async t => { const n = await propAddFromFiles([new File([t], 'mocktails_bar.crocotile')]); return ['added from known file', n]; }, ms));
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 await p.evaluate(async t => { await setLoadFile(new File([t], 'The Roxeno.crocotile')); Object.assign(setEcam(), { pos: [-20, 3.6, -16.5], yaw: 1.5708, pitch: -0.15, fov: 45 }); SET.libTags = ['seat']; anRenderSide(); SC.forceDraw = true; anDrawStage(); }, txt);
 await p.waitForTimeout(3000); await p.screenshot({ path: 'db1.png' });
 // lights: select the lamp, brighten + recolour, add a lamp
 const r = await p.evaluate(() => { SET.lightSel = 1; const L = setLightsEdit(); L[1].color = [1, 0.3, 0.3]; L[1].intensity = 2; anCommit(); anRenderSide(); SC.forceDraw = true; anDrawStage(); return setLights().length; }); console.log('lights', r);
 await p.waitForTimeout(1500); await p.screenshot({ path: 'db2.png' });
 // save the set to the library, then use it in a new scene
 await p.evaluate(async () => { window.prompt = (a, d) => 'Roxeno red lamp'; const B = setBase(), h = setPick(setRay(B.x + B.w * 0.34, B.y + B.h * 0.5, setEcam())); if (setProps()[0]) { setProps()[0].pos[0] += 2; await setPropsChanged(); } await setSaveToLib(false); });
 console.log('index', await p.evaluate(async () => JSON.stringify((await setLibIndex()).map(e => [e.name, e.objects, e.lights, e.thumb.length]))));
 await p.evaluate(async () => { SC.scene.set = null; anCommit(); anRenderAll(); setOpenLibrary(); }); await p.waitForTimeout(1500); await p.screenshot({ path: 'db3.png' });
 await p.evaluate(async () => { document.querySelector('dialog[open]')?.close(); const idx = await setLibIndex(); await setUseRecord(await anGet('set:' + idx[0].id)); SET.lightSel = null; anRenderSide(); });
 await p.waitForTimeout(3000); console.log('reloaded set', await p.evaluate(() => [SC.scene.set.name, setProps().length, (SC.scene.set.lifted || []).length, JSON.stringify(setLights()[1].color)]));
 await p.screenshot({ path: 'db4.png' });
 // file round trip
 console.log('file', await p.evaluate(async () => { const r = setRecord(SC.scene.set), f = new File([JSON.stringify(r)], 'x.set.json'); SC.scene.set = null; await setLoadFile(f); return [SC.scene.set && SC.scene.set.name, setProps().length]; }));
 await p.evaluate(() => propOpenLibrary()); await p.waitForTimeout(8000); await p.screenshot({ path: 'db5.png' }); await b.close(); })();
