// A mug in the hand, every plain body and size, four views, new body: the pixels of background inside the mug's own picture box that are shut in
// (its handle's hole). Prints the count per case; pictures mug_<body>_<size>_<view>.png. Run on two builds and compare.
const imgs = {}, out = {};
for (const body of ['regular', 'thin', 'big', 'pregnant']) for (const size of ['regular', 'short', 'teen', 'child', 'small']) {
  puppet = defaultPuppet(); puppet.rig2 = 1; setBody(body, true); setSize(size, true); const s = slotById('prop'); s.vis = true; s.a = assetList('prop').findIndex(a => a && a.n === 'Mug'); renderAll(); await new Promise(q => setTimeout(q, 15));
  for (const v of ['q', 'f', 'qb', 'b']) { const c = HH.draw(v, null), W = HH.W, H = HH.H, d = c.getContext('2d').getImageData(0, 0, W, H).data, on = p => d[p * 4 + 3] > 127; let n = 0;
    for (let y = 1; y < H - 2; y++) for (let x = 1; x < W - 2; x++) { const p = y * W + x; if (on(p)) continue; const shut = (a, skip) => [1, -1, W, -W].every(k => a + k === skip || on(a + k)); if (shut(p, -1)) n++; else for (const k of [1, W, -1, -W]) if (!on(p + k) && shut(p, p + k) && shut(p + k, p)) { n++; break; } }
    out[body + '_' + size + '_' + v] = n; imgs['mug_' + body + '_' + size + '_' + v + '.png'] = c.toDataURL(); } }
return { imgs, json: { 'mug.json': out } };
