const out = [];
const pp = presetPuppet('Charles'); await applyPuppet(pp.d); puppet.rig2 = 0; renderAll(); await wait(30);
const PS = { rest: null, armsup: { armR_u: -165, armL_u: 165 }, knee: { legL_t: 55, legL_c: -80 } };
let last = null;
const CL = () => { for (const m of [shadeCache, cache, viewMemo, headMatchMemo, hatMaskCache, hatBaseCache, maskMemo, ruleCache, pixMemo, taperMemo, speckMemo, heightCache]) m.clear(); };
const H = (pn, v) => { CL(); const c = document.createElement('canvas'); c.width = 140; c.height = 170; const g = c.getContext('2d'); VIEW_FORCE = v; POSE.on = !!PS[pn]; POSE.angles = { ...(PS[pn] || {}) }; const hs = []; for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 140, 170); g.save(); g.translate(30, 30); drawPuppet(g); g.restore(); const d = g.getImageData(0, 30 + 20, 140, 12).data; let h = 0; for (let i = 0; i < d.length; i++) h = (h * 31 + d[i]) | 0; hs.push(h); } VIEW_FORCE = null; POSE.on = false; last = c; return hs.join(','); };
for (let r = 0; r < 4; r++) for (const pn in PS) for (const v of [0, 1, 3, 4]) { out.push(r + pn + v + ':' + H(pn, v)); if (r > 1) await wait(37); }
return out.join('\n');
