// posed.js (review2_tools/drv.js script): long and tied hair on long-chin heads, posed (arms, legs, head tilt), behind and 3/4 behind.
// Part 0: posed on a plain drawing canvas. Part 1: the same drawn on the stage canvas, where long hair and cloth sway (SWAY_NOW), read back from it.
const PART=window.__PART|0; window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
if (PART===1) { const T0=5000; performance.now=()=>T0; Date.now=()=>T0; }   // (the sway is timed by the clock: a fixed clock, so two builds sway alike)
const imgs={}, info=[], OUT=window.__OUT;
const idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
const poses={ a:{ armL_u: 80, armL_f: 110, armR_u: -20, armR_f: -135, legL_t: 60, legL_c: -90, legR_t: -25, legR_c: 30 }, b:{ armL_u: -60, armR_u: 60, legL_t: -20, legR_t: 20, head: 12 } };
const shot=(nm,v,pz)=>{ CL(); POSE.on=true; POSE.angles={...poses[pz]}; VIEW_FORCE=v; const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d');
  try{ if(PART===0){ for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);} }
       else { const B=bctx.canvas; for(let i=0;i<3;i++){ bctx.save(); bctx.setTransform(1,0,0,1,0,0); bctx.clearRect(0,0,B.width,B.height); bctx.restore(); bctx.save(); bctx.setTransform(1,0,0,1,0,0); drawPuppet(bctx); bctx.restore(); }
              g.drawImage(B,0,0,80,128,0,0,80,128); } }catch(e){errs.push(nm+' '+e.message);}
  VIEW_FORCE=null; POSE.on=false; POSE.angles={}; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL(); };
for (const hn of ['Sophia long','Tied','Lauren long','Ringlets','Flicked']) for (const hd of ['Sophia','Darrick','Jowly','Aged']) for (const sz of ['regular','child']) for (const pz of ['a','b']) {
  puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=1; setSize(sz,true); const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,hn); const T=slotById('hat'); if(T)T.vis=false;
  for(const id of ['beard','mustache','glasses','neckwear']){const s=slotById(id); if(s) s.vis=false;}
  const HD=slotById('head'); HD.a=idx(HD.cat,hd); applyTone('skin',5); applyTone('hair',3); renderAll();
  const tag=['ps'+PART,hn.replace(/[^A-Za-z0-9]/g,'-'),hd,sz,pz].join('_'); info.push(tag); for (const v of [3,4]) shot(tag,v,pz); }
return {errs:errs.slice(0,20),info,imgs};
