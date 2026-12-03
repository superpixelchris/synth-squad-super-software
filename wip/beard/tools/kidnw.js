// kidnw.js (review2_tools/drv.js script, parts 0-1): children with and without neckwear. A child's body wears no drawing made for an adult
// (rig2Items), so with neckwear it should be drawn exactly as without it: tools/kidnw.py compares.
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT, PART=window.__PART|0; const idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v; try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
let k=0;
for (const hn of ['Sophia long','Tied','Afro','Buns','Balding','Bob']) for (const hd of ['Oval','Frank','Aged','Cleft']) for (const sz of ['child','small']) { if ((k++)%2!==PART) continue;
  for (const nw of ['-','Scarf','Bandana','Muffler']) {
    puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=1; setSize(sz,true); const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,hn);
    for(const id of ['beard','mustache','glasses','neckwear','hat','hood']){const s=slotById(id); if(s) s.vis=false;}
    if (nw!=='-') { const s=slotById('neckwear'); s.vis=true; s.a=idx(s.cat,nw); }
    const HD=slotById('head'); HD.a=idx(HD.cat,hd); applyTone('skin',2); applyTone('hair',0); renderAll();
    const tag=['kn',hn.replace(/[^A-Za-z0-9]/g,'-'),hd,sz,nw].join('_'); info.push(tag); for (const v of [1,3,4]) shot(tag,v); } }
return {errs:errs.slice(0,20),info,imgs};
