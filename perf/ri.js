const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1500, height: 950 } }); p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto('file:///tmp/claude-0/sp/new_test.html'); await p.waitForTimeout(4500);
 console.log(await p.evaluate(async () => { const key = () => restItems.filter(it => !it.lost && it.img).map(it => [it.slot.id, it.side, it.x, it.y, it.img.width, it.img.height].join(',')).join(';');
   const P0 = POSE.on; POSE.on = false; drawPuppet(bctx); const a = key(); POSE.on = true; drawPuppet(hctx, true); const b = key(); POSE.on = P0;
   const s = puppet.slots.find(s => s.id === 'hair'); s.a = (s.a + 3) % 20; await new Promise(r => setTimeout(r, 300)); const c = key(); drawPuppet(bctx); const d = key();
   const C = c.split(';'), D = d.split(';'); return JSON.stringify({ same: a === b, afterEditTickMatches: c === d, diff: C.filter(x => !D.includes(x)).concat(['--'], D.filter(x => !C.includes(x))), hairChangedVsA: a !== c, scale, crlive: crLiveOn() }); }));
 await b.close(); })();
