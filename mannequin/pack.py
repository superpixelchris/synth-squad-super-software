# The body pack: the mannequin at rest, drawn whole once per view and split into the parts the tool poses, written in the tool's own
# item coordinates so the tool only has to swap pictures. 0 clear, 1 main, 2 shade, 3 line, 4 soft line.
import numpy as np, json, os, sys
from PIL import Image
import mann5 as M, rig as R, landmarks as LMK
H,WW,OX=M.H,M.WW,M.OX
IDX={tuple(M.MAIN):1,tuple(M.MID):2,tuple(M.DARK):3,tuple(M.SOFT):4}
SW={'L':'R','R':'L'}
TANK_QB='R'      # 3/4 behind: the near armhole is on the right
# Heights: a height is a row map of the regular figure (landmarks.HEIGHTS). The body is built at that height (rig.parts_rest) and every garment
# is made on it from its own landmark table. Nothing is resized here.
def view_parts(body,view,height='regular'):
    if view in('f','q'): p,order,art,head,J=R.parts_rest(body,view,height)
    elif view=='b':
        p,order,art,head,J=R.parts_rest(body,'f',height); head=R.head_at(body,'b',height)
        if p.belly is not None: p.belly=np.zeros_like(p.belly)             # (from behind the body hides its belly)
    else:                                                               # 3/4 behind on screen = the 3/4 front mirrored, near and far swapped
        q,order,art,head,J=R.parts_rest(body,'q',height); p={n[:-1]+SW[n[-1]] if n[-1] in 'LR' and n not in('torso','pelvis','neck') else n:M.mir(m) for n,m in q.items()}
        pv={n[:-1]+SW[n[-1]]:(WW-x,y) for n,(x,y) in q.piv.items()}; p=q.like(p,pv)        # (the same body, so the same landmark table; its pivots mirrored with it)
        art={n[:-1]+SW[n[-1]]:a[:,::-1].copy() for n,a in art.items()}; head=R.head_at(body,'qb',height)
        R.PIV.clear(); R.PIV.update(pv)
    far=['uarmR','larmR','handR']; legs=['thighR','calfR','footR','thighL','calfL','footL']; near=['uarmL','larmL','handL']
    if view=='f': order=legs+['pelvis','torso','neck']+far+near
    elif view=='b': order=legs+['uarmR','larmR','uarmL','larmL','pelvis','torso','neck','handR','handL']
    elif view=='q': order=far+legs+['pelvis','torso','neck']+near
    else: order=near+legs+['pelvis','torso','neck']+far                 # 3/4 behind, as the original draws it: the screen-left arm behind the body, the screen-right arm in front
    return p,order,art,head
def build_pack():
    pack={}
    # every body the tool can show: the four adult builds at regular and short height, then the children (landmarks.DRAWN: bodies of their own, in
    # the builds they are drawn in). All go through the same code below; what a body does not get (a breast, a collar drawing wider than its
    # shoulders) is decided by measuring that body, never by its name.
    for body,height in [(b,h) for b in ('regular','thin','big','pregnant') for h in ('regular','short')]+[(b,h) for h in LMK.DRAWN for b in LMK.KID_BUILDS]:
        bk=body+('' if height=='regular' else '|'+height); Ht=LMK.HEIGHTS[height]; pack[bk]={}
        import wear
        pf,_,_,hf=view_parts(body,'f',height); insf=hf[:,:,3]>0                   # what stands on the shoulders is measured once, from the front (wear.on_shoulders)
        for m_ in pf.values(): insf=insf|m_
        stands={k:wear.stands_on(a,pf.lm,insf) for k,a in (('open',wear.collar_art(pf.lm,'f',36,43,'open')),('hood',wear.collar_art(pf.lm,'f',36,43,'hood')),('turtle',wear.turtle(pf.lm,'f',36,43)))}
        for view,tv in (('q','q'),('f','front'),('qb','qback'),('b','back')):
            p,order,art,head=view_parts(body,view,height); p0=p; lm=p0.lm                # (p0: the body's parts at rest, with its landmark table and pivots; every garment is made from them)
            img,spr=R.whole(p,order,art,head); parts={}; ordk=[]
            import wear; ins=head[:,:,3]>0
            for m_ in list(p.values())+list(p.clad.values()): ins=ins|m_      # (with the leg a garment is made on, not only the bare shin: a hem's line is judged against the leg it hangs on)
            wear.INSIDE=ins
            ti=order.index('torso'); bh=np.zeros_like(ins)
            for n_ in order[:ti]:
                if n_[:4] in('uarm','larm','hand'): bh|=p[n_]
            wear.BEHIND=bh
            merged=view in('b','qb')                                    # from behind the tool poses each leg as one piece
            for n in order:
                if n in art: ordk.append('hand'+(SW[n[-1]] if view=='qb' else n[-1]))
                todo=[(n,spr[n])]; own=n in art and p0.own_hand                # (a hand that is the generator's own drawing is a piece like any other; the tool's drawn hand is not in the pack)
                if merged and n.startswith('calf'):                     # ...at rest; bent, it is thigh and calf as in the other views
                    t=spr['thigh'+n[-1]]; m=spr[n].copy(); k=t[:,:,3]>0; m[k]=t[k]; todo.append(('leg'+n[-1],m))
                for n,s in ([] if n in art and not own else todo):
                  if view=='qb': s=s[:,::-1].copy()                       # the tool draws this view mirrored: its pieces are kept the other way round
                  a=s[:,OX:OX+M.W]; assert not s[:,:OX].any() and not s[:,OX+M.W:].any(),(body,view,n)
                  ys,xs=np.where(a[:,:,3]>0); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
                  rowsd=[''.join(str(IDX.get(tuple(a[y,x]),0)) for x in range(x0,x1+1)) for y in range(y0,y1+1)]
                  side=n[-1] if n[-1] in 'LR' and n not in('torso','pelvis','neck') else ''
                  if view=='qb' and side: side=SW[side]
                  key={'calf':'calves','thigh':'thighs','leg':'leg','foot':'foot','uarm':'uarm','larm':'larm','hand':'hand','torso':'torso','pelvis':'hips','neck':'neck'}[n[:-1] if n[-1] in 'LR' and n not in('torso','pelvis','neck') else n]+side
                  parts[key]=[int(x0),int(y0),int(x1-x0+1),rowsd]
                  if not n.startswith('leg') and not own: ordk.append(key)
            # clothes, made on the same parts at rest
            import wear
            na,nb={'f':(36,43),'b':(36,43),'q':(36,45),'qb':(79-45,79-36)}[view]     # the neck where the tool draws it: columns 36 to 43 in front, 36 to 45 at 3/4 (measured in the tool by program, not by eye)
            def put(prefix,spr,names):
                for n in names:
                    s=spr[n]; s=s[:,::-1] if view=='qb' else s; a=s[:,OX:OX+M.W]; assert not s[:,:OX].any() and not s[:,OX+M.W:].any(),(body,view,prefix,n)
                    ys,xs=np.where(a>0); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
                    side=n[-1] if n[-1] in 'LR' else ''; side=SW[side] if view=='qb' and side else side
                    det=''
                    if '+' in n: side0=n[-1] if n[-1] in 'LR' else ''; n0,det=(n[:-1] if side0 else n).split('+'); n=n0+side0; det='+'+det
                    base={'body':'top','us':'usleeve','ls':'lsleeve','seat':'hips','thigh':'thighs','calf':'calves','skirt':'skirt','jacket':'jacket','shoe':'shoe'}[n[:-1] if n[-1] in 'LR' else n]
                    parts[prefix+':'+base+side+det]=[int(x0),int(y0),int(x1-x0+1),[''.join(str(v) for v in a[y,x0:x1+1]) for y in range(y0,y1+1)]]
            gorder={}
            def over(prefix,d):                                         # details: tiny overlays, kept only where they change something
                d={k:a for k,a in d.items() if a.any()}
                if d: put(prefix,{k[0]+'+'+k[1] if not k[0][-1] in 'LR' else k[0][:-1]+'+'+k[1]+k[0][-1]:a for k,a in d.items()},[k[0]+'+'+k[1] if not k[0][-1] in 'LR' else k[0][:-1]+'+'+k[1]+k[0][-1] for k in d])
            for L in ('shorts','knee','full'):
                for kind in ('reg','slim','wide'):
                    spr,o=wear.trousers(p0,L,kind); put('trs:'+L+'|'+kind,spr,o); over('trs:'+L+'|'+kind,wear.trouser_details(lm,spr,o,view))
                    if L=='full': gorder['trs']=o
            for hem in ('crop','waist','hip','long'):
                put('top:'+hem,*wear.top(p0,view,na,nb,'none',hem,'high','body'))        # one high-necked body per hem; the tool cuts the neck out of it
                for sl in ('short','elbow','34','long'):
                    for sf in ('regular','baggy'):                 # each sleeve fit is its own shape (regular keeps the plain key)
                        slk=sl+('' if sf=='regular' else '~'+sf)
                        spr,o=wear.top(p0,view,na,nb,sl,hem,'high','sleeves',sf); put('top:'+slk+'|'+hem,spr,o)
                        if hem=='hip': over('top:'+slk,wear.sleeve_ends(spr,o))
                    if sl=='long' and hem=='hip': gorder['top']=wear.top(p0,view,na,nb,sl)[1]
            def putraw(key,a):
                a=np.asarray(a).astype(np.uint8); a=a[:,::-1] if view=='qb' else a; a=a[:,OX:OX+M.W]
                if not a.any(): return
                ys,xs=np.where(a>0); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
                parts[key]=[int(x0),int(y0),int(x1-x0+1),[''.join(str(v) for v in a[y,x0:x1+1]) for y in range(y0,y1+1)]]
            hb0=wear.top(p0,view,na,nb,'none','hip','high','body')[0]['body']>0
            nfit=lambda nk:wear.neck_for(p0,view,na,nb,nk,hb0)                    # (the neckline this body wears under that name: its own, or the nearest one that fits it)
            for nk in (wear.NECKS if view in('f','q') else ('crew','sweet')): putraw('cut:'+nk,wear.neck_cut(lm,view,na,nb,nfit(nk)))     # holes: the neck openings and the tank cut
            if view in('f','q'):
                for nk in ('crew','v','deep','square','plain','sweet'): putraw('top:top+rim_'+nk,wear.neck_rim(lm,view,na,nb,nfit(nk),hb0))
                for ck in ('open','hood'): putraw('add:collar_'+ck,wear.on_shoulders(wear.collar_art(lm,view,na,nb,ck),lm,stands[ck]))
            putraw('cut:tank',wear.tank_cut(lm,hb0,{'q':'L','qb':TANK_QB}.get(view,'LR'),na,nb))
            # A top with no sleeves, turned. The one body per hem runs on at the far shoulder to meet the far sleeve (wear.top). With no sleeve there is
            # nothing to meet: the run-on stood out above the bare far arm as a spur of one or two pixels. So beside the pieces the pack keeps what the
            # tool needs to wear the same body with bare arms: 'cut', the run-on's pixels, and 'top', the body's own pixels against them as they are
            # drawn on the body made without the run-on (its line and shade at that shoulder). The same for every hem (checked); a dress has no run-on.
            bare=None
            if view in('q','qb'):
                def raw(a):
                    a=np.asarray(a).astype(np.uint8); a=a[:,::-1] if view=='qb' else a; a=a[:,OX:OX+M.W]; ys,xs=np.where(a>0); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
                    return [int(x0),int(y0),int(x1-x0+1),[''.join(str(v) for v in a[y,x0:x1+1]) for y in range(y0,y1+1)]]
                def runon(hem):
                    A=wear.top(p0,view,na,nb,'none',hem,'high','body')[0]['body']; B=wear.top(p0,view,na,nb,'none',hem,'high','body',far=False)[0]['body']
                    c=(A>0)&(B==0); assert not ((B>0)&(A==0)).any(); pd=np.pad(c,1); nearc=np.zeros_like(c)     # (nearc: the run-on and the pixels against it)
                    for dy in range(3):
                        for dx_ in range(3): nearc|=pd[dy:dy+c.shape[0],dx_:dx_+c.shape[1]]
                    return c,np.where((nearc|(A!=B))&(B>0),B,0)                               # (and wherever else the two bodies differ: on the thin small child one pixel of shade two columns away)
                c,t=runon('hip')
                for hem in ('crop','waist','long'):
                    c2,t2=runon(hem); assert (c2==c).all() and (t2==t).all(),(bk,view,hem)
                if c.any(): bare={'cut':raw(c),'top':raw(t)}
            putraw('add:dressfit',wear.dress_fit(p0,view,wear.dress(p0,view,na,nb,'knee')[0]['body']>0)); putraw('add:turtle',wear.on_shoulders(wear.turtle(lm,view,na,nb),lm,stands['turtle']))
            if p0.breast: putraw('torso+bust',wear.skin_bust(lm,view,na,nb))
            for L in ('mini','knee','long'):
                for fl,nm_ in ((3,'a'),(0,'s')): put('skt:'+L+'|'+nm_,*wear.skirt(p0,L,fl))          # flared (A-line) or straight
                put('top:dress_'+L,*wear.dress(p0,view,na,nb,L))                                   # a dress: a top's body that runs on to the hem (high-necked: the tool cuts its neck)
            # (jackets are their original drawings, worn on this body: none are made here)
            td={('top:'+k[1] if k[1] else 'top'):None for k in []}
            for (dn,hem),a in wear.top_details(p0,view,na,nb).items():
                if a.any(): put('top:'+hem if hem else 'top',{'body+'+dn:a},['body+'+dn])
            put('sho:on',*wear.shoes(p0))
            nm=lambda pre,n:pre+':'+{'body':'top','us':'usleeve','ls':'lsleeve','seat':'hips','thigh':'thighs','calf':'calves'}[n[:-1] if n[-1] in 'LR' else n]+((SW[n[-1]] if view=='qb' else n[-1]) if n[-1] in 'LR' else '')
            sv=lambda s:SW[s] if view=='qb' else s
            trs=[nm('trs',n) for n in gorder['trs']]; tb=['top:top']; slv=lambda s:['top:usleeve'+sv(s),'top:lsleeve'+sv(s)]
            full=[]                                                     # one layer order for the dressed figure: each sleeve sits just above its own arm
            for k in ordk:
                if k=='hand'+sv('R'): full+=slv('R')
                if k=='hand'+sv('L'): full+=slv('L')
                full.append(k)
                if k=='neck': full+=['sho:shoe'+sv('R'),'sho:shoe'+sv('L')]+trs+['skt:skirt']+tb+['add:turtle','jkt:jacket']
            if view=='b':                                               # (from behind the arms and their sleeves are under the body; the hands come last)
                full=[k for k in full if not k.startswith('top:') or k=='top:top']; i=full.index('hips'); full[i:i]=slv('R')+slv('L')
            if view in('f','q'): i=full.index('top:top')+1; full[i:i]=['add:dressfit']   # (with the dress's body, under the arms and sleeves: an arm that moves passes over it)
            ordk=full
            dx=dict(p0.off) if view in('q','qb') else {}                      # (where the limbs sit at 3/4: under the turned head)
            jx=dict(R.JX)
            seen={}                                                     # a piece identical to one already kept is stored as a pointer to it ('=key'); the tool follows it once, on loading
            for k in list(parts):
                sig=json.dumps(parts[k],separators=(',',':'))
                if sig in seen: parts[k]='='+seen[sig]
                else: seen[sig]=k
            # what the tool needs to know about this body beside its pictures: the rows taken out of the regular figure and the head's extra drop (so a drawing
            # made at regular height can be worn), the row of each of the tool's joints, its landmark rows, and (for the record) the rig's absolute pivots
            sv2=lambda n:(n[:-1]+SW[n[-1]]) if view=='qb' else n
            piv={sv2(n):[round(float((WW-x if view=='qb' else x)-OX),2),round(float(y),2)] for n,(x,y) in sorted(p0.piv.items())}
            pack[bk][tv]={'order':ordk,'dx':dx,'jx':jx,'parts':parts,'cut':list(Ht.cut),'head':lm.head_top-LMK.BODIES[body].head_top,'joint':R.joint_rows(lm),'lm':lm.rows(),'piv':piv}   # (head: how far the head is below the regular-height body's of the same build)
            if bare: pack[bk][tv]['bare']=bare                                    # (a field of its own beside 'parts': see 'A top with no sleeves, turned')
            if height in LMK.DRAWN: pack[bk][tv]['drawn']=1                     # a body of its own: no row map leads to it from the regular figure, so nothing drawn for an adult can be fitted to it
    return pack
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else M.HERE; pk=build_pack()
    s=json.dumps(pk,separators=(',',':')); open(os.path.join(out,'body_pack.json'),'w').write(s); print(len(s),'bytes')
    for b in pk:
        for v in pk[b]: print(b,v,pk[b][v]['order'],pk[b][v]['dx'])
        break
