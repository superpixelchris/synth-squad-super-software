// review-4 shots. node drv.js HTML OUT PART rv4.js
// PART 0 cast; 1-8 random looks (own seeds); 10-17 hair x head sweep; 20-23 hair x hat/neckwear; 30-31 posed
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
const HAIRS=assetList(slotById('hair').cat).map(a=>a&&a.n).filter(Boolean), HEADS=assetList(slotById('head').cat).map(a=>a&&a.n).filter(Boolean);
const HATS=assetList(slotById('hat').cat).map(a=>a&&a.n).filter(Boolean), NECKS=['Scarf','Bandana','Muffler','Chain','Choker','Necklace','Tie','Bowtie'];
const SZ=[['regular',0],['regular',1],['short',0],['short',1],['teen',1],['child',1],['small',1]];
const setLook=(hn,hd,sz,rig2,body,cv,sk,hc)=>{ puppet=defaultPuppet(); setBody(body,true); puppet.rig2=rig2; setSize(sz,true); const H=slotById('hair');
  if (hn==='(bald)') H.vis=false; else { H.vis=true; H.a=idx(H.cat,hn); }
  for(const id of ['beard','mustache','glasses','neckwear','hat','hood']){const s=slotById(id); if(s) s.vis=false;}
  for (const c of (cv||'-').split('+')) { if (c==='-') continue; if (c==='Hood') { const s=slotById('hood'); s.vis=true; s.a=0; } else if (NECKS.includes(c)) { const s=slotById('neckwear'); s.vis=true; s.a=idx(s.cat,c); } else if (c==='Beard') { const s=slotById('beard'); s.vis=true; s.a=Math.max(0,s.a); } else { const s=slotById('hat'); s.vis=true; s.a=idx(s.cat,c); } }
  const HD=slotById('head'); HD.a=idx(HD.cat,hd); applyTone('skin',sk); applyTone('hair',hc); if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll(); };
const POSES={ out:{ armL_u: 95, armR_u: -95 }, nod:{ head: 7, armL_u: -30, armR_u: 25 }, reach:{ armL_u: 140, armL_f: 40, armR_u: -20, legR_t: 20 } };
if (PART===0) { for (const n of ['Roddy','Timi','Sophia','Frank','Charles','Lauren','Darrick']) { const pp=presetPuppet(n); if(!pp){info.push(n+' none');continue;}
  for (const rig2 of [0,1]) for (const h of ['regular','short']) { await applyPuppet(pp.d); puppet.rig2=rig2; puppet.height=h; renderAll(); await wait(10); const t='cast_'+n+'_'+h+'_'+(rig2?'new':'old'); info.push(desc(t)); for (const v of [0,1,3,4]) shot(t,v); } } }
else if (PART>=1 && PART<=8) { let seed = 424243+PART*6971; Math.random = () => { seed = (seed * 48271) % 2147483647; return (seed - 1) / 2147483646; };
  for (let i=0;i<30;i++) { const sz=sizes[(i+3*PART)%5], rig2=((i>>1)+PART)%2, b=bodies[(i*3+PART)%4];
    puppet=defaultPuppet(); setBody(b,true); puppet.rig2=rig2; setSize(sz,true); try{randomizeLook();}catch(e){errs.push('rand '+e.message);} if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll(); await wait(5);
    const tag='r4_'+PART+'_'+String(i).padStart(2,'0'); info.push(desc(tag)); for (const v of [0,1,3,4]) shot(tag,v); } }
else if (PART>=10 && PART<=17) { const P=PART-10; let k=0;
  for (const hn of HAIRS.concat(['(bald)'])) for (const hd of HEADS) { const g=k++; if (g%8!==P) continue;
    const hh=Math.imul(g+3301,2246822519)>>>0;
    for (const j of [0,1]) { const [sz,rig2]= j===0 ? SZ[hh%2] : SZ[2+((hh>>>4)%5)], body = ['regular','thin','big','pregnant'][(hh>>>8)%4], sk=[1,3,5,0,2,4,6][(hh>>>11)%7], hc=(hh>>>14)%6;
      const bd = ['child','small'].includes(sz) ? ['regular','thin'][(hh>>>8)%2] : body;
      setLook(hn,hd,sz,rig2,bd,'-',sk,hc);
      const tag=['sw',hn,hd,sz,'r'+puppet.rig2,bd,'s'+sk,'h'+hc].join('_').replace(/[^A-Za-z0-9_]/g,'-'); info.push(desc(tag)); for (const v of (g%3===0?[0,1,3,4]:[3,4])) shot(tag,v); } } }
else if (PART>=20 && PART<=23) { const P=PART-20; let k=0;
  const covs=HATS.concat(NECKS).concat(['Hood','Hood+Scarf','Beanie+Scarf','Cap+Bandana','Headphones+Muffler','Beard','Beard+Scarf']);
  for (const hn of HAIRS) for (const cv of covs) { const g=k++; if (g%4!==P) continue; const hh=Math.imul(g+911,2654435761)>>>0;
    const hd=HEADS[hh%HEADS.length], [sz,rig2]=SZ[(hh>>>5)%7], sk=[0,1,2,3,4,5,6][(hh>>>9)%7], hc=(hh>>>12)%6;
    setLook(hn,hd,sz,rig2,'regular',cv,sk,hc);
    const tag=['cv',hn,cv,hd,sz,'r'+puppet.rig2,'s'+sk,'h'+hc].join('_').replace(/[^A-Za-z0-9_]/g,'-'); info.push(desc(tag)); for (const v of (g%4===0?[0,1,3,4]:[3,4])) shot(tag,v); } }
else if (PART>=30) { const P=PART-30; let seed = 8675309+P*15485863; Math.random = () => { seed = (seed * 48271) % 2147483647; return (seed - 1) / 2147483646; };
  const looks=[];
  if (P===0) { for (const n of ['Roddy','Timi','Sophia','Frank','Charles','Lauren','Darrick']) looks.push(async()=>{ const pp=presetPuppet(n); await applyPuppet(pp.d); puppet.rig2=1; renderAll(); return 'pcast_'+n; }); }
  else for (let i=0;i<14;i++) looks.push(async()=>{ const sz=sizes[i%5], rig2=(i>>1)%2, b=bodies[i%4]; puppet=defaultPuppet(); setBody(b,true); puppet.rig2=rig2; setSize(sz,true); try{randomizeLook();}catch(e){errs.push('rand '+e.message);}
      if (i%2===0) { const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,['Buns','Topknot','Ponytail','Mohican','Updo','Rattail','Cornrows'][(i>>1)%7]); }
      if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll(); return 'p4_'+String(i).padStart(2,'0'); });
  for (const L of looks) { const tag0=await L(); await wait(5); for (const pz of Object.keys(POSES)) { PZ=POSES[pz]; const tag=tag0+'_'+pz; info.push(desc(tag)); for (const v of [0,1,3,4]) shot(tag,v); PZ=null; } } }
return {errs:errs.slice(0,20),info,imgs};
