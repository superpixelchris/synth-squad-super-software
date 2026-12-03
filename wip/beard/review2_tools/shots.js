window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT, PART=window.__PART|0, stats={cb:0,cut:0,second:0,mergeOK:0,mergeMiss:0,flip:0,noSkin:0,hm:0,hmNoSkm:0,hmNC:0};
// instrumentation (observes only; the branch's own functions do the work)
let curTag='';
if (typeof viewCollarBack==='function') { const o=viewCollarBack; viewCollarBack=function(out){ stats.cb++; const hb=out.find(it=>it.hb);
  if(hb){ if(hb.flip) stats.flip++; if(hb.napeCut){ stats.second++; const P=viewPix(hb); if(hb.napeCut.x===hb.x&&hb.napeCut.y===hb.y&&hb.napeCut.w===P.w&&hb.napeCut.h===P.h) stats.mergeOK++; else { stats.mergeMiss++; info.push('MERGEMISS '+curTag+' nc '+[hb.napeCut.x,hb.napeCut.y,hb.napeCut.w,hb.napeCut.h]+' hb '+[hb.x,hb.y,P.w,P.h]); } } if(!(hb.img&&hb.img.skin)) stats.noSkin++; }
  const r=o(out); const hb2=r.find(it=>it.hb); if(hb2&&hb2.napeCut&&hb2!==hb) stats.cut++; return r; }; }
if (typeof viewBackHeadMatch==='function') { const o=viewBackHeadMatch; viewBackHeadMatch=function(out){ stats.hm++; const hb=out.find(it=>it.hb&&it.img&&!it.lost&&!it.ed); if(hb){ if(!hb.img.skin){ stats.hmNoSkm++; info.push('HMNOSKIN '+curTag);} if(hb.napeCut) stats.hmNC++; } return o(out); }; }
const shot=(nm,v)=>{curTag=nm+'_'+v; CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v; try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const wait=ms=>new Promise(q=>setTimeout(q,ms)), idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n);
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
if (PART===0) { for (const n of ['Roddy','Timi','Sophia','Frank','Charles','Lauren','Darrick']) { const pp=presetPuppet(n); if(!pp){info.push(n+' none');continue;}
  for (const rig2 of [0,1]) for (const h of ['regular','short']) { await applyPuppet(pp.d); puppet.rig2=rig2; puppet.height=h; renderAll(); await wait(10); for (const v of [0,1,3,4]) shot('cast_'+n+'_'+h+'_'+(rig2?'new':'old'),v); } } }
else if (PART<=5) { let seed = 777001+PART*31; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  const sizes=['regular','short','teen','child','small'], bodies=['regular','thin','big','pregnant'];
  for (let i=0;i<34;i++) { const sz=sizes[(i+PART)%5], rig2=((i>>1)+PART)%2, b=bodies[(i*3+PART)%4];
    puppet=defaultPuppet(); setBody(b,true); puppet.rig2=rig2; setSize(sz,true); try{randomizeLook();}catch(e){errs.push('rand '+e.message);} if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll(); await wait(5);
    const tag='rnd'+PART+'_'+String(i).padStart(2,'0'); info.push(tag+' '+pupSize()+' '+puppet.body+' rig2='+puppet.rig2+' head:'+nm('head')+' hair:'+nm('hair')+' hb:'+nm('hairback')+' beard:'+nm('beard')+' neck:'+nm('neckwear')+' top:'+nm('top')+' jk:'+nm('jacket')+' hat:'+nm('hat'));
    for (const v of [0,1,3,4]) shot(tag,v); } }
else { // colour sweep: 3 heads x 15 hairstyles x 7 skins x hair colours 1 and 3 (the two that share a skin palette colour), behind and 3/4 behind (+front on a third)
  const H0=slotById('hair'), all=assetList(H0.cat).map((a,i)=>a?[a.n,i]:null).filter(Boolean);
  const want=['Ringlets','Flicked','Lauren long','Sophia long','Curly','Tufts','Balding','Crew','Afro','Bob','Ponytail','Bun','Mohican','Slicked back','Pixie','Long','Braids','Buzz','Wavy','Dreads'];
  let hairs=want.map(n=>all.find(a=>a[0]===n)).filter(Boolean); for(const a of all){ if(hairs.length>=15) break; if(!hairs.includes(a)) hairs.push(a); } hairs=hairs.slice(0,15);
  const heads=['Jowly','Cleft','Oval'], sizes=['regular','short','child','small','teen']; let k=0; const NP=4, P=PART-6;
  for (const hd of heads) for (const [hn,hi] of hairs) { const g=k++; if(g%NP!==P) continue; for (let sk=0;sk<7;sk++) for (const hc of [1,3]) { const kk=sk;
    const sz=sizes[g%5], rig2=(['child','small'].includes(sz)?1:(g>>1)%2);
    puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=rig2; setSize(sz,true); const H=slotById('hair'); H.vis=true; H.a=hi; const T=slotById('hat'); if(T)T.vis=false;
    for(const id of ['beard','mustache','glasses']){const s=slotById(id); if(s) s.vis=false;}
    const HD=slotById('head'); const hix=idx(HD.cat,hd); if(hix<0) errs.push('nohead '+hd); HD.a=hix; applyTone('skin',sk); applyTone('hair',hc); if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll();
    const tag=['col',hd,hn.replace(/[^A-Za-z0-9]/g,'-'),sz,'r'+puppet.rig2,'s'+sk+'h'+hc].join('_'); info.push(tag);
    for (const v of (sk===0?[1,3,4]:[3,4])) shot(tag,v); } } }
return {errs:errs.slice(0,20),info,imgs,stats};
