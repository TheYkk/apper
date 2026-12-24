import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from roadtex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=71,size={'signs':.70,'hardware':.70,'ground':.70}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; NM='RoadSign_'+setn.capitalize(); G0=.170; ZS=2.150; Y0=.055; YP=Y0-.0315; HP=.0255
RED=hexc('#a81519'); WHITE='#eeece2'; GR='#0d5c3f'
def sheeting(m,k=520,seed=0):
    "retroreflective film: hexagon cells, tiny colour steps"
    d,i=t.cells(k,700+seed); u=X*1000/3.2; v=Z*1000/3.2; h=np.minimum(np.abs(((u)%1)-.5),np.minimum(np.abs(((u*.5+v*.866)%1)-.5),np.abs(((u*.5-v*.866)%1)-.5))); t.lay(m*(1-ss(.02,.07,h))*.22,t.C*.6+.05,.5); t.H-=m*(1-ss(.02,.07,h))*1.6e-5; t.R+=m*(i-.5)*.06
def alu_back(m):
    t.base(m,(.50,.51,.52),.42,1,var=.08,grain=2e-5); br=t.noise(700,2,31,sq=(.02,1,1)); t.R+=f(m)*(br-.5)*.16; t.lay(m*ss(.45,.68,t.noise(14,5,32))*.6,(.40,.40,.385),.7,.35,name='oxide'); t.lay(m*ss(.60,.70,t.noise(60,4,33))*.6,(.62,.62,.60),.85,.05,add_h=4e-5,name='white_oxide')
def bend_cracks(m,rd,seed):
    "film that cracked along the fold"
    c=np.abs(t.warp(24,.03,3,seed).noise(20,3,seed+1,sq=(1,1,1))-.5); t.lay(m*rd*(1-ss(.012,.05,c))*.95,(.48,.48,.47),.42,.8,add_h=-1.6e-4,name='film_cracks')
def holes(L,m,y0,r=.0052):
    for a,b in L:
        d=np.hypot(X-a,Z-b)+(t.noise(150,3,34)-.5)*.004; t.lay(m*(1-ss(r*1.9,r*2.3,d)),(.50,.49,.47),.35,1,add_h=-1.2e-4,name='hole_bare'); t.lay(m*(1-ss(r*1.15,r*1.35,d)),(.10,.07,.05),.7,.4); t.rust(m*ss(r*1.6,r*2,d)*(1-ss(r*2.2,r*4.2,d))*.85*ss(.3,.6,t.noise(60,3,35)),.05); t.lay(m*(1-ss(r*2.2,r*3.4,d))*ss(r*1.9,r*2.4,d)*.5,t.C*.5,.6)
if setn=='signs':
    sp=pt('sign_plate'); fr=sp&(t.N[:,1]<0); metals(t); alu_back(sp|M('blade'))
    a=Art(750,750,2.6); c=375; oc=lambda r:[(c+r*math.cos(math.radians(22.5+45*k)),c+r*math.sin(math.radians(22.5+45*k))) for k in range(8)]; R8=375/math.cos(math.radians(22.5)); a.poly(oc(R8*1.01),WHITE); a.poly(oc(R8*.945),'#a81519'); a.text(375,383,'STOP',246,WHITE); a.text(375,664,'MERIDIAN ROADS  R1-1',13,WHITE,MED)
    t.decal(a.im,(0,YP,ZS),F,UP,.750,m=f(fr),depth=.20,cosmin=.0,rough=.30,metal=0,height=6e-5); fm=f(fr)
    sheeting(fm); rn=t.noise(3.2,4,8); t.lay(fm*ss(.38,.72,rn+.22*(Z-ZS)/.375)*.50,t.C*.55+np.array((.20,.12,.105),f32),.55,name='sun_fade'); t.H+=fm*(t.noise(12,3,9)-.5)*3e-4
    # layers of street life: stickers, marker, paint-marker tag, old sticker residue
    S=[(badge(50,50,16,'#17181a',[(18,'MIND',12,'#f08a2c'),(32,'THE GULLS',8,'#f08a2c')],r=25),(-.245,-.085),.075,9),(badge(74,34,16,'#e9c42a',[(17,'NOISE',19,K)],r=2),(.060,-.215),.105,-7),(badge(60,60,14,'#8fd6c9',[(22,'TINY',16,K),(40,'WHALES',12,K)],r=3),(-.170,.262),.070,12),(badge(80,44,14,'#f4f1e6',[(13,'HELLO I AM',9,'#1b4fa0'),(29,'zebo',17,K,MARK)],r=3,edge='#1b4fa0'),(.190,.225),.095,-4)]
    for im,(x,z),w,r in S: t.decal(im.rotate(r,expand=True,resample=Image.BICUBIC),(x,YP,ZS+z),F,UP,w,m=fm,depth=.03,rough=.38,height=1.6e-4,wear=.24)
    for x,z,w,sd in((.262,.035,.06,3),(-.060,-.275,.07,5),(-.285,.095,.055,7)): t.decal(torn(Art(60,40,10,'#cfcbbd').im,sd,.22),(x,YP,ZS+z),F,UP,w,m=fm*ss(.44,.6,t.noise(30,4,sd)),depth=.03,rough=.85,height=1.2e-4)
    v=Art(300,120,6); v.text(150,60,'ORKA',84,'#16181c',MARK); t.decal(v.im.rotate(7,expand=True,resample=Image.BICUBIC),(-.150,YP,ZS-.180),F,UP,.24,m=fm,depth=.03,rough=.28,opacity=.88,wear=.10)
    v=Art(200,90,8); v.text(100,45,'EATING ANIMALS?',26,'#e9e6dc',F2('Caveat')); t.decal(v.im,(.020,YP,ZS-.142),F,UP,.24,m=fm,depth=.03,rough=.4,opacity=.75,wear=.2)
    fold=np.exp(-((((X-(Z-ZS))*.7071)-.262)/.030)**2); bend_cracks(fm,fold,40); bend_cracks(fm,np.exp(-(((-X+(Z-ZS))*.7071-.335)/.022)**2)*.8,50)
    ed=np.maximum(np.abs(X),np.maximum(np.abs(Z-ZS),(np.abs(X)+np.abs(Z-ZS))*.7071)); pe=fm*ss(.352,.374,ed+(t.noise(22,4,36)-.5)*.045); t.lay(pe*ss(.55,.60,t.noise(30,4,37)+.12)*.95,(.50,.505,.51),.42,.9,add_h=-1.4e-4,name='film_peel'); t.lay(pe*.4,(.12,.10,.075),.8,name='edge_dirt')
    t.lay(fm*t.scratches(330,3,7,.83,.018)*.55,(.55,.50,.48),.5,name='scratches'); rub=(1-ss(.045,.075,np.hypot(X+.215,(Z-ZS-.150)*.8)))*fm; t.lay(rub*ss(.40,.55,t.warp(9,.02,2,38).noise(150,3,39,sq=(.12,1,1)))*.6,(.52,.51,.50),.4,.8,add_h=-1e-4,name='truck_rub')
    # back: city asset label, crew marks, spider dirt
    a=Art(100,60,14); a.im=badge(100,60,14,'#f1c216',[(11,'CITY OF MERIDIAN',10,K),(24,'ROAD SIGNS DEPT',8,K,MED),(38,'INST 04 / 2017',10,K,MONO),(51,'THEFT IS AN OFFENCE',6.4,'#b3261c')],edge=K); t.decal(a.im,(-.19,YP+.003,ZS+.03),BK,UP,.105,m=f(sp&~fr),depth=.03,rough=.4,wear=.2); v=Art(200,90,6); v.text(100,45,'nine*',60,'#1a1c20',MARK); t.decal(v.im,(.18,YP+.003,ZS-.04),BK,UP,.20,m=f(sp&~fr),depth=.03,rough=.3,opacity=.9)
    # blades
    bl=M('blade'); 
    def blade(l,s1,s2,n_):
        a=Art(l,160,4,GR); a.rect(4,4,l-8,152,None,WHITE,3.0,r=9); a.text(l/2-(22 if n_ else 0),86,s1,94,WHITE); a.text(l-34 if n_ else 30,36,s2,24,WHITE,MED); a.circ(l-36,108,17,None,WHITE,3); a.line([(l-47,113),(l-40,103),(l-33,111),(l-25,102)],WHITE,3); return a.im
    A=blade(760,'HARBOUR RD','400',1); B=blade(620,'MILL LANE','26',1)
    ya=Y0-HP-.0080; xb=HP+.0080; [t.decal(A,(.030,ya,2.665),n,UP,.760,.160,m=f(pt('blade_a')),depth=.012,cosmin=.6,rough=.33,metal=0,height=5e-5) for n in(F,BK)]; [t.decal(B,(xb,Y0-.020,2.850),n,UP,.620,.160,m=f(pt('blade_b')),depth=.012,cosmin=.6,rough=.33,metal=0,height=5e-5) for n in(LT,RT)]
    fb_=bl*(np.where(pt('blade_a'),np.abs(t.N[:,1]),np.abs(t.N[:,0]))>.6); t.lay(fb_*ss(.40,.72,t.noise(4,4,10)+.15*t.N[:,0])*.45,t.C*.6+np.array((.13,.17,.14),f32),.55,name='sun_fade'); t.lay(fb_*ss(.62,.67,t.noise(26,4,41)+.20*t.edge)*.95,(.50,.51,.52),.42,.9,add_h=-1.2e-4,name='film_peel')
    im=badge(60,60,14,'#e8e4d6',[(20,'BIKE FIX',12,'#1c4686'),(40,'555-0128',10,K)],r=3); t.decal(im.rotate(-8,expand=True,resample=Image.BICUBIC),(.300,ya,2.640),F,UP,.075,m=f(pt('blade_a')),depth=.012,rough=.4,height=1.4e-4,wear=.24)
    # ALL WAY and tow-away plates
    aw=M('plate_red'); pw=M('plate_white'); alu_back(aw|pw); a=Art(450,150,5,'#a81519'); a.rect(5,5,440,140,None,WHITE,4,r=12); a.text(225,80,'ALL WAY',104,WHITE); t.decal(a.im,(0,YP,1.672),F,UP,.450,.150,m=f(aw),depth=.06,cosmin=.2,rough=.32,metal=0,height=5e-5)
    a=Art(225,300,7,WHITE); a.rect(5,5,215,290,None,'#b3261c',4,r=12); a.circ(112,78,52,'#b3261c'); a.circ(112,78,40,'#1f4f9c'); a.line([(84,50),(140,106)],'#b3261c',12); a.line([(140,50),(84,106)],'#b3261c',12); a.text(112,156,'NO STOPPING',33,K); a.text(112,188,'7 to 10    16 to 19',21,K); a.poly([(24,226),(48,208),(48,219),(176,219),(176,208),(200,226),(176,244),(176,233),(48,233),(48,244)],'#b3261c'); a.text(112,266,'TOW AWAY ZONE 555-0100',14,K,MED); t.decal(a.im,(0,YP,1.395),F,UP,.225,.300,m=f(pw),depth=.06,cosmin=.2,rough=.32,metal=0,height=5e-5)
    pf=f((aw|pw)&(t.N[:,1]<-.2)); sheeting(pf,seed=3); t.lay(pf*ss(.40,.72,t.noise(6,4,11)+.1)*.40,t.C*.6+np.array((.19,.14,.12),f32),.55,name='sun_fade'); t.lay(pf*ss(.62,.68,t.noise(30,4,42)+.25*t.edge)*.95,(.50,.51,.52),.42,.9,add_h=-1.2e-4,name='film_peel'); v=Art(160,70,8); v.text(80,35,'KILO 7',46,'#1b2a66',MARK); t.decal(v.im.rotate(6,expand=True,resample=Image.BICUBIC),(.01,YP,1.335),F,UP,.17,m=f(pw),depth=.05,rough=.3,opacity=.85)
    bend_cracks(pf,np.exp(-((np.abs(X)-.10)/.02)**2)*.6,60)
    # LED markers
    ld=M('led_red'); t.base(ld,(.32,.010,.008),.10,0,var=.05,grain=0); pr=np.maximum(np.abs(((X*1000/3)%1)-.5),np.abs(((Z*1000/3)%1)-.5))*2; t.H+=ld*(1-pr)*2.0e-4; led=[(.357*math.cos(math.radians(22.5+45*k)),.357*math.sin(math.radians(22.5+45*k))) for k in range(8)]; dd=np.min(np.stack([np.hypot(X-x,Z-ZS-z) for x,z in led]),0); t.Em+=np.array((1.,.045,.02),f32)[None]*(ld*(1.6*np.exp(-(dd/.0055)**2)+.35))[:,None]; t.base(M('poly_black'),(.022,.022,.023),.52,0,var=.12,grain=6e-5)
    holes([(.205,ZS+.118),(-.120,ZS-.232),(.262,ZS-.070)],f(sp),YP); rg=np.random.default_rng(4)
    AF=f(fr|(aw|pw)|bl); t.bleed([(a_,YP,ZS+b_-.006) for a_,b_ in((.205,.118),(-.120,-.232),(.262,-.070),(0,.255),(0,-.255))]+[(0,YP,z_) for z_ in(1.672+.051,1.672-.051,1.395+.102,1.395-.102)]+[(sx*.0295,ya,2.665+d) for sx in(-1,1) for d in(-.055,.055)],.007,.12,.85,seed=1,m=AF,blob=.012); t.bleed([(x,YP,ZS+z-.012) for x,z in led],.006,.07,.6,color=(.06,.05,.04),seed=2,m=f(fr),blob=.010)
    t.streaks(AF,(.060,.055,.045),.50,90,.022,.50,.70); t.streaks(AF,(.55,.54,.49),.18,120,.03,.6,.78,.8,seed=8,name='mineral_streaks'); al=AF*ss(.60,.72,t.noise(16,5,43)+.20*ss(.30,.375,np.abs(Z-ZS))*fr+.15*t.crev); t.lay(al*.55,(.075,.095,.035),.9,add_h=5e-5,name='algae'); droppings(t,[(-.05,ya,.016,301),(.22,ya,.012,302)],f(bl)); finish(t,out,NM,m=1-.8*ld,scr=.35,grime=.7,dust=.3)
elif setn=='hardware':
    metals(t); g=M('galv'); go=M('galv_old'); galv(t,g,old=.45); galv(t,go,(.42,.43,.44),old=.85); zinc_wear(t); plastics(t,(('poly_black','#17181a',.52),('cable','#191a1b',.55),('lock_blue','#1d4ea6',.36),('ctrl_grey','#9ba09c',.46)))
    po=pt('post_'); al=M('alu')
    # solar cells: blue-black wafers, bus bars, wires, white backsheet
    so=M('solar'); a_=math.radians(32); u=X; v=(Y-(Y0+.010))*math.cos(a_)+(Z-3.075)*math.sin(a_); cu,cv=.0520,.0385; iu=np.floor(u/cu); iv=np.floor(v/cv); fu=np.abs(((u/cu)%1)-.5); fv=np.abs(((v/cv)%1)-.5); gap=np.maximum(ss(.480,.488,fu),ss(.475,.485,fv)); rnd=((np.sin(iu*12.99+iv*78.2)*43758.5)%1)
    t.base(so,(.010,.016,.045),.10,0,var=.05,grain=0); t.lay(f(so),np.array((.010,.018,.055),f32)*(.7+.6*rnd)[:,None],.10); t.lay(so*gap*.95,(.42,.43,.42),.2); bb=np.minimum(np.abs(((v/cv*3)%1)-.5),1); t.lay(so*(1-gap)*(1-ss(.03,.06,bb)),(.45,.45,.44),.3,.7); fi=np.abs(((u*1000/1.9)%1)-.5); t.lay(so*(1-gap)*(1-ss(.05,.14,fi))*.35,(.16,.17,.20),.3)
    ck=np.zeros(t.n,f32); du,dv=u-.07,v+.03; q=np.hypot(du,dv)+1e-6; an=np.arctan2(dv,du)+(t.noise(12,3,41)-.5)*.8; ph=np.abs(((an*13/(2*np.pi))%1)-.5)*2*np.pi/13*q; ck=(1-ss(.0004,.0013,ph))*(q<.10+.05*np.sin(np.floor(an*13/(2*np.pi))*7)); 
    for r_ in(.014,.03,.055): ck=np.maximum(ck,1-ss(.0004,.0012,np.abs(q*(1+.08*t.noise(8,2,42))-r_)))
    t.lay(so*ck*(q<.12)*.9,(.62,.66,.68),.3,add_h=-1.5e-4,name='glass_cracks'); t.lay(so*ss(.42,.70,t.noise(12,5,44)+.45*ss(-.06,-.119,v))*.65,(.24,.20,.145),.8,name='panel_dirt'); 
    for x,y,s_,sd in((-.08,.03,.017,300),(.02,.07,.012,301),(-.11,-.05,.013,302)): nn=t.noise(80,4,sd); d=np.hypot(u-x,v-y)+(nn-.5)*s_*1.2; t.lay(so*(1-ss(.7,1,d/s_))*.95,np.array((.64,.63,.58),f32)*(.7+.45*nn)[:,None],.75,0,add_h=3e-4,name='droppings')
    t.R+=al*(t.noise(700,2,31,sq=(.03,.03,1))-.5)*.14; t.lay(al*ss(.50,.70,t.noise(24,4,32)+t.crev*.25)*.5,(.40,.40,.385),.70,.4,name='oxide')
    # controller labels
    cb=M('ctrl_grey'); yb=Y0+HP+.0890; t.lay(cb*ss(.38,.72,t.noise(6,4,45)+.2*t.up)*.55,hexc('#c3c2b2'),.6,name='uv_yellowing'); a=Art(110,80,14,'#f1c216'); a.rect(1.4,1.4,107,77,None,K,1.4); a.warn(26,32,20,'#f1c216',K,'bolt'); a.text(72,22,'12 V DC',17,K); a.text(72,42,'BLINKMASTER S8',11,K,MED); a.text(55,66,'HALVORN SIGNAL CO',10,K); t.decal(a.im,(.0,yb,1.600),BK,UP,.105,m=f(cb),depth=.02,rough=.36,height=1.2e-4,wear=.18)
    a=badge(90,36,14,'#e9e6da',[(11,'UNIT 0426  AUTODIM',9,K,MONO),(25,'SERVICE 555-0100',10,'#b3261c')],edge='#444'); t.decal(a,(.0,yb,1.505),BK,UP,.09,m=f(cb),depth=.02,rough=.4,height=1e-4,wear=.24)
    # tape, flyer rests and stickers on the post faces
    P=f(po&(t.crev<.8)); 
    for im,ax,z,w in((badge(40,110,12,'#d8432c',[(24,'NIGHT',14,'#fff'),(44,'BUS',18,'#fff'),(80,'N3',26,'#ffd27a')],r=2),F,1.02,.040),(badge(40,70,12,'#e9e4d2',[(20,'LOST',15,'#b3261c'),(38,'GULL',15,K),(56,'555-0177',8,K)],r=1),F,.80,.042),(badge(40,40,14,'#17181a',[(20,'9*',22,'#7fe0c8',MARK)],r=20),RT,1.12,.036),(badge(40,60,12,'#f2c21a',[(20,'LOOK',14,K),(42,'UP',18,K)],r=2),LT,1.20,.040)):
        c=(0,Y0-HP,z) if ax==F else(ax[0]*HP,Y0,z); t.decal(im,c,ax,UP,w,m=P,depth=.006,rough=.4,height=1.5e-4,wear=.25)
    for z0,h in((1.30,.022),(.700,.028)): t.lay(P*(np.abs(Z-z0-.002*np.sin(X*90))<h)*ss(.32,.38,t.noise(26,4,46)),hexc('#b9b4a4'),.55,0,add_h=1.4e-4,name='duct_tape')
    rs=P*(t.N[:,1]<-.7)*(Z<.95)*(Z>.62)*0; rf=pt('post_lo')*(t.N[:,1]<-.7)*(np.abs(Z-.560)<.085); t.lap('art')
    low=1-ss(G0,.42,Z); t.rust((g|go)*ss(.55,.70,t.noise(22,5,17)+low*.24+t.crev*.14)*.92,.10,h=1.6e-4); t.rust(f(pt('(post|sleeve)'))*t.edge*ss(.48,.62,t.noise(40,4,47))*.8,.08)
    rg=np.random.default_rng(4); B=f(g|go|cb|al); t.bleed([(rg.uniform(-.02,.02),Y0+s*HP,z) for z in(1.29,1.70,1.905,2.41,.43) for s in(-1,1) for _ in(0,1)]+[(0,Y0-.03,.38),(.03,Y0,.33),(0,Y0+.03,.38)]+[(sx*.066,yb,1.56+sz*.095) for sx in(-1,1) for sz in(-1,1)],.006,.12,.85,seed=1,m=B,blob=.010); t.streaks(B,(.045,.041,.034),.50,95,.025,.50,.70)
    t.lay((pt('sleeve')|po)*low*ss(.38,.62,.6*t.noise(120,3,21)+.4*t.noise(14,4,22))*.65,(.16,.12,.08),.93,add_h=8e-5,name='splash_dirt'); lk=M('lock_blue'); t.lay(lk*ss(.60,.68,t.noise(60,4,33)+.2*t.edge)*.9,(.05,.05,.05),.7,add_h=-2e-4,name='sheath_wear'); moss(t,(po|go)*low*ss(.58,.7,t.noise(18,5,48)+.3*t.crev),.8); finish(t,out,NM,m=1-.7*so)
else:
    metals(t); soil(t,M('soil')); grass(t,.135,.15); leaves(t); stones(t,'stone'); gz=t.mat('grass')
    pv=M('paving'); ft=M('footing'); cc=t.tri('gravel_concrete_03_diff',.55,.13); cd=t.tri('gravel_concrete_03_disp',.55,.13)[:,0]
    t.lay(f(pv),np.array((.27,.255,.225),f32)*mean1(cc)**1.1*(.65+.7*t.noise(8,4,12))[:,None]*(.85+.3*t.rnd)[:,None],.82,0); t.H+=pv*(cd-.5)*1.4e-3; d,i=t.cells(170,5); br=pv*np.clip(ss(.05,.5,1-t.up)+ss(.60,.72,t.noise(12,4,13)),0,1); t.lay(br*ss(.42,.30,d)*(i>.4)*.85,np.stack([.16+.24*i,.15+.20*i,.13+.16*i],1),.65,add_h=6e-4,name='aggregate')
    t.lay(f(ft),np.array((.25,.24,.22),f32)*mean1(cc)*(.6+.8*t.noise(10,4,14))[:,None],.88,0); t.H+=ft*((t.noise(60,4,15)-.5)*3e-3+(cd-.5)*1.2e-3); g=f(pv|ft); cracks(t,g,9,.005,0,.40)
    t.lay(g*ss(.11,.03,np.hypot(X,Y-Y0)+(t.noise(20,4,16)-.5)*.05)*.6,(.17,.075,.03),.86,name='rust_bleed'); n=t.noise(14,5,20); moss(t,g*ss(.52,.66,n*.8+t.crev*.40+t.occ*.25),.9); lichen(t,g*(t.up>.5),.8,0,.56)
    for x,y,s_,c in((-.25,-.19,.012,'#8d8580'),(.05,-.22,.010,'#a98f8c'),(.31,-.24,.011,'#5a5450')): nn=t.noise(100,3,int(abs(x)*1000)+9); t.lay(pv*(t.up>.5)*(1-ss(.82,1,np.hypot(X-x,Y-y)/s_+(nn-.5)*.5))*.95,hexc(c)*.8,.75,0,add_h=1.1e-3,name='chewing_gum')
    v=Art(160,60,8); v.text(80,30,'W >',44,'#5fb6e8',MARK); t.decal(v.im,(-.22,-.24,G0),UP,(.1,1,0),.13,m=f(pv),depth=.03,rough=.7,opacity=.7,wear=.38); t.lay(pv*(t.up>.5)*ss(.50,.68,t.noise(26,5,23)+.3*t.crev)*.6,(.12,.092,.06),.93,add_h=1.5e-4,name='tracked_soil')
    dn=M('dandelion'); t.base(dn,(.75,.45,.02),.7,0,var=.2,grain=3e-4,grain_f=500); fl=M('fluff'); t.base(fl,(.62,.61,.57),.9,0,var=.1); s_,i_=t.cells(420,49); t.H+=fl*ss(.4,.1,s_)*1.2e-3; t.lay(fl*ss(.35,.5,s_)*.6,(.25,.22,.17),.9); finish(t,out,NM,m=1-.5*f(gz),scr=0,smud=.08,grime=.7,dust=.25)
