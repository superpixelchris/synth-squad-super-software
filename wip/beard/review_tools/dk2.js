window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT, PART=window.__PART|0, NP=4;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v; try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
const H0=slotById('hair'), hairs=assetList(H0.cat).map((a,i)=>a?[a.n,i]:null).filter(Boolean);
const tint=(link,c)=>{for(const s of puppet.slots||[]){} for(const s of SLOTS_ALL()) if(s.link===link){ s.tint='smart'; s.color=c; delete s.shadeMid; delete s.shadeDark; delete s.shadeHi; }};
function SLOTS_ALL(){ const ids=['head','neck','torso','hips','thighs','calves','uarm','larm','hand','earL','earR','hair','hairback','beard','mustache','brows']; const r=[]; for(const id of ids){const s=slotById(id); if(s) r.push(s);} if (typeof puppet!=='undefined' && Array.isArray(puppet.slots)) for (const s of puppet.slots) if(!r.includes(s)) r.push(s); return r; }
let k=0;
for (const [hn,hi] of hairs) for (const sz of ['regular','short','child','small']) for (const [sk,hc] of [[0,1],[0,2],[1,2],[2,3],[0,0]]) { if((k++)%NP!==PART) continue;
  puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=1; setSize(sz,true); H0.vis=true; const H=slotById('hair'); H.vis=true; H.a=hi; const T=slotById('hat'); if(T)T.vis=false;
  for(const id of ['beard','mustache','glasses','neckwear']){const s=slotById(id); if(s) s.vis=false;}
  const HD=slotById('head'); HD.a=idx(HD.cat,window.__HEAD); applyTone('skin',sk); applyTone('hair',hc); renderAll();
  const tag=['dk',window.__HEAD,hn.replace(/[^A-Za-z0-9]/g,'-'),sz,'s'+sk+'h'+hc].join('_'); info.push(tag);
  for (const v of [1,3,4]) shot(tag,v); }
return {errs:errs.slice(0,20),info,imgs, nh:hairs.length};
