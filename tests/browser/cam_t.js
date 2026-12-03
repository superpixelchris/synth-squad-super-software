const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const txt = fs.readFileSync(SP + '/croc/roxeno.crocotile', 'utf8');
 // a dialogue scene with cameras on the cut, in a set; then the page reopens on the Scene tab
 await p.evaluate(async t => { setMode('animate'); await new Promise(r => setTimeout(r, 800)); const fr = cast.find(e => e.name === 'Frank'); await anAddActor('Frank', snapshotPuppet(fr.puppet), true); await setLoadFile(new File([t], 'The Roxeno.crocotile')); anStandardCams(true); SC.camFree = false; anCommit(); await new Promise(r => setTimeout(r, 1500)); setMode('scene'); }, txt);
 await p.waitForTimeout(1000); await p.reload(); await p.waitForTimeout(5000);
 const [L, T, W, H] = await p.evaluate(() => { const c = $('awStage').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; });
 const before = await p.evaluate(() => [view.animSub, setOn(), SC.camFree, JSON.stringify(anView()), JSON.stringify(setEcam())]); console.log('before', before);
 await p.screenshot({ path: 'c1.png', clip: { x: L, y: T, width: W, height: H } });
 await p.mouse.move(L + W / 2, T + H / 2); await p.mouse.down({ button: 'right' }); await p.mouse.move(L + W / 2 + 200, T + H / 2, { steps: 8 }); await p.mouse.up({ button: 'right' });
 await p.keyboard.down('Alt'); await p.mouse.move(L + W / 2, T + H / 2); await p.mouse.down(); await p.mouse.move(L + W / 2 + 100, T + H / 2 + 30, { steps: 8 }); await p.mouse.up(); await p.keyboard.up('Alt');
 for (let i = 0; i < 3; i++) { await p.mouse.wheel(0, -100); await p.waitForTimeout(50); }
 await p.waitForTimeout(1500); console.log('after', await p.evaluate(() => JSON.stringify(setEcam())), await p.evaluate(() => [SET.propSel, (SC.scene.set.lifted || []).length]));
 await p.screenshot({ path: 'c2.png', clip: { x: L, y: T, width: W, height: H } }); await b.close(); })();
