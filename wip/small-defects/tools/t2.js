// tank top with and without a jacket: which sleeve pieces today's body lays out, and what the new body wears
const out = {};
for (const jk of [1, 0]) for (const r of [0, 1]) { await HH.who(ARGS.who, { rig2: r }); if (!jk) { slotById('jacket').vis = false; renderAll(); await new Promise(q => setTimeout(q, 30)); }
  const o = HH.owners('q', null); out['jacket' + jk + '_rig2' + r] = o.names.filter(n => /sleeve|uarm|jkt|jacket/.test(n)).join(' ') + ' | us.link=' + slotById('usleeve').link + ' us.vis=' + slotById('usleeve').vis + ' tank=' + isTankTop(); }
return out;
