const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CERR', m.text().slice(0, 300)); });
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 await p.evaluate(async () => { await bldNewEmptySet(); await propLib(); }); await p.waitForTimeout(1500);
 const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; });
 const scr = (x, z) => p.evaluate(([x, z]) => { const q = setToScene([x, setFloorY(), z], setEcam()), V = anView(), S = $('awStage').getBoundingClientRect().width * V.zoom / AN_FRAME[0]; return [(q.x - V.cam[0]) * S, (q.y - V.cam[1]) * S]; }, [x, z]);
 // room tool: drag from (-4,-3) to (4,3)
 await p.evaluate(() => { SET.tool = 'room'; anRenderSide(); });
 let a = await scr(-4, -3), c = await scr(4, 3); await p.mouse.move(L + a[0], T + a[1]); await p.mouse.down(); await p.mouse.move(L + c[0], T + c[1], { steps: 10 }); await p.screenshot({ path: 'b0.png', clip: { x: L, y: T, width: W, height: H } }); await p.mouse.up(); await p.waitForTimeout(1500);
 console.log(await p.evaluate(() => [Object.keys(bld().walls).length, Object.keys(bld().floors).length, (SET.buildTris || []).length]));
 // a wall splitting the room
 await p.evaluate(() => { SET.tool = 'wall'; }); a = await scr(0, -3); c = await scr(0, 1); await p.mouse.move(L + a[0], T + a[1]); await p.mouse.down(); await p.mouse.move(L + c[0], T + c[1], { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(800);
 // paint the back wall's inside with another paint, shift = whole run
 await p.evaluate(() => { SET.tool = 'paint'; const P = PROPS.lib.paints.filter(t => t.kind === 'wall'); SET.wallPaint = setUsePaint(P.find(t => /warehousebrick/.test(t.name)).id); SET.floorPaint = setUsePaint(PROPS.lib.paints.find(t => /roxeno/i.test(t.name)).id); });
 a = await scr(-2, -2.95); await p.evaluate(() => 0); 
 const hitBack = await p.evaluate(() => { const B = setBase(); for (let fy = 0.2; fy < 0.6; fy += 0.02) { const h = setPick(setRay(B.x + B.w * 0.4, B.y + B.h * fy, setEcam())); if (h && h.build && h.build.type === 'wall') return [0.4, fy, h.build.key, h.build.side]; } return null; }); console.log('wall hit', hitBack);
 if (hitBack) { await p.keyboard.down('Shift'); await p.mouse.click(L + W * hitBack[0], T + H * hitBack[1]); await p.keyboard.up('Shift'); }
 const hitFloor = await p.evaluate(() => { const B = setBase(); for (let fy = 0.95; fy > 0.5; fy -= 0.02) { const h = setPick(setRay(B.x + B.w * 0.3, B.y + B.h * fy, setEcam())); if (h && h.build && h.build.type === 'floor') return [0.3, fy]; } return null; });
 if (hitFloor) { await p.keyboard.down('Shift'); await p.mouse.click(L + W * hitFloor[0], T + H * hitFloor[1]); await p.keyboard.up('Shift'); }
 await p.waitForTimeout(1500); await p.screenshot({ path: 'b1.png', clip: { x: L, y: T, width: W, height: H } });
 // a door in the dividing wall
 await p.evaluate(async () => { SET.tool = null; const d = PROPS.lib.props.find(q => /home_door_2panel/.test(q.name)); await setPlaceProp(d); const it = setProps()[setProps().length - 1]; it.pos = [0.3, setFloorY(), -1]; bldSnapDoor(it); await setPropsChanged(); anCommit(); });
 await p.waitForTimeout(2000); console.log(await p.evaluate(() => JSON.stringify(setProps().map(i => [i.pos, i.rot])))); await p.screenshot({ path: 'b2.png', clip: { x: L, y: T, width: W, height: H } });
 for (const m of ['up', 'down']) { await p.evaluate(m => { SET.wallMode = m; buildSync(); }, m); await p.waitForTimeout(1500); await p.screenshot({ path: `b_${m}.png`, clip: { x: L, y: T, width: W, height: H } }); }
 await p.evaluate(() => { SET.wallMode = 'cut'; Object.assign(setEcam(), { pos: [-2, 3, 2], yaw: 0.3, pitch: -0.2, fov: 55 }); buildSync(); SC.forceDraw = true; anDrawStage(); }); await p.waitForTimeout(1800); await p.screenshot({ path: 'b3.png', clip: { x: L, y: T, width: W, height: H } });
 await p.evaluate(() => { Object.assign(setEcam(), { pos: [3.5, 3, 0.5], yaw: 1.2, pitch: -0.15, fov: 60 }); buildSync(); SC.forceDraw = true; anDrawStage(); }); await p.waitForTimeout(2000); await p.screenshot({ path: 'b5.png', clip: { x: L, y: T, width: W, height: H } });
 await p.screenshot({ path: 'b4.png' }); await b.close(); })();
