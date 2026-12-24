import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from propkit import *
from propkit import _fbm
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=61); prep(t); t.rescale({'body':1.7,'parts':2.2,'glass':2.}[setn]); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; MK='--masks' in sys.argv; C_,S_=math.cos,math.sin; BK=(0,1,0)
RU=(.17,.062,.02); OIL=(.085,.036,.010); BURN=(.018,.011,.007); LOB=f2('Lobster'); LIM=f2('Limelight'); RED='#b3211c'; INK='#2a2622'
def D(rx,im,p,w,h=None,n=FR,up=UP,**k): dec(t,rx,im,p,n,up,w,h,**k)
# ======================================================================= glass
if setn=='glass':
    f=(np.abs(t.N[:,1])>.7); x=X; z=Z-.505; ed=np.minimum(.210-np.abs(x),.100-np.abs(z)); al=np.full(t.n,.05,f32); t.base(np.ones(t.n,f32),(.055,.050,.042),.05,0)
    n=t.noise(22,5,2); g=ss(.030,.0,ed*(.55+.9*n)); t.lay(g*.85,np.array([.13,.055,.016],f32)*(.5+n)[:,None],.45,name='baked_grease'); al=np.maximum(al,g*.72)
    q,i_=t.cells(110,3); s=(1-ss(.08,.12+.2*i_,q))*(i_>.55)*ss(.40,.60,t.noise(9,3,4)); t.lay(s*.9,(.10,.042,.014),.4,name='splatter'); al=np.maximum(al,s*.62)
    for k,(u,l) in enumerate(((-.05,.09),(.07,.06),(.145,.12))): drip(t,'oven_glass',0,u,.012,.604,l,(.10,.045,.014),.8,20+k,420,.35,'grease_runs')
    al=np.maximum(al,t.layers.get('grease_runs',0)*.62); fingerprints(t,[((.05,-.340,.47),FR),((.066,-.340,.473),FR),((.082,-.340,.470),FR)],'oven_glass',2,.9,.009)
    a=img(90,24,ppm=18); a.text(45,8,'Emberlee',9,'#e8e2d0',LOB); a.text(45,18,'HEAT RESISTING GLASS',4.6,'#e8e2d0'); D('oven_glass',a.im,(.155,-.340,.424),.060,rough=.4,opacity=.75,wear=.12,name='print'); al=np.maximum(al,t.layers.get('print',0))
    s=t.scratches(520,4,4,.87); t.lay(s*f*.6,(.45,.42,.38),.4,add_h=-1.0e-5,name='scratches'); al=np.maximum(al,s*f*.07); t.R+=(t.noise(26,4,5)-.4)*.12
    t.save(out,'Stove_Glass',masks=MK); save_opacity(t,out,'Stove_Glass',np.clip(al,0,1)); print('glass done'); sys.exit()
# ======================================================================= 1 base
metals(t,bowl_chrome=((.72,.71,.70),.15,.05,None),alu_cast=((.55,.55,.54),.48,.10,None),galv=((.56,.58,.59),.40,.10,(.44,.46,.48)),wire=((.62,.61,.59),.28,.06,None),cast_iron=((.050,.049,.050),.60,.22,(.075,.062,.052)),skillet_iron=((.028,.026,.026),.38,.18,(.045,.034,.026)))
TURQ=hexc('#74b5ad'); CREAM=hexc('#efe5cb'); en=M('enamel'); pe=M('panel_enamel'); oe=M('oven_enamel'); we=M('well_enamel'); ke=M('kettle_enamel')
t.paint(en,TURQ,.13,peel=3e-5,var=.03); t.paint(pe,CREAM,.14,peel=2.5e-5,var=.03); t.paint(we,(.86,.84,.77),.14,peel=2.5e-5,var=.03); t.paint(ke,hexc('#a81d17'),.12,peel=2.5e-5,var=.04); t.paint(oe,(.020,.024,.036),.24,peel=4e-5,var=.10)
q,i_=t.cells(420,5); t.lay(oe*(1-ss(.10,.13+.24*i_,q))*(i_>.35),(.50,.53,.57),.24,name='enamel_speckle'); q,i_=t.cells(330,6); t.lay(ke*(1-ss(.10,.12+.18*i_,q))*(i_>.45)*.8,(.86,.78,.68),.14,name='enamel_speckle')
plastics(t,dict(black=('#0b0b0c',.8),black_paint=('#161616',.42,8e-5),rubber=('#141312',.78,6e-5),knob=('#e9dfc6',.20,1e-5),bakelite=('#150f0c',.20,1e-5),mark_red=(RED,.25,1e-5),lamp=('#ffe2ac',.2),lamp_amber=('#ff8a10',.12,0),clock_face=('#f3ecd8',.30,0),tube=('#f2f0e6',.18,0),ceramic=('#e6e0d2',.35),
    cap_black=('#131314',.45,9e-5),hose_yellow=('#d9a514',.42,5e-5),dish=('#ece5d3',.10,1e-5),egg_white=('#f1ebdb',.22,2e-5),yolk=('#ee8f08',.10,1e-5),crust=('#c98a3c',.62,2e-4),towel=('#ece6d8',.95,0)))
t.Em[M('lamp')]=(1.,.70,.32); t.Em[M('lamp_amber')]=(1.,.30,.02); t.Em[M('tube')]=np.array((.95,.86,.66),f32)*.55
screws(t,'(side_bolts|door_screws|bg_screws)',.0021,.0004,'mix'); screws(t,'back_screws',.0035,.0006,'slot'); brush(t,M('galv'),0,.4)
# galvanised spangle, cast iron sand texture
gv=M('galv'); q,i_=t.cells(75,7); t.C*=(1+gv*(i_-.5)*.34)[:,None]; t.R+=gv*(i_-.5)*.16
ci=M('cast_iron','skillet_iron','cap_black'); t.H+=ci*(t.noise(520,3,8)-.5)*3.2e-4*np.where(M('skillet_iron'),.5,1); t.H-=M('cast_iron')*ss(.66,.76,t.noise(260,2,9))*2.2e-4; al=M('alu_cast'); t.H+=al*(t.noise(600,2,10)-.5)*2e-4
hz=Pt('gas_hose'); rb=np.sin((Z+X*.6+Y*.5)*2*np.pi/.0045); t.H+=hz*rb*2.5e-4
# towel gingham weave
tw=M('towel')
if tw.any():
    fr=Z; uw=np.sin(X*2*np.pi/.0021)*np.sin(fr*2*np.pi/.0021); a=((X/.0135)%2<1)*1.; b=((fr/.0135)%2<1)*1.; k=(a+b)/2; col=hexc('#ece6d8')*(1-k[:,None])+hexc('#b3211c')*k[:,None]; t.lay(tw,col*(1+.14*uw)[:,None],.95); t.H+=tw*uw*1.2e-4
    t.lay(tw*(Z<.4330),hexc('#ece6d8')*(1+.2*uw)[:,None],.95); t.lay(tw*ss(.56,.70,t.noise(17,4,11))*.55,(.30,.15,.045),.92,name='towel_stains'); t.lay(tw*ss(.64,.72,t.noise(30,4,12))*.6,(.07,.035,.015),.9,name='towel_stains')
print('base %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 2 art
def star(a,x,y,r,fill,n=8):                       # atomic age starburst
    for k in range(n):
        q=math.pi*2*k/n; L=r*(1 if k%2==0 else .55); w=r*.055; a.poly([(x+S_(q)*L,y-C_(q)*L),(x+C_(q)*w*1.6,y+S_(q)*w*1.6),(x-S_(q)*w,y+C_(q)*w),(x-C_(q)*w*1.6,y-S_(q)*w*1.6)],fill)
        if k%2==0: a.circ(x+S_(q)*L*1.12,y-C_(q)*L*1.12,r*.055,fill)
if setn=='body':
    PNn=(0,-.9928,.1200); PK=dict(n=PNn,rough=.16,height=2.5e-5,wear=.10,depth=.010)
    KX=(-.300,-.205,0,.205,.300); NM=('LEFT REAR','LEFT FRONT','OVEN','RIGHT FRONT','RIGHT REAR')
    for i,x in enumerate(KX):
        a=img(92,110,ppm=16); c=(46,55)
        if i==2:
            for T in range(200,526,25): q=math.radians(40+(T-200)*.41); r1=32.5 if T%50==0 else 31; a.line([(c[0]+28.5*S_(q),c[1]-28.5*C_(q)),(c[0]+r1*S_(q),c[1]-r1*C_(q))],INK,.55 if T%50==0 else .35); T%50==0 and a.text(c[0]+38*S_(q),c[1]-37*C_(q),str(T),5.4,INK)
            q=math.radians(212); a.text(c[0]+39*S_(q),c[1]-35*C_(q),'BROIL',5.4,RED); a.d.arc([(c[0]-30)*16,(c[1]-30)*16,(c[0]+30)*16,(c[1]+30)*16],-90+176,-90+228,fill=RED,width=16)
        else:
            for k in range(28): q=math.radians(38+k*9.6); w=.35+1.5*(1-k/27); a.line([(c[0]+28.5*S_(q),c[1]-28.5*C_(q)),(c[0]+(29.2+w)*S_(q),c[1]-(29.2+w)*C_(q))],RED,.75)
            for q,s in((38,'HI'),(168,'MED'),(297,'LO')): q=math.radians(q); a.text(c[0]+37*S_(q),c[1]-36*C_(q),s,5.6,INK)
        a.poly([(c[0]-1.6,c[1]-33),(c[0]+1.6,c[1]-33),(c[0],c[1]-29)],INK); a.text(c[0],c[1]-38,'OFF',6.4,INK); a.text(c[0],c[1]+47.5,NM[i],5.6,INK)
        if i!=2:                                     # four burner pictogram
            for u in(0,1):
                for v in(0,1): on=(u==(i>2))and(v==(i in(1,3))); bx,by=c[0]+31+u*5.4,c[1]+40.5+v*5.4; a.circ(bx,by,2.1,RED if on else None,INK,.4)
        D('panel$',a.im,(x,-.337,.806),.092,.110,**PK)
    for x,s,s2 in((-.105,'SPARK','PUSH TO LIGHT'),(.105,'OVEN ON','')): a=img(50,46,ppm=18); a.text(25,7,s,6,INK); s2 and a.text(25,40,s2,3.7,INK,MED); D('panel$',a.im,(x,-.337,.8085),.050,**PK)
    a=img(738,116,ppm=8); [a.line([(0,y),(738,y)],RED,w) for y,w in((4.2,1.1),(6.4,.4),(111.8,1.1),(109.6,.4))]; D('panel$',a.im,(0,-.337,.806),.738,.1165,**PK)
    # back guard panel
    BN=(0,-.9991,.0419); BKW=dict(n=BN,rough=.16,height=3e-5,wear=.09)
    a=img(660,142,ppm=9); a.rect(6,6,648,130,None,RED,.9,r=11); a.rect(8.4,8.4,643.2,125.2,None,INK,.3,r=9)
    for x,y,r,c in((52,38,17,RED),(88,104,10,'#3f8f88'),(228,28,9,'#c08a2a'),(252,106,14,RED),(396,104,11,'#3f8f88'),(500,32,12,'#c08a2a'),(620,34,11,'#3f8f88'),(612,108,15,RED),(500,108,7,INK),(30,84,6,INK)): star(a,x,y,r,c)
    for k in range(25): q=math.radians(k*13.3); L=3.2 if k%4==0 else 1.7; a.line([(435+25.5*S_(q),71-25.5*C_(q)),(435+(25.5+L)*S_(q),71-(25.5+L)*C_(q))],INK,.5); k%4==0 and a.text(435+34*S_(q),71-33*C_(q),str(k//4*10),6.0,INK)
    a.text(435,117,'MINUTE MINDER',6.4,INK); a.text(560,106,'APPLIANCE OUTLET',5.6,INK); a.text(560,112.5,'10 A  MAX',4.6,RED); D('bg_panel',a.im,(0,.2395,1.0480),.660,.142,**BKW)
    a=img(170,60,ppm=16); outline(a,85,26,'Emberlee',36,RED,LOB,RED,.15,shadow='#e2b04a',sh=(.9,.9)); a.text(85,52,'D U C H E S S   4 0 0',7,INK); D('(bg_panel|script_badge)',a.im,(-.200,.2380,1.0480),.170,.060,**BKW)
    a=img(74,20,ppm=22); a.text(37,10,'DUCHESS 400',6.8,'#1b1815',LIM); a.rect(1.2,1.2,71.6,17.6,None,'#1b1815',.4,r=8); D('door_badge',a.im,(.270,-.3446,.330),.074,.020,rough=.5,metal=.3,height=-1.6e-4,wear=.10,name='badge_engraving')
    # back plate and warnings
    a=img(120,80,'#c5c6c2',16); a.rect(1.2,1.2,117.6,77.6,outline='#1a1a1a',lw=.6,r=1.5); a.rect(1.2,1.2,117.6,13,'#1a1a1a',r=1.5); a.text(60,7.7,'EMBERLEE RANGE WORKS',8,'#dcdcd6')
    for i,(k,v) in enumerate((('MODEL','DUCHESS 400-T'),('SERIAL No.','E4-55-018826'),('TOP BURNERS','4 x 9000 BTU'),('OVEN','18000 BTU'),('GAS','NAT. 4 in. W.C.'),('ELEC','120 V 60 Hz 1.4 A'))): a.text(6,22+i*9.4,k,6,'#1a1a1a',MED,'lm'); a.text(44,22+i*9.4,v,6.6,'#1a1a1a',MONO,'lm')
    D('back_plate',a.im,(0,.3232,.470),.120,.080,n=BK,rough=.4,metal=.5,height=-5e-5,wear=.12)
    a=img(130,56,'#f0c419',14); a.rect(1.5,1.5,127,53,None,'#111',1); a.warn(20,30,15); a.text(80,13,'IF YOU SMELL GAS',11,'#111'); a.text(80,26,'Open windows. No flames.',8,'#111',MED); a.text(80,36,'Close valve at the wall.',8,'#111',MED); a.text(80,46,'Do not touch switches.',8,'#111',MED); D('back_panel',a.im,(.170,.3222,.545),.115,n=BK,rough=.45,height=1.2e-4,wear=.26,rot=2)
    a=img(60,20,ppm=16); a.text(30,10,'GAS INLET 1/2',10,'#1a1a1a'); D('back_panel',a.im,(.190,.3222,.480),.055,n=BK,rough=.4,wear=.2)
    a=img(110,40,'#e9e2cd',14); a.text(55,12,'INSPECTED',11,'#1d4a86'); a.text(55,28,'No. 27  M. Odell',15,'#1d4a86',HAND); a.rect(1.5,1.5,107,37,None,'#1d4a86',.6); D('back_panel',a.im,(-.180,.3222,.545),.080,n=BK,rough=.85,height=1.2e-4,wear=.2,rot=-3)
    # recipe card taped to the right side
    a=img(127,86,'#f3ead0',14); [a.line([(6,22+i*8.2),(121,22+i*8.2)],'#9db6c4',.25) for i in range(8)]; a.line([(6,14.5),(121,14.5)],'#c9504a',.4); a.text(8,9,"Gran's apple pie",13,'#23306b',HAND,'lm')
    for i,s in enumerate(('6 tart apples, 1 lemon','3/4 cup sugar, cinnamon!','butter the size of an egg','2 crusts, slit the top','oven 375, about 50 min','(watch it. ours runs hot)')): a.text(9,19.4+i*8.2,s,9.6,'#23306b',HAND,'lm')
    r_=np.random.default_rng(3); [a.circ(*r_.uniform((8,18),(120,80)),r_.uniform(.5,3.2),None if k%4==0 else (150,96,30,70),(140,85,25,110),.4) for k in range(16)]
    D('body$',a.im,(.380,-.060,.660),.127,n=(1,0,0),rough=.88,height=2.2e-4,rot=2,name='recipe_card')
    for y,z,r in((-.118,.704,42),(-.004,.708,-40)): b=img(34,14,(226,208,150,205),12); D('body$',b.im,(.380,y,z),.034,n=(1,0,0),rough=.35,height=6e-5,rot=r,name='tape')
    a=img(70,70,ppm=16); star(a,35,35,24,'#e2b04a'); a.circ(35,35,9,'#e2b04a'); D('body$',a.im,(-.380,-.200,.300),.05,n=(-1,0,0),rough=.4,height=1e-4,wear=.24,rot=12)
else:
    a=img(94,94,'#f3ecd8',24); a.circ(47,47,45,None,RED,.8)
    for k in range(60): q=k*math.pi/30; r0=39 if k%5 else 36.5; a.line([(47+r0*S_(q),47-r0*C_(q)),(47+42*S_(q),47-42*C_(q))],INK,.35 if k%5 else 1.1)
    for k in range(1,13): q=k*math.pi/6; a.text(47+30.5*S_(q),47-30.5*C_(q),str(k),9.5,INK,LIM)
    a.text(47,31,'Emberlee',7,RED,LOB); a.text(47,64,'ELECTRIC',3.4,INK); star(a,47,47,13,'#8fc4bd'); D('clock_face',a.im,(0,.2340,1.0480),.094,.094,n=(0,-.9991,.0419),rough=.28,name='dial')
    a=img(170,60,ppm=16); outline(a,85,26,'Emberlee',36,RED,LOB,RED,.15,shadow='#e2b04a',sh=(.9,.9)); a.text(85,52,'D U C H E S S   4 0 0',7,INK); D('script_badge',a.im,(-.200,.2380,1.0480),.170,.060,n=(0,-.9991,.0419),rough=.16,height=3e-5,wear=.09)
print('art %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 3 wear
allen=en|pe|we; low=1-ss(.10,.30,Z)
t.chips(allen,.47,primer=(.016,.017,.024),metal_c=(.17,.12,.09),rust=.85,flat=-.10,thick=2.4e-4,bias=.10*low+.05*Pt('top_plate')); t.chips(ke,.40,primer=(.014,.014,.018),metal_c=(.12,.09,.07),rust=.6,flat=-.08,thick=2e-4); t.chips(oe,.38,primer=(.10,.055,.03),metal_c=(.12,.075,.05),rust=.9,flat=-.05,thick=1.5e-4)
cz=t.warp(18,.03,2,50).cells(34,51)[0]; edg=np.abs(t.warp(20,.012,2,52).noise(26,3,53)-.5); t.lay((allen|ke)*(1-ss(.0015,.0045,edg))*ss(.52,.66,t.noise(5,3,54))*.50,(.15,.10,.06),.35,add_h=-1e-5,name='crazing')
t.lay(t.scratches(310,1,5,.84)*allen*.30,t.C*.62,.45,add_h=-1.5e-5,name='scratches'); wear_plastic(t,M('rubber','bakelite','black_paint','hose_yellow'),.45,.4); wear_metal(t,M('screw','zinc','alu','galv','steel','brass','alu_cast'),.4,.4,.83)
ch=M('chrome','bowl_chrome'); t.lay(ch*t.scratches(420,5,5,.82)*.35,t.C*.88,.32,add_h=-1.2e-5,name='scratches'); t.R+=ch*(t.noise(26,4,55)-.42)*.16; t.lay(ch*ss(.76,.83,t.noise(150,3,56)+t.crev*.16)*.7,(.13,.055,.022),.8,.1,add_h=4e-5,name='chrome_pitting')
r=ss(.58,.74,t.noise(30,5,57)+t.crev*.18+(t.rnd-.5)*.2); t.rust(r*M('screw','zinc','galv')*np.where(gv,.55,.85),.05); br=M('brass'); t.lay(br*ss(.45,.72,t.noise(40,4,58)+t.crev*.3)*.6,(.18,.10,.04),.5,.7,name='tarnish')
sw=t.warp(5,.10,2,59).noise(150,2,60,sq=(1,1,.12)); t.R+=allen*(sw-.5)*.10
print('wear %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 4 grease, burnt food, heat
bx=[(sx*.181,y) for sx in(-1,1) for y in(-.152,.108)]; db=np.min([np.hypot(X-x,Y-y) for x,y in bx],axis=0); n=t.noise(24,5,61); n9=t.noise(90,4,62)
q,i_=t.cells(120,63); spot=(1-ss(.08,.12+.24*i_,q)); q2,i2=t.cells(300,64); fine=(1-ss(.10,.14+.2*i2,q2))
up=t.up>.6
if setn=='body':
    tp=Pt('top_plate'); t.lay(tp*up*(1-ss(.09,.21,db*(.55+.9*n)))*.45,OIL,.28,name='grease_film'); t.lay(tp*up*spot*(i_>.55)*.85,OIL,.25,0,add_h=7e-5,name='grease_splatter'); t.lay(tp*up*fine*(i2>.55)*.7,(.13,.060,.018),.35,add_h=4e-5,name='grease_splatter')
    t.lay(tp*ss(.35,.75,t.crev+.5*(n-.5))*.55,(.050,.026,.011),.5,name='burnt_grease')
    pn=Pt('panel$'); t.lay(pn*spot*(i_>.62)*ss(.45,.6,n)*.8,(.16,.075,.022),.28,add_h=5e-5,name='grease_splatter'); kd=np.min([np.hypot(X-x,Z-.806) for x in(-.300,-.205,0,.205,.300)],axis=0); t.lay(pn*(1-ss(.024,.040,kd*(.7+.6*n)))*.42,(.17,.095,.035),.4,name='hand_grease')
    bp=Pt('(bg_panel)'); h=1-ss(.98,1.10,Z+(n-.5)*.06); t.lay(bp*(.20+.5*h)*ss(.35,.65,n)*.6,(.42,.27,.10),.30,name='grease_film'); t.lay(bp*spot*(i_>.55)*(.4+.6*h)*.8,(.20,.095,.028),.26,add_h=6e-5,name='grease_splatter'); t.lay(bp*fine*(i2>.68)*.6,(.24,.12,.04),.3,name='grease_splatter')
    dr=Pt('(door$|win_trim)'); ds=np.hypot(np.maximum(np.abs(X)-.23,0),np.maximum(np.abs(Z-.505)-.115,0)); t.lay(Pt('door$')*(1-ss(.0,.05,ds*(.6+.8*n)))*ss(.585,.66,Z)*.42,(.36,.21,.07),.35,name='heat_stain'); t.lay(Pt('door$')*ss(.708,.728,Z+(n-.5)*.02)*.45,(.22,.12,.04),.45,name='heat_stain')
    for k,(u,l,z0) in enumerate(((-.31,.10,.724),(-.06,.07,.724),(.09,.13,.724),(.17,.06,.724),(.325,.16,.724),(.04,.09,.395),(-.14,.06,.395))): drip(t,'door$',0,u,.011,z0,l,(.17,.080,.024),.6,30+k,420,.28,'grease_runs',FR)
    for k,(u,l) in enumerate(((-.25,.05),(-.10,.035),(.105,.05),(.26,.07))): drip(t,'panel$',0,u,.010,.862,l,(.17,.080,.024),.75,50+k,380,.28,'grease_runs',FR)
    for sg in(-1,1):
        for k,(u,l) in enumerate(((-.20,.22),(-.05,.12),(.09,.28),(.21,.16))): drip(t,'body$',1,u*sg+.02,.018,.894,l,(.20,.105,.035),.62,60+k+4*sg,260,.35,'grease_runs',(sg,0,0))
        for y in(-.250,.296):
            for z in(.130,.500,.870): drip(t,'body$',1,y,.006,z-.004,.055,RU,.8,int(80+z*40+sg),520,.7,'rust_runs',(sg,0,0))
    t.lay(oe*ss(.42,.62,n+.12*(1-ss(.31,.42,Z)))*.80,(.060,.026,.010),.55,add_h=6e-5,name='baked_grease'); t.lay(oe*spot*(i_>.4)*.85,(.030,.014,.007),.45,add_h=1.2e-4,name='baked_grease')
    kk=Pt('(plinth|drawer$|feet)'); t.lay(Pt('(drawer$|drawer_press)')*t.scratches(220,9,3,.80)*.5,(.05,.045,.045),.5,name='kick_scuffs'); rg=np.random.default_rng(6)
    fingerprints(t,[((rg.uniform(-.33,.33),-.3420,rg.uniform(.63,.71)),FR) for i in range(16)]+[((rg.uniform(-.2,.2),-.3345,rg.uniform(.16,.23)),FR) for i in range(8)],'(door$|drawer_press)',3,.7,.0095); fingerprints(t,[((u,-.383,.677+rg.normal()*.003),FR) for u in(.02,.04,.06,.09,.16)],'door_handle',4,.7,.008)
    for z in(.130,.370,.610,.860):
        for x in(-.345,.345): drip(t,'back_panel',0,x,.007,z-.005,.07,RU,.8,int(110+z*50),480,.7,'rust_runs',BK)
    cob=ss(.60,.72,t.noise(16,4,65))*Pt('back_'); t.lay(cob*.45,(.33,.28,.21),.95,name='lint')
else:
    # wells: baked rings and food under each burner
    wl=Pt('wells'); ring=np.exp(-((db-.100-(n-.5)*.02)/.012)**2); t.lay(wl*(1-ss(.07,.16,db*(.55+.9*n)))*.70,OIL,.26,name='grease_film'); t.lay(wl*ring*ss(.3,.6,n9)*.85,BURN,.6,add_h=1.5e-4,name='burnt_ring'); t.lay(wl*spot*(i_>.42)*.9,(.045,.019,.007),.35,add_h=1.4e-4,name='burnt_food'); t.lay(wl*fine*(i2>.5)*.75,OIL,.35,add_h=5e-5,name='grease_splatter')
    # drip bowls: heat tint from straw to blue, burnt centre
    bw=M('bowl_chrome'); w=db+(n-.5)*.016; tint=np.stack([np.interp(w,(.030,.045,.058,.070,.086),c) for c in((.10,.16,.42,.66,.72),(.075,.17,.26,.50,.71),(.07,.30,.20,.27,.68))],1).astype(f32); t.lay(bw*(1-ss(.078,.092,w)),tint,.20,1,name='heat_tint'); t.lay(bw*(1-ss(.040,.066,db*(.6+.85*n9)))*.85,BURN,.65,.1,add_h=1.5e-4,name='burnt_ring'); t.lay(bw*ss(.56,.66,n)*ss(.4,.6,n9)*.85,(.030,.014,.007),.45,.1,add_h=1.6e-4,name='burnt_food'); t.lay(bw*spot*(i_>.5)*.85,(.05,.020,.008),.35,.1,add_h=1e-4,name='burnt_food')
    t.lay(al*ss(.4,.65,n9+t.crev*.2)*.75,(.055,.045,.040),.7,.3,name='soot'); cb=M('cap_black'); t.lay(cb*ss(.5,.72,t.noise(70,4,66)+t.edge*.15)*.55,(.26,.24,.22),.85,name='heat_ash'); t.lay(cb*ss(.60,.72,t.noise(50,4,67))*.7,(.16,.07,.03),.8,name='rust_bloom')
    # grates: greyed fingers over the flame, baked grease, rust
    gt=M('cast_iron'); hot=1-ss(.035,.085,db*(.75+.5*n)); t.lay(gt*hot*(.35+.5*n9),(.21,.185,.165),.78,.25,name='heat_ash'); t.lay(gt*ss(.60,.74,t.noise(34,5,68)+t.crev*.12)*.8,(.17,.068,.026),.85,.05,add_h=8e-5,name='rust_bloom'); t.lay(gt*ss(.52,.66,t.noise(44,4,69))*(1-hot)*.75,(.020,.012,.008),.22,.1,add_h=1.3e-4,name='baked_grease'); t.lay(gt*t.edge*(t.N[:,2]>.3)*.55,(.22,.21,.205),.34,.9,name='edge_polish')
    # skillet: seasoned sheen, oil pool, crumbs; eggs with lacy brown rim
    sk=Pt('skillet$'); r=np.hypot(X+.181,Y+.152); inn=sk*(r<.112)*(t.N[:,2]>.1); t.lay(inn*ss(.35,.6,n+.3*(1-ss(.05,.1,r)))*.85,(.030,.017,.007),.07,.1,name='hot_oil'); q,ii=t.cells(230,70); t.lay(inn*(1-ss(.12,.2,q))*(ii>.65)*.9,(.07,.030,.010),.4,0,add_h=2e-4,name='crumbs'); t.lay(sk*(1-inn)*ss(.5,.68,n9)*.6,(.012,.008,.006),.18,.2,add_h=1e-4,name='baked_grease')
    rg=np.random.default_rng(12); ew=M('egg_white'); yk=[(-.209,-.116),(-.139,-.176)]; de=np.min([np.hypot(X-x,Y-y) for x,y in yk],axis=0); e=ew*ss(.031,.0415,de+(n9-.5)*.016); t.lay(e*.9,np.array([.45,.21,.055],f32)*(.4+1.2*t.noise(260,3,71))[:,None],.42,add_h=-1e-4,name='browned_edge'); t.lay(ew*ss(.62,.76,e+(n9-.5)*.6)*.85,(.10,.038,.012),.5,name='browned_edge'); t.H+=ew*(t.noise(140,4,72)-.5)*1.2e-3; ye=M('yolk'); t.lay(ye*(1-ss(.0068,.012,Z-.9505))*.5,(.90,.42,.05),.2)
    q,ii=t.cells(520,73); pep=(1-ss(.14,.22,q))*(ii>.82); t.lay((ew|ye)*pep,(.03,.02,.015),.7,add_h=1.5e-4,name='pepper'); q,ii=t.cells(480,74); t.lay((ew|ye)*(1-ss(.14,.2,q))*(ii>.88),(.92,.92,.9),.15,add_h=1.5e-4,name='salt')
    # pie: browned crust, crimped edge, sugar, bubbling filling
    pc=M('crust'); r=np.hypot(X-.075,Y+.120); an=np.arctan2(Y+.120,X-.075); top=pc*(t.N[:,2]>.2); b=ss(.35,.75,n+.35*ss(.075,.110,r)+(n9-.5)*.4); t.lay(pc*b*.85,(.34,.125,.030),.5,name='browning'); t.lay(pc*ss(.62,.78,n9+.22*ss(.095,.111,r))*.75,(.10,.034,.010),.55,name='browning'); t.H+=pc*(t.noise(120,4,75)-.5)*1.6e-3; t.H+=pc*ss(.088,.094,r)*np.sin(an*44)*9e-4; t.lay(pc*ss(.088,.094,r)*ss(.3,.9,np.sin(an*44))*.3,(.78,.50,.20),.5)
    sl=np.min([np.where((x>.012)&(x<.060),np.abs(y),1) for k in range(5) for x,y in[(np.cos(k*1.2566)*(X-.075)+np.sin(k*1.2566)*(Y+.12),-np.sin(k*1.2566)*(X-.075)+np.cos(k*1.2566)*(Y+.12))]],axis=0); t.lay(top*(1-ss(.0022,.0075,sl*(.6+.8*n9)))*.92,(.30,.070,.008),.10,0,add_h=-6e-4,name='filling'); q,ii=t.cells(700,76); t.lay(top*(1-ss(.15,.25,q))*(ii>.7),(.92,.85,.70),.2,add_h=1e-4,name='sugar')
    ds=M('dish'); t.lay(ds*(np.abs(r-.1165)<.0022)*(t.N[:,2]>-.5),hexc('#2d5f9a'),.1); t.lay(ds*ss(.55,.68,n9+.2*(Z>.470))*.7,(.12,.038,.010),.35,add_h=1e-4,name='burnt_food')
    # oven racks: browned steel
    wr=M('wire'); t.lay(wr*ss(.35,.65,t.noise(30,4,77))*.75,(.19,.105,.045),.45,.6,name='heat_tint'); t.lay(wr*ss(.60,.72,n9)*.8,(.030,.014,.008),.5,0,add_h=1e-4,name='baked_grease')
    # kettle: sooty base, limescale at spout, water spots
    zk=Z-.9505; so=ke*(1-ss(.0,.045,zk*(.55+.9*n))); t.lay(so*.85,(.020,.013,.010),.55,name='soot'); t.lay(Pt('kettle_spout')*ss(1.058,1.068,Z+(n-.5)*.012)*.45,(.76,.73,.66),.8,add_h=6e-5,name='limescale'); t.lay(ke*spot*(i_>.6)*(zk<.07)*.75,OIL,.25,add_h=5e-5,name='grease_splatter')
    kn=M('knob'); t.lay(kn*ss(.42,.72,t.noise(60,4,78)+t.crev*.45)*.55,(.24,.13,.045),.42,name='hand_grease'); t.lay(kn*(1-ss(.002,.006,np.abs(t.warp(40,.004,2,79).noise(30,2,80)-.5)))*ss(.5,.6,n)*.5,(.18,.10,.05),.4,add_h=-3e-5,name='hairline_cracks')
    cf=M('clock_face'); rr=np.hypot(X,Z-1.048); t.lay(cf*ss(.030,.047,rr+(n-.5)*.012)*.35,(.45,.28,.10),.35,name='yellowing')
    rg=np.random.default_rng(8); fingerprints(t,[((x+rg.normal()*.004,-.36,.806+rg.normal()*.006),PN) for x in(-.3,-.205,0,.205,.3) for PN in((0,-.9928,.12),)],'knob_',5,.5,.008)
keep=M('egg_white','yolk','crust','clock_face','lamp','lamp_amber','tube','dish'); t.smudges(1-.6*keep,.09); t.grime(1-.92*keep,.72,color=(.040,.022,.011),rough=.50); t.dust(1-np.where(keep|M('skillet_iron','towel','kettle_enamel'),.9,0),.32 if setn=='body' else .14,color=(.34,.29,.23),low=.10 if setn=='body' else 0.)
# warm light from the oven lamp, baked as a soft glow so the inside reads through the glass
L=np.array((.200,.170,.640),f32)-t.P; d=np.linalg.norm(L,axis=1); lit=Pt('(cav_liner|rack_|pie|oven_floor)')*np.clip((t.N*L).sum(1)/np.maximum(d,1e-4)*.7+.3,0,1)/(1+(d/.16)**2)*(.35+.65*t.ao); t.Em+=(t.C+.012)*np.array((1.,.66,.34),f32)*(lit*2.6)[:,None]
t.save(out,'Stove_'+setn.capitalize(),masks=MK); print('done %.1f'%(time.time()-t0))
