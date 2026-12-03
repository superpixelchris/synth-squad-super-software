const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.click('#modeSeg button[data-m=scene]'); await p.waitForTimeout(800);
 const pr = p.evaluate(async () => { await bldNewEmptySet(); const L = await propLib(); const ch = L.props.find(q => /home_chair_painted/.test(q.name) && (q.presets || []).length); window.__ch = ch; propPresetDlg(ch, null, () => {}); return [ch.name, ch.presets.length]; });
 console.log(await pr); await p.waitForSelector('dialog.aw-ask[open]'); await p.waitForTimeout(1200);
 // change primary + a detail
 await p.evaluate(() => { const d = document.querySelector('dialog.aw-ask[open]'), ins = d.querySelectorAll('input[type=color]'); ins[0].value = '#22aa44'; ins[0].dispatchEvent(new Event('input')); ins[0].dispatchEvent(new Event('change')); const last = ins[ins.length - 1]; last.value = '#ff00ff'; last.dispatchEvent(new Event('input')); last.dispatchEvent(new Event('change')); });
 await p.waitForTimeout(1500); await p.screenshot({ path: 'preset_dlg.png' });
 await p.click('dialog.aw-ask[open] button:has-text("Save preset")'); await p.waitForTimeout(500);
 console.log(await p.evaluate(() => JSON.stringify(window.__ch.presets[window.__ch.presets.length - 1])));
 // place it with the preset and check the panel
 console.log(await p.evaluate(async () => { const ch = window.__ch, P = ch.presets[ch.presets.length - 1]; await setPlaceProp(ch, P); const it = setProps()[setProps().length - 1]; SET.propSel = it.id; anRenderSide(); await new Promise(r => setTimeout(r, 500));
   return [JSON.stringify(it.colors), [...document.querySelectorAll('#awSide select')].map(s => s.selectedOptions[0] && s.selectedOptions[0].textContent).join(' | ')]; }));
 await b.close(); })();
