# children_clothed.png: every figure is the tool's own render (test build of stage 5c), enlarged 4x with no smoothing
from PIL import Image, ImageDraw, ImageFont
P='/tmp/claude-0/-home-claude/23f4d53e-8966-5e7a-aae1-4b221a3000ba/scratchpad/c5/pic/'; Z=4; BG=(207,214,223,255); INK=(34,34,51); SUB=(74,82,104)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s); FB=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
W=3200; S=Image.new('RGBA',(W,9000),BG); d=ImageDraw.Draw(S); y=30
def fig(name,x,yy,box):
    im=Image.open(P+name+'.png').convert('RGBA').crop(box); S.alpha_composite(im.resize((im.width*Z,im.height*Z),Image.NEAREST),(x,yy)); return im.width*Z,im.height*Z
def title(t,sub=None):
    global y
    d.text((40,y),t,fill=INK,font=FB(34)); y+=46
    if sub:
        for line in sub.split('\n'): d.text((40,y),line,fill=SUB,font=F(22)); y+=30
    y+=8
title('Children in the tool, wearing made clothes (stage 5c, not released)','Every figure is the tool\'s own render, 4x. Bodies exactly as approved in 5b; adult head unchanged. Clothes are made on each child body by the same garment code as the adults.')
LOOKS=[('tee','T-shirt, jeans'),('long','Long sleeve, slim trousers'),('tank','Tank, shorts'),('dress','Dress'),('skirt','Striped sleeves, mini skirt'),('shorts','Polo with pocket, cargo shorts'),('hood','Hoodie (baggy), joggers'),('knit','Cable knit (pattern), long skirt'),('shirt','Shirt, belted trousers'),('plaid','Tank with print, plaid wide trousers')]
CW=52
for size,sn,y0,y1 in (('child','Child',22,120),('small','Small child',40,120)):
    for body in ('regular','thin'):
        d.text((40,y),'%s, %s build: front, 3/4, behind'%(sn,body),fill=INK,font=FB(26)); y+=38
        for r in range(2):
            for i,(n,lab) in enumerate(LOOKS[r*5:r*5+5]):
                x=40+i*(3*CW*Z+6)
                for j,v in enumerate('fqb'): fig('m_%s_%s_%s_%s'%(n,size,body,v),x+j*CW*Z,y,(14,y0,66,y1))
                d.text((x+8,y+(y1-y0)*Z+2),lab,fill=SUB,font=F(19))
            y+=(y1-y0)*Z+34
        y+=10
title('Posed, in the tool: walk, arms up, sit','The same joints rules as the adults; each child turns on its own pivots (the pack\'s), checked against the tool by program.')
for size,sn in (('child','Child'),('small','Small child')):
    d.text((40,y),sn,fill=INK,font=FB(26)); x=230
    for n in ('tee','dress','hood'):
        for pn in ('walk','up','sit'): w,h=fig('p_%s_%s_%s'%(n,size,pn),x,y,(22,22 if size=='child' else 40,96,134)); x+=w
        x+=20
    y+=h+16
title('The size control: Regular | Short | Teen | Child | Small child','One character, front and 3/4. Teen is the short body in the thin build (no new art). Child and Small child switch the new body on.')
x=40
for size,lab in (('regular','Regular'),('short','Short'),('teen','Teen'),('child','Child'),('small','Small child')):
    for v in 'fq': w,h=fig('s_%s_%s'%(size,v),x,y,(14,8,66,120)); x+=w
    d.text((x-2*w+60,y+h+2),lab,fill=INK,font=FB(24)); x+=40
y+=h+50
title('Findings and decisions (each needs a yes or no from the user)')
def row(label,text,figs,box=(14,8,66,120)):
    global y
    d.text((40,y),label,fill=INK,font=FB(24)); yy=y+34
    for line in text.split('\n'): d.text((40,yy),line,fill=SUB,font=F(21)); yy+=28
    x=1270; h=0
    for name,cap,bx in figs:
        w,h=fig(name,x,y,A); d.text((x+4,y+h+2),cap,fill=SUB,font=F(18)); x+=w+14
    y=max(yy,y+h+30 if figs else yy)+26
A=(14,8,66,120); C=(14,34,66,120); Sm=(14,52,66,120)
row('1. Collars and the turtleneck band are not drawn on children','The shirt collar, the hood collar and the turtleneck band are adult drawings, 17 to 22 pixels wide;\na child\'s shoulder line is 12 to 16. A child wears the neck opening, buttons, strings and pouch\nwithout them. Decision: draw child-size collars (3 small drawings), or leave as is?\nRecommended: leave for now, draw with the jackets.',
    [('f_new_shirt_regular','adult shirt',A),('f_new_shirt_child','child',C),('f_new_shirt_small','small',Sm),('f_new_hood_regular','adult hoodie',A),('f_new_hood_child','child',C),('f_new_hood_small','small',Sm),('f_new_mock_regular','adult mock neck',A),('f_new_mock_child','child',C)])
row('2. Nothing drawn for an adult is worn by a child','Left off on Child and Small child: jackets, capes, hoods, neckwear, badges, mantles, tattoos.\nCast tops, sleeves and trousers (worn drawings on adults) become the made garment in the same\ncolour and length. Shoes become one made shoe in the worn shoe\'s colours (every style the same).\nHats, hair, glasses and props stay. Recommended: keep until jackets are made for children.',
    [('f_new_jack_regular','adult',A),('f_new_jack_child','child',C),('f_new_jack_small','small',Sm),('f_new_jack_child_q','child 3/4',C)])
row('3. Wide necklines','A scoop (deep) neck is wider than a child\'s shoulders: a child wears the V under that name.\nA strapless (sweetheart) top needs a bust: a child wears a square neck with straps.\nNo breast art on children. Recommended: keep.',
    [('f_new_scoop_regular','adult scoop',A),('f_new_scoop_child','child: V',C),('f_new_sweet_regular','adult sweetheart',A),('f_new_sweet_child','child: square',C)])
row('4. One hand','A child has one small relaxed hand (the generator\'s, as approved). The hand gestures\n(pointing, fist, thumbs up...) are adult drawings and all show the relaxed hand on a child.\nDecision for later: draw small gesture hands?',
    [('f_new_point_regular','adult pointing',A),('f_new_point_child','child',C)])
row('5. Found, NOT changed on adults: buttons and ribbing run onto the trousers','In 5b (and still, on adults) any long-sleeved made top takes its buttons and ribbed hem from the LONG hem, whatever\nits length: a button stub or a row of ribbing 7 rows below the hem, on the trousers. A naming clash in the tool\n(sleeve "long" / hem "long"). Children do not have it. Fixing it on adults is one word, but it changes 14 of the\n80 seeded looks (only those rows), so it is left for the user: fix it on adults too? Recommended: yes.',
    [('f_new_pull_regular','adult (as 5b)',A),('f_new_shirt_regular','adult (as 5b)',A),('f_new_pull_child','child',C),('f_new_shirt_child','child',C)])
row('6. Found, NOT changed on adults: a prop does not follow the Short body\'s hand','On the Short body (today\'s and the new one) a prop stays on the regular body\'s hand row, 7 rows above the short hand.\nOn a child the socket goes with its bone (a prop is in the child\'s hand; the prop itself is not resized).\nThe same rule would put it in the short adult\'s hand: one line, but it moves props in existing scenes with a short\ncharacter (Frank). Decision: apply it to Short too? Recommended: yes.',
    [('f_prop_short','short (as 5b)',A),('f_prop_child','child',C)])
row('7. Found and fixed: a figure took its joint offsets from the figure drawn before it','The new body\'s joint offsets were set at the end of a drawing, so the next drawing began with the last one\'s: a character on today\'s body,\ndrawn straight after a new-body figure (a child thumbnail in the size chooser did it), had the toe of its shoe cut 2 pixels off (4 to 7 pixels wrong).\nThey are now set at the start of each drawing. No picture: the cast and the 80 looks, drawn alone, are unchanged.',[])
row('8. Sizes and numbers','Size control: Regular | Short | Teen | Child | Small child. Child sizes come in regular and thin; Big and Pregnant are greyed out on a child.\nSwitching the new body off on a child goes back to Short. Random looks never pick a size (a child stays a child, in a child's builds): the 80 seeded looks render pixel for pixel as in 5b.\nBody pack: 1,930,785 bytes in 5b, 2,549,543 now (+32%: four child bodies, each about two thirds of an adult\'s). All eight adult entries are byte-identical to 5b.\nNot patterned: the body of a made top carries no stripe on any size (stripes are on sleeves; trousers have plaid and pinstripe).',[])
S.crop((0,0,W,y+20)).save('/home/claude/children_clothed.png'); print('saved',W,y+20)
