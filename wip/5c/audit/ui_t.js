// UI rules for child sizes: the New body switch, the jacket, saving and loading. Prints one line per check.
window.toast = () => {}; blinking = false; const R = [], ok = (n, c) => R.push((c ? 'ok   ' : 'FAIL ') + n), errs = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
puppet = defaultPuppet(); puppet.rig2 = 0; const j = slotById('jacket'); j.a = 0; j.vis = true; afterPick(j); renderAll();
ok('adult, new body off: button enabled', !$('body2Btn').disabled);
setSize('child'); ok('choosing Child turns the new body on', puppet.rig2 === 1 && puppet.height === 'child');
ok('button greyed on a child, says why', $('body2Btn').disabled && /new body only/.test($('body2Btn').title));
setRig2(false); ok('switching it off on a child does nothing', puppet.rig2 === 1 && puppet.height === 'child');
ok('jacket hidden on a child, sleeves back to the top', j.vis === false && j.kidOff === 1 && slotById('usleeve').link === 'top');
crTab && CREATE_TABS.forEach(t => { try { crTab(t[0]); } catch (e) {} }); let jb = null;
for (const t of CREATE_TABS) { crTab(t[0]); const box = [...$('crBody').querySelectorAll('.crsec')].find(b => b.dataset.sec && /jacket/.test(b.dataset.sec)); if (box) { jb = box; break; } }
ok('Create: jacket row found', !!jb); if (jb) { const bs = [...jb.querySelectorAll('button.tile')]; ok('Create: every jacket tile greyed (' + bs.length + ')', bs.length > 0 && bs.every(b => b.disabled)); ok('Create: note shown', /children/.test(jb.textContent)); }
const sizeBtns = [...($('bodySeg') || $('bodySegWs')).querySelectorAll('button')].map(b => b.textContent + (b.disabled ? '(off)' : '')); ok('body bar: big/pregnant greyed on a child: ' + sizeBtns.join(' '), sizeBtns.includes('Big(off)') && sizeBtns.includes('Pregnant(off)'));
setSize('small'); ok('Small child: jacket still hidden', j.vis === false);
const saved = JSON.parse(JSON.stringify(puppet)); await applyPuppet(saved); ok('saved small child loads as a small child on the new body', puppet.height === 'small' && puppet.rig2 === 1);
setSize('teen'); ok('Teen: jacket back on, its sleeves', slotById('jacket').vis === true && slotById('usleeve').link === 'jacket' && !slotById('jacket').kidOff);
ok('Teen: button enabled', !$('body2Btn').disabled); setRig2(false); ok('Teen: new body can be switched off', puppet.rig2 === 0);
setSize('child'); puppet.slots.find(s => s.id === 'jacket').a = 1; afterPick(slotById('jacket')); ok('picking a jacket on a child keeps it hidden', slotById('jacket').vis === false);
let seed = 3; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
let bad = 0; for (let i = 0; i < 40; i++) { randomizeLook(); if (puppet.height !== 'child' || !['regular', 'thin'].includes(puppet.body) || slotById('jacket').vis) bad++; } ok('40 random looks on a child: stay child, regular/thin build, no jacket shown (' + bad + ' bad)', bad === 0);
for (const n of Object.keys(PRESETS)) { await applyPuppet(presetPuppet(n).d); ok('preset ' + n + ' loads (' + puppet.body + '/' + puppet.height + ')', puppet.name === n); }
return R.join('\n') + '\nerrors: ' + JSON.stringify(errs);
