// helpers injected for snap.js code
window.V = (id, n, extra) => { const s = puppet.slots.find(s => s.id === id); if (n === -1) { s.a = -1; return; } const i = assetList(s.cat).findIndex(a => a && a.n === n); if (i < 0) throw new Error('no ' + id + ' ' + n); s.a = i; s.vis = true; Object.assign(s, extra || {}); };
