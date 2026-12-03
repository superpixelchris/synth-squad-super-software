window.toast = () => {}; blinking = false; try{$('autoBlink').checked=false;}catch(e){} const imgs = {}, info={};
const HG=new Set(['hairback','earR','head','earL','feature','scar','whites','pupils','lids','nose','mouth','lips','beard','mustache','brows','hair','nosering','earring','glasses','hat']);
const V=(id,v)=>{const s=slotById(id); if(!s) return; if(v===-1){s.vis=false;return;} s.vis=true; s.a=typeof v==='number'?v:assetList(s.cat).findIndex(a=>a&&a.n===v); };
const LOOKS=[['bald',-1,-1],['Afro','Afro',-1],['Sophia_long','Sophia long',-1],['Ponytail','Ponytail',-1],['Cap','Crew','Cap'],['Hijab',-1,'Hijab'],['Beanie','Bob','Beanie']];
for (const [name,hair,hat] of LOOKS) {
  puppet = defaultPuppet(); setBody('regular', true); setHeight('regular',true); puppet.rig2=1;
  for (const id of ['beard','mustache','glasses','neckwear','feature']) V(id,-1);
  V('hair',hair); V('hat',hat);
  const hb=slotById('hairback'); if(hb){ const i=typeof hair==='string'?assetList('hairback').findIndex(a=>a&&a.n===hair):-1; if(i>=0){hb.vis=true;hb.a=i;} else hb.vis=false; }
  renderAll(); await new Promise(q => setTimeout(q, 60));
  info[name]={hair:(assetList('hair')[slotById('hair').a]||{}).n, hairvis:slotById('hair').vis, hat:(assetList('hat')[slotById('hat').a]||{}).n, hatvis:slotById('hat').vis, hb:hb&&hb.vis};
  for (const [v, k] of [[0, 'q'], [1, 'f'], [3,'qb'], [4, 'b']]) for (const layer of ['back','front','all']) {
    const c = document.createElement('canvas'); c.width = 80; c.height = 128; VIEW_FORCE = v; const x=c.getContext('2d');
    const keep=RENDER_FILTER;
    RENDER_FILTER = layer==='all' ? null : (it, items) => { if(!HG.has(it.slot.id)) return false; const t=items.findIndex(i=>i.slot.id==='torso'); const b=items.indexOf(it)<t; return layer==='back'?b:!b; };
    try{ drawPuppet(x); x.clearRect(0, 0, 80, 128); drawPuppet(x); } finally { RENDER_FILTER=keep; VIEW_FORCE = null; }
    imgs[name + '_' + k + '_' + layer + '.png'] = c.toDataURL(); } }
return { imgs, info };
