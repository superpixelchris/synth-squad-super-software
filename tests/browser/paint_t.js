const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 await p.evaluate(async () => { await bldNewEmptySet(); await propLib(); SET.tool = 'room'; anRenderSide(); }); await p.waitForTimeout(1200);
 const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; });
 const scr = (x, z) => p.evaluate(([x, z]) => { const q = setToScene([x, setFloorY(), z], setEcam()), V = anView(), S = $('awStage').getBoundingClientRect().width * V.zoom / AN_FRAME[0]; return [(q.x - V.cam[0]) * S, (q.y - V.cam[1]) * S]; }, [x, z]);
 let a = await scr(-4, -3), c = await scr(4, 3); await p.mouse.move(L + a[0], T + a[1]); await p.mouse.down(); await p.mouse.move(L + c[0], T + c[1], { steps: 8 }); await p.mouse.up(); await p.waitForTimeout(1200);
 // pick a paint from the drawer like a user would
 await p.click('#awLibTabs button:nth-child(2)'); await p.waitForTimeout(500);
 const cards = await p.$$('#awLib .awlib-card'); await cards[3].click(); await p.waitForTimeout(400);
 console.log(await p.evaluate(() => [SET.tool, SET.wallPaint, JSON.stringify(Object.values(bld().walls)[0].p)]));
 const hit = await p.evaluate(() => { const B = setBase(); for (let fy = 0.2; fy < 0.6; fy += 0.02) { const h = setPick(setRay(B.x + B.w * 0.4, B.y + B.h * fy, setEcam())); if (h && h.build && h.build.type === 'wall') return [0.4, fy]; } return null; });
 await p.mouse.click(L + W * hit[0], T + H * hit[1]); await p.waitForTimeout(1200);
 console.log(await p.evaluate(() => [...new Set(Object.values(bld().walls).flatMap(w => w.p))]));
 await b.close(); })();
