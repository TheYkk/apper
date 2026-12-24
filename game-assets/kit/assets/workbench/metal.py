C2=lambda c:np.asarray(c,f32)
def axis(rx):
    "distance along the long axis and angle for every matching part"
    s_=np.zeros(t.n,f32); an=np.zeros(t.n,f32); m=t.part(rx)
    for p in np.unique(t.pid[m]):
        i=np.flatnonzero(t.pid==p); q=P[i]-P[i].mean(0); w,v=np.linalg.eigh(np.cov(q.T)); s_[i]=q@v[:,2]; an[i]=np.arctan2(q@v[:,1],q@v[:,0])
    return m,s_,an
def wrap(img,c,r,z0,z1,m,a0=-90,span=None,rough=.5,metal=0,wear=.3,height=8e-5):
    "cylindrical label, a0 = angle that the middle of the art faces"
    a=np.asarray(img.convert('RGBA')).astype(f32)/255; H_,W_=a.shape[:2]; span=span or W_/H_*(z1-z0)/r; tx_=float(np.median(t.tx[m])); k=(z1-z0)/H_/tx_
    if k<.8: a=np.stack([np.asarray(Image.fromarray(a[...,c]).resize((max(8,int(W_*k*1.4)),max(8,int(H_*k*1.4))),Image.LANCZOS)) for c in range(4)],-1); H_,W_=a.shape[:2]
    an=(np.arctan2(Y-c[1],X-c[0])-math.radians(a0)+np.pi)%(2*np.pi)-np.pi; x=an/span+.5; y=(z1-Z)/(z1-z0); ok=m&(x>0)&(x<1)&(y>0)&(y<1)&(np.abs(N[:,2])<.6)&(((X-c[0])*N[:,0]+(Y-c[1])*N[:,1])>0); i=np.flatnonzero(ok); g=[ndi.map_coordinates(a[...,c_],[y[i]*H_-.5,x[i]*W_-.5],order=1,mode='nearest') for c_ in range(4)]
    n=(t.noise(30,4,133)[i]-.5)*1.0+.5+(t.noise(150,2,134)[i]-.5)*.35-t.edge[i]*.3; al=np.clip(g[3],0,1)*ss(wear-.02,wear+.03,n); q=np.zeros(t.n,f32); q[i]=al; c=np.zeros((t.n,3),f32); c[i]=srgb2lin(np.clip(np.stack(g[:3],1),0,1)); t.lay(q,c,rough,metal,add_h=height,name='labels'); return q
# 1. base coats ---------------------------------------------------------------
V=M('vise_enamel'); TB=M('tbox_paint'); LE=M('lamp_enamel'); OE=M('oil_enamel'); BR=M('bracket'); TS=M('tool_steel'); SS=M('saw_steel'); ZN=M('zinc'); SD=M('steel_dark'); TN=M('tin'); CM=M('can_metal'); PU=M('pull')
t.paint(V,hexc('#1a4070'),.34,peel=1.6e-4,var=.12); t.H+=V*(t.noise(150,3,8)-.5)*3.5e-4            # enamel over rough casting
t.paint(TB,RED,.36,var=.10); t.H+=TB*(t.noise(7,2,9)-.5)*1.5e-3; t.paint(LE,GREEN,.28,var=.08); t.paint(OE,AMBER,.32,var=.08); t.paint(BR,(.030,.031,.033),.48,peel=6e-5)
t.base(TS,(.44,.43,.41),.34,1,var=.16,grain=3e-5,hue=(.30,.27,.24),part_var=.10); t.base(SS,(.50,.49,.47),.30,1,var=.12,hue=(.33,.29,.24)); t.H+=SS*(t.noise(18,2,10,sq=(1,1,60))-.5)*3e-5
t.base(ZN,(.58,.56,.50),.36,1,var=.15,hue=(.60,.50,.30),part_var=.18); t.base(M('screw_steel'),(.60,.54,.36),.32,1,var=.12,part_var=.25); t.base(SD,(.20,.195,.19),.42,1,var=.2,grain=5e-5,hue=(.16,.11,.08)); t.base(M('spring'),(.50,.49,.46),.30,1,var=.1)
t.base(TN,(.60,.58,.53),.34,1,var=.12,hue=(.45,.38,.28)); t.base(CM,(.56,.56,.55),.33,1,var=.10,hue=(.42,.40,.36)); t.base(PU,(.34,.24,.12),.42,1,var=.2,grain=5e-5,hue=(.16,.10,.05)); t.base(M('brass'),(.60,.40,.15),.33,1,var=.15,hue=(.26,.15,.06)); t.base(M('ruler_steel'),(.62,.61,.58),.32,1,var=.07,hue=(.46,.42,.36))
t.base(M('rust_fill'),(.10,.05,.03),.85,0,var=.5,grain=8e-4,grain_f=300); f1,fi=t.cells(170,9); t.lay(M('rust_fill'),(np.where(fi[:,None]>.5,C2((.32,.29,.24)),C2((.13,.055,.025))))*(1-ss(.2,.75,f1)*.85)[:,None],.5,.4,add_h=0); t.H-=M('rust_fill')*f1*2e-3
t.base(M('red_plastic'),hexc('#a51d12'),.30); t.base(M('yellow_plastic'),hexc('#d69a0c'),.36); t.base(M('green_plastic'),hexc('#1d6b34'),.30); t.base(M('black_plastic'),(.022,.022,.023),.48,grain=5e-5,grain_f=900); t.base(M('rubber'),(.020,.020,.020),.66,var=.2)
t.base(M('white_enamel'),(.74,.72,.66),.30); t.base(M('bulb'),(.80,.79,.74),.16); t.base(M('paper'),(.62,.55,.40),.85,var=.12,hue=(.42,.30,.16)); t.base(M('tape'),(.055,.055,.058),.45)
tp=M('tape'); rt=np.hypot(X-.590,Z-1.235); t.H+=tp*(np.abs(N[:,1])>.6)*np.sin(rt*2*np.pi/.0016)*6e-5; t.lay(tp*(np.abs(N[:,1])>.6)*(.5+.5*np.sin(rt*2*np.pi/.0021+t.noise(8,2,11)*8))*.35,(.13,.125,.115),.6)
# 2. relief: knurls, threads, springs, castings ---------------------------------
jp=t.part('vise_jawplate')&(np.abs(N[:,1])>.7); k=np.abs(((X+Z)/.0034)%1-.5)+np.abs(((X-Z)/.0034)%1-.5); gv=1-ss(.18,.55,k); t.H-=jp*gv*7e-4; t.lay(jp*gv*.8,(.05,.042,.034),.7); t.lay(jp*(1-gv)*.6,(.62,.60,.56),.24)
m,s_,an=axis('vise_thread'); th=np.sin(s_*2*np.pi/.0032+an); t.H+=m*th*5e-4; t.lay(m*(th<-.2)*.7,(.03,.022,.014),.6)
for rx,ph,h in(('loose_screw|loose_bolt|loose_tinbolts',.0017,2.6e-4),('lamp_spring_',.0030,6e-4),('lamp_cscrew|vise_screw',.0024,1.5e-4)):
    m,s_,an=axis(rx); rad=np.abs(N@np.zeros(3,f32)); th=np.sin(s_*2*np.pi/ph+an); sm=m&(M('spring')|(np.abs(s_)<.017)); t.H+=sm*th*h; t.lay(sm*ss(.1,-.6,-(-th))*0+sm*(1-ss(-.7,-.1,th))*.85,(.03,.025,.018),.6,.5)
def stamp(txt,c,n_,up_,w,m,size=(100,24),sz=16,h=-3.5e-4,ink=.55,f='BarlowCondensed-Bold',**kw):
    a=Art(*size); a.text(size[0]/2,size[1]/2,txt,sz,'#fff',f); t.decal(a.im,c,n_,up_,w,emboss=h,m=m,**kw)
    if ink: b=Art(*size); b.text(size[0]/2,size[1]/2,txt,sz,'#0c0a08',f); t.decal(b.im,c,n_,up_,w,m=m,rough=.7,metal=.3,opacity=ink,**kw)
for sg in(-1,1):
    a=Art(100,40); a.text(50,12,BRAND,20); a.text(50,31,'No 125',14); t.decal(a.im,(-.470+sg*.041,-.176,.9925),(sg,0,0),(0,0,1),.066,emboss=9e-4,m=t.part('vise_fixed'))
a=Art(110,30); a.text(55,15,BRAND,24); t.decal(a.im,(-.470,-.313,1.048),(0,-1,0),(0,0,1),.092,emboss=1.0e-3,m=t.part('vise_moving'),depth=.03)
a=Art(60,60); a.circ(30,30,26,outline='#fff',lw=2); a.text(30,31,'125',24); t.decal(a.im,(-.470,-.337,1.000),(0,-1,0),(0,0,1),.030,emboss=8e-4,m=t.part('vise_moving'),depth=.02)
sizes=(19,17,14,12,10,8); LW=((.250,.026),(.224,.0235),(.2,.021),(.176,.0185),(.154,.0165),(.134,.0148))
for i,(l_,w_) in enumerate(LW):
    zc=1.337-w_*.32-l_/2; wm=t.part('wrench_%d'%(i+1)); g=wm&(np.abs(X-(.110+i*.052))<w_*.27+abs(0))&(np.abs(Z-zc)<l_*.31)&(np.abs(N[:,1])>.7); t.H-=g*2.5e-4; t.lay(g*.35,(.24,.22,.20),.48)
    stamp('%d'%sizes[i]+'   CHROME VANADIUM   '+BRAND,(.110+i*.052,.2932,zc),(0,-1,0),(1,0,0),l_*.60,wm,(150,12),10.5,3.2e-4,.0,depth=.006); t.lay(wm*(np.abs(N[:,1])<.4)*0,(0,0,0))
    stamp(str(sizes[i]),(.110+i*.052,.2932,1.337-w_*.32-l_+w_*1.55),(0,-1,0),(0,0,1),w_*.55,wm,(20,14),13,-3e-4,.8,depth=.008)
stamp('450 g',(-.008,.2832,1.328),(0,-1,0),(0,0,1),.022,t.part('hammer_head'),(40,16),13,-3.5e-4,.8,depth=.004)
stamp(BRAND+'  DROP FORGED',(.490,.2905,1.318),(0,-1,0),(1,0,0),.034,t.part('pliers_head'),(80,14),9,-2.5e-4,.7,depth=.004)
tick('relief')
# 3. printed marks ---------------------------------------------------------------
ca,sa=math.cos(math.radians(2)),math.sin(math.radians(2))
a=Art(240,70); a.d.ellipse([70*12,6*12,170*12,64*12],outline='#1c1a18',width=12); a.text(120,26,BRAND,21,'#1c1a18'); a.text(120,43,'CROSSCUT',10,'#1c1a18'); a.text(120,54,'500 mm   8 TPI',7,'#1c1a18'); a.text(35,30,'WARRANTED',9,'#1c1a18'); a.text(35,41,'SPRING STEEL',8,'#1c1a18'); a.text(205,30,'HAND SET',9,'#1c1a18'); a.text(205,41,'& FILED',9,'#1c1a18')
t.decal(a.im,(-.385,.2993,1.300),(0,-1,0),(sa,0,ca),.200,m=t.part('saw_blade'),rough=.55,metal=.6,wear=.36,opacity=.85,height=-5e-5)
a=Art(310,26,20); W_='#121212'; 
for i in range(0,301):
    h=9 if i%10==0 else 6.5 if i%5==0 else 4.2; x=5+i; a.line([(x,0),(x,h)],W_,.22 if i%5 else .32); 
    if i%5==0: a.line([(x,26),(x,26-(6 if i%25==0 else 3.5))],W_,.3)
    if i%10==0 and 0<i<300: a.text(x,12.4,str(i//10),4.8,W_)
a.text(150,18.5,BRAND+'   STAINLESS   300 mm',4,W_)
r14=math.radians(14); t.decal(a.im,(-.115,-.005,.9016),(0,0,1),(-math.sin(r14),math.cos(r14),0),.310,.026,m=t.part('ruler'),rough=.6,metal=.3,height=-4e-5,wear=.18,depth=.004)
for x,y,s_ in((-.319,-.3076,'BITS & BLADES'),(.319,-.4726,'MEASURING')):
    a=Art(62,17,24); a.rect(1.5,1.5,59,14,outline='#8f2a1c',lw=.35); a.text(31,8.8,s_,8,'#1d2430','ShareTechMono'); t.decal(a.im,(x,y,.7825),(0,-1,0),(0,0,1),.060,m=M('paper'),rough=.85,wear=.12,depth=.004)
a=Art(200,44); a.text(100,16,'WORKSHOP 3',24,'#e8ddc4','SairaStencilOne'); a.text(100,36,'RETURN TO BENCH',12,'#e8ddc4','SairaStencilOne'); t.decal(a.im,(-.330,-.135,.3215),(0,-1,0),(0,0,1),.31,m=t.part('tbox_body'),rough=.55,wear=.40,depth=.02,height=4e-5)
a=Art(100,30); a.text(50,15,BRAND,24,'#e8ddc4'); t.decal(a.im,(-.330,-.040,.4595),(0,0,1),(0,1,0),.12,m=t.part('tbox_lid'),rough=.5,wear=.42,depth=.02)
a=Art(70,46,bg='#ecdca0'); a.rect(0,0,70,46,outline='#1a1a1a',lw=1); a.rect(0,0,70,14,'#1a1a1a'); a.text(35,7,'HANDS OFF',11,'#ecdca0'); a.text(35,24,'these are not',8,'#1a1a1a','BarlowCondensed-Medium'); a.text(35,35,'your tools',8,'#1a1a1a','BarlowCondensed-Medium'); t.decal(a.im,(-.505+.02,-.135,.408+.012),(0,-1,0),(0,0,1),.040,m=t.part('tbox_lid'),rough=.45,wear=.3,depth=.02,height=1.2e-4)
a=Art(70,34,bg='#d9d3bf'); a.text(35,10,BRAND+' LAMP',9,'#1a1a1a'); a.text(35,20,'230 V~  E27',7,'#1a1a1a'); a.text(35,28,'MAX 60 W',7,'#8f1d14'); t.decal(a.im,(.7690,.120,.850),(1,0,0),(0,0,1),.030,m=t.part('lamp_clamp'),rough=.4,wear=.3,height=1e-4)
def dtext(x,s_,z0): stamp(s_,(x,.2755,z0),(0,-1,0),(-1,0,0),.046,t.part('driver_h'),(60,14),12,-2.5e-4,0,depth=.012); b=Art(60,14); b.text(30,7,s_,12,'#efe6cf'); t.decal(b.im,(x,.2755,z0),(0,-1,0),(-1,0,0),.046,m=t.part('driver_h'),rough=.4,wear=.3,depth=.012)
for x,s_ in((-.620,'PH 2'),(-.548,'SL 6.5'),(-.476,'PZ 2'),(-.404,'SL 4'),(-.332,'PH 0')): dtext(x,s_,1.180)
a=Art(40,40,bg=(0,0,0,0)); a.circ(20,20,19,'#e9e2cc'); a.text(20,14,BRAND,6,'#8f1d14'); a.text(20,26,'5 m',14,'#161616'); t.decal(a.im,(.200,-.405,.7100),(0,0,1),(0,1,0),.040,m=t.part('tapem_disc'),rough=.4,wear=.28)
# wrapped labels: coffee tin, paint can, oil can
a=Art(290,58,10,'#7d2016'); a.rect(0,0,290,5,'#d9b25a'); a.rect(0,53,290,5,'#d9b25a')
for q in(72,217): a.d.ellipse([(q-46)*10,8*10,(q+46)*10,50*10],fill='#efe3c2',outline='#d9b25a',width=14); a.text(q,20,'HOLLER & VANE',10,'#3a1a10'); a.text(q,31,'COFFEE',17,'#7d2016','SairaStencilOne'); a.text(q,42.5,'FRESH GROUND  250 g',6,'#3a1a10')
for q in(0,145,290): a.text(q,29,'*',20,'#d9b25a')
lb=wrap(a.im,(.300,-.115),.046,.9100,.9680,t.part('tin_can'),-100,2*np.pi,.40,0,.30)
a=Art(330,95,8,'#e6dfca'); a.rect(0,0,330,22,'#1d4f86'); a.rect(0,86,330,9,'#1d4f86')
for q in(75,240): a.text(q,11.5,BRAND+' COATINGS',10,'#efe6cf'); a.text(q,38,'MACHINE ENAMEL',14,'#16202c'); a.rect(q-52,50,32,22,'#1d4f86'); a.text(q+18,55,'SIGNAL BLUE',11,'#16202c'); a.text(q+18,68,'2.5 L   GLOSS',9,'#16202c','BarlowCondensed-Medium'); a.text(q,80,'Stir well. Keep away from flames.',5.5,'#16202c','BarlowCondensed-Medium')
pc=t.part('paintcan$'); wrap(a.im,(.135,-.090),.0825,.3160,.4110,pc,-96,4.0,.45,0,.30)
a=Art(120,24); a.text(60,12,BRAND+'  OILER',12,'#16202c'); wrap(a.im,(.030,-.060),.040,.9100,.9300,t.part('oilcan_body'),-88,None,.4,0,.34)
# blue paint slopped over the can
an=np.arctan2(Y+.09,X-.135); edge_=.4525-.105*ss(.45,.8,t.noise(26,3,101,sq=(1,1,.03)))-.018*t.noise(9,2,102); pcm=t.part('paintcan')&~M('zinc'); slop=ss(-.0015,.0015,Z-edge_)*ss(.40,.52,t.noise(6,2,103)+.15*(np.cos(an+1.2)))*pcm; t.lay(slop,BLUE*1.1,.26,0,add_h=3e-4,name='paint'); t.lay((t.part('paintcan_lid')&(Z>.449))*ss(.48,.54,t.noise(14,4,104)),BLUE*1.05,.3,0,add_h=2e-4,name='paint')
tick('decals')
# 4. wear ----------------------------------------------------------------------
z=Z; low=1-ss(.02,.30,z); hot=np.clip(t.near((-.47,-.27,1.066),.07)+t.near((-.47,-.12,1.06),.05),0,1)
t.chips(V,.60,primer=(.10,.035,.022),rust=.45,flat=.30,bias=hot*.10); t.chips(TB,.58,primer=(.30,.29,.27),rust=.75,flat=.28,bias=low*.02+ss(.44,.47,z)*.06); t.chips(LE,.52,primer=(.32,.32,.30),rust=.35,flat=.05); t.chips(OE,.50,primer=(.26,.25,.23),rust=.6,flat=.2); t.chips(BR,.60,primer=(.10,.040,.022),rust=.95,flat=.40,bias=low*.10); t.chips(M('white_enamel'),.34,primer=(.12,.12,.11),rust=.8,flat=0)
# polished contact areas
pol=np.clip(t.part('vise_jawplate')*(N[:,2]>.6)+t.part('vise_handle')*.9+t.part('vise_anvil')*(N[:,2]>.5)+t.part('vise_slide')*(np.abs(Y+.248)<.03)+t.part('hammer_head')*(N[:,0]>.8)+t.part('saw_blade')*(1-ss(.004,.016,(Z-1.242)*ca-(X+.225)*-sa+.0)),0,1)*(.55+.6*t.noise(30,3,110)); t.lay(np.clip(pol,0,1)*.8,(.66,.64,.61),.20,1,name='polished')
PL=M('red_plastic','yellow_plastic','green_plastic','black_plastic','rubber'); t.lay(PL*t.edge*(.25+.6*t.noise(60,4,20)),t.C*1.5+.04,.40,name='edge_polish'); t.lay(PL*t.scratches(380,4,5,.80)*.5,t.C*1.35+.05,.6,add_h=-2e-5,name='scratches')
mt=TS|SS|ZN|SD|TN|CM|PU|M('brass','ruler_steel'); t.lay(mt*t.edge*(.3+.6*t.noise(50,3,21))*(t.M>.5),t.C*1.5+.05,.25,1,name='edge_polish'); t.lay(mt*t.scratches(340,5,6,.78)*.55*(t.M>.5),t.C*1.4+.05,.28,add_h=-2e-5,name='scratches'); pt=V|TB|LE|OE|BR; t.lay(pt*t.scratches(320,6,6,.82)*.5,t.C*1.4+.05,.55,add_h=-2.5e-5,name='scratches')
# anvil dents and file marks on the jaws
f1,fi=t.cells(110,120); t.H-=t.part('vise_anvil')*(1-ss(.1,.45,f1))*(fi>.5)*3e-4
# rust, material by material
n5=.62*t.noise(26,5,23)+.38*t.noise(170,3,24)+.0; kp=1-.85*np.clip(pol*1.3,0,1); t.rust(ss(.575,.625,n5+t.crev*.16+(t.rnd-.5)*.08)*TS*.9*kp,.05); t.lay(ss(.46,.60,n5+t.crev*.1)*TS*.45*kp,(.17,.13,.10),.5); t.rust(ss(.555,.62,.6*t.noise(16,5,24)+.4*t.noise(190,3,25)+.06*ss(-.30,-.16,X))*SS*.88*kp,.05); t.lay(ss(.44,.60,t.noise(14,4,24))*SS*.4*kp,(.20,.155,.115),.48); t.rust(ss(.56,.72,n5+t.crev*.18+low*.16+(t.rnd-.5)*.26)*ZN*.85,.07); t.rust(ss(.48,.66,n5+t.crev*.15)*SD*.65*kp,.07); t.rust(ss(.55,.70,n5+t.crev*.14+low*.1)*(TN|CM|PU)*(t.M>.5)*.75,.07); t.rust(ss(.66,.76,n5+t.crev*.1)*M('ruler_steel')*.6,.06)
t.lay(M('brass')*ss(.56,.72,t.noise(30,4,25)+t.crev*.25)*.5,(.09,.16,.11),.75,.2,name='verdigris')
rl=BR|TB|V; t.runs(rl,(.12,.048,.02),.45,70,.05,name='rust_runs'); t.runs(TB|OE|LE,(.07,.055,.04),.35,55,.06,.7,seed=9,name='water_runs')
soot=t.part('lamp_reflector|lamp_bulb')*ss(1.36,1.42,z+(t.noise(40,3,27)-.5)*.02); t.lay(soot*.5,(.22,.13,.06),.5,name='heat_tint')
# 5. dirt ------------------------------------------------------------------------
t.smudges(1,.13); t.grime(1-.55*M('ruler_steel','paper','bulb'),.85)
t.oil([((-.47,-.35,.995),.030,.05),((-.47,-.24,.985),.045,.05),((.03,-.06,.993),.016,.03),((-.026,-.081,1.121),.010,.03),((-.47,-.20,.938),.05,.02)],1-.6*pol,.75)
hg=t.part('driver_h|pliers_grips')*ss(.45,.7,t.noise(30,4,28)); t.lay(hg*.35,(.020,.016,.012),.34,name='hand_grime')
t.dust(1-.45*M('ruler_steel'),.50,low=.14); 
sw=ss(.63,.70,.5*t.noise(700,2,140)+.5*t.noise(40,3,141)+.12*t.crev)*t.up*(t.sky>.25)*np.clip(t.part('vise')*.9+t.part('shoe|plate|tbox|bolt_vise|bolt_top')*.6,0,1); t.lay(sw*.8,(.50,.34,.18),.95,0,add_h=1.2e-4,name='sawdust')
t.M=np.clip(t.M,0,1)
