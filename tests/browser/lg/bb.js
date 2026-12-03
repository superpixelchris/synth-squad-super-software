const out = []; const b = document.getElementById('body2Btn');
for (const name of ['Workshop', 'Moves', 'Set', 'Animate', 'Perform', 'Render', 'Create']) { const t = [...document.querySelectorAll('button')].find(e => (e.textContent || '').replace(/[^A-Za-z]/g, '') === name); if (!t) { out.push(name + ': tab not found'); continue; }
  t.click(); await new Promise(q => setTimeout(q, 150)); out.push(name + ' | ' + document.body.className.split(' ').filter(c => c.startsWith('mode-')).join() + ' | New body button visible: ' + (b.getClientRects().length > 0)); }
return out;
