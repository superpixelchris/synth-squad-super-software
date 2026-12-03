const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 const shot = async (n) => { await p.waitForTimeout(1800); const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; }); await p.screenshot({ path: n, clip: { x: L, y: T, width: W, height: H } }); };
 // build with the real tools: drag on the stage
 const r = await p.evaluate(async () => { await bldNewEmptySet(); await new Promise(r => setTimeout(r, 500)); Object.assign(setEcam(), { pos: [0, 30, 0.01], yaw: 0, pitch: -1.5, fov: 40 }); SC.forceDraw = true; anDrawStage(); return true; });
 const toScreen = async (x, z) => p.evaluate(([x, z]) => { const q = setToScene([x, setFloorY(), z], setEcam()), V = anView(), c = $('awStage').getBoundingClientRect(), S = V.zoom * c.width / AN_FRAME[0]; return [c.left + (q.x - V.cam[0]) * S, c.top + (q.y - V.cam[1]) * S]; }, [x, z]);
 const drag = async (tool, a, bb) => { await p.evaluate(t => { SET.tool = t; }, tool); const A = await toScreen(...a), B = await toScreen(...bb); await p.mouse.move(...A); await p.mouse.down(); await p.mouse.move((A[0] + B[0]) / 2, (A[1] + B[1]) / 2, { steps: 4 }); await p.mouse.move(...B, { steps: 4 }); await p.mouse.up(); await p.waitForTimeout(300); };
 await drag('room', [-6, -5], [2, 3]); await drag('wall', [2, -5], [7, 0]); await drag('wall', [7, 0], [2, 5]); await drag('stairs', [-5.5, 0.5], [-1.5, 1.5]);
 console.log(await p.evaluate(() => { const B = SC.scene.set.build; return [Object.keys(B.walls).filter(k => /[pn]$/.test(k)), Object.keys(B.ceils || {}).length, Object.values(B.stairs || {})]; }));
 await p.evaluate(() => { SET.tool = null; Object.assign(setEcam(), { pos: [4, 15, 16], yaw: 0.25, pitch: -0.62, fov: 45 }); SET.wallMode = 'up'; SC.forceDraw = true; anDrawStage(); }); await shot('b3_above.png');
 await p.evaluate(() => { SET.wallMode = 'cut'; SC.forceDraw = true; anDrawStage(); }); await shot('b3_cut.png');
 await p.evaluate(() => { Object.assign(setEcam(), { pos: [-2, 2.5, -1], yaw: 0.6, pitch: 1.2, fov: 70 }); SC.forceDraw = true; anDrawStage(); }); await shot('b3_inside.png'); console.log(await p.evaluate(() => [SET.R.buildBatch.n, SET.R.buildBatch.nc]));
 await b.close(); })();
