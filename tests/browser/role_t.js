const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CERR', m.text().slice(0, 300)); });
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 console.log(await p.evaluate(async () => { await bldNewEmptySet(); const L = await propLib(); const B = bld(), wk = setUsePaint(paintKeyDefault('wall')), fk = setUsePaint(paintKeyDefault('floor'));
   for (let x = -4; x < 4; x++) for (let z = -3; z < 2; z++) B.floors[`${x},${z}`] = fk; for (const k of bldWallsAlong([-4, -3], [4, -3])) B.walls[k] = { h: 6, p: [wk, wk] };
   const arm = L.props.find(q => /home_sofa_armchair/.test(q.name)), ch = L.props.find(q => /home_chair_painted/.test(q.name) && (q.presets || []).length) || L.props.find(q => /chair_painted/.test(q.name));
   Object.assign(setEcam(), { pos: [0, 4.5, 7], yaw: 0, pitch: -0.35, fov: 40 });
   for (let i = 0; i < 3; i++) { await setPlaceProp(arm); const it = setProps()[setProps().length - 1]; it.pos = [-3 + i * 2.2, setFloorY(), -1.5]; }
   for (let i = 0; i < 3; i++) { await setPlaceProp(ch); const it = setProps()[setProps().length - 1]; it.pos = [-3 + i * 2.2, setFloorY(), 0.8]; }
   const P = setProps(); P[1].colors = { p: '#2e7d4f', s: '#e8d36a' }; P[2].colors = { p: '#30406e' }; P[4].colors = { p: '#c0392b', s: '#f5f5f5' }; if ((ch.presets || []).length) P[5].colors = { p: ch.presets[0].p, s: ch.presets[0].s };
   await setPropsChanged(); anCommit(); SET.propSel = P[1].id; anRenderSide(); SC.forceDraw = true; anDrawStage();
   return [arm.name, JSON.stringify(arm.cols).slice(0, 200), ch.name, JSON.stringify(ch.presets)]; }));
 await p.waitForTimeout(3000); const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; });
 await p.screenshot({ path: 'r1.png', clip: { x: L, y: T, width: W, height: H } }); await p.screenshot({ path: 'r2.png' });
 console.log('cv before', await p.evaluate(() => { const c = $('awStage'); return [c.width, c.height, c.style.width, c.style.height, JSON.stringify(anView()), JSON.stringify(SET.vcam && SET.vcam.pos)]; })); await p.evaluate(() => { const it = setProps()[1]; propRolesDlg(propById(it.prop), () => {}); }); console.log('before', await p.evaluate(() => JSON.stringify([AN_FRAME, setEcam().pos, setBase()]))); await p.waitForTimeout(3000); console.log('after', await p.evaluate(() => JSON.stringify([AN_FRAME, setEcam().pos, setBase()]))); await p.screenshot({ path: 'r3.png' }); await p.evaluate(() => { SC.forceDraw = true; anDrawStage(); }); await p.waitForTimeout(500); await p.screenshot({ path: 'r4.png' }); console.log('cv after', await p.evaluate(() => { const c = $('awStage'); return [c.width, c.height, c.style.width, c.style.height, JSON.stringify(anView()), JSON.stringify(SET.vcam && SET.vcam.pos), SET.R.cv.width, SET.R.cv.height]; }));
 await b.close(); })();
