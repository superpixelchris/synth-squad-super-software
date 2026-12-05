window.toast = () => {}; const out = {};
out.thighs = assetList('thighs').map((a, i) => i + ':' + a.n + ' ' + a.r.join(',')); out.calves = assetList('calves').map((a, i) => i + ':' + a.n + ' ' + a.r.join(','));
for (const n of ['Lauren', 'Sophia']) { const pp = presetPuppet(n); await applyPuppet(pp.d); out[n] = puppet.slots.filter(s => ['hips', 'thighs', 'calves', 'skirt', 'shoe'].includes(s.id)).map(s => [s.id, s.vis, s.a, (assetList(s.cat || s.id)[s.a] || {}).n, JSON.stringify(s.tmod || null), s.color, JSON.stringify(customShades(s) || null)].join(' ')); }
return out;
