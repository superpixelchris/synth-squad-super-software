// node drv.js HTML OUT PART SCRIPT   (review 5 driver: loads the tool, runs SCRIPT in the page, writes the pictures it returns)
const { chromium } = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
(async () => { const [html, out, part, script] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true }); const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('file://' + html); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
  const src = (process.env.LOOKS ? 'const LOOKS = ' + fs.readFileSync(process.env.LOOKS, 'utf8') + ';\n' : '') + fs.readFileSync(script, 'utf8');   // (LOOKS: a JSON file of looks for look5.js)
  const r = await p.evaluate(async ([src, out, part]) => { window.__OUT = out; window.__PART = part; return await (new Function('return (async () => {' + src + '})()'))(); }, [src, out, +part]);
  if (r.imgs) { for (const [n, d] of Object.entries(r.imgs)) fs.writeFileSync(n, Buffer.from(d.split(',')[1], 'base64')); delete r.imgs; }
  fs.writeFileSync(out + '/info_' + part + '.json', JSON.stringify(r, null, 1)); console.log(part, (r.errs || []).length, (r.info || []).length); await b.close(); })();
