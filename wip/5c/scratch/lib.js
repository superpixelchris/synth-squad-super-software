window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const OUT = '/tmp/claude-0/-home-claude/23f4d53e-8966-5e7a-aae1-4b221a3000ba/scratchpad/c5/r', imgs = {}, errs = [], info = [];
window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message) + (e && e.stack ? e.stack.split('\n')[1] : '')); };
const VW = { q: 0, f: 1, qb: 3, b: 4 };
const col = (link, c) => puppet.slots.forEach(s => { if (s.link === link) { s.color = c; delete s.shadeMid; delete s.shadeDark; delete s.shadeHi; } });
const idx = (cat, n) => typeof n === 'number' ? n : assetList(cat).findIndex(a => a && a.n === n);
// spec: { top, tc, slv:{len,fit,end,print}, low:['trousers',{..}] | ['skirt','Mini'] | ['dress','knee'], lc, shoe, sc, hair, hc, skin, off:[ids], on:{id:name} }
function LOOK(sp) {
  puppet = defaultPuppet();
  for (const s of puppet.slots) if (['hat', 'glasses', 'mustache', 'beard', 'feature', 'neckwear', 'scar', 'tattoo', 'tattoo2', 'earring', 'nosering'].includes(s.id)) s.a = -1;
  const t = slotById('top'); t.a = idx('top', sp.top ?? 'Tee'); if (sp.mod) t.mod = sp.mod;
  if (sp.low) { const [k, a] = sp.low; if (k === 'skirt') setLowerStyle('skirt', idx('skirt', a), true); else if (k === 'dress') { setLowerStyle('skirt', idx('skirt', a), true); } else setLowerStyle(k, { ...TRS_DEFAULT, ...a }, true); }
  slvApply(slotById('usleeve'), slotById('lsleeve'), { ...SLV_DEFAULT, ...(sp.slv || {}) });
  if (sp.tc) col('top', sp.tc); if (sp.lc) col('pants', sp.lc);
  if (sp.shoe !== undefined) { const s = slotById('shoe'); s.a = sp.shoe === null ? -1 : idx('shoe', sp.shoe); } if (sp.sc) { col('shoes', sp.sc); slotById('shoe').tint = 'smart'; }
  if (sp.hair !== undefined) { const h = slotById('hair'), hb = slotById('hairback'); h.a = idx('hair', sp.hair); const own = assetList(hb.cat).findIndex(a => a && a.n === sp.hair); if (own >= 0) hb.a = own; if (sp.nohb) hb.a = -1; }
  if (sp.hc) col('hair', sp.hc);
  for (const [id, n] of Object.entries(sp.on || {})) { const s = slotById(id); s.a = idx(s.cat, n); s.vis = true; }
  setBody(sp.body || 'regular', true); if (typeof setSize === 'function') setSize(sp.size || 'regular', true); else puppet.height = sp.size || 'regular'; if (sp.rig2 !== undefined) puppet.rig2 = sp.rig2; else puppet.rig2 = 1;
  try { cache.clear(); } catch (e) {} renderAll();
}
function SHOT(name, v, pose, W = 80, H = 128, ox = 0, oy = 0) { const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'); POSE.on = !!pose; POSE.angles = pose ? { ...pose } : {}; VIEW_FORCE = VW[v];
  try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, W, H); g.save(); g.translate(ox, oy); drawPuppet(g); g.restore(); } } catch (e) { errs.push(name + ' ' + e.message); }
  VIEW_FORCE = null; POSE.on = false; POSE.angles = {}; imgs[OUT + '/' + name + '.png'] = c.toDataURL(); }
const wait = ms => new Promise(q => setTimeout(q, ms));
