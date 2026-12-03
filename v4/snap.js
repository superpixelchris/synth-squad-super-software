// usage: node snap.js out.png '<js to run after load (async ok)>'
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 900 } }); p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file:///tmp/claude-0/sp/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(4500);
 const r = await p.evaluate(async code => { const imgs = []; window.SNAP = () => { blinking = false; drawPuppet(bctx); imgs.push(buf.toDataURL()); }; const res = await eval('(async () => {' + code + '})()'); return { imgs, res }; }, require('fs').readFileSync(__dirname + '/look.js', 'utf8') + process.argv[3]);
 if (r.res) console.log(JSON.stringify(r.res));
 const { createCanvas } = (() => { try { return require('canvas'); } catch (e) { return {}; } })();
 require('fs').writeFileSync(process.argv[2] + '.json', JSON.stringify(r.imgs)); await b.close(); })();
