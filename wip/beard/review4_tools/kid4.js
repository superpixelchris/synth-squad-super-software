// kid4.js: children (Child, Small; and Teen for reference) with each neckwear vs none, back views. Own picks of heads/hairs.
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v;
  try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
const NECKS=['-','Scarf','Bandana','Muffler','Chain','Choker','Necklace','Pendant','Tie','Bowtie','Lanyard','Stethoscope'];
const LOOKS=[['Mohican','Long'],['Buns','Jowly'],['Topknot','Aged'],['Ponytail','Pointed'],['Cornrows','Darrick'],['Sophia long','Heart'],['Tied','Sophia'],['Updo','Frank lined'],['Rattail','Lauren'],['Afro','Square']];
for (const [hn,hd] of LOOKS) for (const sz of ['child','small']) for (const body of ['regular','thin']) for (const nw of NECKS) {
  puppet=defaultPuppet(); setBody(body,true); puppet.rig2=1; setSize(sz,true); const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,hn);
  for(const id of ['beard','mustache','glasses','neckwear','hat','hood']){const s=slotById(id); if(s) s.vis=false;}
  if (nw!=='-') { const s=slotById('neckwear'); s.vis=true; s.a=idx(s.cat,nw); }
  const HD=slotById('head'); HD.a=idx(HD.cat,hd); applyTone('skin',2); applyTone('hair',1); renderAll();
  const tag=['kd',hn,hd,sz,body].join('_').replace(/ /g,'-')+'__'+nw.replace(/ /g,'-'); info.push(tag); for (const v of [3,4]) shot(tag,v); }
return {errs:errs.slice(0,20),info,imgs};
