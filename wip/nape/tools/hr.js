// renders every hairstyle (+hijab, bald) from behind at regular/short/teen, both bodies. OUT dir set below.
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const OUT='__OUT__', TAG='__TAG__', imgs={}, errs=[];
window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const shot=(name,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v;
  try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(name+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+TAG+'_'+name+'.png']=c.toDataURL();};
const wait=ms=>new Promise(q=>setTimeout(q,ms));
const hairN=assetList(slotById('hair').cat).length;
const looks=[]; for(let i=0;i<hairN;i++) if(assetList(slotById('hair').cat)[i]) looks.push(['h'+String(i).padStart(2,'0'),i,-1]);
looks.push(['hijab',-1,11]); looks.push(['bald',-1,-1]);
for(const [nm,hi,hat] of looks) for(const rig2 of [0,1]) for(const sz of ['regular','short','teen']) {
  puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=rig2; setSize(sz,true);
  const H=slotById('hair'); if(hi>=0){H.vis=true;H.a=hi;} else H.vis=false;
  const T=slotById('hat'); if(hat>=0){T.vis=true;T.a=hat;} else T.vis=false;
  for(const id of ['beard','mustache','glasses']){const s=slotById(id); if(s) s.vis=false;}
  renderAll(); await wait(5);
  for(const [v,k] of [[3,'qb'],[4,'b'],[0,'q']]) shot(nm+'_'+(rig2?'new':'today')+'_'+sz+'_'+k,v);
}
return {errs,imgs};
