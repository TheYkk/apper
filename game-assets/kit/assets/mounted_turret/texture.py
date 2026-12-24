import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=51); t.rescale(1.05); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
OL='#5c6757'; W='#dcdccb'; INK='#171a18'; YE='#d9a014'
bases(t,dict(paint_main=(OL,.50),paint_dark=('#2a302e',.50),accent=(YE,.44),bottle=('#8c2b16',.40)))
m=M('paint_main'); t.lay(m*ss(.40,.75,t.noise(2.6,3,5))*.30,hexc(OL)*np.array([1.25,1.12,.85],f32),.56)                                # sun fade
c5=math.cos(math.radians(14)); s5=math.sin(math.radians(14))
if setn=='gun':
    for s in(-1,1):
        n=(s,0,0); sd=Pt('g_side'); q=lambda y,z,s=s:(400+s*(y-.02)*1000,150-(z-1.125)*1000)
        a=Art(800,300,8); L=lambda *p:a.line([q(*v) for v in p],'#fff',1.8); L((-.24,1.262),(-.24,1.14),(-.36,1.10)); L((.06,.985),(.06,1.03),(.12,1.09),(.12,1.262)); L((.12,1.15),(.40,1.15)); L((-.13,.985),(-.13,1.01),(.06,1.01)); [a.rect(q(.30,1.23)[0]-22,q(.30,1.23)[1]+i*9,44,4,'#fff',r=1.8) for i in range(5)]; [a.circ(*q(y,z),3.5,'#fff') for y,z in((-.22,1.25),(.10,1.25),(.14,1.0),(.38,1.13))]
        engrave(t,a.im,(s*.268,.02,1.125),n,UP,.80,.30,m=sd,cut=6e-4,depth=.02)
        a=Art(800,300,8); a.text(*q(-.055,1.185),'T-14',62,W,STEN); a.text(*q(.255,1.10),'SENTRY',26,W); a.text(*q(.255,1.075),BRAND+' DEFENCE',13,W,MED); a.rect(q(.255,1.045)[0]-60,q(.255,1.045)[1],120,6,YE); t.decal(a.im,(s*.268,.02,1.125),n,UP,.80,.30,m=sd,rough=.55,wear=.42,depth=.02)
        t.decal(warnlabel(96,46,'DANGER',['Automatic fire','Moves without warning','Lock out first'],'!',bar='#b3170f'),(s*.268,-.235,1.045),n,UP,.10,m=sd,rough=.36,height=1e-4,wear=.27,depth=.02)
        a=Art(170,100,12); a.rect(6,6,158,88,None,W,1,5); a.text(85,28,'SERVICE PORT',14,W); a.text(85,52,'24 V   DATA   PURGE',9.5,W,MED); a.warn(85,76,12,kind='bolt'); t.decal(a.im,(s*.275,-.03,1.075),n,UP,.17,.10,m=Pt('g_service'),rough=.5,wear=.25)
        # drums: ring lettering and round counter
        a=Art(380,380,8); a.circ(190,190,176,None,'#fff',2); a.circ(190,190,112,None,'#fff',2); engrave(t,a.im,(s*.578,.23,1.08),n,UP,.38,m=Pt('g_drum_[rl]$'),cut=6e-4,depth=.012)
        a=Art(380,380,10)
        for tx,st in(('30 x 90 PLASMA',-58),('900 ROUNDS',118)):
            for i,ch in enumerate(tx):
                an=math.radians(st+i*7.6); g=Image.new('RGBA',(300,300),(0,0,0,0)); ImageDraw.Draw(g).text((150,150),ch,fill=W,font=font(BOLD,230),anchor='mm'); g=g.rotate(-math.degrees(an),resample=Image.BICUBIC); a.im.alpha_composite(g,(int(1900+1440*math.sin(an)-150),int(1900-1440*math.cos(an)-150)))
        t.decal(a.im,(s*.570,.23,1.08),n,UP,.38,m=Pt('g_drum_[rl]$'),rough=.55,wear=.36,depth=.012)
        t.lay(Pt('g_drum_[rl]')*(np.abs(t.N[:,0])<.4)*(np.abs(np.abs(X)-.51)<.016),hexc(YE),.45,name='decals')
        # shield leaves
        sn=(s*s5,-c5,0); sc=np.array([s*(.010+.125*c5),-.352+.125*s5-.03*c5,1.105]); sh=Pt('g_shield_'+('r' if s>0 else 'l')+'$'); a=Art(260,430,8); g=lambda u,v:(130+s*(u*1000-125),215-v*1000)
        L=lambda *p:a.line([g(*v) for v in p],'#fff',1.8); L((.02,.10),(.10,.10),(.12,.08),(.245,.08)); L((.02,-.12),(.06,-.12),(.10,-.16),(.10,-.21)); a.circ(*g(.115,-.010),80,None,'#fff',1.8); L((.16,.11),(.16,.21)); engrave(t,a.im,sc,sn,UP,.26,.43,m=sh,cut=6e-4)
        a=Art(260,430,10); x_,y_=g(.11,-.150)
        if s>0: a.text(x_,y_-14,'14',84,W,STEN)
        else: [a.poly([(x_-58+i*17,y_-26),(x_-48+i*17,y_-26),(x_-52+i*17,y_+8),(x_-62+i*17,y_+8)],W) for i in range(5)]; a.line([(x_-68,y_+4),(x_+22,y_-22)],W,5); [a.poly([(x_+38+i*17,y_-26),(x_+48+i*17,y_-26),(x_+44+i*17,y_+8),(x_+34+i*17,y_+8)],W) for i in range(2)]
        a.im.alpha_composite(hazard(120,16,10,ppm=10),(int((g(.115,.180)[0]-60)*10),int(g(.115,.198)[1]*10))) if g(.115,.18)[0]-60>0 else 0
        t.decal(a.im,sc,sn,UP,.26,.43,m=sh,rough=.55,wear=.40)
        a=Art(200,20,14); a.text(100,10,'BARREL '+('B' if s>0 else 'A')+'   MAX 412 C',11,W); t.decal(a.im,(s*.173,-.40,1.095),n,UP,.13,.013,m=Pt('g_sleeve'),rough=.5,depth=.02)
    a=Art(400,800,6); L=lambda *p:a.line(p,'#fff',2); L((0,230),(400,230)); L((0,560),(400,560)); L((60,230),(60,560)); L((340,230),(340,560)); [a.rect(120,600+i*16,160,7,'#fff',r=3) for i in range(6)]; engrave(t,a.im,(0,.05,1.318),TOP,(0,1,0),.4,.8,m=Pt('g_top'),cut=6e-4,depth=.06,cosmin=.6)
    a=Art(400,800,6); a.text(200,400,'NO STEP',56,W,STEN); a.rect(150,440,100,6,YE); t.decal(a.im,(0,.05,1.318),TOP,(0,1,0),.4,.8,m=Pt('g_top'),rough=.55,wear=.4,depth=.06,cosmin=.6)
    t.decal(plate(120,60,BRAND+' SENTRY GUN',[('MODEL','HV-TR 467'),('SERIAL','467-00014-A'),('SUPPLY','270 V DC  22 kW'),('MASS','386 kg')]),(0,.446,1.321),TOP,(0,-1,0),.12,.06,m=Pt('g_status'),rough=.42,metal=.6,depth=.03,cosmin=.1)
    # eye: iris rings around a hot pupil
    e=Pt('g_eye$'); r=np.hypot(X+.020,Z-1.402)/.035; R_=hexc('#ff2412'); t.lay(e,(.05,.004,.004),.06); an=np.arctan2(Z-1.402,X+.02); ir=(1-ss(.30,.36,r))+.55*ss(.42,.46,r)*(1-ss(.60,.64,r))*(.6+.4*np.sin(an*36))+.8*ss(.76,.79,r)*(1-ss(.86,.89,r)); t.Em+=e[:,None]*(R_*ir[:,None]+np.array([.5,.35,.2],f32)*(1-ss(.0,.24,r))[:,None]); t.lay(e*np.clip(ir,0,1),R_*.5)
    glow(t,M('lens_white'),(.95,.95,.88),.30,.08,1-ss(.0,.04,np.hypot(X-.205,Z-1.345))); lw=M('lens_white'); t.H+=lw*np.sin(X*6.283/.006)*np.sin(Z*6.283/.006)*4e-4; t.lay(M('lens_glass'),(.012,.01,.05),.04); glow(t,M('lamp_red'),hexc('#ff2a18'),.55,.15,ss(-.4,.6,np.sin(Z*700)))
    a=Art(170,30,14); a.text(85,9,'EO / IR  HEAD',10,W); a.text(85,21,'DO NOT WIPE DRY',7,W,MED)
    for s in(-1,1): t.decal(a.im,(s*.110,-.2,1.42),(s,0,0),UP,.10,m=Pt('g_eye_yoke'),rough=.5,wear=.2,depth=.02)
    # heat tint and soot along the barrels
    b=Pt('g_barrel$|g_muzzle_[rl]|g_jacket'); d=(-Y-.55)/.7+(t.noise(12,3,6)-.5)*.3
    for a_,b_,c in((.2,.5,(.34,.25,.13)),(.45,.72,(.24,.13,.18)),(.68,.95,(.11,.14,.28))): t.lay(ss(a_-.08,a_,d)*(1-ss(b_-.05,b_+.05,d))*b*.45,c,.36)
    t.lay(Pt('g_muzzle_[rl]')*ss(1.16,1.28,-Y+(t.noise(30,3,7)-.5)*.10)*.92,(.013,.012,.011),.95,0,name='soot'); t.lay(Pt('g_exhaust|smoke$')*ss(.3,.7,t.noise(22,4,8)+t.occ*.4)*.7,(.014,.013,.012),.95,0,name='soot')
    lk=Pt('chute_[rl]'); t.lay(lk*(np.abs(Y-.122)<.006),(.6,.05,.03),.4); t.lay(lk*(Y<.105),(.45,.22,.12),.35,1)
elif setn=='mount':
    for s in(-1,1):
        n=(s,0,0); ar=Pt('m_arm_[rl]'); q=lambda y,z:(250+s*y*1000,400-(z-.87)*1000); a=Art(500,800,6); L=lambda *p:a.line([q(*v) for v in p],'#fff',2); L((-.13,.90),(.13,.90)); a.circ(*q(0,1.10),104,None,'#fff',2); L((-.12,.96),(-.05,.96)); L((.05,.96),(.12,.96)); engrave(t,a.im,(s*.395,0,.87),n,UP,.5,.8,m=ar,cut=6e-4)
        a=Art(500,800,8); a.text(*q(0,.945),'PITCH  -20 / +65',20,W); t.decal(a.im,(s*.395,0,.87),n,UP,.5,.8,m=ar,rough=.5,wear=.33)
        mp=Pt('m_arm_plates'); a=Art(320,260,8); a.warn(160,70,42,kind='!'); a.text(160,140,'PINCH POINT',30,W); a.text(160,172,'KEEP HANDS CLEAR',17,W,MED); a.rect(60,200,200,14,YE); t.decal(a.im,(s*.407,0,.71),n,UP,.32,.26,m=mp,rough=.5,wear=.33)
        a=Art(100,100,16); a.poly([(50,14),(62,40),(38,40)],INK); a.text(50,64,'0',34,INK); t.decal(a.im,(s*.435,0,1.1),n,UP,.09,m=Pt('m_trunnion_cap'),rough=.45,wear=.25)
    a=Art(660,220,6); [a.line([(x_,0),(x_,220)],'#fff',2) for x_ in(130,530)]; engrave(t,a.im,(0,0,.608),TOP,(0,1,0),.66,.22,m=Pt('m_cross'),cut=6e-4,cosmin=.6)
    a=Art(660,75,8); a.text(330,38,'14  /  YAW 360',44,W,STEN); t.decal(a.im,(0,-.11,.57),FRONT,UP,.66,.075,m=Pt('m_cross'),rough=.5,wear=.35)
    an=np.degrees(np.arctan2(Y,X)); t.lay(Pt('m_disc')*(Z>.50)*(np.hypot(X,Y)>.296)*((an%10<.8)|((an%30<1.6)&(Z>.51))),hexc(W),.5)
else:
    ang=np.degrees(np.arctan2(Y,X)); rr_=np.hypot(X,Y)
    hz=((ang*8.1+Z*0)/45%1*2<1) if 0 else (((ang/3.75)%2)<1); pl=Pt('b_plate$'); ap=np.max([X*math.cos(k*math.pi/4)+Y*math.sin(k*math.pi/4) for k in range(8)],0)
    ring=pl*(ap>.418)*(Z>.03); t.lay(ring,hexc(YE),.46,name='decals'); t.lay(ring*hz,(.013,.014,.014),.5,name='decals')
    for i in range(4):
        th=math.radians(i*90-90); n=(math.cos(th),math.sin(th),0); c=Pt('b_cone'); p=(.27*n[0],.27*n[1],.24)
        a=Art(300,400,6); L=lambda *q_:a.line(q_,'#fff',2); L((40,330),(40,70),(70,40),(230,40),(260,70),(260,330)); L((40,300),(260,300)); engrave(t,a.im,p,n,UP,.30,.40,m=c,depth=.12,cut=7e-4)
        a=Art(300,400,8); a.text(150,(112 if i==0 else 150),('T-14','PWR A','GROUND','PWR B')[i],(34 if i==0 else 40),W,STEN); t.decal(a.im,p,n,UP,.30,.40,m=c,depth=.12,rough=.55,wear=.38)
        th+=math.pi/4; n=(math.cos(th),math.sin(th),0); a=Art(300,400,6); L((20,120),(280,120)); engrave(t,a.im,(.27*n[0],.27*n[1],.24),n,UP,.30,.40,m=c,depth=.12,cut=7e-4)
        a=Art(120,300,8); a.rect(0,0,120,26,YE); a.text(60,110,'LEVEL',26,W); a.text(60,142,'BEFORE USE',15,W,MED); a.poly([(60,250),(84,215),(36,215)],W); t.decal(a.im,(.60*n[0],.60*n[1],.13),TOP,(-n[0],-n[1],0),.12,.30,m=Pt('b_legs'),depth=.06,rough=.55,wear=.38,cosmin=.5)
    t.decal(warnlabel(110,60,'HIGH VOLTAGE',['270 V DC','Isolate at bunker','before opening'],bar='#d9a014'),(0,.419,.178),BACK,UP,.11,m=Pt('b_box_door'),rough=.36,height=1e-4,wear=.25)
    for s in(-1,1): a=Art(120,110,10); a.text(75-8,18,'E-STOP',15,'#ff6a50'); a.text(60,92,'SAFE / ARM',12,W); a.rect(8,8,104,94,None,W,1,5); t.decal(a.im,(s*.288,0,.245),(s,0,0),UP,.12,.11,m=Pt('b_panel'),depth=.05,rough=.5,wear=.2)
    glow(t,M('lamp_amber'),hexc('#ff9a1a'),.7,.2)
print('base+decals %.1f'%(time.time()-t0),flush=True)
low=1-ss(.02,.45,Z); bias=low*.10 if setn=='base' else np.zeros(t.n,f32)
wear(t,.62,rust=.62,primer=(.36,.17,.09),bias=bias,streak=.42,flat=.16)
t.rust(ss(.52,.70,t.noise(20,5,25)+t.crev*.2+low*.12*(setn=='base'))*M('steel_dark','steel')*.55,.09)
if setn=='gun':      # bullet strikes on the shield: bare metal crater, cracked paint, rust weep
    r=np.random.default_rng(9); fr_=Pt('g_shield_[rl]|g_side')
    for i in range(16):
        if i<10: s=1 if i%2 else -1; u=r.uniform(.03,.22); p=np.array([s*(.010+u*c5),-.352+u*s5-.03,1.105+r.uniform(-.18,.18)])
        else: s=1 if i%2 else -1; p=np.array([s*.268,r.uniform(-.3,.3),r.uniform(1.0,1.24)])
        d=np.linalg.norm(t.P-p.astype(f32),axis=1)/r.uniform(.006,.0115)+(t.noise(120,3,300+i)-.5)*.5; k=(1-ss(.75,1.,d))*fr_; t.lay(k,(.42,.41,.40),.35,1); t.H-=(1-ss(0,1.,d))*fr_*2.4e-3; t.H+=np.exp(-((d-1.12)/.18)**2)*fr_*7e-4; t.lay(ss(.95,1.05,d)*(1-ss(1.3,1.8,d))*fr_*.7,(.05,.035,.025),.8); t.lay((1-ss(1.2,3.2,d))*fr_*.28,(.12,.06,.03),name='impacts')
    t.oil([((s*.115,-.52,1.05),.05,.06) for s in(-1,1)]+[((s*.575,.23,1.05),.035,.10) for s in(-1,1)],1,.55)
elif setn=='mount': t.oil([((s*.41,.02,1.03),.04,.20) for s in(-1,1)]+[((s*.25,.2,.80),.03,.12) for s in(-1,1)]+[((s*.12,.185,.55),.06,.05) for s in(-1,1)],1,.75)
else: t.oil([((.12,.25,.45),.05,.18),((-.2,-.18,.45),.05,.15),((.0,.42,.09),.08,.05)],1,.7)
lit=M('eye','lens_.*','lamp_.*'); dirt(t,lit*.92,.82,.60,low=.34 if setn=='base' else 0,dcol=(.36,.29,.20))
finish(t,out,'MountedTurret_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
