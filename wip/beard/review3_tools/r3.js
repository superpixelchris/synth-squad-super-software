// review-3 shots. node drv.js HTML OUT PART r3.js
// PART 0 cast; 1-6 random looks (own seeds); 7-10 long hair x hats/hood/neckwear sweep; 11-14 posed (cast + random, raised arms, tilted heads)
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT, PART=window.__PART|0;
let PZ=null;
const shot=(nm,v)=>{CL(); if(PZ){POSE.on=true; POSE.angles={...PZ};} const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v;
  try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; if(PZ){POSE.on=false; POSE.angles={};} imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const wait=ms=>new Promise(q=>setTimeout(q,ms)), idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
const desc = tag => tag+' '+pupSize()+' '+puppet.body+' rig2='+puppet.rig2+' head:'+nm('head')+' hair:'+nm('hair')+' hb:'+nm('hairback')+' beard:'+nm('beard')+' neck:'+nm('neckwear')+' top:'+nm('top')+' jk:'+nm('jacket')+' hat:'+nm('hat')+' hood:'+nm('hood');
const sizes=['regular','short','teen','child','small'], bodies=['regular','thin','big','pregnant'];
const POSES={ up:{ armL_u: 165, armR_u: -165, armL_f: 20, armR_f: -20 }, tiltL:{ head: -14, armL_u: -50, armR_u: 30 }, tiltR:{ head: 15, armL_u: 120, armL_f: 60, legL_t: -25 } };
if (PART===0) { for (const n of ['Roddy','Timi','Sophia','Frank','Charles','Lauren','Darrick']) { const pp=presetPuppet(n); if(!pp){info.push(n+' none');continue;}
  for (const rig2 of [0,1]) for (const h of ['regular','short']) { await applyPuppet(pp.d); puppet.rig2=rig2; puppet.height=h; renderAll(); await wait(10); const t='cast_'+n+'_'+h+'_'+(rig2?'new':'old'); info.push(desc(t)); for (const v of [0,1,3,4]) shot(t,v); } } }
else if (PART<=6) { let seed = 90210+PART*7919; Math.random = () => { seed = (seed * 48271) % 2147483647; return (seed - 1) / 2147483646; };
  for (let i=0;i<30;i++) { const sz=sizes[(i*2+PART)%5], rig2=(i+PART)%2, b=bodies[(i+2*PART)%4];
    puppet=defaultPuppet(); setBody(b,true); puppet.rig2=rig2; setSize(sz,true); try{randomizeLook();}catch(e){errs.push('rand '+e.message);} if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll(); await wait(5);
    const tag='rnd'+PART+'_'+String(i).padStart(2,'0'); info.push(desc(tag)); for (const v of [0,1,3,4]) shot(tag,v); } }
else if (PART<=10) { const P=PART-7, NP=4;
  const hairs=['Sophia long','Lauren long','Tied','Ringlets','Flicked','Shaggy','Mullet','Ponytail','Rattail','Curly','Pageboy','Coils','Updo','Buns','Afro'];
  const covers=['-','Beanie','Flat cap','Cap','Bobble','Headphones','Headband','Skullcap','Docker','Hood','Scarf','Bandana','Muffler','Hood+Scarf'];
  const heads=['Aged','Darrick','Frank','Jowly','Lauren','Pointed','Sophia','Long','Oval','Cleft'];
  const SZ=[['regular',0],['regular',1],['short',0],['short',1],['teen',1],['child',1],['small',1]];
  let k=0;
  for (const hn of hairs) for (const cv of covers) for (let r=0;r<3;r++) { const g=k++; if(g%NP!==P) continue;
    const hh=Math.imul(g+977,2654435761)>>>0, hd=heads[hh%heads.length], [sz,rig2]=SZ[(hh>>>5)%SZ.length], sk=[0,2,4,6][(hh>>>9)%4], hc=[0,1,2,3,4,5][(hh>>>12)%6];
    puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=rig2; setSize(sz,true); const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,hn);
    for(const id of ['beard','mustache','glasses','neckwear','hat','hood']){const s=slotById(id); if(s) s.vis=false;}
    for (const c of cv.split('+')) { if (c==='-') continue; if (c==='Hood') { const s=slotById('hood'); s.vis=true; s.a=0; } else if (['Scarf','Bandana','Muffler'].includes(c)) { const s=slotById('neckwear'); s.vis=true; s.a=idx(s.cat,c); } else { const s=slotById('hat'); s.vis=true; s.a=idx(s.cat,c); } }
    const HD=slotById('head'); HD.a=idx(HD.cat,hd); applyTone('skin',sk); applyTone('hair',hc); if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll();
    const tag=['lh',hn.replace(/[^A-Za-z0-9]/g,'-'),cv.replace(/[^A-Za-z0-9]/g,'-'),hd,sz,'r'+puppet.rig2].join('_'); info.push(desc(tag)); for (const v of (r===0?[1,3,4]:[3,4])) shot(tag,v); } }
else { const P=PART-11; let seed = 31337+P*104729; Math.random = () => { seed = (seed * 48271) % 2147483647; return (seed - 1) / 2147483646; };
  const looks=[];
  if (P===0) { for (const n of ['Roddy','Timi','Sophia','Frank','Charles','Lauren','Darrick']) for (const rig2 of [0,1]) looks.push(async()=>{ const pp=presetPuppet(n); await applyPuppet(pp.d); puppet.rig2=rig2; renderAll(); return 'pcast_'+n+'_'+(rig2?'new':'old'); }); }
  else for (let i=0;i<16;i++) looks.push(async()=>{ const sz=sizes[(i+P)%5], rig2=(i>>1)%2, b=bodies[(i+P)%4]; puppet=defaultPuppet(); setBody(b,true); puppet.rig2=rig2; setSize(sz,true); try{randomizeLook();}catch(e){errs.push('rand '+e.message);}
      if (i%3===0) { const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,['Sophia long','Lauren long','Tied','Ringlets','Flicked','Shaggy'][(i+P)%6]); }
      if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll(); return 'prnd'+P+'_'+String(i).padStart(2,'0'); });
  for (const L of looks) { const tag0=await L(); await wait(5); for (const pz of Object.keys(POSES)) { PZ=POSES[pz]; const tag=tag0+'_'+pz; info.push(desc(tag)); for (const v of [0,1,3,4]) shot(tag,v); PZ=null; } } }
return {errs:errs.slice(0,20),info,imgs};
