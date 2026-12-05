// node rvt/drv.js <html> <outdir> <suite> [from] [to]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [html, outdir, suite, from = '0', to = '1e9'] = process.argv.slice(2);
fs.mkdirSync(outdir, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage(); const errs = [];
  p.on('pageerror', e => errs.push('PAGEERR ' + e.message)); p.on('console', m => { if (m.type() === 'error') errs.push('CERR ' + m.text()); });
  await p.exposeFunction('saveImg', (n, d) => fs.writeFileSync(path.join(outdir, n + '.png'), Buffer.from(d.split(',')[1], 'base64')));
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
  const lib = (process.env.ONLY ? 'window.ONLY = ' + fs.readFileSync(process.env.ONLY, 'utf8') + ';\n' : '') + fs.readFileSync(path.join(__dirname, 'lib.js'), 'utf8');
  const info = await p.evaluate(async ([lib, suite, from, to]) => { return await (new Function('SUITE', 'FROM', 'TO', 'return (async () => {' + lib + '})()'))(suite, +from, +to); }, [lib, suite, from, to]);
  fs.writeFileSync(path.join(outdir, '_info_' + suite + '_' + from + '.json'), JSON.stringify({ info, errs }, null, 1));
  console.log(suite, 'cases', info.n, 'errs', errs.length + info.errs.length); await b.close();
})();
