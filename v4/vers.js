const out = [];
for (const n of ['Roddy', 'Charles', 'Frank', 'Sophia']) {
  const r = presetPuppet(n); out.push(n + ' missing: ' + JSON.stringify(r.missing) + ' versions: ' + (r.d.versions || []).map(v => v.name + '(' + Object.keys(v.over).join(',') + ':' + Object.keys(v.over.slots || {}).length + ')').join(' | '));
  const m = JSON.parse(JSON.stringify(r.d)); await applyPuppet(JSON.parse(JSON.stringify(m))); SNAP();
  for (const v of m.versions || []) { await applyPuppet(verResolve(m, v.id)); SNAP(); }
}
return out;
