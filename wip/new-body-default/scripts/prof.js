const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const ctx = await b.newContext(); const p = await ctx.newPage(); await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
  await p.evaluate(async () => { window.toast = () => {}; $('autoBlink').checked = false; await applyPuppet(presetPuppet('Roddy').d); puppet.rig2 = 1; renderAll(); });
  const cdp = await ctx.newCDPSession(p); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 200 }); await cdp.send('Profiler.start');
  await p.evaluate(() => { const g = makeCanvas(80, 128).getContext('2d'); POSE.on = true; for (let i = 0; i < 150; i++) { POSE.angles = walkPose((i % 24) / 24); mouthFrame = i % 6; drawPuppet(g); } POSE.on = false; });
  const { profile } = await cdp.send('Profiler.stop'); const self = {}, dt = {}; profile.samples.forEach((s, i) => dt[s] = (dt[s] || 0) + profile.timeDeltas[i]);
  for (const n of profile.nodes) { const k = n.callFrame.functionName || '(anon)'; self[k] = (self[k] || 0) + (dt[n.id] || 0); }
  const tot = Object.values(self).reduce((a, b) => a + b, 0); console.log(Object.entries(self).sort((a, b) => b[1] - a[1]).slice(0, 15).map(([k, v]) => k + ' ' + (100 * v / tot).toFixed(1) + '%').join('\n')); await b.close(); })();
