const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const set = fs.readFileSync(SP + '/native/sets/The Roxeno _ Inside NewV2.set', 'utf8');
 const urls = await p.evaluate(async t => { setMode('animate'); await new Promise(r => setTimeout(r, 800)); await setLoadFile(new File([t], 'x.set'));
   for (const n of ['Frank', 'Timi']) { const c = cast.find(e => e.name === n); await anAddActor(n, snapshotPuppet(c.puppet), true); }
   const P = setPrim(), A = SC.scene.actors; let q = setToScene([-16, setFloorY(), -16.5], P); A[0].x = q.x; A[0].y = q.y; A[0].flip = true; q = setToScene([-19, setFloorY(), -18.5], P); A[1].x = q.x; A[1].y = q.y; A[1].flip = false;
   anStandardCams(true); setAutoReverse(true); anCommit(); const out = [];
   for (const c of anCams().filter(c => c.kind === 'ots' || c.kind === 'wide').slice(0, 3)) { const cv = document.createElement('canvas'); cv.width = 960; cv.height = 540; SC.camFree = false; SC.viewCam = c.id;
     const keep = anActiveCam; window.anActiveCam = () => c; try { anRenderFrame(cv.getContext('2d'), 0, 960, 540, { sel: null }); } finally { window.anActiveCam = keep; } out.push(cv.toDataURL()); }
   return out; }, set);
 urls.forEach((u, i) => fs.writeFileSync(`shot_${i}.png`, Buffer.from(u.split(',')[1], 'base64'))); console.log(urls.length); await b.close(); })();
