// skins.js: replay random looks of rv4.js (window.__LOOKS = "1_07,1_12") and render each on every skin tone, back views
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v;
  try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const sizes=['regular','short','teen','child','small'], bodies=['regular','thin','big','pregnant'];
const LOOKS=(window.__LOOKS_STR||'').split(',');
const byPart={}; for (const L of LOOKS) { const [p,i]=L.split('_').map(Number); (byPart[p]=byPart[p]||[]).push(i); }
for (const PART of Object.keys(byPart).map(Number)) { let seed = 424243+PART*6971; Math.random = () => { seed = (seed * 48271) % 2147483647; return (seed - 1) / 2147483646; };
  for (let i=0;i<30;i++) { const sz=sizes[(i+3*PART)%5], rig2=((i>>1)+PART)%2, b=bodies[(i*3+PART)%4];
    puppet=defaultPuppet(); setBody(b,true); puppet.rig2=rig2; setSize(sz,true); try{randomizeLook();}catch(e){errs.push('rand '+e.message);} if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll();
    if (!byPart[PART].includes(i)) continue; const save=JSON.stringify(puppet); const sv=Math.random;
    for (let s=0;s<7;s++) { puppet=JSON.parse(save); applyTone('skin',s); renderAll(); const tag='k'+PART+'_'+String(i).padStart(2,'0')+'_s'+s; info.push(tag); for (const v of [3,4]) shot(tag,v); }
    puppet=JSON.parse(save); Math.random=sv; }
}
return {errs:errs.slice(0,20),info,imgs};
