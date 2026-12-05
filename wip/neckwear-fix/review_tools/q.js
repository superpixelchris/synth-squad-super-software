const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
 p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CERR', m.text()); });
 await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
 const r = await p.evaluate(process.argv[3]); console.log(JSON.stringify(r)); await b.close(); })();
