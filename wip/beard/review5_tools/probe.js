const L = c => assetList(c).map(a => a && a.n);
const r = {}; for (const id of ['skirt', 'trousers', 'collar', 'mantle', 'cape', 'top', 'shoe']) { const s = slotById(id); r[id] = s ? { cat: s.cat, list: L(s.cat || id) } : null; }
r.SIZES = SIZES; r.builds = SIZES.map(z => [z[0], sizeBuilds(z[0])]); r.BODY_TYPES = BODY_TYPES; r.DRAWN = DRAWN_SIZES;
r.wardrobe = puppet.wardrobe;
return { info: [JSON.stringify(r)] };
