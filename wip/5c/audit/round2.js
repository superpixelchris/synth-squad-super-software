// Round 2 before/after renders (run on the round-1 build and on the new one; __OUT__ and __TAG__ filled by sed)
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const OUT = '__OUT__', TAG = '__TAG__', imgs = {}, errs = [], info = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const VW = { q: 0, f: 1, qb: 3, b: 4 };
const CL = () => { for (const n of ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo']) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
function SHOT(name, v) { CL(); const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = VW[v];
  try { for (let i = 0; i < 2; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(name + ' ' + e.message); }
  VIEW_FORCE = null; imgs[OUT + '/' + TAG + '_' + name + '.png'] = c.toDataURL(); }
const wait = ms => new Promise(q => setTimeout(q, ms));
// Darrick as Child and Small child
for (const size of ['child', 'small']) { await applyPuppet(presetPuppet('Darrick').d); setSize(size, true); renderAll(); await wait(10);
  info.push('Darrick ' + size + ' sleeves ' + slotById('usleeve').color + ' jacket vis ' + slotById('jacket').vis); for (const v of ['q', 'f', 'b']) SHOT('darrick_' + size + '_' + v, v); }
// a saved outfit with a jacket (dark), worn on a child in a white tee
{ puppet = defaultPuppet(); puppet.rig2 = 1; const j = slotById('jacket'); j.a = 0; j.vis = true; afterPick(j); puppet.slots.forEach(q => { if (q.link === 'jacket') { q.color = '#2e2724'; delete q.shadeMid; delete q.shadeDark; } });
  saveOutfit('kid test'); const oid = outfits[outfits.length - 1].id;
  puppet = defaultPuppet(); setSize('child', true); for (const id of ['mustache', 'beard', 'glasses']) slotById(id).a = -1; applyTone('hair', 2); puppet.slots.forEach(q => { if (q.link === 'top') { q.color = '#f0ede4'; delete q.shadeMid; delete q.shadeDark; } }); renderAll();
  wearOutfit(oid); await wait(10); info.push('outfit: jacket vis ' + slotById('jacket').vis + ' sleeves ' + slotById('usleeve').color); for (const v of ['q', 'f']) SHOT('outfit_' + v, v); }
// 8 random child looks (the same seed on both builds)
{ let seed = 5; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  for (let i = 0; i < 8; i++) { puppet = defaultPuppet(); setSize(i % 2 ? 'small' : 'child', true); randomizeLook(); renderAll(); await wait(10); SHOT('rnd' + i + '_q', 'q'); } }
// the shoe (bare legs, a red shoe)
{ puppet = defaultPuppet(); const t = slotById('top'); setSize('child', true); setLowerStyle('shorts', { ...TRS_DEFAULT, len: 'shorts' }, true); const s = slotById('shoe'); s.a = assetList('shoe').findIndex(a => a && a.n === 'Sneakers'); s.tint = 'smart';
  puppet.slots.forEach(q => { if (q.link === 'shoes') { q.color = '#d8342c'; delete q.shadeMid; delete q.shadeDark; } }); renderAll(); await wait(10); for (const v of ['q', 'f']) SHOT('shoe_' + v, v); }
return { errs, info, imgs };
