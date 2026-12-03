// Pictures for beard.png (run with tools/par2-style wrapper: window.__OUT, window.__TAG, window.__PART, window.__NP).
// Charles (preset) at regular and short on both bodies; then the "Aged" head (Charles's) with every facial-hair option (none, 13 beards, 8 moustaches)
// on 4 hairstyles (bald, Tufts, Lauren long, Balding) at Regular and Short on the new body. Views: 3 = 3/4 behind, 4 = behind, 1 = front. Auto-blink off, caches cleared.
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const OUT=window.__OUT, TAG=window.__TAG, imgs={}, PART=window.__PART|0, NP=window.__NP|0||1;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v; try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+TAG+'_'+nm+'_'+v+'.png']=c.toDataURL();};
const wait=ms=>new Promise(q=>setTimeout(q,ms)), idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
let k=0;
if (PART===0) { const pp=presetPuppet('Charles'); for(const rig2 of [0,1]) for(const h of ['regular','short']){ await applyPuppet(pp.d); puppet.rig2=rig2; puppet.height=h; renderAll(); await wait(15); for(const v of [1,3,4]) shot('charles_'+h+'_'+(rig2?'new':'today'),v); } }
if (PART===0) {   // the review's cases: hair sharing a colour with the skin (Cleft head), and reviewer random looks (review_tools/rv.js seeds)
  for (const [hn,sz,sk,hc] of [['Ringlets','regular',0,1],['Ringlets','child',0,1],['Flicked','regular',0,1],['Flicked','child',0,1],['Sophia long','regular',2,3],['Sophia long','small',0,1],['Curly','child',2,3]]) {
    puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=1; setSize(sz,true); const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,hn); const T=slotById('hat'); if(T)T.vis=false;
    for(const id of ['beard','mustache','glasses','neckwear']){const s=slotById(id); if(s) s.vis=false;} const HD=slotById('head'); HD.a=idx(HD.cat,'Cleft'); applyTone('skin',sk); applyTone('hair',hc); renderAll();
    for(const v of [1,3,4]) shot(['col',hn.replace(/ /g,'-'),sz,'s'+sk+'h'+hc].join('_'),v); }
  const R0=Math.random, saved={};
  for (const [P,want] of [[3,14],[3,27],[2,26]]) { let seed=1000+P; Math.random=()=>{ seed=(seed*16807)%2147483647; return (seed-1)/2147483646; };
    const sizes=['regular','short','teen','child','small'], bodies=['regular','thin','big','pregnant'];
    for (let i=0;i<=want;i++) { const sz=sizes[i%5], rig2=(Math.floor(i/5)%2), b=bodies[Math.floor(i/10)%4]; puppet=defaultPuppet(); setBody(b,true); puppet.rig2=rig2; setSize(sz,true); try{randomizeLook();}catch(e){} if(!['child','small'].includes(sz)) puppet.rig2=rig2; if(i===want) saved['rnd'+P+'_'+want]=JSON.stringify(puppet); } }
  Math.random=R0; for (const [k,pz] of Object.entries(saved)) { puppet=JSON.parse(pz); renderAll(); await wait(10); for(const v of [1,3,4]) shot('rv_'+k,v); } }
const FH=[['none',-1]].concat(assetList('beard').map((a,i)=>a?['beard-'+a.n,i]:null).filter(Boolean), assetList('mustache').map((a,i)=>a?['mustache-'+a.n,i]:null).filter(Boolean));
for(const h of ['bald','Tufts','Lauren long','Balding']) for(const sz of ['regular','short']) for(const [fn,fi] of FH){ if((k++)%NP!==PART) continue;
  puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=1; setSize(sz,true); const H=slotById('hair'); if(h==='bald')H.vis=false; else {H.vis=true;H.a=idx(H.cat,h);} const T=slotById('hat'); if(T)T.vis=false;
  for(const id of ['beard','mustache','glasses','neckwear']){const s=slotById(id); if(s) s.vis=false;} const HH=slotById('head'); HH.a=idx(HH.cat,'Aged');
  if(fi>=0){const s=slotById(fn.split('-')[0]); s.vis=true; s.a=fi;} renderAll();
  for(const v of [3,4]) shot(['fh',h.replace(/ /g,'-'),sz,fn.replace(/ /g,'-')].join('_'),v); }
return {errs:errs.slice(0,10),imgs};
