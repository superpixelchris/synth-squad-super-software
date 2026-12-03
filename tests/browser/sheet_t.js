const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const ctx = await b.newContext(); const p = await ctx.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const r = await p.evaluate(async () => { await tilesReady(); const c = makeCanvas(60, 60), g = c.getContext('2d'); const keys = [];
   for (let i = 0; i < 700; i++) { g.fillStyle = `rgb(${i % 256},${(i >> 8) * 40},${(i * 7) % 256})`; g.fillRect(0, 0, 60, 60); keys.push(tileAdd(c, 0, 0, 60, 60)); }
   await tilesSave(); return [TILES.us.length, TILES.us.map(u => u.cv.height), keys[0], keys[699]]; });
 console.log(r);
 await p.reload(); await p.waitForTimeout(1500);
 console.log(await p.evaluate(async k => { await tilesReady(); const a = tileAt(k[0]), z = tileAt(k[1]); const px = t => Array.from(t.cv.getContext('2d').getImageData(t.r[0] + 5, t.r[1] + 5, 1, 1).data).join(); return [TILES.us.length, a.sheet, z.sheet, px(a), px(z)]; }, [r[2], r[3]]));
 await b.close(); })();
