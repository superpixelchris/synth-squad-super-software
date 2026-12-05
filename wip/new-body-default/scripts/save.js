// node save.js <html> [code5h_old] [code5h_new]: how saved characters, look codes and packages carry the body choice
const { chromium } = require('playwright'); const path = require('path');
const [html, c5o, c5n] = process.argv.slice(2);
(async () => { const b = await chromium.launch(); const p = await b.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
  const r = await p.evaluate(async ([c5o, c5n]) => { window.toast = () => {}; const R = {}; let dl = null; const real = window.download; window.download = (n, blob) => { dl = { n, blob }; };
    const roundFile = async () => { const o = JSON.parse(JSON.stringify(puppetForSave(puppet))); await applyPuppet(o); return [('rig2' in o) ? o.rig2 : 'absent', puppet.rig2]; };
    await applyPuppet(defaultPuppet()); R.newChar = puppet.rig2;
    R.fileNew = await roundFile();
    setRig2(false); R.fileOld = await roundFile(); R.fileOldAgain = await roundFile();
    { const o = JSON.parse(JSON.stringify(puppetForSave(puppet))); delete o.rig2; await applyPuppet(o); R.fileNoField = puppet.rig2; }
    { const pp = presetPuppet('Frank'); const o = puppetForSave(pp.d); delete o.rig2; o.height = 'child'; await applyPuppet(o); R.childNoField = [puppet.rig2, puppet.height]; }
    // look codes
    await applyPuppet(presetPuppet('Lauren').d); R.codeNew = (await lookFromCode(await lookCode())).rig2; await applyLookCode(await lookCode()); R.codeNewApplied = puppet.rig2;
    setRig2(false); await applyLookCode(await lookCode()); R.codeOldApplied = puppet.rig2;
    R.code5h = {}; await applyPuppet(presetPuppet('Lauren').d); R.myCodeFresh = await lookCode(); setRig2(false); R.myCodeOld = await lookCode(); setRig2(true); R.myCodeNew = await lookCode();
    if (c5o) { await applyLookCode(c5o); R.code5h.old = puppet.rig2; await applyLookCode(c5n); R.code5h.new = puppet.rig2; }
    // a package with an old-body character, imported back
    await applyPuppet(presetPuppet('Timi').d); setRig2(false); puppet.name = 'Timi old'; await packExport({ character: snapshotPuppet(puppet) });
    if (dl) { const f = new File([dl.blob], dl.n); const n0 = cast.length; await packImport(f, true); const e = cast.slice(n0)[0]; R.pack = e ? [e.name, e.puppet.rig2] : 'none';
      await applyPuppet(snapshotPuppet(e.puppet)); R.packLoaded = puppet.rig2; }
    // a .character file through the real load path (the file input handler), old body
    return R; }, [c5o || '', c5n || '']);
  console.log(JSON.stringify({ r, errs })); await b.close(); })();
