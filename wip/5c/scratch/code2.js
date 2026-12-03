info.push('default rig2 ' + defaultPuppet().rig2 + ' puppet.rig2 at start ' + puppet.rig2);
const c = cast.find(c => c.puppet && /Frank/.test(c.puppet.name || c.name || '')); info.push('cast rig2 ' + c.puppet.rig2 + ' h ' + c.puppet.height);
await applyPuppet(JSON.parse(JSON.stringify(c.puppet))); info.push('after apply ' + puppet.rig2);
const P = await lookFromCode(await lookCode()); info.push('decoded rig2 ' + P.rig2 + ' height ' + P.height);
return { info };
