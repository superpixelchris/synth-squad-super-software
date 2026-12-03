const SP = require('path').resolve(__dirname, '../..');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } }); p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(5000);
 const r = await p.evaluate(async () => { const L = []; const ok = (n, c) => L.push(n + ' | ' + !!c);
   const e = cast.find(x => x && x.name === 'Roddy'); await loadCastEntry(e.id); await new Promise(r => setTimeout(r, 300)); ok('preset brings versions', puppet.versions.length === 2); puppet.versions = [];
   const S = id => puppet.slots.find(s => s.id === id), hair0 = S('hair').a, shoe0 = S('shoe').a, body0 = puppet.body;
   window.prompt = () => 'Young'; await verNew(); ok('version open', puppet.verOn && puppet.versions.length === 1);
   ok('picker shows it', $('charPick').options[0].textContent.includes('Young') && [...$('charPick').options].some(o => o.value === 'ver:'));
   const hairN = (hair0 + 1) % assetList('hair').filter(Boolean).length; S('hair').a = hairN; S('hair').x += 2; puppet.body = 'thin';
   const thumbs = [thumbFor(puppet)];
   await verSwitch(''); ok('main back: hair', S('hair').a === hair0 && puppet.body === body0 && !puppet.verOn);
   ok('version stored', JSON.stringify(puppet.versions[0].over).includes('thin') && puppet.versions[0].over.slots.hair.d.x === 2);
   const shoeN = shoe0 === 0 ? 1 : 0; S('shoe').a = shoeN; S('hair').color = '#123456'; thumbs.push(thumbFor(puppet));
   await verSwitch(puppet.versions[0].id); ok('inherits shoe', S('shoe').a === shoeN); ok('keeps own hair', S('hair').a === hairN && puppet.body === 'thin');
   ok('inherits hair colour (not overridden)', S('hair').color === '#123456');
   undo(); await new Promise(r => setTimeout(r, 300)); ok('undo -> main', !puppet.verOn); redo(); await new Promise(r => setTimeout(r, 300)); ok('redo -> version', !!puppet.verOn);
   updateEntry(e.id); const ce = cast.find(x => x.id === e.id); ok('cast entry saved as main + versions', !ce.puppet.verOn && ce.puppet.versions.length === 1 && ce.puppet.body === body0);
   // file round trip
   const f = JSON.parse(JSON.stringify(puppetForSave(puppet))); ok('saved file collapsed', !f.verOn && f.versions.length === 1 && !f._ver);
   await applyPuppet(puppetFromSave(f)); ok('reload keeps versions', puppet.versions.length === 1 && S('shoe').a === shoeN);
   const res = verResolve(f, f.versions[0].id); ok('resolve from rel', res.body === 'thin');
   await applyPuppet(res); ok('resolved hair', S('hair').a === hairN);
   await loadCastEntry(e.id);
   // animate
   document.querySelector('#modeSeg button[data-m="animate"]').click(); await new Promise(r => setTimeout(r, 2500));
   await anAddActor(ce.name, snapshotPuppet(ce.puppet), true); const a = SC.scene.actors[0]; const vid = a.puppet.versions[0].id;
   ok('actor has versions', anVersions(a).length === 1);
   SC.actor = a.id; SC.sideTab = 'char'; anRenderSide(); ok('version select shown', [...document.querySelectorAll('#awSide select, .awside select, select')].some(s => [...s.options].some(o => o.textContent.includes('Costume change'))));
   await anSetVersion(a, vid); ok('prepared as young', SC.actorsP[a.id].body === 'thin');
   SC.t = 1; anAddCostume(a, ''); await anWarmCostumes(); ok('key', a.tracks.outfit.length === 1 && anVerAt(a, 0.5) === vid && anVerAt(a, 1.5) === '');
   const cv = document.createElement('canvas'); cv.width = 400; cv.height = 300; const g = cv.getContext('2d');
   const pz = anPos(a, 0); SC.camFree = true; SC.scene.zoom = 4;
   anRenderFrame(g, 0.5, 400, 300); const A1 = cv.toDataURL(); const P1 = SC.actorsP[a.id];
   anRenderFrame(g, 1.5, 400, 300); const A2 = cv.toDataURL(); ok('base restored after frame', SC.actorsP[a.id] === P1);
   ok('frames differ', A1 !== A2);
   // wardrobe in version doesn't bake into main
   const W = SC.actorsP[a.id].wardrobe || []; if (W.length) { await anWearOutfit(a, W[0]); ok('outfit into version', !a.puppet.slots.some(s => 0) && puppetFromSave(a.puppet).body === body0 && verResolve(a.puppet, vid).body === 'thin'); }
   SC.sideTab = 'char'; anRenderSide(); await new Promise(r => setTimeout(r, 300));
   ok('scene json keeps version + keys', JSON.parse(SC.lastSnap).actors[0].version === vid && JSON.parse(SC.lastSnap).actors[0].tracks.outfit.length === 1);
   await anSetVersion(a, ''); ok('main now', SC.actorsP[a.id].body === body0);
   anUndo(); await new Promise(r => setTimeout(r, 2500)); ok('undo -> young again', SC.scene.actors[0].version === vid && SC.actorsP[SC.scene.actors[0].id].body === 'thin');
   const before = JSON.stringify(SC.scene.actors[0].version);
   return { L, imgs: [A1, A2, ...thumbs] }; }).catch(e => ({ L: ['ERR ' + e.message + e.stack] }));
 console.log(r.L.join('\n')); await p.screenshot({ path: SP + '/gl/ver_ui.png' }); (r.imgs || []).forEach((u, i) => fs.writeFileSync(`${SP}/gl/ver_${i}.png`, Buffer.from(u.split(',')[1], 'base64'))); await b.close(); })();
