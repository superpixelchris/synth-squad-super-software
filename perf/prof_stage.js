const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }); const ctx = await b.newContext({ viewport: { width: 1500, height: 950 } }); const p = await ctx.newPage();
 await p.goto('file://' + require('path').resolve(process.argv[2])); await p.waitForTimeout(4000);
 await p.click('#modeSeg button[data-m="animate"]'); await p.waitForTimeout(2500);
 const pk = fs.readFileSync('/tmp/claude-0/sp/ts/TESTset1.sspack').toString('base64'), sc = fs.readFileSync('/tmp/claude-0/sp/gl/u/Scene_1.scene', 'utf8');
 await p.evaluate(async ([pk, sc]) => { window.confirm = () => true; const bin = Uint8Array.from(atob(pk), c => c.charCodeAt(0)); await packImport(new File([bin], 'TESTset1.sspack'), true); await new Promise(r => setTimeout(r, 1500)); await anOpenFile(new File([sc], 'Scene_1.scene')); await new Promise(r => setTimeout(r, 6000)); }, [pk, sc]);
 const cdp = await ctx.newCDPSession(p); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 200 }); await cdp.send('Profiler.start');
 const info = await p.evaluate(() => { const t = performance.now(); for (let i = 0; i < 15; i++) { SC.t = 1 + i / 24; SC.forceDraw = true; anDrawStage(); } const c = $('awStage'); return [(performance.now() - t) / 15, c.width, c.height, typeof SET.gl, SET.glc && [SET.glc.width, SET.glc.height]]; });
 const { profile } = await cdp.send('Profiler.stop'); fs.writeFileSync('/tmp/claude-0/sp/perf/stage.cpuprofile', JSON.stringify(profile)); console.log(JSON.stringify(info)); await b.close(); })();
