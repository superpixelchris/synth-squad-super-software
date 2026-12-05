# THE LANDMARK TABLE. One place that says on which pixel row each part of a body sits. Everything that draws the body or a garment
# (mann5.py, rig.py, garments.py, wear.py) names its rows from this table: a landmark, a landmark plus a few rows, or a span from one
# landmark to another. No file but this one knows that the regular body's waist is on row 65.
#
# How to write a row (see LANDMARKS.md for the reasoning):
#   lm.bust                       a landmark
#   lm.bust-2                     something drawn a fixed distance from a landmark: it goes wherever the landmark goes
#   range(lm.armpit+2,lm.waist+3) something that runs from one landmark to another: it grows and shrinks with the body
#   lm.mid_thigh                  halfway between two landmarks (whole rows, rounded up the body)
# What is NOT a row stays a plain number: widths, columns, pixel counts, radii, tones, a step ("every 4th row").
#
# Rows count down from the top of the 128-row sheet, the same rows the tool uses. A body's table must run in this order.
ROWS=(
 # name            regular  what it is
 ('head_top',        13, "first row of the head drawing"),
 ('neck_top',        39, "first row of the neck under the head (a turtleneck starts one row above it)"),
 ('shoulder',        42, "the shoulder line: first row of the torso, and of every top, dress and jacket"),
 ('arm_top',         45, "first row of the hanging arm (the arm's own slope starts here)"),
 ('shoulder_joint',  47, "the row the tool turns the arm on; a breast begins level with it"),
 ('chest',           50, "the chest at its full width, clear of the shoulder slope: widths are measured here"),
 ('armpit',          52, "first row under the arm's join: a sleeve's cap is above it, the armpit fold starts on it"),
 ('bust',            58, "the bust line: the crescent under each breast (under-bust shade is the row below)"),
 ('elbow',           62, "the elbow joint"),
 ('waist',           65, "the waist: the middle of the narrowest rows of the torso"),
 ('navel',           69, "the navel; the belly's widest row on the pregnant body"),
 ('waistband',       71, "where trousers and skirts begin"),
 ('torso_end',       75, "last row of the torso: a hip-length top ends here"),
 ('wrist',           76, "the wrist joint"),
 ('hip',             82, "the hip joint"),
 ('crotch',          84, "last row of the pelvis: below it the legs are apart"),
 ('hand_end',        85, "last row of the hanging hand"),
 ('knee',            97, "the knee joint"),
 ('ankle',          111, "the ankle joint: a full-length trouser leg ends here"),
 ('floor',          117, "the ground line: last row of the foot"),
)
NAMES=tuple(r[0] for r in ROWS)
ARM=('arm_top','shoulder_joint','elbow','wrist','hand_end')      # the hanging arm's own rows: they interleave with the trunk's, so they are ordered among themselves
class Landmarks:
    """The rows of one body. Read-only: a different body is a different table, never an edited one."""
    __slots__=NAMES+('name',)
    def __init__(self,name,**rows):
        missing=[n for n in NAMES if n not in rows]; extra=[n for n in rows if n not in NAMES]
        assert not missing and not extra,(name,'missing',missing,'unknown',extra)
        for chain in ([n for n in NAMES if n not in ARM or n=='shoulder_joint'],ARM):
            v=[rows[n] for n in chain]; assert all(a<b for a,b in zip(v,v[1:])),(name,'rows out of order',list(zip(chain,v)))
        object.__setattr__(self,'name',name)
        for n in NAMES: object.__setattr__(self,n,int(rows[n]))
    def __setattr__(self,k,v): raise AttributeError('a landmark table is read-only')
    # ---- rows worked out from the landmarks
    @property
    def mid_thigh(self): return (self.crotch+self.knee)//2       # halfway down the thigh: shorts end here (regular: 90)
    @property
    def mid_shin(self): return (self.knee+self.ankle)//2         # halfway down the shin (regular: 104)
    def rows(self): return {n:getattr(self,n) for n in NAMES}
    def moved(self,name,fn):
        """another body's table made from this one: fn(row) -> row, applied to every landmark"""
        return Landmarks(name,**{n:fn(v) for n,v in self.rows().items()})
    def keyed(self,anchor,table):
        """a table of art written as {rows from a landmark: value}, returned as {sheet row: value} for this body"""
        y0=getattr(self,anchor); return {y0+dy:v for dy,v in table.items()}
    def __repr__(self): return 'Landmarks(%s: %s)'%(self.name,', '.join('%s %d'%(n,getattr(self,n)) for n in NAMES))
REGULAR=Landmarks('regular',**{n:v for n,v,_ in ROWS})
# ---- HEIGHTS. The raw art is drawn at regular height. Another height is the regular bare body with whole rows taken out where nobody
# notices (a row map), and its landmark table is the regular table carried through that row map. Clothes are then MADE on that body from
# that table: nothing that is drawn (a cuff, a pocket, a hem) is ever cut.
class Height:
    def __init__(self,name,cut=(),head=0):
        self.name=name; self.cut=tuple(cut); self.head=head            # cut: rows of the regular figure that go (the feet stay on the ground); head: how much further the head drops (a shorter neck)
    def row(self,y): return y+sum(1 for d in self.cut if d>y)          # where a row of the regular figure lands
    def head_drop(self): return len(self.cut)+self.head
    def take(self,a):
        """a shape or picture of the regular figure with the cut rows taken out"""
        import numpy as np
        if not self.cut: return a
        o=np.zeros_like(a)
        for y in range(a.shape[0]):
            if y not in self.cut: o[self.row(y)]=a[y]
        return o
    def lower(self,a):
        """the head: moved down whole"""
        import numpy as np
        n=self.head_drop()
        if not n: return a
        o=np.zeros_like(a); o[n:]=a[:-n]; return o
    def table(self,lm):
        if not self.cut: return lm
        r={n:self.row(v) for n,v in lm.rows().items()}; r['head_top']=lm.head_top+self.head_drop()
        r['elbow']=elbow_row(r['arm_top'],r['wrist'])                  # (a joint is placed by its rule on the body it belongs to, not carried over)
        return Landmarks(lm.name+'|'+self.name,**r)
SHOULDER_R=3.5                                                         # the shoulder is a ball of this radius whose top is the top of the arm (PIVOTS.md rule 4): half the adult arm's width
def elbow_row(arm_top,wrist,r=SHOULDER_R):
    # PIVOTS.md rule 5: the elbow is halfway between the shoulder's pivot and the wrist, on a whole row (regular: 62.25 -> 62; short: 70.75 -> 71)
    # r: the shoulder ball's radius on this body (half its arm's width: a child's arm is 5 wide, so 2.5)
    return int((arm_top+r+wrist)/2+0.5)
assert elbow_row(REGULAR.arm_top,REGULAR.wrist)==REGULAR.elbow
# short (design A, Frank's own proportions): two rows from the chest and upper arm, one from the waist and forearm, four from the thigh,
# three from the shin; the head four lower still. The same rows the tool takes out of a drawing made at regular height.
HEIGHTS={'regular':Height('regular'),'short':Height('short',(54,55,69,87,88,89,90,103,104,105),4)}
SHORT=HEIGHTS['short'].table(REGULAR)
# thin, big and pregnant are drawn on the same rows as regular (measured: every part starts and ends on the same row, every joint is on the same row)
BODIES={'regular':REGULAR,'thin':REGULAR,'big':REGULAR,'pregnant':REGULAR}
# ---- CHILDREN (5a). A child is not a row map of the adult: it is a body of its own, drawn by rule on its own table (mann5.kid_build), with the
# adult head on a shorter neck. Its size is chosen where an adult's height is ('child', 'small' beside 'regular', 'short'), and its build is
# regular or thin (KID_BUILDS: there is no pregnant child, and no big child yet). Feet on the same ground line as every other body.
#   child: 80 rows, 3.0 heads (about 7 to 10 years).   small: 62 rows, 2.3 heads (about 3 to 5 years).
# How the rows were chosen is in LANDMARKS.md section 8. 'bust' on a child is the chest line (where a print or a pocket sits): there is no breast art.
KID_ARM_R=2.5                                                          # a child's arm is 5 wide: its shoulder ball is half of that
CHILD=Landmarks('child',head_top=38,neck_top=64,shoulder=66,arm_top=68,shoulder_joint=69,chest=71,armpit=73,bust=76,elbow=81,waist=81,navel=84,
                waistband=86,torso_end=89,wrist=91,hip=95,crotch=97,hand_end=97,knee=103,ankle=112,floor=117)
SMALL=Landmarks('small',head_top=56,neck_top=82,shoulder=83,arm_top=85,shoulder_joint=86,chest=88,armpit=90,bust=91,elbow=94,waist=94,navel=96,
                waistband=97,torso_end=99,wrist=100,hip=103,crotch=105,hand_end=104,knee=108,ankle=113,floor=117)
DRAWN={'child':CHILD,'small':SMALL}                                    # sizes that are their own drawn body (not a row map of the regular figure)
KID_BUILDS=('regular','thin')
for _n,_t in DRAWN.items():
    HEIGHTS[_n]=Height(_n)                                             # (nothing is taken out of a drawn body: its row map is the identity)
    assert _t.floor==REGULAR.floor and _t.elbow==elbow_row(_t.arm_top,_t.wrist,KID_ARM_R),_n
    assert _t.shoulder_joint-_t.arm_top==KID_ARM_R-1.5                 # (the tool's shoulder joint sits 1.5 rows above the ball's centre on every body: jx is the same for all)
def for_body(body,height='regular'):
    if height in DRAWN:
        assert body in KID_BUILDS,(body,height,'no such build for a child'); return DRAWN[height]
    return HEIGHTS[height].table(BODIES[body])
class Parts(dict):
    """A body's parts at rest (name -> shape on the sheet) that know which body they are:
       .lm  the body's landmark table      .piv  its pivots in sheet coordinates (joint name -> (x,y))
    Every garment is made from one of these, so it is made on that body's rows and turns on that body's joints.
    Garments also read from them what is the body's own beside its rows: .shoulder_r (the shoulder ball's radius), .slope (the arm's shoulder slope:
    rows below the arm's top and how far in its outer side sits), .breast (whether the body has breasts: a child has none),
    .own_hand: the hand is the generator's own drawing (a child's), not the tool's drawn hand.  .off: how far each limb sits from its front place in this view.
    .belly: None on a body without one. On a body with a belly (the pregnant one): the shape of the belly where it is a form drawn ON the trunk in this view
    (from the front: mann5.belly_front), and an empty shape where it is not (turned, it is in the trunk's outline; from behind, hidden). A garment on the
    hips sits under the belly; a garment over the trunk shows it by its shade.
    .clad: the shin and foot pieces of the leg a garment is made on ('calfL', 'footL', ...): the leg as it falls from the knee. The parts themselves are the
    bare leg, whose shin has a calf and an ankle and stands clear of the other one (mann5.shin). Read a leg for a garment with .worn(name)."""
    def __init__(self,parts,lm,piv=None,shoulder_r=SHOULDER_R,slope=None,breast=True,own_hand=False,off=None,belly=None,clad=None):
        super().__init__(parts); self.lm=lm; self.piv=dict(piv or {}); self.shoulder_r=shoulder_r; self.slope=slope; self.breast=breast; self.own_hand=own_hand; self.off=dict(off or {}); self.belly=belly
        self.clad=dict(clad or {})
    def worn(self,name):
        """the part a garment is made on: the clad leg below the knee, the part itself everywhere else"""
        return self.clad.get(name,self[name])
    def like(self,parts,piv):
        """the same body seen another way (mirrored): other shapes and pivots, the same table and build"""
        sw={'L':'R','R':'L'}
        return Parts(parts,self.lm,piv,self.shoulder_r,self.slope,self.breast,self.own_hand,self.off,None if self.belly is None else self.belly[:,::-1].copy(),
                     {n[:-1]+sw[n[-1]]:m[:,::-1].copy() for n,m in self.clad.items()})
def check(p,head=None):
    """the table must describe the body it is used with: each part starts and ends on the row the table says"""
    import numpy as np
    lm=p.lm; ext=lambda m:(int(np.where(m.any(1))[0][0]),int(np.where(m.any(1))[0][-1]))
    want={'torso':(lm.shoulder,lm.torso_end),'neck':(lm.neck_top,lm.shoulder+3)}
    for k,(a,b) in want.items(): assert ext(p[k])==(a,b),(lm.name,k,ext(p[k]),(a,b))
    assert ext(p['pelvis'])[1]==lm.crotch,(lm.name,'pelvis',ext(p['pelvis']))
    for s in 'LR':
        assert ext(p['uarm'+s])[0]==lm.arm_top and ext(p['hand'+s])[1]==lm.hand_end and ext(p['foot'+s])[1]==lm.floor,(lm.name,s)
    if head is not None: assert int(np.where((head[:,:,3]>0).any(1))[0][0])==lm.head_top,(lm.name,'head')
    for j,row in (('elbow',lm.elbow),('knee',lm.knee),('ankle',lm.ankle),('hip',lm.hip)):
        for s in 'LR': assert p.piv[j+s][1]==row,(lm.name,j+s,p.piv[j+s],row)
if __name__=='__main__':
    for n,v,what in ROWS: print('%-15s %4d %4d  %s'%(n,v,getattr(SHORT,n),what))
    print('%-15s %4d  %s'%('mid_thigh',REGULAR.mid_thigh,'(worked out) halfway from crotch to knee'))
    print('%-15s %4d  %s'%('mid_shin',REGULAR.mid_shin,'(worked out) halfway from knee to ankle'))
