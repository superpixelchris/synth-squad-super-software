window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT, PART=window.__PART|0;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v; try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const wait=ms=>new Promise(q=>setTimeout(q,ms));
const nm = id => { const s = slotById(id); return s && s.vis !== false && s.a >= 0 ? (assetList(s.cat || id)[s.a] || {}).n : '-'; };
if (PART===0) { for (const n of ['Roddy','Timi','Sophia','Frank','Charles','Lauren','Darrick']) { const pp=presetPuppet(n); if(!pp){info.push(n+' none');continue;}
  for (const rig2 of [0,1]) for (const h of ['regular','short']) { await applyPuppet(pp.d); puppet.rig2=rig2; puppet.height=h; renderAll(); await wait(10); for (const v of [0,1,3,4]) shot('cast_'+n+'_'+h+'_'+(rig2?'new':'old'),v); } } }
else { let seed = 1000+PART; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  const sizes=['regular','short','teen','child','small'], bodies=['regular','thin','big','pregnant'];
  for (let i=0;i<40;i++) { const sz=sizes[i%5], rig2=(Math.floor(i/5)%2), b=bodies[Math.floor(i/10)%4];
    puppet=defaultPuppet(); setBody(b,true); puppet.rig2=rig2; setSize(sz,true); try{randomizeLook();}catch(e){errs.push('rand '+e.message);} if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll(); await wait(10);
    const tag='rnd'+PART+'_'+String(i).padStart(2,'0'); info.push(tag+' '+pupSize()+' '+puppet.body+' rig2='+puppet.rig2+' head:'+nm('head')+' hair:'+nm('hair')+' beard:'+nm('beard')+' mus:'+nm('mustache')+' neck:'+nm('neckwear')+' top:'+nm('top')+' jk:'+nm('jacket')+' hat:'+nm('hat'));
    for (const v of [0,1,3,4]) shot(tag,v); } }
return {errs:errs.slice(0,20),info,imgs};
