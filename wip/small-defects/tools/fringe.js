// Skin fringe at a posed shoe. For each look, view and pose: draw the figure whole, and again without the body's own leg pieces (foot, calves, thighs).
// A: pixels the shoe covers (shoe drawn alone has alpha there) whose colour changes when the leg is left out: leg seen through the shoe's soft edge.
// B: pixels with no shoe, touching the shoe, that are only there because of the leg, and lie below the shoe's own middle row (beside or under the sole).
const POSES = { knee: { legL_t: -70, legL_c: 80 }, kneeR: { legR_t: 70, legR_c: -80 }, walk: { armL_u: 25, armR_u: -25, legL_t: -25, legL_c: 20, legR_t: 25, legR_c: 10 }, bend: { legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30 }, toes: { legL_f: 30, legR_f: -30 } };
const out = {}; let TA = 0, TB = 0; const W = HH.W, H = HH.H, px = c => c.getContext('2d').getImageData(0, 0, W, H).data;
for (const who of ARGS.who) { await HH.who(who, { rig2: 1 }); for (const v of ['q', 'f', 'qb', 'b']) for (const [pn, pose] of Object.entries(POSES)) {
  const full = px(HH.draw(v, pose)), noleg = px(HH.draw(v, pose, it => !/^(foot|calves|thighs)[LR]$/.test(it.rig2 || ''))), shoe = px(HH.draw(v, pose, it => /^sho:/.test(it.rig2 || '')));
  let ys = 0, n = 0; for (let k = 0; k < W * H; k++) if (shoe[k * 4 + 3] > 0) { ys += (k / W) | 0; n++; } const mid = n ? ys / n : 0; let A = 0, B = 0;
  for (let k = 0; k < W * H; k++) { const o = k * 4, diff = Math.abs(full[o] - noleg[o]) + Math.abs(full[o + 1] - noleg[o + 1]) + Math.abs(full[o + 2] - noleg[o + 2]) + Math.abs(full[o + 3] - noleg[o + 3]) > 12; if (!diff) continue;
    if (shoe[o + 3] > 0) A++; else if (((k / W) | 0) > mid && [1, -1, W, -W].some(d => shoe[(k + d) * 4 + 3] > 0)) B++; }
  if (A || B) out[who + '_' + v + '_' + pn] = [A, B]; TA += A; TB += B; } }
return { TA, TB, out };
