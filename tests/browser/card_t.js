const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const set = fs.readFileSync(SP + '/native/sets/The Roxeno _ Inside NewV2.set', 'utf8');
 await p.evaluate(async t => { setMode('animate'); await new Promise(r => setTimeout(r, 800)); await setLoadFile(new File([t], 'x.set'));
   for (const n of ['Frank', 'Timi']) { const c = cast.find(e => e.name === n); await anAddActor(n, snapshotPuppet(c.puppet), true); }
   const P = setPrim(); const A = SC.scene.actors; let q = setToScene([-26, setFloorY(), -20.5], P); A[0].x = q.x; A[0].y = q.y; q = setToScene([-25, setFloorY(), -15.2], P); A[1].x = q.x; A[1].y = q.y; anCommit(); setMode('scene'); await new Promise(r => setTimeout(r, 1500)); }, set);
 const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; });
 const shots = [['level', { pos: [-17, 3.2, -18], yaw: 1.5708, pitch: -0.08, fov: 50 }], ['high', { pos: [-19, 12, -18], yaw: 1.5708, pitch: -0.95, fov: 50 }], ['low', { pos: [-19, 0.6, -18], yaw: 1.5708, pitch: 0.25, fov: 50 }]];
 for (const [n, c] of shots) { await p.evaluate(c => { Object.assign(setEcam(), c); SC.forceDraw = true; anDrawStage(); }, c); await p.waitForTimeout(2000); await p.screenshot({ path: `card_${n}.png`, clip: { x: L, y: T, width: W, height: H } }); }
 await p.evaluate(() => { SC.scene.set.pixelLight = true; SC.forceDraw = true; anDrawStage(); Object.assign(setEcam(), { pos: [-17, 3.2, -18], yaw: 1.5708, pitch: -0.08, fov: 50 }); SC.forceDraw = true; anDrawStage(); }); await p.waitForTimeout(2000); await p.screenshot({ path: 'card_snap.png', clip: { x: L, y: T, width: W, height: H } });
 await b.close(); })();
