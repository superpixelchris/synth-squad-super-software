const SP = require('path').resolve(__dirname, '.');
require('fs').mkdirSync(SP + '/tpl', { recursive: true });   // output folder for this test's pictures
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
 const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('dialog', d => d.accept());
 const run = async (rig2) => {
 await p.goto('file://' + (process.argv[2] || SP + '/new_test.html')); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(2000);
 return await p.evaluate(async (rig2) => { window.__T = 1; blinking = false; nextBlink = performance.now() + 1e9; puppet.rig2 = rig2;   // (rig2: the body the check runs on)
   const W = 80, H = 128, shot = (pose) => { const c = makeCanvas(W, H), keep = POSE.on, ka = POSE.angles; POSE.on = !!pose; if (pose) POSE.angles = pose; try { drawPuppet(c.getContext('2d')); } finally { POSE.on = keep; POSE.angles = ka; } return c; };
   const dif = (A, B) => { const a = A.getContext('2d').getImageData(0, 0, W, H).data, b = B.getContext('2d').getImageData(0, 0, W, H).data; let n = 0; for (let i = 0; i < a.length; i += 4) if (a[i] !== b[i] || a[i + 1] !== b[i + 1] || a[i + 2] !== b[i + 2] || a[i + 3] !== b[i + 3]) n++; return n; };
   const out = { files: {} }, bend = { armR_u: -35, armR_f: -70, armL_u: 30, armL_f: 60, legR_t: -30, legR_c: 45, legL_t: 20, legL_c: 35, torso: 6 };
   const T = tplTemplate(puppet.body || 'regular'); out.files.template = T.t.toDataURL(); out.files.guide = T.gd.toDataURL();
   const A0 = shot(), P0 = shot(bend); out.files.before = A0.toDataURL(); out.files.beforePose = P0.toDataURL();
   for (const [kind, sid] of [['top', 'top'], ['bottoms', 'hips'], ['shoes', 'shoe']]) { const d = tplDraft(kind); out.files['draft_' + kind] = d.toDataURL();
     const blob = await new Promise(r => d.toBlob(r)); await tplImportFile(new File([blob], 'my ' + kind + '.png', { type: 'image/png' }), slotById(sid)); }
   const A1 = shot(), P1 = shot(bend); out.files.after = A1.toDataURL(); out.files.afterPose = P1.toDataURL();
   out.restDiff = dif(A0, A1); out.poseDiff = dif(P0, P1);
   out.worn = ['top', 'hips', 'shoe'].map(id => { const s = slotById(id), r = resolve(s), as = assetList(r.cat)[r.idx]; return id + ':' + (as.tpl ? 'drawn' : 'sheet'); });
   out.parts = restItems.filter(it => it.tp).map(it => it.slot.id + (it.side || '') + (it.toe ? 'toe' : '')).join(' ');
   setBody('thin', true); await new Promise(r => setTimeout(r, 200)); out.files.thin = shot().toDataURL(); out.files.thinPose = shot(bend).toDataURL(); setBody('regular', true);
   // save / load round trip
   const json = JSON.stringify(puppet); await applyPuppet(JSON.parse(json)); await new Promise(r => setTimeout(r, 400)); const A2 = shot(); out.reloadDiff = dif(A1, A2);
   return out; }, rig2); };
 const r = await run(0), r2 = await run(1); delete r2.files;   // the old body: what the drafted pieces are worn on; the new body does not wear them yet (5i notes)
 for (const [k, v] of Object.entries(r.files)) fs.writeFileSync(SP + '/tpl/' + k + '.png', Buffer.from(v.split(',')[1], 'base64')); delete r.files;
 console.log(JSON.stringify(r)); console.log('new body (not worn there yet, for the record):', JSON.stringify(r2)); console.log('errors', JSON.stringify(errs.slice(0, 4)), r.reloadDiff === 0 && r.restDiff < 200 ? '' : 'FAIL'); await b.close(); })();
