// which item draws each pixel in rows y0..y1 (last opaque in the final view list)
window.toast=()=>{}; try{$('autoBlink').checked=false;}catch(e){} blinking=false;
const info=[]; const HI=__HAIR__, SZ='__SZ__', V=__V__, Y0=__Y0__, Y1=__Y1__;
const CL=()=>{for(const n of ['shadeCache','cache','viewMemo','headMatchMemo','hatMaskCache','hatBaseCache','maskMemo','ruleCache','pixMemo','taperMemo','speckMemo','heightCache','rig2Memo']){try{const m=eval(n); if(m&&m.clear)m.clear();}catch(e){}}};
const oV=viewItems; let last=null;
window.viewItems=function(items,v){const r=oV(items,v); last=r; return r;}; window.__noop=1;
puppet=defaultPuppet(); setBody('regular',true); puppet.rig2=1; setSize(SZ,true); const H=slotById('hair'); if(HI>=0){H.vis=true; H.a=HI;} else H.vis=false; for(const id of ['beard','mustache','glasses','hat']){const s=slotById(id); if(s) s.vis=false;} renderAll();
CL(); const c=document.createElement('canvas'); c.width=80;c.height=128; VIEW_FORCE=V; const NDR=__ND__; for(let i=0;i<NDR;i++){c.getContext('2d').clearRect(0,0,80,128); drawPuppet(c.getContext('2d'));} VIEW_FORCE=null; const px=c.getContext('2d').getImageData(26,0,28,128).data; for(let Y=Y0;Y<Y1;Y++){let s='';for(let X=0;X<28;X++){s+=px[(Y*28+X)*4+3]>127?'#':'.';} info.push('final '+Y+' '+s);}
const its=last.filter(it=>it&&it.img&&!it.lost); const code={}; const L='abcdefghijklmnopqrstuvwxyz0123456789';
its.forEach((it,i)=>{const k=it.slot.id+(it.hb?'*':'')+(it.side||''); if(!(k in code)) code[k]=L[Object.keys(code).length];});
info.push(JSON.stringify(code)); info.push(its.map(it=>it.slot.id+(it.hb?'*':'')+' x'+it.x+' y'+it.y+(it.flip?' F':'')).join(' | '));
for(let Y=Y0;Y<Y1;Y++){let s='';for(let X=26;X<54;X++){let ch='.'; for(const it of its){const P=viewPix(it), x=X-it.x, y=Y-it.y; if(x>=0&&y>=0&&x<P.w&&y<P.h&&P.d[(y*P.w+x)*4+3]>127) ch=code[it.slot.id+(it.hb?'*':'')+(it.side||'')];} s+=ch;} info.push(Y+' '+s);}
return info.join('\n');
