const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'] }); const p = await b.newPage();
 p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file://' + SP + '/new_test.html'); await p.waitForTimeout(1500);
 const txt = fs.readFileSync(SP + '/croc/all/Roddy_bedroom.crocotile', 'utf8');
 console.log(await p.evaluate(async t => { setMode('animate'); await new Promise(r => setTimeout(r, 800)); const P = setParse(t);
   SC.scene.set = { id: anId(), name: 'Old Roddy bedroom', data: t, cams: [P.fileCam], cam: 'file', charH: 4.5, bright: 1, light: true, floorDy: 0, base: { x: 0, y: 0, w: 320 }, props: [{ id: 'a', prop: 'x', pos: [0, 0, 0], fromIns: 5 }], lifted: [5] };
   await setEnsure(); return [setOn(), SC.scene.set.data.slice(0, 15), setProps().length, SC.scene.set.lifted]; }, txt)); await b.close(); })();
