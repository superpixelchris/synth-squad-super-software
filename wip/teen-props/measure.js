// Where the held prop sits against the hand, by program.
// Run from the repository root:  bash wip/teen-props/run.sh measure.js [build.html]
// For every body, size and view: the prop's corner minus the hand's corner (opaque pixels), at rest. The rule holds when that
// gap is the same on every size as on the Regular body of the same build and view.
window.toast = () => {}; blinking = false; if ($('autoBlink')) $('autoBlink').checked = false;
let last = null; const w = n => { const f = window[n]; window[n] = function () { const r = f.apply(this, arguments); last = r; return r; }; };
w('rig2Outline'); w('despeckle');
const box = it => { const P = itemPix(it); let x0 = 1e9, y0 = 1e9, x1 = -1, y1 = -1; for (let y = 0; y < P.h; y++) for (let x = 0; x < P.w; x++) if (P.d[(y * P.w + x) * 4 + 3] > 0) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } return [P.x0 + x0, P.y0 + y0, P.x0 + x1, P.y0 + y1]; };
const rows = [], PROPS = ['Mug', 'Phone', 'Briefcase', 'Keys'];
for (const rig of [1, 0]) for (const body of ['regular', 'thin', 'big', 'pregnant']) for (const size of ['regular', 'short', 'child', 'small']) {
  if (!rig && (size === 'child' || size === 'small')) continue; if ((size === 'child' || size === 'small') && (body === 'big' || body === 'pregnant')) continue;
  for (const pn of PROPS) {
    puppet = defaultPuppet(); puppet.rig2 = rig; setBody(body, true); puppet.height = size; if (size === 'child' || size === 'small') puppet.rig2 = 1;
    const s = slotById('prop'); s.vis = true; s.a = assetList('prop').findIndex(a => a && a.n === pn); if (s.a < 0) { rows.push('no prop ' + pn); continue; }
    renderAll(); await new Promise(q => setTimeout(q, 10));
    for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; POSE.on = false; last = null;
      drawPuppet(c.getContext('2d')); drawPuppet(c.getContext('2d')); VIEW_FORCE = null;
      const p = (last || []).find(it => it.slot.id === 'prop' && it.img && !it.lost), sd = p && /^hand/.test(p.socket) ? p.socket.slice(-1) : 'R';
      const hs = (last || []).filter(it => it.slot.id === 'hand' && it.img && !it.lost), h = hs.find(it => it.side === sd) || hs[0];
      if (!p || !h) { rows.push([rig, body, size, pn, k, 'missing', !!p, hs.length].join(' ')); continue; }
      const pb = box(p), hb = box(h);
      rows.push([rig ? 'new' : 'old', body, size, pn, k, p.socket, 'prop', pb.join(','), 'hand' + (h.side || '?'), hb.join(','), 'gap', pb[0] - hb[0], pb[1] - hb[1]].join(' ')); } } }
return rows.join('\n');
