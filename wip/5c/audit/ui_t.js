// UI rules for child sizes: the New body switch, the jacket, saving and loading. Prints one line per check.
window.toast = () => {}; blinking = false; const R = [], ok = (n, c) => R.push((c ? 'ok   ' : 'FAIL ') + n), errs = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
puppet = defaultPuppet(); puppet.rig2 = 0; const j = slotById('jacket'); j.a = 0; j.vis = true; afterPick(j); renderAll();
ok('adult, new body off: button enabled', !$('body2Btn').disabled);
setSize('child'); ok('choosing Child turns the new body on', puppet.rig2 === 1 && puppet.height === 'child');
ok('button greyed on a child, says why', $('body2Btn').disabled && /new body only/.test($('body2Btn').title));
setRig2(false); ok('switching it off on a child does nothing', puppet.rig2 === 1 && puppet.height === 'child');
ok('jacket hidden on a child, sleeves back to the top', j.vis === false && !!j.kidOff && slotById('usleeve').link === 'top');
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

// --- round 2 ---
// (1) random looks on child sizes: no beard, moustache, grey/white hair (tones 6, 7) or lipstick
{ let n = 0, bad = []; for (const size of ['child', 'small']) { puppet = defaultPuppet(); setSize(size, true); seed = 11;
    for (let i = 0; i < 150; i++) { randomizeLook(); const hs = puppet.slots.find(q => q.link === 'hair' && q.linked), m = roleSlot('mouth');
      const beard = ['beard', 'mustache'].some(id => { const q = slotById(id); return q && q.a >= 0 && q.vis !== false; }), grey = hs && hs.tint === 'tone' && hs.tone >= 6, lips = m && m.lips;
      n++; if (beard || grey || lips) bad.push(size + i + (beard ? ' beard' : '') + (grey ? ' grey' : '') + (lips ? ' lips' : '')); } }
  ok('300 random child looks: no facial hair, grey hair or lipstick (' + bad.length + ' bad) ' + bad.slice(0, 3).join(';'), n === 300 && bad.length === 0);
  puppet = defaultPuppet(); setSize('child', true); slotById('beard').a = 0; slotById('beard').vis = true; renderAll(); ok('a beard picked by hand stays on a child', slotById('beard').a === 0 && slotById('beard').vis !== false);
  // the same seed on an adult still draws grey hair and beards sometimes (the rule is for children only)
  puppet = defaultPuppet(); seed = 11; let g = 0, b = 0; for (let i = 0; i < 150; i++) { randomizeLook(); const hs = puppet.slots.find(q => q.link === 'hair' && q.linked); if (hs && hs.tint === 'tone' && hs.tone >= 6) g++; if (['beard', 'mustache'].some(id => slotById(id).a >= 0)) b++; }
  ok('adults still get grey hair (' + g + ') and facial hair (' + b + ') in random looks', g > 0 && b > 0); }
// (2) Darrick: a child's sleeves take the top's colour; back to an adult, his stored sleeves exactly
{ await applyPuppet(presetPuppet('Darrick').d); const keep = JSON.stringify(['usleeve', 'lsleeve', 'jacket'].map(id => slotById(id)));
  const top = slotById('top'); setSize('child', true); renderAll(); const u = slotById('usleeve'), l = slotById('lsleeve');
  ok('Darrick as a child: jacket hidden, sleeves in the top colour ' + u.color + '/' + l.color + ' (top ' + top.color + ')', !slotById('jacket').vis && u.color === top.color && l.color === top.color && u.linked && u.link === 'top');
  setSize('small', true); ok('Darrick as a small child: the same', !slotById('jacket').vis && slotById('usleeve').color === top.color);
  setSize('regular', true); ok('Darrick back to Regular: jacket and sleeves exactly as stored', JSON.stringify(['usleeve', 'lsleeve', 'jacket'].map(id => slotById(id))) === keep);
  setSize('child', true); setSize('teen', true); ok('Darrick via Teen: exactly as stored', JSON.stringify(['usleeve', 'lsleeve', 'jacket'].map(id => slotById(id))) === keep); }
// (5) a saved outfit with a jacket, worn on a child
{ puppet = defaultPuppet(); setSize('regular', true); const jj = slotById('jacket'); jj.a = 0; jj.vis = true; afterPick(jj); recolorSlot && puppet.slots.forEach(q => { if (q.link === 'jacket') q.color = '#2e2724'; });
  saveOutfit('kid test'); const oid = outfits[outfits.length - 1].id; puppet = defaultPuppet(); setSize('child', true); slotById('top').color = '#ffffff'; puppet.slots.forEach(q => { if (q.link === 'top') q.color = '#ffffff'; });
  wearOutfit(oid); const t2 = slotById('top');
  ok('wearing a saved outfit with a jacket on a child: jacket hidden, sleeves in the top colour', !slotById('jacket').vis && slotById('jacket').a === 0 && slotById('usleeve').color === t2.color && slotById('usleeve').link === 'top');
  setSize('regular', true); ok('...and back on an adult the outfit\'s jacket and its sleeves', slotById('jacket').vis && slotById('usleeve').link === 'jacket' && slotById('usleeve').color === '#2e2724');
  outfits.splice(outfits.findIndex(o => o.id === oid), 1); }
// (6) Create: Big and Pregnant greyed and refused on a child
{ puppet = defaultPuppet(); setSize('child', true); renderAll(); let bb = null; for (const t of CREATE_TABS) { crTab(t[0]); const box = [...$('crBody').querySelectorAll('.crsec')].find(b => b.dataset.sec && /bodytype/.test(b.dataset.sec)); if (box) { bb = box; break; } }
  const tiles = bb ? [...bb.querySelectorAll('button.tile')] : [], st = n => { const t = tiles.find(b => b.textContent.trim() === n); return t ? (t.disabled ? 'off' : 'on') : 'missing'; };
  ok('Create body type on a child: Regular ' + st('Regular') + ', Thin ' + st('Thin') + ', Big ' + st('Big') + ', Pregnant ' + st('Pregnant'), st('Regular') === 'on' && st('Thin') === 'on' && st('Big') === 'off' && st('Pregnant') === 'off');
  setBody('big'); ok('setBody(big) refused on a child', puppet.body === 'regular'); setBody('thin'); ok('setBody(thin) allowed on a child', puppet.body === 'thin');
  setSize('regular', true); setBody('big', true); ok('adults: big allowed', puppet.body === 'big'); renderAll();
  for (const t of CREATE_TABS) { crTab(t[0]); const box = [...$('crBody').querySelectorAll('.crsec')].find(b => b.dataset.sec && /bodytype/.test(b.dataset.sec)); if (box) { bb = box; break; } }
  ok('Create body type on an adult: no tile greyed', [...bb.querySelectorAll('button.tile')].every(b => !b.disabled)); }
for (const n of Object.keys(PRESETS)) { await applyPuppet(presetPuppet(n).d); ok('preset ' + n + ' loads (' + puppet.body + '/' + puppet.height + ')', puppet.name === n); }
return R.join('\n') + '\nerrors: ' + JSON.stringify(errs);
