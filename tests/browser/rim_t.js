const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CERR', m.text().slice(0, 300)); });
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.evaluate(async () => { setMode('animate'); await new Promise(r => setTimeout(r, 800)); for (const n of ['Timi', 'Frank']) { const c = cast.find(e => e.name === n); await anAddActor(n, snapshotPuppet(c.puppet), true); } setMode('scene'); await new Promise(r => setTimeout(r, 600));
   await bldNewEmptySet(); const L = await propLib(); const B = bld(), wk = setUsePaint(L.paints.find(t => /warehousebrick/.test(t.name)).id), fk = setUsePaint(L.paints.find(t => /roxeno/i.test(t.name)).id);
   for (let x = -5; x < 5; x++) for (let z = -4; z < 3; z++) B.floors[`${x},${z}`] = fk; for (const k of [...bldWallsAlong([-5, -4], [5, -4]), ...bldWallsAlong([-5, -4], [-5, 3])]) B.walls[k] = { h: 6, p: [wk, wk] };
   const A = SC.scene.actors; let q = setToScene([-0.8, setFloorY(), -1], setPrim()); A[0].x = q.x; A[0].y = q.y; A[0].flip = false; q = setToScene([1.6, setFloorY(), -1.2], setPrim()); A[1].x = q.x; A[1].y = q.y; A[1].flip = true;
   SC.scene.set.lights = [{ type: 'AmbientLight', color: [1, 1, 1], intensity: 0.12 }, { id: 's1', type: 'SpotLight', position: [-4, 5, 0.5], target: [0, 0.5, -1], color: [1, 0.55, 0.35], intensity: 2.4, distance: 16, shadowCameraFar: 16, angle: 0.55, penumbra: 0.3, castShadow: true, shadowMapSize: [512, 512], shadowCameraNear: 0.5 },
     { id: 'p2', type: 'PointLight', position: [4, 3.5, 0], color: [0.35, 0.6, 1], intensity: 1.6, distance: 9, decay: 1, castShadow: false }];
   Object.assign(setEcam(), { pos: [0.4, 2.6, 6], yaw: 0, pitch: -0.15, fov: 34 }); anCommit(); await buildSync(true); anRenderSide(); SC.forceDraw = true; anDrawStage(); });
 await p.waitForTimeout(3500); const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; });
 await p.screenshot({ path: 'rim_on.png', clip: { x: L, y: T, width: W, height: H } });
 await p.evaluate(() => { SC.scene.set.lights = [{ type: 'AmbientLight', color: [1, 1, 1], intensity: 0.12 }, { id: 'p3', type: 'PointLight', position: [0.3, 3.2, 3], color: [1, 1, 1], intensity: 1.4, distance: 12, decay: 1, castShadow: false }]; SC.forceDraw = true; anDrawStage(); }); await p.waitForTimeout(2500);
 await p.screenshot({ path: 'rim_front.png', clip: { x: L, y: T, width: W, height: H } }); await b.close(); })();
