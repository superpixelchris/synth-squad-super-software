// seed 29: every call of the hole-closing step while the look is set up and drawn from behind: view, what it adds, and the hair's left edge going in
const keep = rig2Close, log = [];
const left = L => { const h = L.find(it => it.slot.id === 'hair' && it.img && !it.lost); if (!h) return null; const P = itemPix(h); let a = 1e9; for (let y = 0; y < P.h; y++) for (let x = 0; x < P.w; x++) if (P.d[(y * P.w + x) * 4 + 3] > 127) a = Math.min(a, P.x0 + x); return a; };
window.rig2Close = (o, n, v) => { const r = ARGS.mode === 'off' ? n : keep(o, n, v); log.push(v + ' hairLeft ' + left(o) + ' fills ' + r.filter(it => it.r2fill).map(it => it.slot.id + (it.side || '') + '@' + it.x + ',' + it.y + ' ' + it.img.width + 'x' + it.img.height).join(' ')); return r; };
await HH.who(230651, { rig2: 1, body: 'thin', height: 'short' }); log.push('--- set up'); HH.draw('b', null);
window.rig2Close = keep;
return log.join('\n');
