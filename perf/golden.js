// node golden.js <html> <outdir> : deterministic renders of characters and scenes, one PNG each (for pixel-identical checks)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const HTML = path.resolve(process.argv[2]); const OUT = process.argv[3]; fs.mkdirSync(OUT, { recursive: true });
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1500, height: 950 } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
 await p.goto('file://' + HTML); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(4000);
 const save = o => { for (const [k, u] of Object.entries(o)) fs.writeFileSync(path.join(OUT, k + '.png'), Buffer.from(u.split(',')[1], 'base64')); };
 // 1) characters on the Create stage
 save(await p.evaluate(async () => { let s = 1; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; const seed = v => { s = v >>> 0; };
   const out = {}, shot = k => { blinking = false; nextBlink = performance.now() + 1e9; const cv = document.createElement('canvas'); cv.width = 100; cv.height = 130; const g = cv.getContext('2d'); g.translate(10, 1); drawPuppet(g); out[k] = cv.toDataURL(); };
   for (const n of Object.keys(PRESETS)) { const r = presetPuppet(n), m = JSON.parse(JSON.stringify(r.d));
     for (const bd of ['regular', 'thin', 'big', 'pregnant']) { const d = JSON.parse(JSON.stringify(m)); d.body = bd; seed(7); await applyPuppet(d); shot(`c_${n}_${bd}`); }
     for (const v of m.versions || []) { seed(7); await applyPuppet(verResolve(m, v.id)); shot(`c_${n}_v_${v.name.replace(/\W+/g, '')}`); } }
   for (let i = 0; i < 60; i++) { seed(1000 + i); randomizeLook(); seed(5); shot(`r_${i}`); if (i % 10 === 0) { for (const bd of ['thin', 'big']) { setBody(bd, true); seed(5); shot(`r_${i}_${bd}`); } setBody('regular', true); } }
   return out; }));
 // 2) the Animate page: the cast in front and 3/4 views, then a scene with its set
 await p.click('#modeSeg button[data-m="animate"]'); await p.waitForTimeout(2500);
 save(await p.evaluate(async () => { const out = {}; const cv = document.createElement('canvas'); cv.width = 480; cv.height = 270; const g = cv.getContext('2d');
   for (const e of cast.filter(c => c && c.builtin)) { SC.scene.actors.length = 0; SC.scene.cams = []; await anAddActor(e.name, snapshotPuppet(e.puppet), true); const a = SC.scene.actors[0];
     for (const v of ['front', 'q']) { a.tracks.view = [{ t: 0, v }]; await anPrepare(a); anActorCanvas.clear(); g.clearRect(0, 0, 480, 270); anRenderFrame(g, 0, 480, 270, {}); out[`a_${e.name}_${v}`] = cv.toDataURL(); } }
   return out; }));
 const pk = fs.readFileSync('/tmp/claude-0/sp/ts/TESTset1.sspack').toString('base64'), sc = fs.readFileSync('/tmp/claude-0/sp/gl/u/Scene_1.scene', 'utf8');
 await p.evaluate(async ([pk, sc]) => { window.confirm = () => true; const bin = Uint8Array.from(atob(pk), c => c.charCodeAt(0)); await packImport(new File([bin], 'TESTset1.sspack'), true); await new Promise(r => setTimeout(r, 1500)); await anOpenFile(new File([sc], 'Scene_1.scene')); await new Promise(r => setTimeout(r, 6000)); }, [pk, sc]);
 for (const t of [0, 1.5, 3, 5, 8]) { save(await p.evaluate(async t => { const cv = document.createElement('canvas'); cv.width = 640; cv.height = 360; const g = cv.getContext('2d'); SC.t = t; anRenderFrame(g, t, 640, 360, {}); await new Promise(r => setTimeout(r, 400)); g.clearRect(0, 0, 640, 360); anRenderFrame(g, t, 640, 360, {}); return { ['s_' + String(t).replace('.', '_')]: cv.toDataURL() }; }, t)); }
 fs.writeFileSync(path.join(OUT, '_errors.txt'), errs.join('\n')); console.log('golden', fs.readdirSync(OUT).length - 1, 'images', errs.length, 'errors'); await b.close(); })();
