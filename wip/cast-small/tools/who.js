// Who painted each pixel: node who.js <html> <setup> <view q|f|qb|b> <x0,y0,x1,y1> [rig2=1] [stackX,stackY ...]
// setup: a cast name ("Roddy") or "rnd:<i>" (random look i of rnd100.js / rnd20.js, seed 52025).
// Prints a letter grid of the box (top item per pixel) and a legend; for each stack pixel, every item with a pixel there in draw order.
// Columns are the picture's columns; a mirrored view is un-mirrored for the items ("fig" column).
const { chromium } = require('playwright');
(async () => { const [html, setup, view, box, rig = '1', ...stk] = process.argv.slice(2);
 const b = await chromium.launch(); const p = await b.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
 await p.goto(html.startsWith('file:') ? html : 'file://' + require('path').resolve(html)); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
 const r = await p.evaluate(async ({ setup, view, box, rig, stk }) => {
  window.toast = () => {}; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; const errs = []; window.reportError = (e, w) => { errs.push(String(w) + ':' + (e && e.message)); };
  if (setup.startsWith('rnd:')) { const n = +setup.slice(4); let seed = 52025; const R0 = Math.random; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    const bodies = ['regular', 'thin', 'big', 'pregnant']; let saved;
    for (let i = 0; i <= n; i++) { puppet = defaultPuppet(); setBody(bodies[i % 4], true); puppet.height = i % 3 === 2 ? 'short' : 'regular'; randomizeLook(); saved = JSON.stringify(puppet);
      if (i < n) for (const r of [1, 0]) { puppet = JSON.parse(saved); puppet.rig2 = r; renderAll(); await new Promise(q => setTimeout(q, 30)); const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); for (const v of [0, 1, 3, 4]) { VIEW_FORCE = v; for (let j = 0; j < 3; j++) drawPuppet(g); } VIEW_FORCE = null; } }
    puppet = JSON.parse(saved); Math.random = R0;
  } else { await applyPuppet(presetPuppet(setup).d); }
  puppet.rig2 = +rig; try { $('autoBlink').checked = false; } catch (e) {} blinking = false; renderAll(); await new Promise(q => setTimeout(q, 40));
  const c = document.createElement('canvas'); c.width = 80; c.height = 128; const g = c.getContext('2d'); VIEW_FORCE = { q: 0, f: 1, qb: 3, b: 4 }[view];
  let items = null; VIEW_CAPTURE = its => { items = its; }; for (let i = 0; i < 3; i++) { g.clearRect(0, 0, 80, 128); drawPuppet(g); } VIEW_CAPTURE = null; VIEW_FORCE = null;
  const mir = VIEW_LAST && VIEW_LAST.mir, ax = VIEW_LAST && VIEW_LAST.ax; const [x0, y0, x1, y1] = box.split(',').map(Number);
  const live = items.filter(it => it.img && !it.lost), pix = live.map(it => itemPix(it));
  const name = it => it.slot.id + (it.side ? '.' + it.side : '') + (it.rig2 ? '[' + it.rig2 + ']' : '');
  const at = (k, X, Y) => { const P = pix[k], sx = X - P.x0, sy = Y - P.y0; if (sx < 0 || sy < 0 || sx >= P.w || sy >= P.h) return null; const o = (sy * P.w + sx) * 4; return P.d[o + 3] > 0 ? [P.d[o], P.d[o + 1], P.d[o + 2], P.d[o + 3]] : null; };
  const fig = X => mir ? 2 * ax - 1 - X : X;
  const leg = new Map(), L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'; const rows = [];
  for (let Y = y0; Y < y1; Y++) { let s = ''; for (let X = x0; X < x1; X++) { let top = -1; for (let k = 0; k < live.length; k++) if (at(k, fig(X), Y)) top = k; if (top < 0) { s += '.'; continue; } if (!leg.has(top)) leg.set(top, L[leg.size % L.length]); s += leg.get(top); } rows.push(String(Y).padStart(3) + ' ' + s); }
  const stacks = stk.map(q => { const [X, Y] = q.split(',').map(Number); return q + ' (fig ' + fig(X) + '): ' + live.map((it, k) => { const c = at(k, fig(X), Y); return c ? k + ':' + name(it) + '@' + it.x + ',' + it.y + ' ' + it.img.width + 'x' + it.img.height + ' ' + c.join(',') : null; }).filter(Boolean).join(' | '); });
  return { mir, ax, errs, x0, rows, legend: [...leg].map(([k, l]) => l + ' ' + k + ' ' + name(live[k]) + ' @' + live[k].x + ',' + live[k].y + ' ' + live[k].img.width + 'x' + live[k].img.height + (live[k].flip ? ' flip' : '') + (live[k].clip ? ' clip' : '')), stacks, order: live.map((it, k) => k + ':' + name(it)).join(' ') };
 }, { setup, view, box, rig, stk });
 console.log('mirror', r.mir, 'axis', r.ax, 'errs', r.errs.join(';')); console.log('    ' + Array.from({ length: r.rows[0].length - 4 }, (_, i) => (r.x0 + i) % 10).join('')); console.log(r.rows.join('\n')); console.log(r.legend.join('\n')); console.log(r.stacks.join('\n')); if (process.env.ORDER) console.log(r.order);
 await b.close(); })();
