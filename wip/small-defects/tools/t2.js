// a tattoo under a made sleeve: how many tattoo pixels show, with a long sleeve, on today's body and the new one (seed 71's look, tank cut taken off)
const out = {};
for (const r of [0, 1]) { await HH.who(563249, { rig2: r }); const tp = slotById('top'); if (ARGS && ARGS.untank) { tp.mod = { ...tp.mod, shape: null }; renderAll(); await new Promise(q => setTimeout(q, 30)); }
  for (const v of ['q', 'f', 'qb', 'b']) { const o = HH.owners(v, null), ti = o.names.map((n, i) => n === 'tattoo' ? i : -1).filter(i => i >= 0); let n = 0; for (const x of o.own) if (ti.includes(x)) n++; out['rig2' + r + '_' + v] = n; } out['tank' + r] = isTankTop(); }
return out;
