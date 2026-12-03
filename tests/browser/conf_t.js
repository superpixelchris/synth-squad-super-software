const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const clickWhenAsk = async (label) => { await p.waitForSelector('dialog.aw-ask[open]'); await p.waitForTimeout(400); await p.screenshot({ path: 'conf_' + label.replace(/\W+/g, '') + '.png' }); await p.click(`dialog.aw-ask[open] button:has-text("${label}")`); };
 // 1: object conflict -> use the new one
 const pr = p.evaluate(async () => { const L = await propLib(); const old = L.props.find(q => q.name === 'home_sofa_armchair'); const nw = JSON.parse(JSON.stringify({ ...old, builtin: undefined })); nw.id = anId(); nw.sig = 'FAKE123'; nw.source = 'Test file'; nw.pos = old.pos.map((v, i) => i % 3 === 1 ? v * 1.5 : v); delete nw.cols;
   const r = await propResolve(L, nw, {}, 0); if (r.act === 'replace') await propReplace(L, r.old, nw); await propSave(); PROPS.lib = null; PROPS.libP = null; const L2 = await propLib(); const x = L2.props.find(q => q.id === old.id);
   return [r.act, x && x.sig, x && x.builtin, (L2.removed || []).includes(old.id), L2.props.filter(q => q.name === 'home_sofa_armchair').length]; });
 await clickWhenAsk('Use the new one'); console.log('object', await pr);
 // 2: object conflict -> keep library one (links)
 const pr2 = p.evaluate(async () => { const L = await propLib(); const old = L.props.find(q => q.name.startsWith('home_chair_painted')); const nw = { ...JSON.parse(JSON.stringify(old)), id: anId(), sig: 'FAKE456', source: 'Other' };
   const r = await propResolve(L, nw, {}, 3); return [r.act, (old.alts || []).includes('FAKE456')]; });
 await clickWhenAsk('Keep the library one'); console.log('object2', await pr2);
 // 3: package art conflict -> keep both
 const pr3 = p.evaluate(async () => { await charArtReady(); const mk = col => { const c = makeCanvas(4, 4), g = c.getContext('2d'); g.fillStyle = col; g.fillRect(0, 0, 4, 4); return c; };
   CHART.owners.Frank = { body: { '0,0,4,4': { tile: charTileAdd(mk('#0f0'), 0, 0, 4, 4), base: 'x' } } }; await charArtSave();
   const png = new Uint8Array(await (await new Promise(r => mk('#f0f').toBlob(r, 'image/png'))).arrayBuffer()), enc = new TextEncoder();
   const fr = cast.find(c => c.name === 'Frank'), snap = JSON.parse(JSON.stringify(snapshotPuppet(fr.puppet))); snap.artOwner = 'Frank'; snap.name = 'Frank';
   const files = { 'manifest.json': enc.encode(JSON.stringify({ type: 'synthSquadPackage', ver: 1, name: 'T' })), 'char-art.png': png, 'char-art.json': enc.encode(JSON.stringify({ idx: { tstA: [0, 0, 4, 4] }, owners: { Frank: { body: { '0,0,4,4': { tile: 'tstA', base: 'x' } } } } })), 'characters/Frank.character': enc.encode(JSON.stringify(snap, null, 1)) };
   const z = await zipDeflate(files); await packImport(new File([z], 'T.sspack'), true); const c = cast[cast.length - 1];
   return [Object.keys(CHART.owners), c.name, c.puppet.artOwner, JSON.stringify(CHART.owners.Frank).includes('tstA')]; });
 await clickWhenAsk('Keep both'); console.log('art', await pr3);
 await b.close(); })();
