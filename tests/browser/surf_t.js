const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 const set = fs.readFileSync(SP + '/native/sets/The Roxeno _ Inside NewV2.set', 'utf8');
 await p.evaluate(async t => { await setLoadFile(new File([t], 'x.set')); Object.assign(setEcam(), { pos: [-20, 3.6, -16.5], yaw: 1.5708, pitch: -0.15, fov: 45 }); SC.forceDraw = true; anDrawStage(); }, set); await p.waitForTimeout(2500);
 const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; });
 await p.screenshot({ path: 'surf0.png', clip: { x: L, y: T, width: W, height: H } });
 await p.click('#awLibTabs button:nth-child(2)'); await p.waitForTimeout(500);
 const cards = await p.$$('#awLib .awlib-card'); await cards[1].click(); await p.waitForTimeout(300);   // a wall paint
 await p.mouse.click(L + W * 0.5, T + H * 0.45); await p.waitForTimeout(800);
 const fl = await p.$$('#awLib .awlib-card'); await fl[fl.length - 3].click(); await p.waitForTimeout(300);   // a floor paint
 await p.keyboard.down('Shift'); await p.mouse.click(L + W * 0.5, T + H * 0.85); await p.keyboard.up('Shift'); await p.waitForTimeout(2500);
 console.log(await p.evaluate(() => [Object.keys(SC.scene.set.surf || {}).length, SET.parsed.tris.length, (SET.buildTris || []).length]));
 await p.screenshot({ path: 'surf1.png', clip: { x: L, y: T, width: W, height: H } });
 await p.keyboard.press('Control+z'); await p.waitForTimeout(1500); console.log('undo', await p.evaluate(() => Object.keys(SC.scene.set.surf || {}).length));
 await b.close(); })();
