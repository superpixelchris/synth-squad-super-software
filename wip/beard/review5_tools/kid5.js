// kid5.js: children, the same look with no neckwear and with each neckwear; back views (and front on a few). node drv.js HTML OUT PART kid5.js (PART 0-3)
window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false;
const errs = []; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
const CL = () => { for (const n of ['shadeCache', 'cache', 'viewMemo', 'headMatchMemo', 'hatMaskCache', 'hatBaseCache', 'maskMemo', 'ruleCache', 'pixMemo', 'taperMemo', 'speckMemo', 'heightCache', 'rig2Memo']) { try { const m = eval(n); if (m && m.clear) m.clear(); } catch (e) {} } };
const imgs = {}, info = [], OUT = window.__OUT, PART = window.__PART | 0;
const shot = (nm, v) => { CL(); const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = v;
  try { for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } } catch (e) { errs.push(nm + ' ' + e.message); } VIEW_FORCE = null; imgs[OUT + '/' + nm + '_' + v + '.png'] = c.toDataURL(); };
const idx = (cat, n) => assetList(cat).findIndex(a => a && a.n === n);
const put = (id, n) => { const s = slotById(id); if (!s) return; if (n == null) { s.vis = false; return; } const i = idx(s.cat || id, n); if (i < 0) { errs.push('no ' + id + ' ' + n); return; } s.vis = true; s.a = i; };
const names = id => assetList(slotById(id).cat).map(a => a && a.n).filter(Boolean);
const HAIRS = names('hair'), HEADS = names('head'), NECKS = [null].concat(names('neckwear'));
const OUTF = [['top', 'Tee'], ['top', 'Shirt'], ['top', 'Hoodie'], ['top', 'Mockneck'], ['top', 'Camisole'], ['top', 'Pinafore & tee'], ['skirt', 'Sophia dress'], ['skirt', 'Maxi']];
let k = 0;
for (const [sl, on] of OUTF) for (let j = 0; j < 4; j++) for (const sz of ['child', 'small']) for (const b of ['regular', 'thin']) { const g = k++; if (g % 4 !== PART) continue; const hh = Math.imul(g + 99991, 2246822519) >>> 0;
  const hn = HAIRS[hh % HAIRS.length], hd = HEADS[(hh >>> 6) % HEADS.length], sk = (hh >>> 11) % 7, hc = (hh >>> 14) % 6;
  for (const nw of NECKS) { puppet = defaultPuppet(); setSize(sz, true); setBody(b, true); for (const id of ['beard', 'mustache', 'glasses', 'hat', 'hood']) put(id, null);
    put('hair', hn); put('head', hd); put('neckwear', nw); put(sl, on); if (sl !== 'top') put('top', 'Tee'); applyTone('skin', sk); applyTone('hair', hc); renderAll();
    const t = ['kn', g, sz, b, (nw || 'none')].join('_').replace(/[^A-Za-z0-9_]/g, '-'); info.push(t + ' ' + pupSize() + ' ' + puppet.body + ' ' + on + ' ' + hn + ' ' + hd);
    for (const v of [3, 4]) shot(t, v); } }
return { errs: errs.slice(0, 30), info, imgs };
