const PVN = { q: 'q', f: 'front', qb: 'qback', b: 'back' }, out = { n: 0, bad: [], sample: null };
const MAP = { shoulder: 'arm%_u', elbow: 'arm%_f', wrist: 'arm%_h', hip: 'leg%_t', knee: 'leg%_c', ankle: 'leg%_f' };
for (const size of ['regular', 'short', 'child', 'small']) for (const body of ['regular', 'thin']) { LOOK({ top: 'Tee', low: ['trousers', {}], hair: 'Bob', shoe: 'Sneakers', size, body });
  for (const v of ['q', 'f', 'qb', 'b']) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = VW[v]; drawPuppet(c.getContext('2d')); 
    const piv = RIG2_PACK[rig2Body()][PVN[v]].piv; if (!out.sample) out.sample = Object.keys(piv);
    for (const [pn, pat] of Object.entries(MAP)) for (const s of 'LR') { const p = piv[pn + s]; if (!p) continue; const j = jointRest(pat.replace('%', s)); const jy = j[1]; out.n++;
      const jx = v === 'qb' ? null : j[0]; if ((jx !== null && Math.abs(jx - p[0]) > 0.01) || Math.abs(jy - p[1]) > 0.01) out.bad.push([size, body, v, pn + s, j, p]); }
    VIEW_FORCE = null; } }
return JSON.stringify(out);
