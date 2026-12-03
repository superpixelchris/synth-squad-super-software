const c = cast.find(c => c.puppet && /Frank/.test(c.puppet.name || c.name || '')); await applyPuppet(JSON.parse(JSON.stringify(c.puppet))); await wait(100);
const st = () => [puppet.name, puppet.height, puppet.body, puppet.rig2, pupHeight()].join('/'); info.push(st()); const code = await lookCode(); await applyLookCode(code); await wait(100); info.push(st());
info.push(String(applyLookCode).slice(0, 1500));
return { info };
