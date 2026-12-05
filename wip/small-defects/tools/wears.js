// what each of the 200 random looks wears that this job touches: tattoo shown, tank-cut top, jacket, shoe, trousers. Prints one JSON object by seed number.
const out = {}, nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : null; };
for (let s = 0; s < 200; s++) { await HH.who(1000 + s * 7919, { rig2: 1, body: ['regular', 'thin', 'big', 'pregnant'][s % 4], height: s % 5 === 4 ? 'short' : 'regular' });
  const tp = slotById('top'), h = slotById('hips');
  out[s] = { tat: [nm('tattoo'), nm('tattoo2')].filter(Boolean).join('+') || null, tank: !!(tp && tp.mod && tp.mod.shape === 'tankcut'), jacket: nm('jacket'), shoe: nm('shoe'), skirt: nm('skirt'), trs: h && h.vis !== false ? ((h.tmod || {}).len || 'full') : null, body: puppet.body, height: puppet.height }; }
return JSON.stringify(out);
