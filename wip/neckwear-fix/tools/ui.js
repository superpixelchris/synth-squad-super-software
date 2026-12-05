// the picker path in the real interface: Roddy, click the Muffler tile, then undo / redo; a saved character reloads; presets reload exactly
const nameOf = (cat, i) => (assetList(cat)[i] || {}).n || '-';
const r = {}, nw = () => { const s = slotById('neckwear'); return [nameOf('neckwear', s.a), s.x, s.y, s.tint, s.vis]; };
const pp = presetPuppet('Roddy'); await applyPuppet(pp.d); renderAll(); commitHistory(); r.loaded = nw();
selectSlot('neckwear'); renderAll(); await new Promise(q => setTimeout(q, 200));
const tiles = [...document.querySelectorAll('button')].filter(b => /^Muffler\b/.test(b.title || '') || (b.textContent || '').trim() === 'Muffler');
r.tiles = tiles.length; r.tileKinds = tiles.map(b => b.className + '|' + (b.title || '').slice(0, 30));
const t = tiles.find(b => b.offsetParent !== null) || tiles[0]; if (t) t.click(); await new Promise(q => setTimeout(q, 100)); commitHistory();
r.afterClick = nw();
undo(); await new Promise(q => setTimeout(q, 50)); r.afterUndo = nw();
redo(); await new Promise(q => setTimeout(q, 50)); r.afterRedo = nw();
// clicking the piece already worn changes nothing
const p2 = presetPuppet('Roddy'); await applyPuppet(p2.d); renderAll(); const s = slotById('neckwear'); pickPiece(s, s.a); r.samePiece = nw();
// None, then the glasses again: the glasses come back without their nudge (the nudge went with the piece when it was taken off and a piece picked)
pickPiece(s, -1); r.none = nw(); pickPiece(s, assetList('neckwear').findIndex(a => a && a.n === 'Muffler')); r.noneThenMuffler = nw();
// a saved character (JSON) with a hand nudge on its own piece reloads exactly
const p3 = presetPuppet('Roddy'); await applyPuppet(p3.d); const saved = JSON.stringify(puppet); puppet = defaultPuppet(); await applyPuppet(JSON.parse(saved)); r.savedReload = nw();
// reroll one part
const p4 = presetPuppet('Roddy'); await applyPuppet(p4.d); rerollPart('neckwear'); r.reroll = nw();
// catalogue card path
const p5 = presetPuppet('Roddy'); await applyPuppet(p5.d); ovOpen('neckwear', assetList('neckwear').findIndex(a => a && a.n === 'Scarf')); r.ovOpen = nw();
r.default = [DEFAULT_SLOT.neckwear.x, DEFAULT_SLOT.neckwear.y, DEFAULT_SLOT.neckwear.tint];
return r;
