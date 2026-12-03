const SP = require('path').resolve(__dirname, '..');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto(process.env.HTML||'file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const src = fs.readFileSync(process.argv[2], 'utf8');
 const r = await p.evaluate(async (src) => {
   window.V = (id, v) => { const s = slotById(id); if (!s) return; if (v === -1) { s.vis = false; } else { s.vis = true; s.a = typeof v === 'number' ? v : assetList(s.cat).findIndex(a => a.n === v); } };
   window.SNAP = () => renderAll();
   return await (new Function('return (async () => {' + src + '})()'))(); }, src);
 if (r && r.imgs) { for (const [n, d] of Object.entries(r.imgs)) fs.writeFileSync(n, Buffer.from(d.split(',')[1], 'base64')); delete r.imgs; }
 console.log(typeof r === 'string' ? r : JSON.stringify(r, null, 1)); await b.close(); })();
