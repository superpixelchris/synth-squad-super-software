p=open('template_v2.html').read()
def R(old,new,count=1):
    global p
    assert p.count(old)==count, (p.count(old), old[:80])
    p=p.replace(old,new)

# ---------- CSS ----------
R("""  .tile{background:repeating-conic-gradient(#2a2a40 0 25%,#1e1e30 0 50%) 0 0/8px 8px;border:2px solid var(--line);padding:2px;cursor:pointer;display:flex;flex-direction:column;align-items:center;box-shadow:none}""",
"""  .tile{position:relative;border:2px solid var(--line);padding:2px;cursor:pointer;display:flex;flex-direction:column;align-items:center;box-shadow:none}
  .tile.lightbg{background:repeating-conic-gradient(#e4e4ee 0 25%,#cfcfdc 0 50%) 0 0/8px 8px}
  .tile.darkbg{background:repeating-conic-gradient(#2e2e46 0 25%,#22223a 0 50%) 0 0/8px 8px}
  .tile.lightbg span{color:#333}""")
R("""  .tile.on{border-color:var(--accent);background-color:#2a1830}""",
"""  .tile.on{border-color:#fff;box-shadow:0 0 0 3px var(--accent)}
  .tile.on::after{content:'✓';position:absolute;top:0;right:2px;color:#fff;background:var(--accent);font-weight:bold;font-size:11px;padding:0 3px}""")
R("""  .sheetbox{max-height:420px;overflow:auto;background:repeating-conic-gradient(#2a2a40 0 25%,#1e1e30 0 50%) 0 0/16px 16px;border:2px solid var(--line)}""",
"""  .sheetbox{max-height:460px;overflow:auto;background:repeating-conic-gradient(#6a6a80 0 25%,#56566c 0 50%) 0 0/16px 16px;border:2px solid var(--line)}
  .sheetbox.light{background:repeating-conic-gradient(#e4e4ee 0 25%,#cfcfdc 0 50%) 0 0/16px 16px}
  .sheetbox.dark{background:repeating-conic-gradient(#2a2a40 0 25%,#1e1e30 0 50%) 0 0/16px 16px}""")

# ---------- HTML: mouth set + sheet panel ----------
R("""<label>Set <select id="mSet"><option value="neutral">Neutral</option><option value="happy">Happy</option><option value="sad">Sad</option></select></label>""",
  """<label>Set <select id="mSet"></select></label>""")
R("""      <div class="row">
        <select id="sheetSel"></select>
        <label>Zoom <select id="zoom"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>6</option></select></label>
        <label><input type="checkbox" id="snap"> Snap to grid</label>
        <label>Cell <input type="number" id="cellW" value="16" min="1"> × <input type="number" id="cellH" value="16" min="1"></label>
      </div>
      <div class="row">
        <button id="addVariant">+ Add selection as variant of selected part</button>
        <button id="replaceSheetBtn">Replace sheet image…</button>
        <input type="file" id="replaceSheet" accept="image/png,image/*" hidden>
        <button id="restoreSheet" class="danger">Restore built-in</button>
      </div>""",
"""      <div class="hint">Each sheet is a grid. Every filled cell is a variant; empty cells are spare room. Draw a new item into an empty cell
        (positioned like its neighbours), then use <b>Replace sheet image…</b> and it appears as a new variant automatically.</div>
      <div class="row">
        <select id="sheetSel"></select>
        <label>Zoom <select id="zoom"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>6</option></select></label>
        <label>Backdrop <select id="sheetBg"><option value="">Mid grey</option><option value="light">Light</option><option value="dark">Dark</option></select></label>
        <label><input type="checkbox" id="showGrid" checked> Show grid</label>
        <label><input type="checkbox" id="snap" checked> Click selects a whole cell</label>
      </div>
      <div class="row">
        <button id="downloadSheet">Download this sheet PNG</button>
        <button id="replaceSheetBtn">Replace sheet image…</button>
        <input type="file" id="replaceSheet" accept="image/png,image/*" hidden>
        <button id="restoreSheet" class="danger">Restore built-in</button>
      </div>
      <div class="row">
        <button id="addVariant">+ Add selection as variant of selected part</button>
      </div>""")
R("""        <li>Found an item that isn't rigged yet? In <b>Spritesheets</b>, drag a box around it and add it as a new variant of the selected part.</li>""",
  """        <li>Want more items? Download a sheet from <b>Spritesheets</b>, draw into an empty grid cell (lined up like the items next to it), then load it back with <b>Replace sheet image…</b>.</li>""")
R("""        <li>Your six spritesheets are built into this file and already rigged to a puppet.</li>""",
  """        <li>Your sprites live in 12 category sheets built into this file, already rigged to a puppet.</li>""")

# ---------- data consts ----------
R("""const SHEET_DATA = __SHEETS__;
const CATALOG = __CATALOG__;
const DEFAULT_RIG = __DEFAULTS__;

const SHEET_NAMES = { skin: 'Skin', hair: 'Hair', mouths: 'Mouths', tops: 'Tops', bottoms: 'Bottoms', accessories: 'Accessories' };
const BLUE_SHEETS = new Set(['skin', 'hair', 'tops', 'mouths']);   // drawn in blue-grey; bottoms/accessories in white-grey
""",
"""const SHEET_DATA = __SHEETS__;
const LAYOUT = __LAYOUT__;        // where each category's grid lives on each sheet
const DEFAULT_RIG = __DEFAULTS__;
const MIGRATE = __MIGRATE__;      // converts puppets saved with the previous version

let CATALOG = {};                 // built at start-up by scanning the sheet grids
const SHEET_NAMES = Object.fromEntries(Object.entries(LAYOUT).map(([k, v]) => [k, v.name]));
const MOUTH_SETS = [['neutral', 'Neutral'], ['happy', 'Happy'], ['sad', 'Sad'], ['set4', 'Set 4'], ['set5', 'Set 5']];
const CAT_LABEL = { head: 'Head', ear: 'Ear', neck: 'Neck', collar: 'Collarbone', top: 'Top', hood: 'Hood', usleeve: 'Upper sleeve',
  lsleeve: 'Lower sleeve', hair: 'Hair', brows: 'Brows', mustache: 'Mustache', beard: 'Beard', mouthOne: 'Expression', whites: 'Eye whites',
  pupils: 'Pupils', lids: 'Eyelids', nose: 'Nose', feature: 'Face mark', hips: 'Hips', thighs: 'Thighs', calves: 'Calves', skirt: 'Skirt',
  uarm: 'Upper arm', larm: 'Lower arm', hand: 'Hand', tattoo: 'Tattoo', scar: 'Scar', glasses: 'Glasses', hat: 'Headwear',
  neckwear: 'Neckwear', nosering: 'Nose ring', shoe: 'Shoe' };
""")

# ---------- default puppet version ----------
R("""  return { version: 2, app: 'pixel-puppet-rigger',""","""  return { version: 3, app: 'pixel-puppet-rigger',""")

# ---------- catalog build ----------
R("""const loadAllSheets = () => Promise.all(Object.keys(SHEET_DATA).map(loadSheet));""",
"""const loadAllSheets = () => Promise.all(Object.keys(SHEET_DATA).map(loadSheet));

// Scan every grid cell: a cell with any pixels becomes a variant, positioned exactly where it sits in its cell.
function buildCatalog() {
  const out = {};
  for (const [key, sh] of Object.entries(LAYOUT)) {
    const img = sheetImgs[key]; if (!img) continue;
    const W = img.width, H = img.height, data = img.getContext('2d').getImageData(0, 0, W, H).data;
    for (const s of sh.sections) {
      const cats = s.kind === 'cols' ? s.cats : [s.cat];
      cats.forEach((cat, ci) => {
        const n = s.kind === 'cols' ? s.rows : s.cols * s.rows, list = [];
        for (let i = 0; i < n; i++) {
          const col = s.kind === 'cols' ? ci : i % s.cols, row = s.kind === 'cols' ? i : Math.floor(i / s.cols);
          const cx = s.x + col * s.cw, cy = s.y + row * s.ch;
          let x0 = 1e9, y0 = 1e9, x1 = -1, y1 = -1;
          for (let y = cy; y < Math.min(cy + s.ch, H); y++)
            for (let x = cx; x < Math.min(cx + s.cw, W); x++)
              if (data[(y * W + x) * 4 + 3]) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
          if (x1 < 0) { list.push(null); continue; }
          const name = s.kind === 'cols' ? (PHONEMES[i] || 'Frame ' + (i + 1))
                                         : ((s.names && s.names[i]) || `${CAT_LABEL[cat] || cat} ${i + 1}`);
          list.push({ n: name, s: key, r: [x0, y0, x1 - x0 + 1, y1 - y0 + 1], o: [x0 - cx, y0 - cy], ramp: s.ramp });
        }
        while (list.length && list[list.length - 1] === null) list.pop();
        out[cat] = list;
      });
    }
  }
  CATALOG = out; cache.clear();
}
const validIdx = cat => assetList(cat).map((a, i) => a ? i : -1).filter(i => i >= 0);""")

# ---------- tint by ramp ----------
R("""function tintCanvas(src, sheet, hex, mode, strength) {""","""function tintCanvas(src, ramp, hex, mode, strength) {""")
R("""  const blue = BLUE_SHEETS.has(sheet);""","""  const blue = ramp !== 'grey';""")
R("""    img = tintCanvas(c, as.s, slot.color, slot.tint, slot.strength);""","""    img = tintCanvas(c, as.ramp || 'blue', slot.color, slot.tint, slot.strength);""")

# ---------- mouth fallback ----------
R("""    return { cat: 'mouth_' + slot.set, idx: mouthFrame };""",
"""    const cat = 'mouth_' + slot.set;
    return assetList(cat)[mouthFrame] ? { cat, idx: mouthFrame } : { cat: 'mouth_neutral', idx: mouthFrame };""")

# ---------- selection box visible on any background ----------
R("""    sctx.save(); sctx.strokeStyle = '#ff4f9a'; sctx.lineWidth = 2; sctx.setLineDash([6, 4]);
    for (const d of drawn) if (d.id === sel)
      sctx.strokeRect(d.x * scale + 1, d.y * scale + 1, d.img.width * scale - 2, d.img.height * scale - 2);
    sctx.restore();""",
"""    sctx.save();
    for (const d of drawn) if (d.id === sel) {
      const x = d.x * scale - 2, y = d.y * scale - 2, w = d.img.width * scale + 4, h = d.img.height * scale + 4;
      sctx.setLineDash([]); sctx.lineWidth = 4; sctx.strokeStyle = '#000'; sctx.strokeRect(x, y, w, h);
      sctx.setLineDash([6, 4]); sctx.lineWidth = 2; sctx.strokeStyle = '#fff'; sctx.strokeRect(x, y, w, h);
      sctx.lineDashOffset = 5; sctx.strokeStyle = '#ff4f9a'; sctx.strokeRect(x, y, w, h); sctx.lineDashOffset = 0;
    }
    sctx.restore();""")

# ---------- randomize uses valid indices ----------
R("""  const pick = (id, chanceNone = 0) => { const s = slotById(id); if (!s) return; const n = assetList(s.cat).length; s.a = Math.random() < chanceNone ? -1 : r(n); };""",
  """  const pick = (id, chanceNone = 0) => { const s = slotById(id); if (!s) return; const v = validIdx(s.cat); s.a = (!v.length || Math.random() < chanceNone) ? -1 : v[r(v.length)]; };""")
R("""  const pants = r(9); for (const id of ['hips', 'thighs', 'calves']) { const s = slotById(id); if (s) s.a = pants; }
  const brows = slotById('brows'); if (brows) brows.a = r(2) * 4 + EXPRESSIONS[puppet.expression].brow;""",
"""  const pv = validIdx('hips'), pants = pv.length ? pv[r(pv.length)] : -1;
  for (const id of ['hips', 'thighs', 'calves']) { const s = slotById(id); if (s) s.a = assetList(s.cat)[pants] ? pants : -1; }
  const brows = slotById('brows'), bRows = Math.ceil(assetList('brows').length / 4);
  if (brows && bRows) { const a = r(bRows) * 4 + EXPRESSIONS[puppet.expression].brow; if (assetList('brows')[a]) brows.a = a; }""")

# ---------- expression brows guard ----------
R("""  const brows = roleSlot('brows'); if (brows && brows.a >= 0) brows.a = Math.floor(brows.a / 4) * 4 + ex.brow;""",
  """  const brows = roleSlot('brows');
  if (brows && brows.a >= 0) { const a = Math.floor(brows.a / 4) * 4 + ex.brow; if (assetList('brows')[a]) brows.a = a; }""")
R("""  const mouth = roleSlot('mouth'); if (mouth) { mouth.set = ex.mouth; mouthFrame = pickMouthFrame(mouthState, mouth); }""",
  """  const mouth = roleSlot('mouth');
  if (mouth) { if (validIdx('mouth_' + ex.mouth).length) mouth.set = ex.mouth; mouthFrame = pickMouthFrame(mouthState, mouth); }""")
R("""  const lids = roleSlot('lids'); if (lids && lids.a >= 0) lids.a = ex.lids;""",
  """  const lids = roleSlot('lids'); if (lids && lids.a >= 0 && assetList('lids')[ex.lids]) lids.a = ex.lids;""")

# ---------- thumbnails with automatic contrast ----------
R("""function thumb(slot, cat, idx) {
  const c = makeCanvas(44, 44), x = c.getContext('2d');
  const got = assetImage(slot, cat, idx);
  if (got) {
    const { img } = got, z = Math.max(1, Math.min(4, Math.floor(44 / Math.max(img.width, img.height))));
    x.imageSmoothingEnabled = false;
    x.drawImage(img, Math.floor((44 - img.width * z) / 2), Math.floor((44 - img.height * z) / 2), img.width * z, img.height * z);
  }
  return c;
}
function tile(slot, cat, idx, label, on, onclick) {
  return el('button', { className: 'tile' + (on ? ' on' : ''), title: label, onclick },
    idx === null ? el('canvas', { width: 44, height: 44 }) : thumb(slot, cat, idx), el('span', { textContent: label }));
}""",
"""// Pick a light or dark backdrop for each thumbnail so the item always stands out.
function brightness(img) {
  const d = img.getContext('2d').getImageData(0, 0, img.width, img.height).data;
  let sum = 0, n = 0;
  for (let i = 0; i < d.length; i += 4) if (d[i + 3]) { sum += 0.3 * d[i] + 0.59 * d[i + 1] + 0.11 * d[i + 2]; n++; }
  return n ? sum / n : 0;
}
function thumb(slot, cat, idx) {
  const c = makeCanvas(44, 44), x = c.getContext('2d');
  const got = assetImage(slot, cat, idx);
  let bg = 'darkbg';
  if (got) {
    const { img } = got, z = Math.max(1, Math.min(6, Math.floor(42 / Math.max(img.width, img.height))));
    x.imageSmoothingEnabled = false;
    x.drawImage(img, Math.floor((44 - img.width * z) / 2), Math.floor((44 - img.height * z) / 2), img.width * z, img.height * z);
    if (brightness(img) < 150) bg = 'lightbg';
  }
  return { c, bg };
}
function tile(slot, cat, idx, label, on, onclick) {
  const t = idx === null ? { c: el('canvas', { width: 44, height: 44 }), bg: 'darkbg' } : thumb(slot, cat, idx);
  return el('button', { className: `tile ${t.bg}` + (on ? ' on' : ''), title: label, onclick }, t.c, el('span', { textContent: label }));
}""")

# ---------- variant grid skips empty cells ----------
R("""    : `${list.length} variant(s). Click one to wear it.`;""","""    : `${list.filter(Boolean).length} variant(s). Click one to wear it.`;""")
R("""  list.forEach((as, i) => g.append(tile(slot, slot.cat, i, as.n, slot.a === i, () => { slot.a = i; slot.vis = true; renderAll(); })));""",
  """  list.forEach((as, i) => { if (as) g.append(tile(slot, slot.cat, i, as.n, slot.a === i, () => { slot.a = i; slot.vis = true; renderAll(); })); });""")

# ---------- mouth panel ----------
R("""function fillSelect(sel_, names, value, extra) {
  sel_.innerHTML = '';
  if (extra) sel_.append(el('option', { value: -1, textContent: extra }));
  names.forEach((n, i) => sel_.append(el('option', { value: i, textContent: n })));
  sel_.value = value;
}
function renderMouth(slot) {
  $('mSet').value = slot.set; $('mLively').checked = !!slot.lively;
  fillSelect($('mClosed'), PHONEMES, slot.closed);
  fillSelect($('mHalf'), PHONEMES, slot.half);
  fillSelect($('mWide'), PHONEMES, slot.wide);
  fillSelect($('mRest'), assetList('mouthOne').map(a => a.n), slot.rest, 'Closed frame (no override)');
  const cat = 'mouth_' + slot.set, g = $('mouthGrid'); g.innerHTML = '';
  assetList(cat).forEach((as, i) => g.append(tile(slot, cat, i, i < PHONEMES.length ? PHONEMES[i] : as.n, false,
    () => { preview = { slot: slot.id, cat, idx: i, until: performance.now() + 1500 }; })));
  const g2 = $('mouthOneGrid'); g2.innerHTML = '';
  assetList('mouthOne').forEach((as, i) => g2.append(tile(slot, 'mouthOne', i, as.n, slot.rest === i,
    () => { slot.rest = slot.rest === i ? -1 : i; renderMouth(slot); })));
}""",
"""function fillSelect(sel_, list, value, extra) {
  sel_.innerHTML = '';
  if (extra) sel_.append(el('option', { value: -1, textContent: extra }));
  list.forEach((as, i) => { if (as) sel_.append(el('option', { value: i, textContent: as.n })); });
  sel_.value = value;
}
function renderMouth(slot) {
  const ms = $('mSet'); ms.innerHTML = '';
  for (const [k, label] of MOUTH_SETS) if (validIdx('mouth_' + k).length) ms.append(el('option', { value: k, textContent: label }));
  ms.value = slot.set; $('mLively').checked = !!slot.lively;
  const cat = 'mouth_' + slot.set, frames = assetList(cat);
  fillSelect($('mClosed'), frames, slot.closed);
  fillSelect($('mHalf'), frames, slot.half);
  fillSelect($('mWide'), frames, slot.wide);
  fillSelect($('mRest'), assetList('mouthOne'), slot.rest, 'Closed frame (no override)');
  const g = $('mouthGrid'); g.innerHTML = '';
  frames.forEach((as, i) => { if (as) g.append(tile(slot, cat, i, as.n, i === slot.closed || i === slot.half || i === slot.wide,
    () => { preview = { slot: slot.id, cat, idx: i, until: performance.now() + 1500 }; })); });
  const g2 = $('mouthOneGrid'); g2.innerHTML = '';
  assetList('mouthOne').forEach((as, i) => { if (as) g2.append(tile(slot, 'mouthOne', i, as.n, slot.rest === i,
    () => { slot.rest = slot.rest === i ? -1 : i; renderMouth(slot); })); });
}""")

# ---------- applyPuppet: accept v2 (migrate) and v3 ----------
R("""  if (!obj || obj.version !== 2 || !Array.isArray(obj.slots)) throw new Error('not a puppet file from this version of the tool');
  const d = defaultPuppet(), defs = Object.fromEntries(d.slots.map(s => [s.id, s]));""",
"""  if (!obj || ![2, 3].includes(obj.version) || !Array.isArray(obj.slots)) throw new Error('not a puppet file from this tool');
  let dropped = false;
  if (obj.version === 2) {                       // older layout: shift positions to the new sheet grid
    obj = clone(obj);
    for (const s of obj.slots) {
      const sh = MIGRATE.shift[s.id];
      if (sh) { if (s.pair) s.spread = (+s.spread || 0) + sh[0]; else s.x = (+s.x || 0) + sh[0]; s.y = (+s.y || 0) + sh[1]; }
      if (s.id === 'feature') {
        if (s.a === 8 || s.a === 9) { obj.slots.push(Object.assign({}, s, { id: 'scar', name: 'Face scars', cat: 'scar', a: s.a - 8 })); s.a = -1; }
        else if (s.a === 10) s.a = 8;
      }
    }
    const nd = {};
    for (const [cat, m] of Object.entries(obj.nudge || {})) for (const [i, v] of Object.entries(m || {})) {
      const base = (MIGRATE.nudge[cat] || {})[i] || [0, 0], n = [(+v[0] || 0) - base[0], (+v[1] || 0) - base[1]];
      if (n[0] || n[1]) (nd[cat] = nd[cat] || {})[i] = n;
    }
    obj.nudge = nd;
    dropped = Object.keys(obj.custom || {}).length > 0 || Object.keys(obj.sheetOverrides || {}).length > 0;
    obj.custom = {}; obj.sheetOverrides = {}; obj.version = 3;
  }
  const d = defaultPuppet(), defs = Object.fromEntries(d.slots.map(s => [s.id, s]));""")
R("""  for (const s of d.slots) if (!slots.some(x => x.id === s.id)) slots.push(clone(s));   // parts added in newer versions""",
"""  // parts added in newer versions go in at their default depth
  d.slots.forEach((s, i) => {
    if (slots.some(x => x.id === s.id)) return;
    const prev = i > 0 ? slots.findIndex(x => x.id === d.slots[i - 1].id) : -1;
    slots.splice(prev + 1, 0, clone(s));
  });""")
R("""  cache.clear();
  await loadAllSheets();
  resizeStage();""","""  cache.clear();
  await loadAllSheets(); buildCatalog();
  if (dropped) toast('Converted an older puppet. Custom variants and replaced sheets from the old layout were left out.', true);
  resizeStage();""")

# ---------- sheet viewer ----------
R("""$('sheetSel').onchange = e => { curSheet = e.target.value; sheetSelRect = null; renderSheetView(); };
for (const id of ['zoom', 'snap', 'cellW', 'cellH']) $(id).addEventListener('input', () => renderSheetView());""",
"""$('sheetSel').onchange = e => { curSheet = e.target.value; sheetSelRect = null; renderSheetView(); };
for (const id of ['zoom', 'snap', 'showGrid']) $(id).addEventListener('input', () => renderSheetView());
$('sheetBg').onchange = e => { document.querySelector('.sheetbox').className = 'sheetbox ' + e.target.value; };
function sectionAt(p) {
  return LAYOUT[curSheet].sections.find(s => p.x >= s.x && p.y >= s.y && p.x < s.x + s.cols * s.cw && p.y < s.y + s.rows * s.ch);
}
const sectionLabel = s => s.kind === 'cols' ? 'Mouth sets' : (CAT_LABEL[s.cat] || s.cat);""")
R("""  if ($('snap').checked) {
    const cw = clampInt($('cellW').value, 1, 512, 16), ch = clampInt($('cellH').value, 1, 512, 16);
    c.strokeStyle = 'rgba(79,209,255,.3)'; c.lineWidth = 1; c.beginPath();
    for (let x = cw; x < img.width; x += cw) { c.moveTo(x * z + .5, 0); c.lineTo(x * z + .5, cv.height); }
    for (let y = ch; y < img.height; y += ch) { c.moveTo(0, y * z + .5); c.lineTo(cv.width, y * z + .5); }
    c.stroke();
  }""",
"""  if ($('showGrid').checked) {
    const hues = ['#ff4f9a', '#4fd1ff', '#5dff8a', '#ffd24f', '#b48aff', '#ff9a4f'];
    LAYOUT[curSheet].sections.forEach((s, si) => {
      c.strokeStyle = hues[si % hues.length]; c.globalAlpha = 0.35; c.lineWidth = 1; c.beginPath();
      for (let i = 1; i < s.cols; i++) { const x = (s.x + i * s.cw) * z + .5; c.moveTo(x, s.y * z); c.lineTo(x, (s.y + s.rows * s.ch) * z); }
      for (let i = 1; i < s.rows; i++) { const y = (s.y + i * s.ch) * z + .5; c.moveTo(s.x * z, y); c.lineTo((s.x + s.cols * s.cw) * z, y); }
      c.stroke(); c.globalAlpha = 1; c.lineWidth = 2;
      c.strokeRect(s.x * z + 1, s.y * z + 1, s.cols * s.cw * z - 2, s.rows * s.ch * z - 2);
    });
  }""")
R("""  let info = `${SHEET_NAMES[curSheet]}: ${img.width}×${img.height}px. Yellow = the selected part's variants, green = the one showing.`;
  if (r) info += `  Selection: ${r.w}×${r.h} at ${r.x},${r.y}.`;
  if (hover) info += `  Mouse: ${hover.x},${hover.y}`;""",
"""  let info = `${SHEET_NAMES[curSheet]}: ${img.width}×${img.height}px. Yellow = the selected part's variants, green = the one showing.`;
  if (r) info += `  Selection: ${r.w}×${r.h} at ${r.x},${r.y}.`;
  if (hover) { const s = sectionAt(hover); info += `  Mouse: ${hover.x},${hover.y}` + (s ? ` — ${s.label || sectionLabel(s)} (cell ${s.cw}×${s.ch})` : ''); }""")
R("""function sheetRect(a, b) {
  const img = sheetImgs[curSheet]; let x0, y0, x1, y1;
  if ($('snap').checked) {
    const cw = clampInt($('cellW').value, 1, 512, 16), ch = clampInt($('cellH').value, 1, 512, 16);
    x0 = Math.floor(Math.min(a.x, b.x) / cw) * cw; y0 = Math.floor(Math.min(a.y, b.y) / ch) * ch;
    x1 = (Math.floor(Math.max(a.x, b.x) / cw) + 1) * cw; y1 = (Math.floor(Math.max(a.y, b.y) / ch) + 1) * ch;
  } else { x0 = Math.min(a.x, b.x); y0 = Math.min(a.y, b.y); x1 = Math.max(a.x, b.x) + 1; y1 = Math.max(a.y, b.y) + 1; }""",
"""function sheetRect(a, b) {
  const img = sheetImgs[curSheet]; let x0, y0, x1, y1;
  const s = $('snap').checked && sectionAt(a);
  if (s) {
    x0 = s.x + Math.floor((a.x - s.x) / s.cw) * s.cw; y0 = s.y + Math.floor((a.y - s.y) / s.ch) * s.ch;
    x1 = x0 + s.cw; y1 = y0 + s.ch;
  } else { x0 = Math.min(a.x, b.x); y0 = Math.min(a.y, b.y); x1 = Math.max(a.x, b.x) + 1; y1 = Math.max(a.y, b.y) + 1; }""")
R("""  puppet.custom[slot.cat].push({ n: 'Custom ' + n, s: curSheet, r: [r.x, r.y, r.w, r.h], o: [-(r.w >> 1), 0] });""",
  """  const sec = sectionAt(r) || LAYOUT[curSheet].sections[0];
  puppet.custom[slot.cat].push({ n: 'Custom ' + n, s: curSheet, r: [r.x, r.y, r.w, r.h], o: [-(r.w >> 1), 0], ramp: sec.ramp });""")
R("""  puppet.sheetOverrides[curSheet] = data;
  await loadSheet(curSheet); renderAll();
  toast(`Replaced the ${SHEET_NAMES[curSheet]} sheet. Items keep their positions, so use the same layout.`);""",
"""  const before = Object.values(CATALOG).reduce((n, l) => n + l.filter(Boolean).length, 0);
  puppet.sheetOverrides[curSheet] = data;
  await loadSheet(curSheet); buildCatalog(); renderAll();
  const after = Object.values(CATALOG).reduce((n, l) => n + l.filter(Boolean).length, 0);
  toast(`Replaced the ${SHEET_NAMES[curSheet]} sheet: ${after - before >= 0 ? after - before + ' new' : before - after + ' fewer'} variant(s) found.`);""")
R("""  delete puppet.sheetOverrides[curSheet]; await loadSheet(curSheet); renderAll(); toast('Restored the built-in sheet.');""",
  """  delete puppet.sheetOverrides[curSheet]; await loadSheet(curSheet); buildCatalog(); renderAll(); toast('Restored the built-in sheet.');""")
R("""$('replaceSheetBtn').onclick = () => $('replaceSheet').click();""",
  """$('replaceSheetBtn').onclick = () => $('replaceSheet').click();
$('downloadSheet').onclick = () => sheetImgs[curSheet].toBlob(b => download(curSheet + '.png', b));""")

# ---------- startup ----------
R("""  await loadAllSheets();
  setExpression('neutral');""","""  await loadAllSheets(); buildCatalog();
  setExpression('neutral');""")
R("""let curSheet = 'skin', sheetSelRect = null, sheetDrag = null;""","""let curSheet = 'head', sheetSelRect = null, sheetDrag = null;""")
open('template3.html','w').write(p)
print('patched')
