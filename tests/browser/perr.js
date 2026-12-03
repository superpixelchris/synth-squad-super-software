const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage(); p.on('pageerror', e => console.log('ERR', e.message, (e.stack||'').split('\n')[1])); await p.goto('file://' + SP + '/new_test.html'); await p.waitForTimeout(1500); await b.close(); })();
