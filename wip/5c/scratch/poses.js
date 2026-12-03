const P = allPoses(); info.push(JSON.stringify(Object.fromEntries(Object.entries(P).map(([k, v]) => [k, v])) ).slice(0, 2500));
info.push(String(walkPose).slice(0, 400)); info.push(String(setPose).slice(0, 500));
return { info };
