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
const FH=[['none',-1]].concat(assetList('beard').map((a,i)=>a?['beard-'+a.n,i]:null).filter(Boolean), assetList('mustache').map((a,i)=>a?['mustache-'+a.n,i]:null).filter(Boolean));
for(const h of ['bald','Tufts','Lauren long','Balding']) for(const sz of ['regular','short']) for(const [fn,fi] of FH){ if((k++)%NP!==PART) continue;
  puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=1; setSize(sz,true); const H=slotById('hair'); if(h==='bald')H.vis=false; else {H.vis=true;H.a=idx(H.cat,h);} const T=slotById('hat'); if(T)T.vis=false;
  for(const id of ['beard','mustache','glasses','neckwear']){const s=slotById(id); if(s) s.vis=false;} const HH=slotById('head'); HH.a=idx(HH.cat,'Aged');
  if(fi>=0){const s=slotById(fn.split('-')[0]); s.vis=true; s.a=fi;} renderAll();
  for(const v of [3,4]) shot(['fh',h.replace(/ /g,'-'),sz,fn.replace(/ /g,'-')].join('_'),v); }
return {errs:errs.slice(0,10),imgs};
