// node scene.js <html> <outprefix> : a 4-character dialogue scene; body each actor opened on, frame times, face keys, mouths, an old-body actor, Spine export
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const [html, pre] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } }); const errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
  await p.evaluate(() => { window.toast = () => {}; $('autoBlink').checked = false; blinking = false; setMode('animate'); }); await p.waitForTimeout(1200);
  const r = await p.evaluate(async () => { const R = {}, imgs = {};
    const who = ['Frank', 'Lauren', 'Timi', 'Roddy'], C = who.map(n => ({ name: n, snap: snapshotPuppet(cast.find(e => e.name === n).puppet) }));
    await anQuickDialogue({ name: 'Bench', cast: C, mode: 'none', files: [], script: 'LAUREN: Did you lock the lab?\nFRANK: (thinking) I think so. Maybe.\nTIMI: (happy) I saw him do it!\nRODDY: (angry) Then who left the door open?\nLAUREN: (surprised) Frank!', act: true, cams: true });
    R.actors = SC.scene.actors.map(a => [a.name, SC.actorsP[a.id].rig2 ?? null, a.tracks.mouth.length]);
    R.cams = anCams().map(c => c.name); R.cuts = anCuts().length;
    const time = (W, H, n) => { const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d'); SC.renderCam = 'cut';
      for (let i = 0; i < 3; i++) anRenderFrame(g, 0.3 + i * 0.1, W, H); const t0 = performance.now(); for (let i = 0; i < n; i++) anRenderFrame(g, 0.5 + i * (1 / 24), W, H); const ms = (performance.now() - t0) / n; SC.renderCam = null; return +ms.toFixed(1); };
    const coldCv = document.createElement('canvas'); coldCv.width = 1920; coldCv.height = 1080; anAnimCache.clear(); cache.clear(); { const t0 = performance.now(); anRenderFrame(coldCv.getContext('2d'), 2.0, 1920, 1080); R.cold1080 = +(performance.now() - t0).toFixed(1); }
    R.ms540 = time(960, 540, 48); R.ms1080 = time(1920, 1080, 48); R.ms540b = time(960, 540, 48);
    // the wide picture, 4 screen pixels per art pixel, at a speaking moment with everyone in
    SC.renderCam = null; const z = anView(1.2, false).zoom, W = Math.round(4 * 1920 / z), H = Math.round(W * 9 / 16); const cv = document.createElement('canvas'); cv.width = W; cv.height = H; anRenderFrame(cv.getContext('2d'), 1.2, W, H); imgs.wide = cv.toDataURL(); R.wide = [W, H, z];
    // face acting keys (what a webcam take records): head position and rotation on Frank
    const fr = SC.scene.actors.find(a => a.name === 'Frank'), shot = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; anRenderFrame(c.getContext('2d'), 1.2, W, H); return c; };
    const px = c => c.getContext('2d').getImageData(0, 0, W, H).data, nd = (A, B) => { let n = 0; for (let i = 0; i < A.length; i += 4) if (A[i] !== B[i] || A[i + 1] !== B[i + 1] || A[i + 2] !== B[i + 2]) n++; return n; };
    const before = px(shot()); anSetFace(fr, 'head', 1.0, [3, -2]); anSetFace(fr, 'tilt', 1.0, 12); anSetFace(fr, 'eyes', 1.0, 0); const fc = shot(); R.faceDiff = nd(before, px(fc)); imgs.face = fc.toDataURL();
    // lip sync: two mouth shapes on the same frame
    const lau = SC.scene.actors.find(a => a.name === 'Lauren'); R.mouthKeys = [...new Set(lau.tracks.mouth.map(k => k.v))].length;
    // an actor switched to the old body keeps it in the scene
    const ti = SC.scene.actors.find(a => a.name === 'Timi'); ti.puppet = { ...ti.puppet, rig2: 0 }; await anPrepare(ti); R.oldActor = SC.actorsP[ti.id].rig2; const oc = shot(); imgs.oldTimi = oc.toDataURL(); R.oldActorDiff = nd(px(fc), px(oc));
    // what the scene saves for each actor
    R.saved = SC.scene.actors.map(a => [a.name, a.puppet.rig2 ?? 'absent']);
    return { R, imgs }; });
  for (const [n, d] of Object.entries(r.imgs)) fs.writeFileSync(pre + '_' + n + '.png', Buffer.from(d.split(',')[1], 'base64'));
  // Spine export of a cast member, both bodies
  await p.evaluate(() => setMode('create')); await p.waitForTimeout(800);
  const sp = await p.evaluate(async () => { const out = {}; for (const body of [1, 0]) { await applyPuppet(presetPuppet('Roddy').d); puppet.rig2 = body; renderAll();
      try { const r = await buildSpineExport(), js = r.files.find(f => /\.json$/.test(f.name)); const J = JSON.parse(new TextDecoder().decode(js.data));
        const sl = J.slots || [], bones = J.bones || []; out[body ? 'new' : 'old'] = { files: r.files.map(f => f.name).join(' '), bones: bones.length, slots: sl.length, byBone: Object.entries(sl.reduce((m, s) => (m[s.bone] = (m[s.bone] || 0) + 1, m), {})).map(e => e.join(':')).join(' ') };
      } catch (e) { out[body ? 'new' : 'old'] = 'ERROR ' + e.message; } } return out; });
  console.log(JSON.stringify({ ...r.R, spine: sp, errs }, null, 1)); await b.close(); })();
