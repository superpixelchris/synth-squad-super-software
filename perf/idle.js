const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1500, height: 950 } });
 await p.goto('file:///tmp/claude-0/sp/new_test.html'); await p.waitForTimeout(6000);
 console.log(await p.evaluate(async () => { const why = {}; const d0 = draw; let n = 0; window.draw = function () { n++; const now = performance.now();
     const sig = [look, blinking, mouthState, mouthFrame, mouthReact, puppet.expression, POSE.on, POSE.anim, !!audio, preview && now < preview.until, PXE.on, sel, view.mode].join('|');
     const k = STAGE_DIRTY ? 'dirty' : POSE.anim ? 'anim' : audio ? 'audio' : (preview && now < preview.until + 50) ? 'preview' : swayBusy() ? 'sway' : (now / 1000 - LIVE_ATT.t0 < ATT_BLEND + 0.05) ? 'att' : sig !== lastStageSig ? 'sig' : (now - lastStageDraw > 1000) ? 'second' : crLiveOn() ? 'crlive' : '?';
     why[k] = (why[k] || 0) + 1; return d0.apply(this, arguments); };
   await new Promise(r => setTimeout(r, 4000)); return JSON.stringify({ n, why, anim: POSE.anim && POSE.anim.name, crlive: crLiveOn() }); }));
 await b.close(); })();
