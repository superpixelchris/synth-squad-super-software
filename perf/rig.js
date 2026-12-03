const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1500, height: 950 } }); p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file:///tmp/claude-0/sp/new_test.html'); await p.waitForTimeout(4500);
 console.log(await p.evaluate(async () => { POSE.on = true; POSE.angles = { armR_u: 30, legL_t: 10 }; STAGE_DIRTY = true; await new Promise(r => setTimeout(r, 300)); const s = puppet.slots.find(s => s.id === 'top'); setBody('big', true); STAGE_DIRTY = true; await new Promise(r => setTimeout(r, 400));
   const live = JSON.stringify(POSE.rig && POSE.rig.W); const keepOn = POSE.on; drawPuppet(bctx); const fresh = JSON.stringify(POSE.rig && POSE.rig.W);
   return JSON.stringify({ match: live === fresh, have: !!POSE.rig, crlive: crLiveOn() }); }));
 await b.close(); })();
