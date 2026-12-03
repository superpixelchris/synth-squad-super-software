// swskin.js: replay sweep/cover tags (window.__LOOKS_STR, comma list of tags without view) on every skin tone, back views
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const errs=[]; window.reportError=(e,w)=>{errs.push(String(w)+':'+(e&&e.message));};
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const imgs={}, info=[], OUT=window.__OUT;
const shot=(nm,v)=>{CL(); const c=document.createElement('canvas'); c.width=80; c.height=128; const g=c.getContext('2d'); VIEW_FORCE=v;
  try{for(let i=0;i<3;i++){g.clearRect(0,0,80,128); drawPuppet(g);}}catch(e){errs.push(nm+' '+e.message);} VIEW_FORCE=null; imgs[OUT+'/'+nm+'_'+v+'.png']=c.toDataURL();};
const idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n), san=s=>s.replace(/[^A-Za-z0-9_]/g,'-');
const HAIRS=assetList(slotById('hair').cat).map(a=>a&&a.n).filter(Boolean).concat(['(bald)']), HEADS=assetList(slotById('head').cat).map(a=>a&&a.n).filter(Boolean);
const HATS=assetList(slotById('hat').cat).map(a=>a&&a.n).filter(Boolean), NECKS=['Scarf','Bandana','Muffler','Chain','Choker','Necklace','Tie','Bowtie'];
const covs=['-'].concat(HATS,NECKS,['Hood','Hood+Scarf','Beanie+Scarf','Cap+Bandana','Headphones+Muffler','Beard','Beard+Scarf']);
for (const tag of (window.__LOOKS_STR||'').split(',').filter(Boolean)) {
  const p=tag.split('_'); let hn,hd,cv='-',sz,rig2,body='regular',hc;
  if (p[0]==='sw') { hn=HAIRS.find(h=>san(h)===p[1]); hd=HEADS.find(h=>san(h)===p[2]); sz=p[3]; rig2=+p[4].slice(1); body=p[5]; hc=+p[7].slice(1); }
  else { hn=HAIRS.find(h=>san(h)===p[1]); cv=covs.find(c=>san(c)===p[2]); hd=HEADS.find(h=>san(h)===p[3]); sz=p[4]; rig2=+p[5].slice(1); hc=+p[7].slice(1); }
  for (let s=0;s<7;s++) { puppet=defaultPuppet(); setBody(body,true); puppet.rig2=rig2; setSize(sz,true); const H=slotById('hair');
    if (hn==='(bald)') H.vis=false; else { H.vis=true; H.a=idx(H.cat,hn); }
    for(const id of ['beard','mustache','glasses','neckwear','hat','hood']){const q=slotById(id); if(q) q.vis=false;}
    for (const c of cv.split('+')) { if (c==='-') continue; if (c==='Hood') { const q=slotById('hood'); q.vis=true; q.a=0; } else if (NECKS.includes(c)) { const q=slotById('neckwear'); q.vis=true; q.a=idx(q.cat,c); } else if (c==='Beard') { const q=slotById('beard'); q.vis=true; q.a=Math.max(0,q.a); } else { const q=slotById('hat'); q.vis=true; q.a=idx(q.cat,c); } }
    const HD=slotById('head'); HD.a=idx(HD.cat,hd); applyTone('skin',s); applyTone('hair',hc); if(!['child','small'].includes(sz)) puppet.rig2=rig2; renderAll();
    const t=tag+'__s'+s; info.push(t+' '+hn+'|'+hd+'|'+cv); for (const v of [3,4]) shot(t,v); } }
return {errs:errs.slice(0,20),info,imgs};
