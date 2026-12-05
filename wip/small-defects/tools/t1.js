await HH.who(ARGS.who, ARGS.o || { rig2: 1 });
const o = HH.owners(ARGS.view || 'q', null); const us = slotById('usleeve'), ls = slotById('lsleeve'), jk = slotById('jacket'), tp = slotById('top');
const S = s => s && { vis: s.vis, a: s.a, cat: s.cat, n: (assetList(s.cat)[s.a] || {}).n, color: s.color, tint: s.tint, link: s.link, smod: s.smod, mod: s.mod, cs: !!customShades(s) };
return { names: o.names.join(' '), us: S(us), ls: S(ls), jk: S(jk), tp: S(tp), size: puppet.size, body: puppet.body, h: puppet.height };
