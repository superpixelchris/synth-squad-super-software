const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(2000);
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 const t = fs.readFileSync(SP + '/native/sets/Roddy bedroom V2.set', 'utf8');
 await p.evaluate(async t => { await setLoadFile(new File([t], 'x.set')); await new Promise(r => setTimeout(r, 1000)); }, t);
 const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; });
 // pick a paint in the drawer, then go back to objects and place an armchair
 await p.click('#awLibTabs button:has-text("Paints")'); await p.waitForTimeout(500); await p.click('#awLib .awlib-card'); await p.waitForTimeout(300);
 await p.click('#awLibTabs button:has-text("Objects")'); await p.waitForTimeout(500);
 await p.evaluate(() => { const q = $('awLib').querySelector('input'); q.value = 'armchair'; q.dispatchEvent(new Event('input')); }); await p.waitForTimeout(500); await p.click('#awLib .awlib-card'); await p.waitForTimeout(800);
 await p.evaluate(() => { const it = setProps()[setProps().length - 1]; Object.assign(setEcam(), { pos: [it.pos[0], it.pos[1] + 4, it.pos[2] + 7], yaw: 0, pitch: -0.35, fov: 45 }); SC.forceDraw = true; anDrawStage(); });
 await p.waitForTimeout(2000); await p.screenshot({ path: 'r4_a.png', clip: { x: L, y: T, width: W, height: H } });
 const pt = await p.evaluate(() => { const it = setProps()[setProps().length - 1], d = propById(it.prop), q = setToScene([it.pos[0], it.pos[1] + (d.max[1] - d.min[1]) / 2, it.pos[2]], setEcam()), V = anView(), c = $('awStage').getBoundingClientRect(), S = V.zoom * c.width / AN_FRAME[0]; return [c.left + (q.x - V.cam[0]) * S, c.top + (q.y - V.cam[1]) * S]; });
 await p.mouse.click(...pt); await p.waitForTimeout(2000); await p.screenshot({ path: 'r4_b.png', clip: { x: L, y: T, width: W, height: H } });
 console.log(await p.evaluate(() => { const it = setProps()[setProps().length - 1]; return [SET.tool, it.paint || null, SET.propSel === it.id]; }));
 await b.close(); })();
