const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 const set = fs.readFileSync(SP + '/native/sets/Roddy bedroom V2.set', 'utf8');
 await p.evaluate(async t => { await setLoadFile(new File([t], 'x.set')); }, set); await p.waitForTimeout(2500); await p.screenshot({ path: 'sui1.png' });
 const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; });
 // pick an object by clicking around the middle until something gets picked
 for (const [fx, fy] of [[0.5, 0.6], [0.4, 0.65], [0.6, 0.65], [0.5, 0.75], [0.3, 0.7]]) { await p.mouse.click(L + W * fx, T + H * fy); await p.waitForTimeout(300); if (await p.evaluate(() => !!SET.propSel)) break; }
 await p.waitForTimeout(1500); await p.screenshot({ path: 'sui2.png' });
 // drag a library card onto the stage
 await p.click('#awLib .awlib-cats button:has-text("Seating")'); await p.waitForTimeout(500); const card = await p.$('.awlib-card'); const cb = await card.boundingBox(); await p.mouse.move(cb.x + 20, cb.y + 20);
 await p.evaluate(([x, y]) => { const c = document.querySelector('.awlib-card'), st = $('awStage'), dt = new DataTransfer(); c.dispatchEvent(new DragEvent('dragstart', { dataTransfer: dt, bubbles: true })); st.dispatchEvent(new DragEvent('dragover', { dataTransfer: dt, bubbles: true, clientX: x, clientY: y, cancelable: true })); st.dispatchEvent(new DragEvent('drop', { dataTransfer: dt, bubbles: true, clientX: x, clientY: y, cancelable: true })); }, [L + W * 0.45, T + H * 0.7]);
 await p.waitForTimeout(1500); console.log('after drop', await p.evaluate(() => [setProps().length, (propById((setProps().find(i => i.id === SET.propSel) || {}).prop) || {}).name]));
 await p.evaluate(() => { SET.libTab = 'paints'; setLibPane(); }); await p.waitForTimeout(1500); await p.screenshot({ path: 'sui3.png' });
 await b.close(); })();
