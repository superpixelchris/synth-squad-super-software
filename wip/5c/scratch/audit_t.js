// children audit: 60 seeded random looks per size; a child stays a child, gets a child's build, draws without error in 4 views x 4 poses,
// and nothing drawn for an adult is on the body: every drawn piece is a head piece, a prop, or a piece made from the pack (img._r2)
const P = allPoses(), PO = { rest: null, walk: walkPose(0.3), up: P['Arms up'].pose.angles, sit: P['Sit'].pose.angles }; const res = { n: 0, bodies: {}, sizes: {}, foreign: {}, lowpx: 0, ids: {} };
const headIds = new Set(puppet.slots.filter(s => s.g === 'head').map(s => s.id));
for (const size of ['child', 'small']) for (let i = 0; i < 60; i++) { let seed = 977 + i * 7919; const R = Math.random; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  puppet = defaultPuppet(); setSize(size, true); try { randomizeLook(); } catch (e) { errs.push('rand ' + size + i + ' ' + e.message); } Math.random = R;
  res.bodies[puppet.body] = (res.bodies[puppet.body] || 0) + 1; res.sizes[pupSize() + '/' + puppet.rig2] = (res.sizes[pupSize() + '/' + puppet.rig2] || 0) + 1;
  try { cache.clear(); } catch (e) {} renderAll(); await wait(5);
  const lm = RIG2_PACK[rig2Body()].q.lm;
  for (const v of ['q', 'f', 'qb', 'b']) for (const pn in PO) { const c = document.createElement('canvas'); c.width = 140; c.height = 170; const g = c.getContext('2d'); POSE.on = !!PO[pn]; POSE.angles = { ...(PO[pn] || {}) }; VIEW_FORCE = VW[v];
    try { g.save(); g.translate(30, 30); drawPuppet(g); g.restore(); } catch (e) { errs.push(size + i + v + pn + ' ' + e.message); }
    for (const d of drawn) { res.ids[d.id] = (res.ids[d.id] || 0) + 1; if (!headIds.has(d.id) && d.id !== 'prop' && !(d.img && d.img._r2)) res.foreign[d.id] = (res.foreign[d.id] || 0) + 1; }
    if (pn === 'rest') { const D = g.getImageData(0, 30 + 118, 140, 22).data; for (let k = 3; k < D.length; k += 4) if (D[k]) res.lowpx++; }   // nothing below the floor row
    VIEW_FORCE = null; POSE.on = false; POSE.angles = {}; res.n++; } }
return JSON.stringify({ errs, res });
