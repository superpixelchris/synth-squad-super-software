// Probe: random look 3 of ident.js (pregnant, today's body) from behind, drawn alone and after its own new-body drawing; with what it wears.
window.toast = () => {}; blinking = false; nextBlink = performance.now() + 1e9; { const ab = $('autoBlink'); if (ab) ab.checked = false; }
const imgs = {}, info = {};
let seed = 11; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const bodies = ['regular', 'thin', 'big', 'pregnant'];
for (let i = 0; i < 4; i++) { const b = bodies[i % 4]; puppet = defaultPuppet(); setBody(b, true); puppet.height = 'regular'; randomizeLook(); setBody(b, true); }
info.seed = seed; info.wear = puppet.slots.filter(s => s.vis !== false && s.a >= 0 && ['top', 'jacket', 'collar', 'usleeve', 'lsleeve', 'hips', 'skirt', 'neckwear', 'hair'].includes(s.id)).map(s => s.id + ':' + (assetList(s.cat || s.id)[s.a] || {}).n);
const shot = async (tag, v) => { renderAll(); await new Promise(q => setTimeout(q, 30)); const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v;
  for (let n = 0; n < 3; n++) { c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); } VIEW_FORCE = null; imgs[tag + '.png'] = c.toDataURL(); };
puppet.rig2 = 0; await shot('s0_b_first', 4); await shot('s1_q', 0); await shot('s2_b_after_q', 4); await shot('s3_f', 1); await shot('s4_b_after_f', 4); await shot('s5_qb', 3); await shot('s6_b_after_qb', 4);
return { imgs, info };
