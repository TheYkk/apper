import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vehlib import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=11); t.rescale(.62); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
BR='KORVANT'; YEL=hexc('#d98a06'); GRY=(.030,.032,.035)
bases(t)
# 1. coats ---------------------------------------------------------------
bp=M('body_paint'); t.paint(bp,YEL,.32,var=.05); fade=ss(.3,1,t.up)*ss(.35,.7,t.noise(4,3,5)); t.lay(bp*fade*.30,(.74,.42,.11),.52,name='sun_fade')
cp=M('cast_paint'); t.paint(cp,(.040,.042,.046),.46,peel=2.6e-4); t.H+=cp*((t.noise(120,3,6)-.5)*5e-4+(t.noise(26,3,7)-.5)*8e-4); pit=ss(.70,.80,t.noise(170,2,8)); t.H-=cp*pit*4e-4
gp=M('guard_paint'); t.paint(gp,GRY,.42,peel=5e-5); mp=M('mast_paint'); t.paint(mp,(.024,.025,.027),.44,peel=6e-5); rp=M('rim_paint'); t.paint(rp,(.60,.58,.52),.42,peel=5e-5)
lp=M('lpg_paint'); t.paint(lp,(.50,.51,.51),.40,var=.07); t.base(M('tread_plate'),(.40,.40,.39),.42,1,var=.10); t.paint(M('hazard_paint'),hexc('#e8b008'),.45)
t.base(M('fork_steel'),(.060,.060,.062),.50,.55,var=.2,grain=1.2e-4,grain_f=500)
low=1-ss(.05,.55,Z); tp=np.zeros(t.n,f32)
# 2. relief + decals -----------------------------------------------------
if setn=='body':
    tp=tread_plate(t,Pt('floor_plate')); 
    f=Pt('floor_edge'); a=hazard(560,34,26); [t.decal(a.im,(s*.543,-.03,.617),(0,0,1),(s,0,0),.56,.034,m=f,rough=.45,wear=.42,depth=.03) for s in(-1,1)]; [t.decal(a.im,(s*.549,-.03,.601),(s,0,0),(0,0,1),.56,.034,m=f,rough=.45,wear=.42,depth=.02) for s in(-1,1)]
    cw=Pt('cw$'); a=hazard(1100,60,46)
    t.decal(a.im,(0,1.43,.985-.045),(0,1,0),(0,0,1),1.10,.060,m=cw&(Z<1.0),rough=.42,height=6e-5,wear=.36,depth=.35,cosmin=.25)
    a=Art(300,80); a.text(150,40,BR,72); t.decal(a.im,(0,1.43,.512),(0,1,0),(0,0,1),.27,m=cw,depth=.2,emboss=3e-3,color=False); t.decal(Image.composite(Image.new('RGBA',a.im.size,'#d98a06'),a.im,a.im.split()[3]),(0,1.43,.512),(0,1,0),(0,0,1),.27,m=cw,depth=.2,rough=.45,wear=.42)
    for s in(-1,1):
        a=Art(330,60); a.text(4,24,BR,44,'#1a1b1d',anchor='lm'); a.rect(4,50,215,3.4,'#1a1b1d'); a.text(226,51,'MATERIAL HANDLING',10,'#1a1b1d',anchor='lm')
        t.decal(a.im,(s*.50,.455,.955),(s,0,0),(0,0,1),.40,m=Pt('hood$'),rough=.32,height=6e-5,wear=.36,depth=.03)
        a=Art(200,70); a.text(100,34,'K 25',66,'#e9e6da'); a.text(100,64,'2500 KG  LPG',12,'#e9e6da'); t.decal(a.im,(s*.545,.985,.80),(s,0,0),(0,0,1),.25,m=cw,rough=.35,height=6e-5,wear=.34,depth=.05)
        stencil(t,'UNIT 14',(s*.546,.30,.505),(s,0,0),(0,0,1),.20,bp,'#1a1b1d'); a=Art(60,60); a.circ(30,30,27,outline='#e9e6da',lw=3); a.text(30,31,'20',30,'#e9e6da'); t.decal(a.im,(s*.545,.82,.66),(s,0,0),(0,0,1),.085,m=cw,rough=.4,wear=.4,depth=.05)
        a=warning('WARNING',('Keep hands and feet inside','the operator compartment.','Fasten seat belt. If truck tips,','stay in seat and lean away.','Lower forks before leaving.')); t.decal(a.im,(s*.50,.265,.675-.02),(s,0,0),(0,0,1),.10,m=Pt('hood$'),rough=.34,height=1e-4,wear=.26,depth=.03)
        a=Art(90,40); a.rect(0,0,90,40,'#1e5fae',r=3); a.text(45,14,'TYRE PRESSURE',9,'#fff'); a.text(45,29,'10 bar / 145 psi',10,'#fff'); t.decal(a.im,(s*.546,-.035,.545-.05),(s,0,0),(0,0,1),.055,m=bp,rough=.35,wear=.33)
    a=warning('NO RIDERS',('Do not stand on or under forks.','Rated load at 500 mm centre.','See the capacity plate.','Trained operators only.'),band='#c01810'); t.decal(a.im,(-.17,.195,.80),(0,-1,0),(0,0,1),.16,m=Pt('hood_front'),rough=.34,height=1e-4,wear=.24,depth=.03)
    a=Art(180,110,16); a.rect(1,1,178,108,outline='#1a1a1a',lw=.8,r=3); a.rect(1,1,178,18,'#1a1a1a',r=3); a.text(90,10,BR+'  K 25   LOAD CAPACITY',11,'#d8d8d4')
    for i,r_ in enumerate((('LIFT mm','500','600','700'),('3000','2500','2280','2070'),('3300','2500','2250','2040'),('4000','2310','2100','1910'),('4700','1980','1800','1650'))):
        for j,c in enumerate(r_): a.rect(6+j*24,24+i*12,24,12,outline='#1a1a1a',lw=.35); a.text(18+j*24,30+i*12,c,6.4,'#1a1a1a','ShareTechMono' if i else 'BarlowCondensed-Medium')
    a.line([(112,80),(112,34),(118,34),(118,74),(168,74),(168,80),(112,80)],'#1a1a1a',.8); a.rect(122,48,34,26,outline='#1a1a1a',lw=.8); a.text(139,61,'kg',9,'#1a1a1a')
    for i,s_ in enumerate(('SERIAL  K25-0418-2207','MASS 3780 KG   MAST 2x 3300','TILT 6 / 10 DEG   YEAR 2019')): a.text(8,89+i*6.2,s_,5,'#1a1a1a','ShareTechMono','lm')
    t.decal(a.im,(.17,.200,.815),(0,-1,0),(0,0,1),.178,m=Pt('plate_load'),rough=.5,metal=.2,height=-5e-5,depth=.03)
    a=Art(140,60); a.text(70,20,'LPG  11 KG',26,'#1a1b1d'); a.text(70,44,'LIQUID WITHDRAWAL ONLY',11,'#a01810'); t.decal(a.im,(.02,1.165+.105,1.215+.105),(0,.7,.7),(0,-.7,.7),.24,m=Pt('lpg_tank'),depth=.06,rough=.4,wear=.36); a=Art(60,60); d=[(30,2),(58,30),(30,58),(2,30)]; a.poly(d,'#c01810'); a.poly([(30+(x-30)*.88,30+(y-30)*.88) for x,y in d],'#f3efe6'); a.poly([(30+(x-30)*.82,30+(y-30)*.82) for x,y in d],'#c01810'); a.text(30,28,'FLAMMABLE',7.5,'#f3efe6'); a.text(30,40,'2.1',9,'#f3efe6'); t.decal(a.im,(-.10,1.165+.125,1.215+.085),(0,.8,.55),(0,-.55,.8),.085,m=Pt('lpg_tank'),depth=.06,rough=.35,height=8e-5,wear=.25)
    a=Art(70,34,bg='#f0c010'); a.rect(0,0,70,34,outline='#111',lw=.8); a.text(35,11,'FUEL SHUTOFF',9,'#111'); a.text(35,24,'CLOSE WHEN PARKED',6.4,'#111'); t.decal(a.im,(-.28,.62,1.01),(0,0,1),(0,-1,0),.10,m=Pt('hood$'),rough=.34,height=8e-5,wear=.3)
    a=Art(120,40); a.text(60,20,BR,28,'#c9c6bc'); t.decal(a.im,(0,-.29,.93),(0,1,0),(0,0,1),.17,m=Pt('cowl$'),depth=.03,rough=.4,wear=.2)
    welds(t,Pt('guard_welds'))
elif setn=='mast':
    for s in(-1,1):
        a=hazard(60,900,50); t.decal(a.im,(s*.368,-.76,.60),(s,0,0),(0,0,1),.130,.62,m=Pt('mast_outer'),rough=.45,wear=.46,depth=.02)
        a=Art(176,40); a.text(88,20,BR,34,'#e9e6da'); im=a.im.rotate(90,expand=True); t.decal(im,(s*.368,-.76,1.45),(s,0,0),(0,0,1),.075,m=Pt('mast_outer'),rough=.4,wear=.32)
        a=warning('CRUSH HAZARD',('Never reach through the mast.','Keep clear of moving chains.'),70,40,band='#e8b008',kind='!'); t.decal(a.im,(s*.368,-.76,1.12),(s,0,0),(0,0,1),.105,m=Pt('mast_outer'),rough=.34,height=8e-5,wear=.26)
        a=Art(200,40); a.text(100,20,'2500 KG',30,'#e9e6da','SairaStencilOne'); im=a.im.rotate(90,expand=True); t.decal(im,(s*.265,-.944,.52),(0,-1,0),(0,0,1),.055,m=Pt('fork_'),rough=.6,wear=.42,depth=.02)
        a=Art(80,30); a.text(40,10,'ISO 2330 2A',9); a.text(40,22,'1070 x 120 x 40',9); t.decal(a.im,(s*.265+.060,-.925,.34),(1,0,0),(0,0,1),.030,m=Pt('fork_[rl]'),emboss=-3e-4,color=False,depth=.02)
        a=Art(20,120); [a.rect(4,6+i*11,12,5,'#e9e6da') for i in range(10)]
    a=Art(220,46,bg='#111214'); a.text(110,23,BR,38,'#d98a06'); t.decal(a.im,(0,-.690,1.08+.045),(0,-1,0),(0,0,1),.24,.036,m=Pt('mast_cross_mid'),rough=.4,wear=.3,depth=.03)
elif setn=='wheels':
    for s in(-1,1):
        f=Pt('tyre_f'+('r' if s>0 else 'l')); c=(s*(.478+.10),-.50,.345); tyre_text(t,f,c,.262,[('KORVANT SOLID',90),('28x9-15  8.15-15',270)],s,.034); tyre_text(t,f,c,.232,[('LOAD 3075 KG',180),('NON SKID',0)],s,.018)
        a=Art(60,60); a.text(30,30,'K',44); t.decal(a.im,(s*.56,-.50,.345),(s,0,0),(0,0,1),.05,m=Pt('hub_f'),emboss=1.2e-3,color=False,depth=.05)
else:
    c,s_=math.cos(math.radians(32)),math.sin(math.radians(32)); pn=np.array([0,s_,c]); pu=np.array([0,c,-s_]); pu=-pu*-1; po=np.array([-.185,-.335,1.160]); at=lambda x,y,z=.0185:tuple(po+np.array([x,0,0])+pu*-y*-1+pn*z)
    # operator reads it from +Y looking to -Y: up is towards the mast
    up=-pu; T=lambda A,x,y,w,m,**k:t.decal(A.im,tuple(po+np.array([x,0,0])+pu*y+pn*.0185),tuple(pn),tuple(up),w,m=m,rough=.2,depth=.012,**k)
    a=Art(190,100,10); a.rect(3,3,184,94,outline='#d9d6ca',lw=.8,r=4)
    for i,q in enumerate(('OIL','BATT','TEMP','PARK','LPG')): a.text(190/2-4-15.5*i,82-6,q,5,'#d9d6ca')
    a.text(147,92-2,'HOURS',6,'#d9d6ca'); a.text(73,48+6,'FUEL',5,'#d9d6ca'); a.text(28,50,BR,8,'#d98a06'); T(a,0,0,.188,Pt('pod_face'))
    T(dial(25,5,'km/h',20),-.052,.006,.062,Pt('pod_dial$')); T(dial(4,1,'LPG'),.022,.022,.036,Pt('pod_dial2'))
    a=warning('PULL PIN',('Aim at base of fire.','Squeeze, sweep.','ABC powder 2 KG'),70,60,band='#f0ede2',kind='hot'); t.decal(a.im,(-.36,.87+.0,1.42),(1,0,0),(0,0,1),.070,m=Pt('ext_body'),rough=.3,depth=.05,wear=.2); t.decal(a.im,(-.405,.823,1.42),(0,-1,0),(0,0,1),.070,m=Pt('ext_body'),rough=.3,depth=.05,wear=.2)
    a=Art(120,40); a.text(60,20,BR,30); t.decal(a.im,(0,.655+.02,1.70),(0,-1,.2),(0,0,1),.13,m=Pt('seat_head'),emboss=-9e-4,color=False,depth=.08)
    v=M('vinyl'); u=t.P; st=np.zeros(t.n,f32)
    for y0 in(.33,.44,.55): st=np.maximum(st,(1-ss(0,.0035,np.abs(Y-y0)))*Pt('seat_base'))
    for z0 in(1.30,1.40,1.50): st=np.maximum(st,(1-ss(0,.0035,np.abs(Z-z0)))*Pt('seat_back$'))
    t.H-=st*2.2e-3; t.lay(st*.6,(.008,.008,.008),.7); th=np.sin(X*900)>.1; near=lambda c,q:(1-ss(.001,.0022,np.abs(np.abs(c-q)-.0085)))
    sm=sum(near(Y,y0)*Pt('seat_base') for y0 in(.33,.44,.55))+sum(near(Z,z0)*Pt('seat_back$') for z0 in(1.30,1.40,1.50)); t.lay(np.clip(sm,0,1)*th,(.42,.40,.36),.8,add_h=5e-4,name='stitching')
    w=ss(.45,.75,t.near((.10,.32,1.19),.16)+t.noise(20,4,50)*.35-.1)*v; t.lay(w*.55,(.055,.052,.050),.36,name='seat_wear')
    tear=ss(.78,.86,t.near((.215,.27,1.20),.075)+(t.noise(60,4,51)-.5)*.5)*v; t.lay(tear,(.38,.27,.10),.95,add_h=-2.5e-3,name='torn_foam')
print('base+decals %.1f'%(time.time()-t0),flush=True)
# 3. wear ----------------------------------------------------------------
hand=np.clip(t.near((-.55,-.25,1.3),.2)+t.near((.52,.2,.6),.25)+t.near((-.52,.2,.6),.25),0,1)
t.chips(bp|M('hazard_paint'),.60,primer=(.33,.32,.30),rust=.55,flat=.16,bias=hand*.08+low*.05)
t.chips(cp,.50,primer=(.13,.055,.03),rust=.75,flat=.10,bias=low*.06+ss(.9,1.4,Y)*.03)
t.chips(gp|M('black_paint'),.44,primer=(.16,.15,.14),rust=.6,flat=.08,bias=hand*.06)
t.chips(mp,.55,primer=(.12,.05,.028),rust=.75,flat=.22,bias=ss(-.80,-.90,Y)*.06)
t.chips(rp,.55,primer=(.20,.10,.06),rust=.85,flat=.2,bias=.03); t.chips(lp,.46,primer=(.26,.24,.22),rust=.7,flat=.2)
fk=M('fork_steel'); b=ss(.20,.55,ss(-1.0,-2.0,Y)*.55+(1-ss(.17,.26,Z))*.2+t.edge*.6+(t.noise(18,5,60,sq=(1,.15,1))-.5)*.9+ss(.5,1,np.abs(t.N[:,2]))*.12)*fk; t.lay(b,(.42,.41,.40),.30,1,name='fork_polish'); t.lay(fk*t.scratches(200,61,4,.74,aniso=.02)*.7,(.50,.49,.48),.32,1,add_h=-6e-5,name='scratches'); t.rust(ss(.52,.66,t.noise(16,5,62)+t.crev*.1)*fk*(1-b)*.85,.12)
rs=M('rail_steel'); t.lay(rs*ss(.45,.6,t.noise(26,3,63,sq=(1,1,.06)))*.6,(.52,.51,.50),.24,1,name='roller_track')
t.lay(M('chrome')*0+rs*ss(.42,.7,t.noise(14,4,64))*.55,(.030,.022,.012),.30,name='grease')
sc=t.scratches(300,1,5,.83); t.lay(sc*(bp|lp)*.5,t.C*1.3+.05,.55,add_h=-2.5e-5,name='scratches'); t.lay(t.scratches(300,2,4,.82)*(cp|gp|mp|M('black_paint'))*.6,(.12,.12,.12),.5,add_h=-2e-5,name='scratches')
# horizontal rub marks on counterweight corners and frame
rub=ss(.60,.72,t.noise(60,3,65,sq=(.10,.10,3))+(t.noise(5,3,66)-.5)*.5)*(cp|Pt('frame_side'))*(np.abs(t.N[:,2])<.5); rub*=ss(.5,.62,t.noise(9,4,68))*ss(.3,.6,t.edge*.6+t.noise(30,3,69)*.7); t.lay(rub*.5,(.20,.195,.19),.46,.5,add_h=-6e-5,name='rubs')
k=np.clip(tp,0,1); t.lay(k*(.4+.6*t.noise(20,3,67)),(.62,.62,.61),.24,1,name='tread_polish')
metal_wear(t,.45,low); rubber_wear(t,Pt('tyre|lugs|ribs')*ss(.2,.9,1-np.abs(t.N[:,0])),low)
t.runs(bp|cp|lp|gp,(.13,.052,.02),.40,70,.05,name='rust_runs'); t.runs(bp|lp,(.10,.085,.06),.36,50,.05,.7,seed=9,name='water_runs')
print('wear %.1f'%(time.time()-t0),flush=True)
# 4. dirt ----------------------------------------------------------------
t.smudges(1,.10); t.grime(1-.6*M('gauge_face','panel_dark','mirror','lens_clear'),.85)
if setn=='mast': t.oil([((s*.335,-.625,1.225),.06,.5) for s in(-1,1)]+[((s*.335,-.60,.165),.06,.1) for s in(-1,1)]+[((.065,-.84,.6),.05,.25)],1,.75); ch=M('chain'); t.lay(ch*ss(.35,.65,t.noise(60,3,70)+t.crev*.2)*.75,(.016,.012,.008),.34,name='chain_grease')
elif setn=='body': t.oil([((-.30,.70,1.0),.05,.10),((-.36,.80,1.05),.05,.05),((.1,-.15,.62),.08,.02),((.52,.655,.76),.04,.16)],1,.7)
elif setn=='wheels': t.oil([((s*.57,-.50,.345),.09,.16) for s in(-1,1)],1,.6)
sp=Pt('frame|fender|cw$|belly|axle|knuck|hub|rim|bolts|step'); t.lay(sp*low*ss(.42,.62,.6*t.noise(90,3,71)+.4*t.noise(12,4,72)+low*.12)*.60,(.115,.094,.066),.92,add_h=6e-5,name='splash')
t.dust(1-.8*M('gauge_face','mirror','lens_clear','lens_amber','lens_red'),.52,low=.34)
finish(t,out,'Forklift_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
