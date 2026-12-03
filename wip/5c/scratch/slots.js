const o = puppet.slots.map(s => s.id + ':' + s.g + ':' + (s.cat || '') + (s.pair ? ':pair' : ''));
return { slots: o.join('  '), hands: assetList('hand').map(a => a && a.n).join(','), ns: [...NATIVE_SHORT].join(','), sockets: JSON.stringify(DEFAULT_SETTINGS.sockets), hide: [...RIG2_HIDE].join(',') };
