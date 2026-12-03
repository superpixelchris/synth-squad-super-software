window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT, PART=window.__PART|0, NP=4;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v; try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
const HD0=slotById('head'), heads=assetList(HD0.cat).map(a=>a&&a.n).filter(Boolean);
const hairs=['Sophia long','Lauren long','Ringlets','Flicked','Curly','Tied','Shaggy','Mullet','Rattail','Ponytail','Pageboy','Bob','Afro','Coils','Swept'];
let k=0;
for (const hn of hairs) for (const hd of heads) for (const [sz,rig2] of [['regular',0],['regular',1],['short',0],['short',1],['teen',1],['child',1],['small',1]]) { if((k++)%NP!==PART) continue;
  puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=rig2; setSize(sz,true); const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,hn); const T=slotById('hat'); if(T)T.vis=false;
  for(const id of ['beard','mustache','glasses','neckwear']){const s=slotById(id); if(s) s.vis=false;}
  const HD=slotById('head'); HD.a=idx(HD.cat,hd); applyTone('skin',5); applyTone('hair',3); if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll();
  const tag=['lh',hn.replace(/[^A-Za-z0-9]/g,'-'),hd,sz,'r'+puppet.rig2].join('_'); info.push(tag);
  for (const v of [3,4]) shot(tag,v); }
return {errs:errs.slice(0,20),info,imgs};
