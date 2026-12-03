// focus.js: regenerate random looks from r3.js parts 1-6 (same seed walk) and render each with its own skin and with every other skin tone,
// views 3 and 4. window.__FOCUS = [[part, i], ...] set via PART encoding: PART = part*100 + i.
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT, PART=window.__PART|0, FP=Math.floor(PART/100), FI=PART%100;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v;
  try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const sizes=['regular','short','teen','child','small'], bodies=['regular','thin','big','pregnant'];
let seed = 90210+FP*7919; Math.random = () => { seed = (seed * 48271) % 2147483647; return (seed - 1) / 2147483646; };
for (let i=0;i<=FI;i++) { const sz=sizes[(i*2+FP)%5], rig2=(i+FP)%2, b=bodies[(i+2*FP)%4];
  puppet=defaultPuppet(); setBody(b,true); puppet.rig2=rig2; setSize(sz,true); try{randomizeLook();}catch(e){errs.push('rand '+e.message);} if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll(); }
const tag0='f'+FP+'_'+String(FI).padStart(2,'0'), H=slotById('head'); info.push(tag0+' skin tone '+JSON.stringify(H.tone)+' hair tone '+JSON.stringify(slotById('hair').tone));
for (const v of [1,3,4]) shot(tag0+'_own',v);
const nS=SKIN_PALETTE.length; for (let s=0;s<nS;s++) { applyTone('skin',s); renderAll(); for (const v of [3,4]) shot(tag0+'_s'+s,v); }
return {errs:errs.slice(0,20),info,imgs};
