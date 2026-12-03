const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }); const p = await b.newPage();
 await p.setContent('<canvas id=s width=828 height=466></canvas>');
 console.log(await p.evaluate(() => { const out = {}; const s = document.getElementById('s').getContext('2d');
  for (const pm of [false, true]) for (const pr of [true, false]) { const c = document.createElement('canvas'); c.width = 828; c.height = 466; const gl = c.getContext('webgl', { premultipliedAlpha: pm, preserveDrawingBuffer: pr, antialias: false, alpha: true });
    let t = 0; for (let i = 0; i < 10; i++) { gl.clearColor(Math.random(), 0.3, 0.2, 1); gl.clear(gl.COLOR_BUFFER_BIT); gl.finish(); const t0 = performance.now(); s.drawImage(c, 0, 0); s.getImageData(0, 0, 1, 1); t += performance.now() - t0; }
    out[`pm${pm}_pr${pr}`] = +(t / 10).toFixed(1); }
  const bm = document.createElement('canvas'); bm.width = 828; bm.height = 466; const gl2 = bm.getContext('webgl', { premultipliedAlpha: false, preserveDrawingBuffer: true }); gl2.clearColor(0.2,0.3,0.4,1); gl2.clear(gl2.COLOR_BUFFER_BIT);
  const px = new Uint8Array(828 * 466 * 4); let t = performance.now(); for (let i = 0; i < 10; i++) gl2.readPixels(0, 0, 828, 466, gl2.RGBA, gl2.UNSIGNED_BYTE, px); out.readPixels = +((performance.now() - t) / 10).toFixed(1);
  return JSON.stringify(out); }));
 await b.close(); })();
