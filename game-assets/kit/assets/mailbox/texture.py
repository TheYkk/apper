import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from streettex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=47,size=.95 if setn=='shell' else .80); M,pt=t.mat,t.part; X,Y,Z=t.P.T; F=(0,-1,0); BK=(0,1,0); UP=(0,0,1); K='#141414'
BLUE=hexc('#1e4379'); YL='#f0b81e'; WH='#eef0ea'
bp=M('blue_paint'); t.paint(f(bp),BLUE,.33,var=.09,rvar=.07); t.lay(bp*ss(.40,.75,t.noise(3.5,3,5)+.10*t.up)*.42,hexc('#48689a'),.52,name='sun_fade'); t.lay(bp*ss(.2,.9,t.up)*.38,hexc('#5f7da8'),.58,name='sun_fade')
t.H+=bp*((t.noise(15,3,10)-.5)*4e-4+(t.noise(280,2,11)-.5)*4e-5); 
for n,c,r,v in(('handle_steel',(.50,.49,.47),.33,.14),('inner_metal',(.40,.41,.41),.48,.14),('brass',(.62,.43,.17),.32,.14),('alu_plate',(.60,.60,.59),.36,.06),('anchor_steel',(.34,.33,.31),.42,.15)): t.base(M(n),c,r,1,var=v,part_var=.08,grain=2e-5)
t.base(M('card'),hexc('#f1efe6'),.30,0,var=.03,grain=0); t.base(M('paper'),hexc('#ece8dc'),.85,0,var=.04,grain=2e-5); t.base(M('kraft'),hexc('#b38a55'),.88,0,var=.10,grain=4e-5)
def horn(a,x,y,r,c):
    "operator mark: envelope with a compass star"
    a.poly([(x-r,y-.62*r),(x+r,y-.62*r),(x+r,y+.62*r),(x-r,y+.62*r)],c); bg=(0,0,0,0)
    a.line([(x-.92*r,y-.54*r),(x,y+.12*r),(x+.92*r,y-.54*r)],bg,.11*r)
    for i in range(8):
        q=i*math.pi/4; R_=.40*r if i%2==0 else .22*r; a.poly([(x+R_*math.sin(q),y+.12*r-R_*math.cos(q)),(x+.09*r*math.sin(q+.4),y+.12*r-.09*r*math.cos(q+.4)),(x+.09*r*math.sin(q-.4),y+.12*r-.09*r*math.cos(q-.4))],bg)
def sticker(txts,w,h,bg,fg,seed,r=2):
    a=Art(w,h,16); a.rect(0,0,w,h,bg,r=r); [a.text(w/2,y,q,s_,fg,fn) for q,y,s_,fn in txts]; return a
LETTER=lambda L,z:None
if setn=='shell':
    con=M('concrete'); mort=M('mortar'); mean1=lambda a:a/a.mean(0,keepdims=True)
    cc=t.tri('cracked_concrete_diff',.62,.13); cd=t.tri('cracked_concrete_disp',.62,.13)[:,0]; cr=t.tri('cracked_concrete_rough',.62,.13)[:,0]
    t.lay(f(con),np.array((.24,.23,.21),f32)*mean1(cc)**1.2*(.62+.75*t.noise(8,4,12))[:,None],.82+.12*(cr-.5),0); t.H+=con*(cd-.5)*1.2e-3
    d_,ci=t.cells(150,5); ag=ss(.42,.30,d_)*(ci>.45); ex=np.clip(ss(.05,.5,1-t.up)+ss(.58,.70,t.noise(12,4,13)),0,1); t.lay(con*ex*ag*.85,np.stack([.16+.22*ci,.15+.19*ci,.135+.15*ci],1),.62,add_h=5.5e-4,name='aggregate'); p_=ss(.71,.80,t.noise(230,2,14)); t.lay(con*p_*.6,(.07,.065,.055),.9,add_h=-4e-4)
    t.base(mort,(.25,.24,.21),.88,0,var=.25,grain=8e-4,grain_f=70)
    # side art
    for s_ in(-1,1):
        a=Art(400,300,7); horn(a,200,72,86,WH); a.text(200,172,'MERIDIAN',62,WH); a.rect(28,203,344,5,YL); a.text(200,233,'POST',50,YL); t.decal(a.im,(s_*.25,0,.76),(s_,0,0),UP,.34,m=f(bp),rough=.38,height=4e-5,wear=.315,depth=.012,cosmin=.8)
        a=Art(260,40,8); a.text(130,20,'LETTERS  AND  SMALL  PARCELS',19,WH,MED); t.decal(a.im,(s_*.25,0,.315),(s_,0,0),UP,.36,m=f(bp),rough=.42,wear=.36,depth=.012,cosmin=.8)
    a=Art(300,60,8); a.text(150,30,'MERIDIAN POST',44,WH); t.decal(a.im,(0,.255,1.066),BK,UP,.27,m=f(pt('body$')),rough=.4,wear=.34,depth=.03)
    a=Art(200,50,10); a.text(100,25,'BOX 0471',42,WH,STEN); t.decal(a.im,(0,.264,.520),BK,UP,.20,m=f(pt('back_plate')),rough=.5,wear=.36,depth=.01)
    # street stickers, a tag and scrubbed remains on the sides and back
    P=f(bp)
    a=sticker((('LOST CAT',11,14,BOLD),('"BISCUIT"',68,10,MARK),('GREY TABBY  WHITE PAWS',78,5,MED),('CALL 555-0147   REWARD',86,6,BOLD)),74,94,'#efeadb',K,1); a.rect(12,20,50,40,'#8c8a84'); a.poly([(24,30),(29,22),(34,29),(41,29),(46,22),(51,30),(52,44),(44,54),(31,54),(23,44)],'#3e3d3b'); a.circ(32,38,2.6,'#d8c257'); a.circ(43,38,2.6,'#d8c257'); a.poly([(36,44),(39.5,44),(37.7,46.5)],'#c98a86')
    t.decal(torn(a.im.rotate(3,expand=True,resample=Image.BICUBIC),3,.05),(.25,-.09,.52),(1,0,0),UP,.155,m=P,rough=.8,height=1.5e-4,wear=.26,depth=.012,cosmin=.8)
    a=sticker((('NIGHT',14,17,BOLD),('SIGNAL',30,17,BOLD),('LIVE  FRI 21:00',43,6,MONO)),62,50,'#d4371f','#f3ead2',2); t.decal(a.im.rotate(-8,expand=True,resample=Image.BICUBIC),(-.25,.10,.50),(-1,0,0),UP,.105,m=P,rough=.35,height=1.2e-4,wear=.27,depth=.012,cosmin=.8)
    a=Art(50,50,16); a.circ(25,25,24,'#f2c21a'); a.circ(25,25,21.5,None,K,1); a.text(25,20,'RAD',14,K); a.text(25,34,'WHEELS',8,K); t.decal(a.im.rotate(12),(-.25,-.02,.435),(-1,0,0),UP,.072,m=P,rough=.35,height=1.2e-4,wear=.24,depth=.012,cosmin=.8)
    a=Art(220,90,7); a.text(110,45,'Kosmo',70,'#d8d8d4',MARK); t.decal(a.im.rotate(9,expand=True,resample=Image.BICUBIC),(.25,.06,.40),(1,0,0),UP,.33,m=P,rough=.3,opacity=.85,depth=.012,cosmin=.8)
    a=Art(200,90,7); a.text(100,45,'VX-9',70,'#101012',MARK); t.decal(a.im.rotate(6,expand=True,resample=Image.BICUBIC),(.02,.27,.395),BK,UP,.24,m=P,rough=.3,opacity=.8,depth=.02,cosmin=.8)
    for (p,n_,w,sd) in(((.25,-.13,.86),(1,0,0),.09,4),((-.25,.15,.70),(-1,0,0),.08,5),((-.06,.262,.89),BK,.075,6)):       # peeled sticker ghosts
        a=Art(60,40,10,'#cfcbbd'); t.decal(torn(a.im,sd,.2),p,n_,UP,w,m=P*ss(.42,.60,t.noise(26,4,sd)),rough=.88,height=8e-5,depth=.012,cosmin=.8)
    a=Art(110,62,22); a.rect(1.5,1.5,107,59,outline='#fff',lw=.7,r=2); a.text(55,9,'MERIDIAN POST  PROPERTY',7.5); a.line([(5,15),(105,15)],lw=.5)
    for i,(k_,v_) in enumerate((('TYPE','MB-50 ROUND TOP'),('SERIAL','0471-1988-C'),('MAKER','HALVORN WORKS'),('MASS','61 KG'))): a.text(6,22+i*8,k_,5.4,f=MED,anchor='lm'); a.text(36,22+i*8,v_,5.6,f=MONO,anchor='lm')
    a.text(55,55,'TAMPERING IS AN OFFENCE',4.6); dp=f(pt('data_plate')); 
    t.lap('art')
    low=1-ss(.17,.32,Z); rim=pt('rim_')
    t.enamel(f(bp),(hexc('#8d9aa0'),hexc('#2f6b4c'),hexc('#7b2f1c')),.52,bias=rim*.13+pt('base_skirt')*.08+low*.06+pt('rivets_side')*.10,flat=.38,thick=1.4e-4,rust=.8)
    n=t.noise(26,4,15); t.lay(rim*ss(.25,.8,t.edge+.35*t.up)*ss(.48,.64,n)*.8,np.array((.42,.40,.38),f32)*(.75+.5*n)[:,None],.32,1,add_h=-1e-4,name='rim_wear')
    t.rust(ss(.52,.70,t.noise(20,5,16)+low*.17+t.crev*.18)*(pt('base_skirt')|rim)*.9,.10,h=1.4e-4); 
    B=P; rg=np.random.default_rng(5)
    t.bleed([(s_*.252,(-.242 if q<.5 else .242),.215+i*.093-.004) for s_ in(-1,1) for i in range(8) for q in(0,1) if rg.random()<.7],.007,.10,.85,seed=1,m=B,blob=.012); t.bleed([(s_*.252,.242*math.cos(math.pi*i/10),1.01+.227*math.sin(math.pi*i/10)) for s_ in(-1,1) for i in range(1,10) if rg.random()<.7],.007,.13,.85,seed=2,m=B,blob=.012)
    t.bleed([(sx*.136,.266,.52+sz*.166) for sx in(-1,1) for sz in(-1,0,1)],.006,.10,.85,seed=3,m=B,blob=.011); t.bleed([(rg.uniform(-.09,.09),.270,.912+i*.026) for i in range(4) for _ in(0,1)],.008,.10,.8,seed=4,m=B,blob=.010); t.bleed([(sx*.048,.263,.776) for sx in(-1,1)],.004,.07,.7,seed=6,m=B,blob=.007)
    t.streaks(P,(.055,.050,.042),.50,80,.03); t.streaks(P,(.50,.50,.46),.11,110,.03,.6,.78,.8,seed=8,name='mineral_streaks')
    # bird droppings on the crown
    for x,y,s_,L in((.10,.05,.016,.0),(.135,-.10,.012,.09),(-.12,.13,.014,.11),(-.05,.02,.009,.0)):
        z=1.01+.245*math.sqrt(max(0,1-(y/.26)**2)); q=t.noise(70,4,int(x*1000)+300); d=np.hypot(X-x,Y-y)+(q-.5)*s_*1.1; w_=(1-ss(.7,1.0,d/s_))*(Z>1.0); fl=(np.abs(X-x+(t.noise(30,2,55)-.5)*.012)<s_*.32*(.6+q))*(np.sign(Y-y)==np.sign(y))*(np.abs(Y)>abs(y))*(Z>z-L)*(Z<z)*(Z>.9) if L else 0
        w_=np.maximum(w_,fl)*bp; t.lay(w_*.92,np.array((.62,.62,.57),f32)*(.75+.4*q)[:,None],.75,0,add_h=3.5e-4,name='droppings'); t.lay(w_*(1-ss(.15,.45,d/s_))*.8,(.10,.10,.075),.7)
    # ground: moss, rust round the feet
    foot=np.min(np.stack([np.maximum(np.abs(X-sx*.205),np.abs(Y-sy*.21)) for sx in(-1,1) for sy in(-1,1)]),0); g=con|mort
    t.lay(g*ss(.085,.050,foot+(t.noise(18,4,17)-.5)*.05)*.5,(.17,.075,.03),.86,name='rust_bleed'); nf=t.noise(260,3,18); n2=t.noise(14,5,19); ms=ss(.52,.68,n2*.8+t.crev*.35+t.occ*.25+ss(.30,.33,np.maximum(np.abs(X),np.abs(Y)))*.12)*g; t.lay(ms*.85,np.stack([.050+.07*nf,.068+.095*nf,.016+.018*nf],1),.95,0,add_h=6e-4,name='moss'); t.H+=ms*(nf-.5)*1.1e-3
    w=t.warp(16,.05,3,20); cl=np.abs(w.noise(9,3,21)-.5); t.lay((1-ss(.0025,.006,cl))*g*ss(.42,.54,t.noise(5,2,22))*.9,(.030,.026,.020),.95,add_h=-9e-4,name='cracks')
    t.lay(t.scratches(420,1,6,.83,.022)*bp*.45,t.C*1.35+.03,.55,add_h=-3e-5,name='scratches'); t.lay(t.scratches(330,7,4,.868,.018)*bp*.9,(.36,.35,.33),.35,.9,add_h=-9e-5,name='deep_scratches')
    t.smudges(P,.13); t.grime(1.,.78,color=(.034,.029,.021)); t.dust(1.,.50,low=0); sp=(1-ss(.12,.42,Z+(t.noise(16,5,23)-.5)*.25))*ss(.40,.64,.6*t.noise(130,3,24)+.4*n2)*bp; t.lay(sp*.55,(.17,.135,.095),.92,name='splash_dirt')
else:
    P=f(bp); door=pt('cdoor$')
    a=Art(300,205,8); horn(a,150,62,64,WH); a.text(150,130,'MERIDIAN',46,WH); a.text(150,172,'POST',38,YL); t.decal(a.im,(0,-.262,.681),F,UP,.270,m=f(door),rough=.38,height=4e-5,wear=.32,depth=.012)
    a=Art(260,24,10); a.text(130,12,'PULL DOWN  -  DROP MAIL  -  CHECK IT FELL',14.5,WH,BOLD); q=math.radians(17); hb=np.array((0,-.264,.912)); dn=np.array((0,-math.cos(q),math.sin(q)*-1)); 
    Rz=lambda y,z:(0,-.264+y*math.cos(q)-z*math.sin(q),.912+y*math.sin(q)+z*math.cos(q))
    t.decal(a.im,Rz(-.0038,.038),(0,-math.cos(q),-math.sin(q)),(0,-math.sin(q),math.cos(q)),.300,m=f(pt('hop_door$')),rough=.4,wear=.36,depth=.006)
    # cards
    a=Art(250,33,16,'#f1efe6'); a.rect(0,0,58,33,'#1c4686'); a.text(29,17,'BOX 0471',14,'#fff'); a.text(66,10,'NEXT COLLECTION',8,K,anchor='lm'); a.text(66,23,'MON - FRI 17:30   SAT 11:00',10,'#1c4686',anchor='lm'); a.text(244,17,'ZONE C',11,'#c8231c',anchor='rm'); t.decal(a.im,(0,-.2635,.8640),F,UP,.250,m=f(pt('info_card')),rough=.18,depth=.004)
    ta=math.radians(41.7); nn=(0,-math.cos(ta),math.sin(ta)); uu=(0,math.sin(ta),math.cos(ta)); a=Art(172,88,16,'#f1efe6'); a.rect(0,0,172,17,'#1c4686'); a.text(86,9,'COLLECTION TIMES',12,'#fff'); 
    for i,(d1,d2,d3) in enumerate((('MONDAY - FRIDAY','09:15','17:30'),('SATURDAY','09:15','11:00'),('SUNDAY','NONE','NONE'))): y=27+i*12; a.text(6,y,d1,8,K,anchor='lm'); a.text(112,y,d2,8.5,K,MONO); a.text(150,y,d3,8.5,K,MONO); a.line([(5,y+6),(167,y+6)],'#999',.4)
    a.text(6,65,'LATER COLLECTION: HARBOUR ROAD 12, 19:00',5.6,K,MED,'lm'); a.text(6,73,'NO CASH. NO LIQUIDS. PARCELS UP TO 2 KG.',5.6,K,MED,'lm'); a.text(6,81,'QUESTIONS? 0800 555 0110',5.6,'#1c4686',BOLD,'lm'); a.text(166,81,'REV 03/24',4.6,'#666',MED,'rm')
    t.decal(a.im,(0,-.1990-math.cos(ta)*.002,1.1676+math.sin(ta)*.002),nn,uu,.172,m=f(pt('times_card')),rough=.18,depth=.006)
    cd=f(M('card')); t.lay(cd*ss(.5,.72,t.noise(12,4,6))*.4,(.52,.44,.28),.35,name='card_yellowing'); t.lay(cd*ss(.45,.7,t.crev+t.noise(20,4,7)*.3)*.5,(.18,.15,.10),.6,name='grime'); cr=np.abs(t.warp(50,.02,2,8).noise(22,2,9)-.5); t.lay(cd*(1-ss(.004,.012,cr))*ss(.55,.66,t.noise(7,3,10))*.6,(.75,.74,.70),.6,add_h=-1e-4,name='perspex_cracks')
    # letters: address and stamp
    lx=(-math.sin(0),0,0)
    t.lay(M('paper')*ss(.62,.8,t.noise(9,3,11))*.3,(.35,.3,.2),.8)
    # notices on the door
    a=Art(120,60,14,'#f1c216'); a.rect(1.2,1.2,117.6,57.6,outline=K,lw=1.2); a.warn(20,33,16,'#f1c216',K); a.text(76,14,'NOTICE',13,K); a.text(76,28,'THIS BOX IS EMPTIED',6.6,K); a.text(76,36,'BY AUTHORISED STAFF ONLY',6.6,K); a.text(76,48,'Report damage 0800 555 0110',5.6,K,MED); t.decal(a.im,(-.080,-.2640,.300),F,UP,.105,m=P,rough=.33,height=1e-4,wear=.27,depth=.006) if 0 else None
    t.decal(torn(a.im,3,.03),(.062,-.262,.5495),F,UP,.105,m=f(door),rough=.33,height=1e-4,wear=.26,depth=.012)
    a=Art(50,50,16); a.circ(25,25,24,'#f3f0e4'); a.circ(25,25,22,None,'#c8231c',1.4); arctext(a,25,25,16.5,'HARBOUR ROAD',5.6,0,'#c8231c'); arctext(a,25,25,16.5,'RUN CLUB',5.6,180,'#c8231c',flip=True); a.text(25,25,'5K',15,'#1c4686'); t.decal(a.im.rotate(-14),(-.115,-.262,.5480),F,UP,.055,m=f(door),rough=.35,height=1.2e-4,wear=.24,depth=.012)
    a=Art(170,60,8); a.text(85,30,'RIKO!',46,'#e6e3da',MARK); t.decal(a.im.rotate(7,expand=True,resample=Image.BICUBIC),(.02,-.262,.42),F,UP,.24,m=P,rough=.3,opacity=.85,depth=.03)
    a=Art(60,40,10,'#cfcbbd'); t.decal(torn(a.im,8,.2),(.100,-.262,.760),F,UP,.07,m=P*ss(.42,.6,t.noise(26,4,8)),rough=.88,height=8e-5,depth=.012)
    lp=f(pt('lock_plate')); a=Art(44,88,20); a.text(22,8,'MP-7',5); a.text(22,80,'HALVORN',5); t.decal(a.im,(.158,-.2755,.545),F,UP,.044,m=lp,emboss=-2.5e-4,depth=.004)
    a=Art(110,62,22); a.rect(1.5,1.5,107,59,outline='#fff',lw=.8,r=2); a.text(55,9,'MERIDIAN POST  PROPERTY',7.5); a.line([(5,15),(105,15)],lw=.6)
    for i,(k_,v_) in enumerate((('TYPE','MB-50 ROUND TOP'),('SERIAL','0471-1988-C'),('MAKER','HALVORN WORKS'),('MASS','61 KG'))): a.text(6,22+i*8,k_,5.4,f=MED,anchor='lm'); a.text(36,22+i*8,v_,5.6,f=MONO,anchor='lm')
    a.text(55,55,'TAMPERING IS AN OFFENCE',4.6); dp=f(pt('data_plate')); b=np.asarray(a.im).copy(); b[...,:3]=20; t.decal(a.im,(0,.2616,.800),BK,UP,.110,m=dp,emboss=2e-4,depth=.003); t.decal(Image.fromarray(b),(0,.2616,.800),BK,UP,.110,m=dp,opacity=.8,metal=.1,rough=.6,depth=.003)
    t.lap('art')
    low=1-ss(.06,.20,Z); hd=pt('hop_door')
    grab=ss(.045,.115,np.abs(X))*0+(1-ss(.10,.17,np.abs(X)))*pt('hop_door_fold')
    t.enamel(P,(hexc('#8d9aa0'),hexc('#2f6b4c'),hexc('#7b2f1c')),.53,bias=grab*.30+pt('(leg|foot)_')*.10+low*.06+pt('hop_visor')*.08+pt('cdoor_frame')*.04+t.near((.158,-.27,.545),.07)*.07,flat=.38,thick=1.4e-4,rust=.8)
    # polished by hands: handle, fold, lock
    hs=M('handle_steel'); sil=ss(.48,.66,t.noise(28,5,12)+t.crev*.34+(t.rnd-.5)*.16-pt('hop_handle$')*.22); t.rust(sil*(hs|M('anchor_steel'))*.88,.08,h=1.1e-4); t.edgewear(hs|M('anchor_steel')|M('brass')|M('alu_plate')); t.lay(pt('hop_handle$')*(1-ss(.045,.075,np.abs(X)))*.75,(.66,.65,.62),.16,1,name='hand_polish')
    t.rust(ss(.52,.70,t.noise(22,5,13)+t.crev*.2)*M('inner_metal')*.8,.10); t.lay(M('inner_metal')*t.scratches(300,3,5,.80,.02)*.6,(.62,.62,.61),.3,1,add_h=-3e-5)
    t.lay(M('brass')*ss(.5,.7,t.noise(40,4,14)+t.crev*.3)*.7,(.10,.20,.15),.8,.1,name='verdigris')
    pries=t.near((.180,-.262,.640),.05)+t.near((.178,-.262,.460),.045); t.lay(np.clip(pries,0,1)*t.scratches(520,9,5,.76,.05)*bp,(.46,.44,.42),.3,1,add_h=-1.6e-4,name='pry_marks')
    kn=t.near((.158,-.275,.565),.045)*t.scratches(900,10,6,.74,.03)*(lp>0); t.lay(kn,(.70,.69,.66),.2,1,add_h=-2e-5,name='key_scratches')
    B=P; rg=np.random.default_rng(8)
    t.bleed([(-.191,-.275,z-.036) for z in(.342,.541,.740)],.010,.13,.9,seed=1,m=B,blob=.016); t.bleed([(sx*.202,-.276,.985+sz*.0915) for sx in(-1,-.33,.33,1) for sz in(-1,1)],.005,.06,.85,seed=2,m=B,blob=.010); t.bleed([(x,-.27,.878) for x in rg.uniform(-.17,.17,9)],.007,.07,.8,seed=3,m=B,blob=.009)
    t.bleed([(.158+rg.uniform(-.012,.012),-.27,.500) for _ in range(3)],.007,.13,.85,seed=4,m=B,blob=.012); t.bleed([(x,-.264,.448) for x in rg.uniform(-.12,.12,6)],.006,.09,.75,seed=5,m=B,blob=.008); t.bleed([(sx*.205+dx*.0385,sy*.21+dy*.0385,.064) for sx in(-1,1) for sy in(-1,1) for dx in(-1,1) for dy in(-1,1)],.010,.02,.9,seed=6,m=B,blob=.017)
    t.streaks(P,(.055,.050,.042),.45,85,.03); t.streaks(P,(.50,.50,.46),.10,110,.03,.6,.78,.8,seed=8,name='mineral_streaks')
    t.lay(P*ss(.40,.65,t.noise(20,4,15))*np.clip(t.near((0,-.27,1.02),.13)+t.near((.158,-.27,.54),.08),0,1)*.45,(.050,.042,.032),.36,name='hand_grease')
    t.lay(t.scratches(420,1,6,.83,.022)*bp*.45,t.C*1.35+.03,.55,add_h=-3e-5,name='scratches'); t.lay(t.scratches(330,7,4,.868,.018)*bp*.9,(.36,.35,.33),.35,.9,add_h=-9e-5,name='deep_scratches')
    t.smudges(P,.13); t.grime(1-.7*cd,.80,color=(.034,.029,.021)); t.dust(1-.6*cd,.50); n2=t.noise(16,5,23); sp=(1-ss(.10,.42,Z+(n2-.5)*.25))*ss(.40,.64,.6*t.noise(130,3,24)+.4*n2)*(bp|M('anchor_steel')); t.lay(sp*.55,(.17,.135,.095),.92,name='splash_dirt')
t.lap('done'); t.save(out,'Mailbox_'+setn.capitalize(),masks='--masks' in sys.argv)
