// Sophia with each wrap (scarf, muffler, bandana) on both bodies, four views at rest: pictures sc_<piece>_<body>_<view>.png
const imgs = {};
for (const nw of ['Scarf', 'Muffler', 'Bandana']) for (const r of [0, 1]) { await HH.cast('Sophia', { rig2: r }); const s = slotById('neckwear'); s.vis = true; s.a = assetList(s.cat).findIndex(a => a && a.n === nw); renderAll(); await new Promise(q => setTimeout(q, 30));
  for (const v of ['q', 'f', 'qb', 'b']) imgs['sc_' + nw + '_' + r + '_' + v + '.png'] = HH.png(v); }
return { imgs };
