// nw4.js: neckwear that raises the nape cut (Bandana, Scarf, Muffler, Choker, Chain) x hairs x heads x Regular/Short/Teen x both bodies; back views
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT, PART=window.__PART|0;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v;
  try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
const HAIRS=['(bald)','Bob','Feathered','Textured','Asymmetric','Crew','Classic','Sophia long','Tied','Buns','Mohican','Ponytail','Afro','Curly'];
const HEADS=['Oval','Long','Aged','Sophia','Jowly','Round'];
const NW=['Bandana','Scarf','Muffler','Choker','Chain'], SZ=[['regular',0],['regular',1],['short',0],['short',1],['teen',1],['teen',0]];
let k=0;
for (const nw of NW) for (const hn of HAIRS) for (const hd of HEADS) for (const [sz,rig2] of SZ) { if ((k++)%8!==PART) continue;
  puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=rig2; setSize(sz,true); const H=slotById('hair');
  if (hn==='(bald)') H.vis=false; else { H.vis=true; H.a=idx(H.cat,hn); }
  for(const id of ['beard','mustache','glasses','neckwear','hat','hood']){const s=slotById(id); if(s) s.vis=false;}
  const s=slotById('neckwear'); s.vis=true; s.a=idx(s.cat,nw);
  const HD=slotById('head'); HD.a=idx(HD.cat,hd); applyTone('skin',4); applyTone('hair',3); puppet.rig2=rig2; renderAll();
  const tag=['nw',nw,hn,hd,sz,'r'+rig2].join('_').replace(/[^A-Za-z0-9_]/g,'-'); info.push(tag+' '+pupSize()+' rig2='+puppet.rig2); for (const v of [3,4]) shot(tag,v); }
return {errs:errs.slice(0,20),info,imgs};
