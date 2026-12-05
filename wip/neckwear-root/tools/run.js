// usage: node run.js <build.html> <script.js> <outdir> [jsonArg]
const { chromium } = require('/opt/node22/lib/node_modules/playwright'); const fs = require('fs'), path = require('path');
(async () => { const [html, scr, outd, arg] = process.argv.slice(2); fs.mkdirSync(outd, { recursive: true });
 const b = await chromium.launch(); const p = await b.newPage();
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + path.resolve(html)); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.exposeFunction('SAVE', (n, d) => { fs.writeFileSync(path.join(outd, n), Buffer.from(d.split(',')[1], 'base64')); });
 const src = fs.readFileSync(scr, 'utf8');
 const r = await p.evaluate(async ([src, arg]) => { window.ARG = arg ? JSON.parse(arg) : null; window.toast = () => {}; $('autoBlink').checked = false; blinking = false;
   return await (new Function('return (async () => {' + src + '})()'))(); }, [src, arg || '']);
 fs.writeFileSync(path.join(outd, 'out.json'), JSON.stringify(r, null, 1)); console.log(JSON.stringify(r).slice(0, 4000)); await b.close(); })();
