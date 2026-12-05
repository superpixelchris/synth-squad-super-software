// ARGS: {list:[{tag, who, o, view, pose}], own:bool, meta:name}: one picture each (and its owner map when own); meta: what each character wears
const imgs = {}, json = {}, meta = {}; let last = '';
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : null; };
for (const A of ARGS.list) { const k = JSON.stringify([A.who, A.o]); if (k !== last) { await HH.who(A.who, A.o); last = k; const h = slotById('hips');
    meta[k] = { body: puppet.body, height: puppet.height, top: nm('top'), jacket: nm('jacket'), skirt: nm('skirt'), shoe: nm('shoe'), hips: nm('hips'), tmod: h && h.tmod, neckwear: nm('neckwear'), hair: nm('hair'), smod: (slotById('usleeve') || {}).smod }; }
  imgs[A.tag + '.png'] = HH.png(A.view, A.pose || null);
  if (ARGS.own) { const o = HH.owners(A.view, A.pose || null); imgs[A.tag + '_own.png'] = o.png; json[A.tag + '_own.json'] = o.names; } }
if (ARGS.meta) json[ARGS.meta] = meta;
return { imgs, json, n: ARGS.list.length };
