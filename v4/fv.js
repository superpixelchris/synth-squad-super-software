const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } }); p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file:///tmp/claude-0/sp/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(5000);
 await p.click('#modeSeg button[data-m="animate"]'); await p.waitForTimeout(2500);
 const all = [];
 for (const nm of ['Roddy', 'Charles', 'Frank', 'Sophia']) {
  const r = await p.evaluate(async (nm) => { const e = cast.find(x => x && x.name === nm); const out = []; SC.scene.bg = '#ff00ff'; SC.scene.actors.length = 0; await anAddActor(e.name, snapshotPuppet(e.puppet), true); const a = SC.scene.actors[0];
    for (const ver of ['', ...(a.puppet.versions || []).map(v => v.id)]) { if (ver) a.version = ver; else delete a.version; await anPrepare(a); anActorCanvas.clear();
      for (const v of ['front', 'q']) { a.tracks.view = [{ t: 0, v }]; SC.camFree = true; SC.scene.zoom = 3; const pz = anPos(a, 0); SC.scene.cam = [pz.x - AN_FRAME[0] / 6, pz.y - 70 - AN_FRAME[1] / 6 + 50]; SC.sel = null; SC.actor = null; SC.forceDraw = true; anDrawStage(); await new Promise(r => setTimeout(r, 250)); out.push($('awStage').toDataURL()); } }
    return out; }, nm); all.push(...r); }
 fs.writeFileSync('fv.json', JSON.stringify(all)); await b.close(); })();
