// What the shoe-on-the-ankle rule measures (needs a build that logs window.__sy; a debugging aid, not part of the tool).
window.toast = () => {}; const out = {};
const shot = () => { window.__sy = {}; for (const v of [0, 1, 3, 4]) { VIEW_FORCE = v; const c = document.createElement('canvas'); c.width = 80; c.height = 128; drawPuppet(c.getContext('2d')); } VIEW_FORCE = null; return JSON.stringify(window.__sy); };
for (const b of ['regular', 'thin', 'big']) for (const o of ['shorts', 'skirt']) { puppet = defaultPuppet(); setBody(b, true); if (o === 'skirt') setLowerStyle('skirt', 0, true); else setLowerStyle('trousers', { ...TRS_DEFAULT, len: 'shorts' }, true); puppet.rig2 = 1; renderAll(); out[b + ' ' + o] = shot(); }
return out;
