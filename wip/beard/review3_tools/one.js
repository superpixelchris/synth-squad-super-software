// one.js: listed combos [hair, cover, head, size, rig2, hairTone], every skin tone, views 3 and 4 (+front 1 on skin 3)
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v;
  try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
const COMBOS=[['Flicked','Muffler','Long','short',0,1],['Curly','Bobble','Jowly','short',0,1],['Pageboy','-','Jowly','short',1,1],['Flicked','-','Aged','short',0,3],['Flicked','-','Jowly','short',1,3],['Shaggy','-','Long','short',0,3]];
for (const [hn,cv,hd,sz,rig2,hc] of COMBOS) for (let s=0;s<SKIN_PALETTE.length;s++) {
  puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=rig2; setSize(sz,true); const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,hn);
  for(const id of ['beard','mustache','glasses','neckwear','hat','hood']){const q=slotById(id); if(q) q.vis=false;}
  for (const c of cv.split('+')) { if (c==='-') continue; if (c==='Hood') { const q=slotById('hood'); q.vis=true; q.a=0; } else if (['Scarf','Bandana','Muffler'].includes(c)) { const q=slotById('neckwear'); q.vis=true; q.a=idx(q.cat,c); } else { const q=slotById('hat'); q.vis=true; q.a=idx(q.cat,c); } }
  const HD=slotById('head'); HD.a=idx(HD.cat,hd); applyTone('skin',s); applyTone('hair',hc); if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll();
  const tag=['o',hn,cv,hd,sz,'r'+rig2,'h'+hc,'s'+s].join('_').replace(/ /g,'-'); info.push(tag); for (const v of (s===3?[1,3,4]:[3,4])) shot(tag,v); }
return {errs:errs.slice(0,20),info,imgs};
