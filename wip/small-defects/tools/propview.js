// pictures of the props the seam rule adds a pixel beside (ARGS.list: [who, size, prop, view]): pv_<who>_<size>_<prop>_<view>.png
const imgs = {};
for (const [who, size, pn, v] of ARGS.list) { const pp = presetPuppet(who); await applyPuppet(pp.d); puppet.rig2 = 1; setSize(size, true); const s = slotById('prop'); s.vis = true; s.a = assetList('prop').findIndex(a => a && a.n === pn); delete s.socket;
  renderAll(); await new Promise(q => setTimeout(q, 15)); imgs['pv_' + [who, size, pn.replace(' ', ''), v].join('_') + '.png'] = HH.png(v, null); }
return { imgs };
