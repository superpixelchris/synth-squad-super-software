const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const idx=(cat,n)=>assetList(cat).findIndex(a=>a&&a.n===n); const res=[];
let CAP=null; const orig=viewCollarBack; viewCollarBack=function(out){ if(!CAP){ const nk=out.find(it=>it.slot.id==='neck'&&it.img), hb=out.find(it=>it.hb&&it.img); if(nk&&hb) CAP={nk:viewPix(nk),hb:viewPix(hb),sk:hb.img.skin}; } return orig(out); };
for(let sk=0;sk<SKIN_PALETTE.length;sk++) for(let hc=0;hc<HAIR_PALETTE.length;hc++){ const shared=new Set();
 for(const rig2 of [0,1]) for(const hn of ['Lauren long','Tufts','Curly','Ringlets','Flicked']){ puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=rig2; setSize('regular',true); const H=slotById('hair'); H.vis=true; H.a=idx(H.cat,hn); applyTone('skin',sk); applyTone('hair',hc); renderAll();
  CL(); CAP=null; const c=document.createElement('canvas'); c.width=80;c.height=128; VIEW_FORCE=4; drawPuppet(c.getContext('2d')); VIEW_FORCE=null;
  if(!CAP) continue; const S=new Set(); for(let o=0;o<CAP.nk.d.length;o+=4) if(CAP.nk.d[o+3]>200) S.add(CAP.nk.d[o]+','+CAP.nk.d[o+1]+','+CAP.nk.d[o+2]);
  const d=CAP.hb.d; for(let i=0;i<d.length/4;i++){ const o=i*4; if(d[o+3]>200 && CAP.sk && !CAP.sk[i]) { const k=d[o]+','+d[o+1]+','+d[o+2]; if(S.has(k)) shared.add(k); } } }
 if(shared.size) res.push('SHARE s'+sk+'h'+hc+' '+[...shared].join(' ')); }
return res;
