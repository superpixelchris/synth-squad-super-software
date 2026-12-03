puppet = defaultPuppet(); let val; Object.defineProperty(puppet, 'rig2', { configurable: true, enumerable: true, set(v) { val = v; info.push('SET ' + v + ' ' + new Error().stack.split('\n').slice(2, 6).join(' <- ').replace(/file:\/\/\/tmp\/claude-0\/sp\//g, '')); }, get() { return val; } });
renderAll(); await wait(300); const c = cast.find(c => c.puppet && /Frank/.test(c.puppet.name || '')); await applyPuppet(JSON.parse(JSON.stringify(c.puppet))); await wait(300); info.push('after apply ' + puppet.rig2);
Object.defineProperty(puppet, 'rig2', { configurable: true, enumerable: true, set(v) { val = v; info.push('SET2 ' + v + ' ' + new Error().stack.split('\n').slice(2, 7).join(' <- ').replace(/file:\/\/\/tmp\/claude-0\/sp\//g, '')); }, get() { return val; } }); val = undefined;
renderAll(); await wait(500); info.push('later ' + puppet.rig2);
return { info };
