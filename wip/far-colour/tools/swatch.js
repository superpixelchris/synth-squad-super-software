// Far-side step of sample colours before (hard grey threshold) and now (the tint fades with the colour's strength), and a sweep of colour strength
// at fixed lightness and hue to show there is no jump. Run on the fixed build: HTML=file:///.../new_test.html node tests/browser/lg/run.js wip/far-colour/tools/swatch.js
const hx = n => n.toString(16).padStart(2, '0'), H = c => '#' + c.map(hx).join(''), R = a => a.map(x => Math.max(0, Math.min(255, Math.round(x))));
const far = (c, own) => { const [L] = rgbToOklch(c); return R(shadeCurve(H(c), own)(L * FAR_STEP)); };
const de = (a, b) => { const p = rgbToOklch(a), q = rgbToOklch(b); return Math.hypot(p[0] - q[0], p[1] * Math.cos(p[2]) - q[1] * Math.cos(q[2]), p[1] * Math.sin(p[2]) - q[1] * Math.sin(q[2])); };
const S = [['near-black', [[46,39,36],[29,25,22],[42,42,42],[20,20,24],[40,36,44],[36,42,38]]], ['near-white', [[250,249,244],[244,244,238],[255,255,255],[252,250,243],[231,229,220],[240,244,250]]],
  ['grey', [[128,128,128],[91,96,111],[157,166,174],[200,190,180],[70,60,50],[90,70,60]]], ['saturated', [[232,63,65],[49,127,255],[65,164,38],[247,208,19],[141,87,55],[145,105,231]]]];
const sw = S.map(([g, cs]) => [g, cs.map(c => { const [L, C, h] = rgbToOklch(c); return { c, C: +C.toFixed(4), before: far(c, false), now: far(c, true) }; })]);
const sweep = [];
for (const [L, hd] of [[0.28, 45], [0.28, 265], [0.6, 45], [0.6, 150], [0.95, 97], [0.95, 330]]) { let pb = null, pn = null, jb = 0, jn = 0; const row = [];
  for (let i = 0; i <= 80; i++) { const C = i * 0.0005, c0 = oklchToRgb(L, C, hd * Math.PI / 180);
    const B = far(R(c0), false), N = far(R(c0), true);
    if (pb) { jb = Math.max(jb, de(B, pb.B) - de(R(c0), pb.c)); jn = Math.max(jn, de(N, pn.N) - de(R(c0), pn.c)); } pb = { B, c: R(c0) }; pn = { N, c: R(c0) };
    if (i % 10 === 0) row.push(C.toFixed(3) + ': ' + R(c0).join(',') + ' -> before ' + B.join(',') + ' | now ' + N.join(',')); }
  sweep.push({ L, hue: hd, maxJumpBefore: +jb.toFixed(4), maxJumpNow: +jn.toFixed(4), row }); }
return { sw, sweep };
