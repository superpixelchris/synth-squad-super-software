// nothing drawn for an adult hangs off a child: with the head pieces and the prop hidden, every pixel of the figure at rest lies on the union of the
// child's own pack pieces for that view (grown by one pixel for the outline pass)
const res = { n: 0, bad: [], worn: {} }; const PVN = { q: 'q', f: 'front', qb: 'qback', b: 'back' };
const masks = {}; const maskOf = (bk, v) => masks[bk + v] || (masks[bk + v] = (() => { const V = RIG2_PACK[bk][PVN[v]], m = new Uint8Array(80 * 128), o = new Uint8Array(80 * 128);
  for (let p of Object.values(V.parts)) { if (typeof p === 'string') p = V.parts[p.slice(1)]; if (!p || !p[3]) continue; p[3].forEach((r, j) => { for (let i = 0; i < r.length; i++) if (r[i] !== '0') { const X = p[0] + i, Y = p[1] + j; if (X >= 0 && X < 80 && Y >= 0 && Y < 128) m[Y * 80 + X] = 1; } }); }
  for (let y = 0; y < 128; y++) for (let x = 0; x < 80; x++) { let a = 0; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const X = x + dx, Y = y + dy; if (X >= 0 && X < 80 && Y >= 0 && Y < 128 && m[Y * 80 + X]) a = 1; } o[y * 80 + x] = a; } return o; })());
for (const size of ['child', 'small']) for (let i = 0; i < 60; i++) { let seed = 977 + i * 7919; const R = Math.random; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  puppet = defaultPuppet(); setSize(size, true); try { randomizeLook(); } catch (e) { errs.push('rand'); } Math.random = R;
  if (i % 3 === 0) for (const id of ['jacket', 'cape', 'neckwear', 'badge', 'mantle', 'tattoo']) { const s = slotById(id); if (s) { s.a = Math.max(0, s.a); s.vis = true; } }   // (and force the adult-only drawings on for a third of them)
  for (const s of puppet.slots) { if (s.vis !== false && s.a >= 0 && s.g !== 'head') res.worn[s.id] = (res.worn[s.id] || 0) + 1; if (s.g === 'head' || s.id === 'prop') s.vis = false; }
  try { cache.clear(); } catch (e) {} renderAll(); await wait(5);
  for (const v of ['q', 'f', 'qb', 'b']) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = VW[v]; try { for (let k = 0; k < 2; k++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(size + i + v + ' ' + e.message); } VIEW_FORCE = null;
    const D = g.getImageData(0, 0, 80, 128).data, M = maskOf(rig2Body(), v); let n = 0, y0 = 999, y1 = -1; for (let k = 0; k < 80 * 128; k++) if (D[k * 4 + 3] && !M[k] && !(v === "qb" && M[k - (k % 80) + 79 - (k % 80)]) && !(v === "qb" && M[k - (k % 80) + 80 - (k % 80)])) { n++; const y = (k / 80) | 0; y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
    res.n++; if (n) res.bad.push([size, i, v, n, y0, y1]); } }
return JSON.stringify({ errs, res });
