const SP = require('path').resolve(__dirname, '.');
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 950 } }); const errs = [];
 p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
 await p.goto('file://' + SP + '/new_test.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 await p.evaluate(() => { window.__t = []; const o = window.toast; window.toast = (m, e) => { window.__t.push(m); return o(m, e); }; setMode('animate'); });
 await p.waitForTimeout(1000); await p.screenshot({ path: 'd_0_empty.png' });
 const wav = fs.readFileSync('dlg.wav').toString('base64');
 const r1 = await p.evaluate(async (d) => { const bin = Uint8Array.from(atob(d), c => c.charCodeAt(0)), f = new File([bin], 'dialogue.wav', { type: 'audio/wav' });
   const fr = cast.find(e => e.name === 'Frank'), ti = cast.find(e => e.name === 'Timi');
   await anQuickDialogue({ name: 'Test', cast: [{ name: 'Frank', snap: snapshotPuppet(fr.puppet) }, { name: 'Timi', snap: snapshotPuppet(ti.puppet) }], mode: 'one', files: [f],
     script: 'TIMI: (happy) Hello there, how are you doing today?\nFRANK: Not bad at all, thanks.\nTIMI: (surprised) Really? I heard otherwise!\nFRANK: (angry) Who told you that?', act: true, cams: true });
   const c = SC.scene.audio[0];
   return { voices: c.voices.map(v => v.id + '>' + anName(anActor(v.actor))), turns: c.turns.map(t => t.v.join() + ':' + (t.text || '').slice(0, 15) + ':' + (t.emo || '')), cams: anCams().map(c => c.name), cuts: anCuts().map(k => k.t + ' ' + anCamById(k.cam).name),
     actors: SC.scene.actors.map(a => ({ n: a.name, x: a.x, flip: a.flip, look: a.lookAt, mouth: a.tracks.mouth.length, expr: (a.tracks.expr || []).map(k => k.t + k.v).join(' ') })), lines: anLines().length, toasts: window.__t.slice(-3) }; }, wav);
 console.log(JSON.stringify(r1, null, 1));
 await p.waitForTimeout(800); await p.screenshot({ path: 'd_1_scene.png' });
 // framing: look through each camera at a speaking moment
 const shots = await p.evaluate(() => { const out = {}; const cv = document.createElement('canvas'); cv.width = 960; cv.height = 540; const g = cv.getContext('2d');
   for (const c of anCams()) { SC.renderCam = c.id; anRenderFrame(g, 1.2, 960, 540); out[c.name] = cv.toDataURL(); } SC.renderCam = 'cut'; SC.renderSubs = true; anRenderFrame(g, 1.2, 960, 540); out.subs = cv.toDataURL(); SC.renderSubs = false; SC.renderCam = null; return out; });
 for (const [k, u] of Object.entries(shots)) fs.writeFileSync(`d_cam_${k.replace(/[^a-z]/gi, '_')}.png`, Buffer.from(u.split(',')[1], 'base64'));
 const chk = await p.evaluate(() => anCheckScene().map(x => x.msg)); console.log('check:', chk);
 // prompter on stage
 await p.evaluate(() => { view.prompter = true; anSeek(3.0); anRenderAll(); }); await p.waitForTimeout(400); await p.screenshot({ path: 'd_2_prompt.png' });
 // animatic: no recording
 const r2 = await p.evaluate(async () => { const fr = cast.find(e => e.name === 'Frank'), la = cast.find(e => e.name === 'Lauren');
   await anQuickDialogue({ name: 'Animatic', cast: [{ name: 'Frank', snap: snapshotPuppet(fr.puppet) }, { name: 'Lauren', snap: snapshotPuppet(la.puppet) }], mode: 'none', files: [], script: 'LAUREN: Did you lock the lab?\nFRANK: (thinking) I think so. Maybe.\nLAUREN: (angry) Frank!', act: true, cams: true });
   return { audio: SC.scene.audio.map(c => [c.name, c.start, c.dur && c.dur.toFixed(2), c.gain, c.placeholder]), mouths: SC.scene.actors.map(a => a.tracks.mouth.length), spans: anSpeechSpans().length, cuts: anCuts().length, toast: window.__t.slice(-1) }; });
 console.log(JSON.stringify(r2));
 // a recording replaces the typed-out timing for that character
 const r3 = await p.evaluate(async (d) => { const bin = Uint8Array.from(atob(d), c => c.charCodeAt(0)), f = new File([bin], 'frank_line.wav', { type: 'audio/wav' });
   await anAddAudioFiles([f]); return SC.scene.audio.map(c => [c.name, c.placeholder || false, (c.text || '').slice(0, 20), c.speaker && anName(anActor(c.speaker))]); }, wav);
 console.log(JSON.stringify(r3));
 // templates
 const r4 = await p.evaluate(async () => { window.prompt = () => 'Lab set'; await anSaveTemplate(); const T = await anGet('sceneTemplates'); window.anReplaceOk = async () => true;
   await anDuplicateSetup(); return { T: T.map(t => t.name), name: SC.scene.name, actors: SC.scene.actors.length, audio: SC.scene.audio.length, cams: anCams().length }; });
 console.log(JSON.stringify(r4));
 // ask dialog when adding audio with 2 characters
 const askP = p.evaluate(async (d) => { const bin = Uint8Array.from(atob(d), c => c.charCodeAt(0)), f = new File([bin], 'take.wav', { type: 'audio/wav' }); await anAddAudioFiles([f]); return SC.scene.audio.map(c => [c.name, c.speaker && anName(anActor(c.speaker))]); }, wav);
 await p.waitForTimeout(800); await p.screenshot({ path: 'd_3_ask.png' });
 await p.click('dialog.aw-ask button:has-text("Lauren")'); console.log(JSON.stringify(await askP));
 await p.evaluate(() => { SC.sideTab = 'scene'; anRenderSide(); }); await p.screenshot({ path: 'd_4_side.png' });
 await p.evaluate(() => anOpenQuickDialogue()); await p.waitForTimeout(500); await p.screenshot({ path: 'd_5_qd.png' });
 console.log('errs', errs.slice(0, 8)); await b.close(); })();
