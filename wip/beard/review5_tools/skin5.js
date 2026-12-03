// skin5.js: one look on all 7 skins (hair colour fixed; hair colours 1-4 share a colour with skins 0-3). Back views. node drv.js HTML OUT PART skin5.js (PART 0-1)
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const errs = []; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const CL = () => { for (const n of ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo']) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
const imgs = {}, info = [], OUT = window.__OUT, PART = window.__PART | 0;
const shot = (nm, v) => { CL(); const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
  try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(nm + ' ' + e.message); } VIEW_FORCE = null; imgs[OUT + '/' + nm + '_' + v + '.png'] = c.toDataURL(); };
const idx = (cat, n) => assetList(cat).findIndex(a => a && a.n === n);
const put = (id, n) => { const s = slotById(id); if (!s) return; if (n == null) { s.vis = false; return; } const i = idx(s.cat || id, n); if (i < 0) { errs.push('no ' + id + ' ' + n); return; } s.vis = true; s.a = i; };
const names = id => assetList(slotById(id).cat).map(a => a && a.n).filter(Boolean);
const HAIRS = names('hair'), HEADS = names('head'), NW = [null, 'Bandana', 'Scarf', 'Muffler', 'Chain', 'Choker', 'Lanyard'], BEARDS = names('beard');
const SZ = [['regular', 'regular', 0], ['regular', 'big', 1], ['short', 'regular', 1], ['short', 'pregnant', 0], ['teen', 'thin', 1], ['child', 'regular', 1], ['small', 'thin', 1]];
for (let i = 0; i < 40; i++) { if (i % 2 !== PART) continue; const hh = Math.imul(i + 55511, 2654435761) >>> 0;
  const hn = HAIRS[hh % HAIRS.length], hd = HEADS[(hh >>> 6) % HEADS.length], [sz, b, rig2] = SZ[(hh >>> 10) % SZ.length], nw = NW[(hh >>> 13) % NW.length], hc = 1 + ((hh >>> 16) % 4), bd = (hh >>> 19) % 3 === 0 ? BEARDS[(hh >>> 21) % BEARDS.length] : null;
  for (let sk = 0; sk < 7; sk++) { puppet = defaultPuppet(); puppet.rig2 = rig2; setSize(sz, true); setBody(b, true); if (!['child', 'small'].includes(sz)) puppet.rig2 = rig2;
    for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood']) put(id, null); put('hair', hn); put('head', hd); put('neckwear', nw); if (bd) put('beard', bd);
    applyTone('skin', sk); applyTone('hair', hc); renderAll();
    const t = ['sk', i, 's' + sk].join('_'); info.push(t + ' ' + [sz, b, 'r' + puppet.rig2, hn, hd, nw, bd, 'h' + hc].join(' ')); for (const v of [3, 4]) shot(t, v); } }
return { errs: errs.slice(0, 30), info, imgs };
