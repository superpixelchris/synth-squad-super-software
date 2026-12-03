const o = []; const st = () => pupSize() + '|h=' + puppet.height + '|b=' + puppet.body + '|rig2=' + (puppet.rig2 ? 1 : 0) + '|' + (rig2On() ? rig2Body() : 'today');
const seg = () => [...($('bodySeg') || $('bodySegWs')).querySelectorAll('button')].map(b => b.textContent + (b.className === 'on' ? '*' : '') + (b.disabled ? '(off)' : '')).join(' ');
puppet = defaultPuppet(); puppet.rig2 = 0; renderAll(); o.push('start ' + st()); o.push(seg());
const click = t => { const b = [...($('bodySeg') || $('bodySegWs')).querySelectorAll('button')].find(b => b.textContent.replace(/^[↥↧] /, '') === t); b.click(); return t + ' -> ' + st(); };
o.push(click('Teen')); o.push(click('Short')); o.push(click('Big')); o.push(click('Child')); o.push(seg()); o.push(click('Thin')); o.push(click('Small child')); o.push(click('Pregnant') + ' (disabled button)');
$('body2Btn').click(); o.push('new body off -> ' + st()); $('body2Btn').click(); o.push('new body on -> ' + st());
o.push(click('Child')); o.push(click('Teen')); o.push(click('Child')); o.push(click('Regular'));
// save / load, look code, cast presets
setSize('small', true); const saved = JSON.parse(JSON.stringify(puppetForSave(puppet))); puppet = defaultPuppet(); await applyPuppet(saved); o.push('saved small child loads as ' + st());
const code = await lookCode(); puppet = defaultPuppet(); await applyPuppet(await lookFromCode(code)); o.push('look code -> ' + st());
saved.rig2 = 0; puppet = defaultPuppet(); await applyPuppet(saved); o.push('a child saved with new body off loads as ' + st());
for (const n of Object.keys(PRESETS)) { try { const pp = presetPuppet(n); await applyPuppet(pp.d); renderAll(); o.push('preset ' + n + ' ' + st()); for (const z of ['child', 'small']) { setSize(z, true); renderAll(); for (const v of ['q', 'f', 'qb', 'b']) SHOT('x', v); } } catch (e) { errs.push(n + ' ' + e.message); } }
delete imgs[OUT + '/x.png'];
// random on a child, a teen, an adult
puppet = defaultPuppet(); setSize('child', true); const bs = {}; for (let i = 0; i < 40; i++) { randomizeLook(); bs[st()] = (bs[st()] || 0) + 1; } o.push('40 random looks on a child: ' + JSON.stringify(bs));
puppet = defaultPuppet(); const as = {}; for (let i = 0; i < 40; i++) { randomizeLook(); as[pupSize() + '/rig2=' + (puppet.rig2 ? 1 : 0)] = (as[pupSize() + '/rig2=' + (puppet.rig2 ? 1 : 0)] || 0) + 1; } o.push('40 random looks on a regular adult, today\'s body: ' + JSON.stringify(as));
return o.join('\n') + '\nerrs ' + JSON.stringify(errs);
