// node rvt/ui2.js <html>: does loading Timi from the Character menu depend on what was loaded and edited before?
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 1000 } }); p.on('dialog', d => d.accept());
  await p.goto('file://' + path.resolve(process.argv[2])); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(2000);
  const pick = async n => { const v = await p.evaluate(n => [...$('charPick').options].find(o => o.textContent.includes(n)).value, n); await p.selectOption('#charPick', v); await p.waitForTimeout(400); };
  const sl = () => p.evaluate(() => ['usleeve', 'lsleeve', 'jacket'].map(id => { const s = slotById(id); return id + ':' + s.a + '/' + s.color + '/' + s.link + '/' + s.vis; }).join(' '));
  const steps = process.argv[3].split(',');
  for (const st of steps) { if (st.startsWith('pick:')) await pick(st.slice(5)); else if (st.startsWith('jk:')) await p.evaluate(n => { const j = slotById('jacket'); j.a = assetList('jacket').findIndex(a => a && a.n === n); j.vis = true; afterPick(j); renderAll(); commitHistory(); }, st.slice(3)); else if (st === 'code') await p.evaluate(async () => { const c = await lookCode(); await applyPuppet(defaultPuppet()); await applyLookCode(c); renderAll(); }); else if (st === 'save') await p.evaluate(() => { $('saveFile').click(); }); console.log(st, await sl()); }
  await b.close();
})();
