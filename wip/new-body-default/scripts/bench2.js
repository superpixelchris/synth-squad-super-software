// node bench2.js <html>: ms per drawPuppet for one cast member, old vs new body: still (memo warm), talking, walking (a new pose every frame)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage(); await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
  const r = await p.evaluate(async () => { window.toast = () => {}; $('autoBlink').checked = false; blinking = false; const out = {};
    for (const n of ['Roddy', 'Lauren']) for (const body of [0, 1]) { await applyPuppet(presetPuppet(n).d); puppet.rig2 = body; renderAll(); const c = makeCanvas(80, 128), g = c.getContext('2d');
      const T = f => { for (let i = 0; i < 5; i++) f(i); const t0 = performance.now(); for (let i = 0; i < 60; i++) f(i); return +((performance.now() - t0) / 60).toFixed(2); };
      const still = T(() => drawPuppet(g));
      const talk = T(i => { mouthState = i % 2 ? 'open' : 'closed'; mouthFrame = i % 6; drawPuppet(g); }); mouthState = 'closed';
      POSE.on = true; const walk = T(i => { POSE.angles = walkPose((i % 24) / 24); drawPuppet(g); }); POSE.on = false;
      out[n + (body ? ' new' : ' old')] = { still, talk, walk }; }
    return out; });
  console.log(JSON.stringify(r)); await b.close(); })();
