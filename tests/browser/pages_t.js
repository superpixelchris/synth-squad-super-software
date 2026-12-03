const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(2000);
 for (const m of ['create', 'workshop', 'moves', 'scene', 'animate', 'render']) { await p.click(`#modeSeg button[data-m=${m}]`); await p.waitForTimeout(1800); await p.screenshot({ path: `pg_${m}.png` }); }
 // menus on the scene page
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 const menus = await p.evaluate(() => [...document.querySelectorAll('.menubar > *, #menuBar > *, nav.menus > *')].map(e => e.textContent.trim()).slice(0, 12)); console.log(menus);
 await b.close(); })();
