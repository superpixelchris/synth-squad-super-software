// The socket marker (Workshop "show where props attach", Spine export) must be where the prop's grip is drawn:
// socket position minus the held prop's corner is the same number on every body, size and view.
window.toast = () => {}; blinking = false; if ($('autoBlink')) $('autoBlink').checked = false;
let last = null; const w = n => { const f = window[n]; window[n] = function () { const r = f.apply(this, arguments); last = r; return r; }; }; w('rig2Outline'); w('despeckle');
const seen = {}, rows = []; let n = 0;
for (const rig of [1, 0]) for (const body of ['regular', 'thin', 'big', 'pregnant']) for (const size of ['regular', 'short', 'child', 'small']) for (const sock of ['handR', 'handL']) {
  if ((size === 'child' || size === 'small') && (!rig || body === 'big' || body === 'pregnant')) continue;
  puppet = defaultPuppet(); puppet.rig2 = rig; setBody(body, true); puppet.height = size; const s = slotById('prop'); s.vis = true; s.a = 0; s.socket = sock; renderAll(); await new Promise(q => setTimeout(q, 10));
  for (const [v, k] of [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']]) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; last = null; drawPuppet(c.getContext('2d')); drawPuppet(c.getContext('2d')); VIEW_FORCE = null;
    const p = (last || []).find(it => it.slot.id === 'prop'), q = socketRest(sock), d = [q[0] - p.x, q[1] - p.y].join(','); n++; seen[d] = (seen[d] || 0) + 1;
    if (rig && size !== 'regular') rows.push([body, size, sock, k, 'socket', q.join(','), 'prop', p.x + ',' + p.y].join(' ')); } }
return JSON.stringify({ checked: n, 'socket minus prop corner (one value = all agree)': seen }) + '\n' + rows.filter((r, i) => i % 9 === 0).join('\n');
