const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 const errs = []; p.on('pageerror', e => errs.push(e.message + ' ' + (e.stack||'').split('\n')[1])); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 await p.evaluate(async () => { await bldNewEmptySet(); await propLib(); const B = bld(), fk = setUsePaint(paintKeyDefault('floor')); for (let x = -10; x < 10; x++) for (let z = -8; z < 8; z++) B.floors[x + ',' + z] = fk; anCommit(); await buildSync(true); const c = setEcam(); Object.assign(c, { pos: [0, 14, 16], yaw: 0, pitch: -0.7 }); SC.forceDraw = true; anDrawStage(); });
 await p.waitForTimeout(1000); const log = [];
 // the tool and its type picker
 await p.click('#awSide button:has-text("🚧 Fence")'); await p.waitForTimeout(400); log.push('types shown: ' + await p.locator('#awSide button:has-text("Wrought iron")').count());
 await p.click('#awSide button[title^="Wood "]'); await p.waitForTimeout(200);
 // drag from grid point (-6,0) to about (5,0)
 const scr = await p.evaluate(() => { const r = $('awStage').getBoundingClientRect(), V = anView(), W = r.width, S = V.zoom * W / AN_FRAME[0], [cx, cy] = V.cam, cam = setEcam(), fy = setFloorY(), f = (x, z) => { const q = setToScene([x, fy, z], cam); return [r.left + (q.x - cx) * S + W / 2 * 0, r.top + (q.y - cy) * S]; }; return { a: f(-6, 0), b: f(5.2, 0.3) }; });
 // stage coordinates: anStageXY maps client to base; use the editor's own mapping via setToScene + anView - verify by hover
 await p.mouse.move(scr.a[0], scr.a[1]); await p.mouse.down(); await p.mouse.move((scr.a[0] + scr.b[0]) / 2, scr.a[1], { steps: 4 }); await p.mouse.move(scr.b[0], scr.b[1], { steps: 4 });
 await p.waitForTimeout(300); await p.screenshot({ path: 'fui_drag.png' }); await p.mouse.up(); await p.waitForTimeout(800);
 log.push('fences after drag: ' + await p.evaluate(() => JSON.stringify(bld().fences)));
 // pick it with no tool
 await p.keyboard.press('Escape'); await p.waitForTimeout(200);
 const mid = await p.evaluate(() => { const r = $('awStage').getBoundingClientRect(), V = anView(), S = V.zoom * r.width / AN_FRAME[0], [cx, cy] = V.cam, F = Object.values(bld().fences)[0], q = setToScene([(F.a[0] + F.b[0]) / 2, setFloorY() + 1.5, (F.a[1] + F.b[1]) / 2], setEcam()); return [r.left + (q.x - cx) * S, r.top + (q.y - cy) * S]; });
 await p.mouse.click(mid[0], mid[1]); await p.waitForTimeout(600);
 log.push('picked: ' + await p.evaluate(() => SET.fenceSel) + ' panel: ' + await p.locator('#awSide .awsel').first().innerText().then(t => t.slice(0, 120).replace(/\n/g, ' | ')).catch(() => 'none'));
 await p.screenshot({ path: 'fui_pick.png' });
 // recolour primary through the panel's colour input
 await p.evaluate(() => { const i = document.querySelector('#awSide .awsel input[type=color]'); i.value = '#3366ff'; i.dispatchEvent(new Event('input')); i.dispatchEvent(new Event('change')); }); await p.waitForTimeout(800);
 log.push('colors: ' + await p.evaluate(() => JSON.stringify(Object.values(bld().fences)[0].colors)) + ' items coloured: ' + await p.evaluate(() => fenceItems().filter(i => i.colors).length));
 // change type
 await p.evaluate(() => { const s = document.querySelector('#awSide .awsel select'); s.value = 'chainlink'; s.dispatchEvent(new Event('change')); }); await p.waitForTimeout(800);
 log.push('type now: ' + await p.evaluate(() => Object.values(bld().fences)[0].t) + ' pieces: ' + await p.evaluate(() => fenceItems().map(i => propById(i.prop).name.replace('outdoor_fence_', '')).join(',')));
 await p.screenshot({ path: 'fui_type.png' });
 // erase with a click, then undo
 await p.click('#awSide button:has-text("⌫ Erase")').catch(async () => { await p.evaluate(() => { SET.objTab = 'set'; anRenderSide(); }); await p.click('#awSide button:has-text("⌫ Erase")'); }); await p.waitForTimeout(300);
 await p.mouse.move(mid[0], mid[1]); await p.waitForTimeout(400); log.push('erase hover tris: ' + await p.evaluate(() => (bldHoverTarget() || { tris: [] }).tris.length));
 await p.mouse.click(mid[0], mid[1]); await p.waitForTimeout(600); log.push('after erase: ' + await p.evaluate(() => Object.keys(bld().fences || {}).length + ' fences, ' + fenceItems().length + ' pieces'));
 await p.keyboard.press('Control+z'); await p.waitForTimeout(900); log.push('after undo: ' + await p.evaluate(() => Object.keys((SC.scene.set.build || {}).fences || {}).length + ' fences, ' + fenceItems().length + ' pieces, drawn batches ' + SET.R.propBatches.length));
 console.log(log.join('\n')); console.log('errors', errs.slice(0, 5)); await b.close(); })();
