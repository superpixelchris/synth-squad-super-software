window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const OUT = '/tmp/claude-0/-home-claude/23f4d53e-8966-5e7a-aae1-4b221a3000ba/scratchpad/c5/r', imgs = {}, errs = [], info = [];
const re = window.reportError; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message) + (e && e.stack ? e.stack.split('\n')[1] : '')); };
const VIEWS = [[0, 'q'], [1, 'f'], [3, 'qb'], [4, 'b']], NM = { q: 'q', f: 'front', qb: 'qback', b: 'back' };
for (const size of ['child', 'small']) for (const body of ['regular', 'thin']) {
  puppet = defaultPuppet(); setBody(body, true); setSize(size, true); renderAll(); await new Promise(q => setTimeout(q, 30));
  for (const [v, k] of VIEWS) { const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; for (let i = 0; i < 2; i++) { c.getContext('2d').clearRect(0, 0, 80, 128); drawPuppet(c.getContext('2d')); }
    // joints against the pack's pivots (drawn twice, so RIG2_DX is this view's)
    const P = RIG2_PACK[rig2Body()][NM[k]], bad = [];
    for (const [b, n] of [['arm_u', 'shoulder'], ['arm_f', 'elbow'], ['leg_t', 'hip'], ['leg_c', 'knee'], ['leg_f', 'ankle']]) for (const sd of ['L', 'R']) { const j = jointRest(b.replace('_', sd + '_')), want = P.piv[n + sd]; if (Math.abs(j[0] - want[0]) > 0.01 || Math.abs(j[1] - want[1]) > 0.01) bad.push(b + sd + ' ' + j + ' want ' + want); }
    info.push(size + ' ' + body + ' ' + k + ' joints ' + (bad.length ? bad.join('; ') : 'ok') + ' head ' + jointRest('head') + ' torso ' + jointRest('torso') + ' root ' + jointRest('root'));
    VIEW_FORCE = null; imgs[OUT + '/k1_' + size + '_' + body + '_' + k + '.png'] = c.toDataURL(); } }
return { imgs, errs, info };
