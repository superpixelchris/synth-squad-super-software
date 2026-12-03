// How dark is the outline of the adult original shoe drawings, against their main colour, as the tool tints them? Every shoe drawing x six colours.
// Outline = the commonest colour on the drawing's outer edge; main = the chosen colour. Brightness as rig2Tone measures it (Rec. 709).
window.toast = () => {}; blinking = false; const out = [], lum = c => 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
const R0 = rig2Items; let got = null; rig2Items = function (items, v) { got = items.filter(it => it.slot.id === 'shoe' && it.img && !it.lost && !it.ed); return R0(items, v); };
const COLS = ['#d8342c', '#3f7fe0', '#2f8f83', '#e8b03f', '#7a4fd0', '#6a4a36'], shoes = assetList('shoe');
for (let i = 0; i < shoes.length; i++) { if (!shoes[i] || isCharOnly('shoe', i)) continue;
  for (const hex of COLS) { puppet = defaultPuppet(); puppet.rig2 = 1; const s = slotById('shoe'); s.a = i; s.vis = true; s.tint = 'smart'; puppet.slots.forEach(q => { if (q.link === 'shoes') { q.color = hex; delete q.shadeMid; delete q.shadeDark; delete q.shadeHi; } }); renderAll();
    got = null; const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = 1; cache.clear(); drawPuppet(c.getContext('2d')); VIEW_FORCE = null; if (!got || !got.length) continue;
    const P = itemPix(got[0]), n = new Map(), op = (x, y) => x >= 0 && y >= 0 && x < P.w && y < P.h && P.d[(y * P.w + x) * 4 + 3] > 0;
    for (let y = 0; y < P.h; y++) for (let x = 0; x < P.w; x++) { if (!op(x, y) || (op(x - 1, y) && op(x + 1, y) && op(x, y - 1) && op(x, y + 1))) continue; const o = (y * P.w + x) * 4, k = P.d[o] + ',' + P.d[o + 1] + ',' + P.d[o + 2]; n.set(k, (n.get(k) || 0) + 1); }
    const edge = [...n].sort((a, b) => b[1] - a[1])[0][0].split(',').map(Number), m = hexToRgb(hex), S = shadesOf(hex);
    out.push({ shoe: shoes[i].n, hex, edge: '#' + edge.map(v => v.toString(16).padStart(2, '0')).join(''), drop: +(1 - lum(edge) / lum(m)).toFixed(3), darkIsEdge: S.dark.map(Math.round).join(',') === edge.join(',') }); } }
return { out, shadeDark: SETTINGS.shadeDark, shadePartial: SETTINGS.shadePartial };
