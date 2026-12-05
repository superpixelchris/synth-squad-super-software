const imgs = {}, json = {}; const CAST = ['Roddy', 'Timi', 'Sophia', 'Frank', 'Charles', 'Lauren', 'Darrick'];
for (const n of CAST) for (const r of [0, 1]) { await HH.cast(n, { rig2: r }); for (const v of ['q', 'f', 'qb', 'b']) { imgs[`rest_${n}_${r}_${v}.png`] = HH.png(v); if (r) { const o = HH.owners(v); imgs[`rest_${n}_${r}_${v}_own.png`] = o.png; json[`rest_${n}_${r}_${v}_own.json`] = o.names; } } }
return { imgs, json };
