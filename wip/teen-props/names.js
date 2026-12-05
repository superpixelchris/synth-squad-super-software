// The props the tool has (name, picture size, usual socket) and the cast presets.
return JSON.stringify({ props: assetList('prop').map((a, i) => a ? [a.n, a.r && a.r.slice(2), propInfo(i).socket, propInfo(i).behind ? 'behind' : ''].join(' ') : null), cast: Object.keys(PRESETS).map(n => n + ':' + (PRESETS[n].height || 'regular') + ':' + (PRESETS[n].body || 'regular')) });
