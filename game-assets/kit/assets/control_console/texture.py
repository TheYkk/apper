import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=21); t.rescale(.9 if setn=='shell' else 1.5); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
bases(t); cT,sT=.96709,.25444
if setn=='deck':
    DN=(0,-sT,cT); DU=(0,cT,sT); dp=lambda u,v,w=0:(u,-.165+v*cT-w*sT,.81+v*sT+w*cT)
    # lit push buttons: every key gets its own colour, two thirds are lit
    b=M('btn_lit'); cols=[hexc(c) for c in('#e8e4d2','#2fb8c9','#d8761a','#36b45c','#c9291c','#e8e4d2')]; q=(t.rnd*977%1*6).astype(int); lit=(t.rnd*313%1)>.34
    for i,c in enumerate(cols):
        m=b&(q==i); t.lay(m,c*.55+.03,.32); t.Em+=c*(m&lit)[:,None]*(.32*np.clip(DN@t.N.T,0,1))[:,None]
    # one drawing for the whole deck, millimetres, origin top left at u=-.75 v=.30
    a=Art(1500,600,6); x=lambda u:(u+.75)*1000; y=lambda v:(.30-v)*1000; W='#dcd9cc'; K='#15181a'
    for cx,hw in((-.49,.2275),(0,.245),(.49,.2275)): a.rect(x(cx-hw)+6,y(.21)+6,hw*2000-12,428,None,'#5a6064',.5,5)
    T=lambda u,v,s,z=5,c=W,f=BOLD,an='mm':a.text(x(u),y(v),s,z,c,f,an)
    def grp(u0,v0,u1,v1,s): a.line([(x(u0),y(v1)+4),(x(u0),y(v1)),(x(u0)+5,y(v1))],W,.5); a.line([(x(u1),y(v1)+4),(x(u1),y(v1)),(x(u1)-5,y(v1))],W,.5); a.line([(x(u0)+7+len(s)*2.6,y(v1)),(x(u1)-5,y(v1))],W,.35); a.text(x(u0)+6,y(v1),s,4.6,W,BOLD,'lm')
    grp(-.710,-.21,-.470,-.0225,'SYSTEM SELECT'); grp(-.458,-.2,-.285,-.060,'TRIM / GAIN'); grp(-.705,.02,-.460,.074,'BUS ARM'); T(-.60,.1625,'REACTOR LOAD  %',4.6); T(-.365,.053,'INTERCOM',4.6)
    nm=['PWR A','PWR B','AUX','COOL','VENT','LOCK','NAV','COMM','SENS','SHLD','GRAV','O2','BAY 1','BAY 2','BAY 3','LIFT','DOCK','CREW','TEST','MUTE','ACK','HOLD','SAFE','EXEC']
    for i in range(6):
        for j in range(4): u,v=-.59+(i-2.5)*.0365,-.115+(j-1.5)*.0385; T(u,v+.003,nm[(3-j)*6+i],5.2,K); T(u,v-.007,f'{(3-j)*6+i+1:02d}',3.6,K,MONO)
    for i in range(6): u=-.675+i*.0385; T(u,.020,('GEN 1','GEN 2','JETT L','JETT R','PUMP','FUEL')[i],4.4); T(u-.011,.052,'ON',3.2); T(u-.011,.030,'OFF',3.2)
    for i in range(3):
        for j,v in enumerate((-.17,-.095)):
            u=-.43+i*.058
            for k in range(11): an=math.radians(-135+k*27); r0,r1=(23.2,26 if k%5 else 27.5); a.line([(x(u)+r0*math.sin(an),y(v)-r0*math.cos(an)),(x(u)+r1*math.sin(an),y(v)-r1*math.cos(an))],W if k<9 else OR,.6)
            T(u,v-.0315,('ROLL','PITCH','YAW','SQL','VOL','DIM')[i+3*j],4.6)
    rows=[['ESC','1','2','3','4','5','6','7','8','9','0','-','=','BK','DEL'],['TAB','Q','W','E','R','T','Y','U','I','O','P','[',']','F1','F2'],['CTL','A','S','D','F','G','H','J','K','L',';','#','ENT','F3','F4'],['SHF','Z','X','C','V','B','N','M',',','.','/','UP','ALT','F5','F6'],['FN','SYM','<','>','','','','','','','','LT','DN','RT','F7']]
    for j in range(5):
        for i in range(15):
            s=rows[4-j][i]; u,v=-.03+(i-7)*.0252,-.14+(j-2)*.0258
            if i>=13: a.rect(x(u)-10,y(v)-10,20,20,'#7a2c08')
            if s: a.text(x(u)-(4.5 if len(s)<2 else 0),y(v)-(3.5 if len(s)<2 else 0),s,8 if len(s)<2 else 6,W)
    T(.206,-.205,'CURSOR',4.6); T(0,.172,'TACTILE SURFACE  /  ROUTING',4.8); T(.205,.172,'MIC 1',4.4)
    grp(.283,-.2,.418,-.055,'MAIN THRUST'); [T(.320+i*.03,-.202,s,4.8) for i,s in enumerate(('1','2','RV'))]; grp(.285,-.03,.497,.128,'LEVELS')
    for i in range(6): T(.39+(i-2.5)*.031,-.0275,('O2','N2','H2O','TMP','LUX','PA')[i],4.2)
    for i in range(6):
        for k in range(9): a.line([(x(.39+(i-2.5)*.031)+5,y(.045)-40+k*10),(x(.39+(i-2.5)*.031)+(9 if k%4==0 else 7.5),y(.045)-40+k*10)],W,.4)
    a.circ(x(.62),y(-.13),62,None,W,.5); [T(.62+dx,-.13+dy,s,4.8) for dx,dy,s in((0,.071,'FWD'),(0,-.071,'AFT'),(-.075,0,'PORT'),(.075,0,'STBD'))]
    T(.640,.106,'EMERGENCY',6,RE); T(.33,.178,'CONSOLE LOCK',4.4); T(.31,.158,'0',5); T(.350,.158,'1',5); a.rect(x(.505),y(.193),150,22,'#d0c9b2'); a.text(x(.51),y(.182),'cal due 03/88  - Oda',9,'#22304e',PEN,'lm')
    a.rect(x(-.225),y(-.055)-2,0.1,.1,W)
    t.decal(a.im,dp(0,0),DN,DU,1.5,.6,depth=.034,m=M('panel_dark','btn_lit','key','steel_dark')&~Pt('(screws|mic|stick)'),rough=.42,wear=.13,cosmin=.6)
    g=Art(100,100,20,'#e0a80c'); g.circ(50,50,50,'#e0a80c')
    for i in range(12): an=i*math.pi/6; g.poly([(50+50*math.cos(an),50+50*math.sin(an)),(50+50*math.cos(an+.26),50+50*math.sin(an+.26)),(50+43*math.cos(an+.26),50+43*math.sin(an+.26)),(50+43*math.cos(an),50+43*math.sin(an))],'#15181a')
    t.decal(g.im,dp(.635,.04,.012),DN,DU,.096,m=Pt('estop_plate'),rough=.42,depth=.01)
    g=Art(56,56,20); g.text(28,28,'STOP',15,'#f1ede2'); t.decal(g.im,dp(.635,.04,.043),DN,DU,.056,m=Pt('estop_btn'),rough=.36,depth=.01,wear=.2)
    # slider and knob pointers, stitched wrist pads
    t.lay(Pt('sliders')*(np.abs(((t.P@np.array(DU,f32))*1000)%22-11)<0),(.8,.1,0))
    le=M('leather'); t.H+=le*(t.cells(170,3)[0]-.5)*1.6e-4; vv=np.abs(((X-.0)*1000)%8-4); sm=le*(np.abs(t.N[:,2]-.45)<.05)*(t.N[:,1]<0); t.lay(sm*(vv<2.6)*1.,(.50,.18,.05),.8,add_h=2.5e-4)
    t.lay(le*ss(.35,.7,t.noise(7,4,61))*t.up*.5,(.075,.062,.05),.34)
    # ----- displays
    sc=M('screen')
    a=scr(600,354,7); a.rect(0,0,600,17,'#0a2a31'); a.text(8,9,BRAND+' BRIDGE OS 4.11',8,CY,BOLD,'lm'); a.text(300,9,'ORBITAL INSERTION  /  KEPLER-9 TRANSFER',8,OR); a.text(592,9,'SHIP TIME 14:27:06',8,CY,MONO,'rm')
    cx,cy=250,190; a.circ(cx,cy,34,'#0d3a55','#3fa9c9',.8); a.circ(cx-9,cy-7,20,'#114a63'); a.d.arc([(cx-34)*7,(cy-34)*7,(cx+34)*7,(cy+34)*7],20,160,fill='#8fdcef',width=8)
    for i,(rx,ry,ro) in enumerate(((70,40,20),(105,62,-14),(150,92,8),(190,128,-6))):
        th=np.linspace(0,6.283,200); c_,s_=math.cos(math.radians(ro)),math.sin(math.radians(ro)); p=[(cx+rx*math.cos(q)*c_-ry*math.sin(q)*s_,cy+rx*math.cos(q)*s_+ry*math.sin(q)*c_) for q in th]; 
        if i==2: a.line(p,OR,1.1)
        else: [a.line(p[k:k+4],'#2a8a98',.5) for k in range(0,196,7)]
        k=(37*i+30)%200; a.circ(*p[k],3+i*.8,GR if i==2 else CY); a.text(p[k][0]+7,p[k][1]-5,('RELAY-2','MOON A','HLV-07','MOON B')[i],6,GR if i==2 else CY,MONO,'lm')
    a.line([(cx+150,cy+20),(cx+120,cy+70),(cx+40,cy+110)],RE,.9); a.text(cx+45,cy+118,'BURN 02  T-00:04:31',7,RE,MONO)
    for k in range(120): r=np.random.default_rng(k); a.circ(10+r.random()*420,24+r.random()*320,.4+.5*r.random(),'#6fb8c2')
    box(a,8,24,96,96,'VECTOR'); table(a,12,38,88,[('VEL','7.812 km/s'),('ALT','418.6 km'),('INCL','51.64 deg'),('ECC','0.0012'),('DV','1 204 m/s',OR),('MASS','88.4 t')],7.2)
    box(a,8,126,96,70,'ATTITUDE'); a.circ(56,164,26,'#0c3a4a',CY,.7); a.poly([(31,168),(81,157),(80,172),(71,185),(56,190),(41,185),(32,174)],'#5a3511'); a.line([(30,168),(82,157)],'#ffffff',.7); a.line([(44,164),(52,164),(56,168),(60,164),(68,164)],OR,1.2)
    box(a,8,202,96,144,'PROPELLANT'); bars(a,12,214,88,112,6,4); [a.text(19.5+i*14.7,335,s,6,CY,MED) for i,s in enumerate(('T1','T2','T3','T4','RC','EM'))]
    box(a,448,24,144,120,'CONTACTS'); radar(a,520,89,50)
    box(a,448,150,144,78,'DRIVE HARMONICS'); wave(a,452,163,136,28,3,CY,.7,fill=True); wave(a,452,196,136,28,8,OR,.7,(3,7,17),True)
    box(a,448,234,144,112,'EVENT LOG'); log(a,452,247,[('14:26:58 GUID  solution ok',GR),('14:26:41 RCS   quad B warm',CY),('14:25:12 LIFE  scrubber 2 low',OR),('14:24:50 NAV   star fix 4/4',GR),('14:22:07 CARGO clamp 3 open',RE),('14:21:33 COMM  relay-2 link',CY),('14:20:00 WATCH handover Oda',CY),('14:18:46 PWR   bus B 98%',GR),('14:17:09 HULL  stress nominal',GR)],6.6,1.6)
    a.rect(120,330,310,14,'#0a2a31'); [a.rect(122+i*51.5,332,49,10,'#0d4650' if i!=2 else '#7a3a08',CY if i!=2 else OR,.4) or a.text(146+i*51.5,337,s,6.6,CY if i!=2 else '#fff') for i,s in enumerate(('MAP','NAV','BURN','DOCK','CREW','LOG'))]
    SN=lambda ang:(math.sin(math.radians(ang))*.93969,-math.cos(math.radians(ang))*.93969,.34202)
    t.decal(a.im,(0,.200-.0125*.94,1.120+.0125*.342),SN(0),UP,.600,.354,m=Pt('screen_c'),depth=.01)
    a=scr(380,354,7); box(a,6,6,368,180,'VESSEL  HLV-07  KESTREL ARGO',s=8); ship(a,48,104,290); [a.text(X,Y,s,7,c,MONO) for X,Y,s,c in((103,176,'ENG',CY),(155,24+4,'RAD-L',CY),(214,150,'HOLD 4  OPEN',RE),(296,140,'BRIDGE',GR))]
    box(a,6,192,180,156,'SUBSYSTEMS',s=8); table(a,12,214,168,[('REACTOR','91 %',GR),('COOLANT LOOP A','NOMINAL',GR),('COOLANT LOOP B','WARM',OR),('SHIELD GRID','STANDBY'),('GRAVITY','0.98 g',GR),('HULL','99.2 %',GR),('CARGO CLAMP 3','FAULT',RE),('ESCAPE PODS','4 / 4',GR),('WATER','61 %')],9)
    box(a,192,192,182,74,'POWER BUS',s=8); wave(a,198,210,170,50,12,GR,.9,(1,4,9),True); box(a,192,272,182,76,'TANK PRESSURE',s=8); bars(a,198,289,170,54,12,9)
    ce=lambda s:(s*.335+s*.225*math.cos(math.radians(16)),.200-.225*math.sin(math.radians(16)),1.120)
    t.decal(a.im,ce(-1),SN(16),UP,.380,.354,m=Pt('screen_l'),depth=.02)
    a=scr(380,354,7); box(a,6,6,240,240,'DECK 2  LIFE SUPPORT',s=8)
    for (X,Y,w_,h_,c,s) in((16,30,70,60,GR,'MED'),(92,30,90,60,GR,'QUARTERS A'),(188,30,50,60,CY,'LAB'),(16,120,54,54,CY,'STORE'),(76,120,106,54,OR,'GALLEY  23.8 C'),(188,120,50,54,GR,'GYM'),(16,180,110,56,RE,'HOLD 4  VACUUM'),(132,180,106,56,GR,'AIRLOCK 7')): a.rect(X,Y,w_,h_,'#06222a' if c!=RE else '#3a0f0a',c,.9); a.text(X+w_/2,Y+h_/2-3,s,7.4,c); a.text(X+w_/2,Y+h_/2+8,'101.3 kPa' if c!=RE else '0.0 kPa',6,c,MONO)
    a.line([(16,105),(238,105)],CY,.6); [a.circ(30+i*34,105,2.4,GR) for i in range(7)]
    box(a,252,6,122,160,'AIR MIX',s=8)
    for i,(v,c,s) in enumerate(((.78,CY,'N2'),(.209,GR,'O2'),(.05,OR,'CO2'))): a.d.arc([(278+0-0)*7-0,(30+i*44)*7,(312)*7,(64+i*44)*7],-90,-90+int(360*v),fill=c,width=28); a.text(326,42+i*44,s,10,c,BOLD,'lm'); a.text(326,56+i*44,f'{v*100:.1f}',9,c,MONO,'lm')
    box(a,252,172,122,74,'CREW 6/6',s=8); [wave(a,258,186+i*19,110,15,30+i,GR if i else OR,.6,(6,12,24)) for i in range(3)]
    box(a,6,252,368,96,'TIMELINE',s=8); [a.rect(60+q[0],272+q[1]*13,q[2],9,q[3]) for q in((0,0,120,'#0f6a77'),(130,0,70,'#8a4210'),(30,1,200,'#0f6a77'),(210,2,90,'#1f7d42'),(10,3,60,'#1f7d42'),(90,3,150,'#0f6a77'),(150,4,140,'#7c1c14'))]; [a.text(12,276.5+i*13,s,7,CY,MED,'lm') for i,s in enumerate(('NAV','LIFE','DOCK','CREW','HULL'))]; a.line([(190,264),(190,344)],'#ffffff',.9)
    t.decal(a.im,ce(1),SN(-16),UP,.380,.354,m=Pt('screen_r'),depth=.02)
    a=scr(410,142,8); box(a,4,4,130,134,'ROUTE',s=6); r=np.random.default_rng(5); pts=[(14+r.random()*110,22+r.random()*108) for i in range(16)]
    for i in range(15): a.line([pts[i],(pts[i+1][0],pts[i][1]),pts[i+1]],DIM if i%4 else OR,.8)
    for i,p in enumerate(pts): a.circ(*p,2.4,OR if i%4==0 else CY)
    for i in range(12): X,Y=142+(i%4)*48,6+(i//4)*44; on=i in(1,4,6,11); a.rect(X,Y,44,40,'#0d4650' if on else '#06181d',CY if on else DIM,.8,3); a.text(X+22,Y+15,('PUMP','DOOR','LIFT','CAM','HEAT','FAN','LAMP','BAY','TURRET','SCAN','PING','CRYO')[i],8.4,'#e8ffff' if on else CY); a.rect(X+8,Y+27,28,4,GR if on else '#123')
    box(a,336,4,70,134,'PWR',s=6); bars(a,342,20,58,112,4,7); t.decal(a.im,dp(0,.075,.0128),DN,DU,.410,.142,m=Pt('touch_face'),depth=.01)
    a=scr(150,50,14); [a.line([(8+i*5.4,34),(8+i*5.4,24 if i%5 else 18)],CY if i<20 else RE,.6) for i in range(26)]; [a.text(8+i*27,12,str(i*20),6,CY,MONO) for i in range(6)]; a.rect(8,36,98,7,GR); a.poly([(106,33),(102,46),(110,46)],'#fff'); t.decal(a.im,dp(-.6,.12,.0138),DN,DU,.150,.050,m=Pt('meter_face'),depth=.01)
    # bezels: key legends and model names
    a=Art(596,14,12); [a.text(298+(i-5.5)*42,3.2,s,4.2,W) for i,s in enumerate(('MENU','<','>','SRC','F1','F2','F3','F4','BRT-','BRT+','LOCK','PWR'))]
    t.decal(a.im,(0,.200+(-.183)*.342-.02*.94,1.120+(-.183)*.94+.02*.342),SN(0),UP,.596,.014,m=Pt('bezel_c'),rough=.4,depth=.01)
    for s,n in((-1,'HV-38  VESSEL'),(1,'HV-38  HABITAT')):
        c_=ce(s); nn=np.array(SN(-16*s)); uu=np.array(UP)-nn*nn[2]; uu/=np.linalg.norm(uu); a=Art(200,12,14); a.text(2,6,BRAND,8,W,BOLD,'lm'); a.text(198,6,n,6,'#9aa3a6',MED,'rm'); t.decal(a.im,np.array(c_)+uu*.1915+nn*.02,nn,uu,.200,.012,m=Pt('bezel_'+('r' if s>0 else 'l')),rough=.4,depth=.012)
    a=Art(260,12,14); a.text(130,6,BRAND+'   HV-60   MAIN NAVIGATION',8,W); t.decal(a.im,(0,.200+.1915*.342-.02*.94,1.120+.1915*.94+.02*.342),SN(0),UP,.26,.012,m=Pt('bezel_c'),rough=.4,depth=.012)
    X,Y,Z=t.P.T; L=M('lamp_lens')
    for i,c in enumerate((GR,GR,OR,GR,RE,GR,CY,CY,OR,GR)): glow(t,L&(np.abs(X-(-.18+i*.04))<.015),hexc(c),.85 if i not in(2,8) else .05)
    glow(t,M('ball_glow'),hexc('#1f9fb4'),.35,.12,ss(.3,.8,t.noise(60,3,9))); t.lay(M('lens_glass'),(.01,.012,.03),.05); glow(t,M('led_red'),hexc(RE),1.)
else:
    W='#e4e1d5'; pl=M('paint_light','paint_grey')
    # side armour: panel lines, unit number, warnings
    for s in(-1,1):
        n=(s,0,0); up=Pt('armour_u'+('r' if s>0 else 'l')); lo=Pt('armour_l'+('r' if s>0 else 'l')); fx=lambda y:y
        a=Art(700,560,5); rx=lambda y:350+s*(y-.02)*1000; ry=lambda z:280-(z-.95)*1000
        a.line([(rx(-.30),ry(.745)),(rx(.02),ry(.845)),(rx(.10),ry(.93))],'#fff',2); a.line([(rx(.10),ry(.70)),(rx(.10),ry(.93)),(rx(.33),ry(.93))],'#fff',2); a.line([(rx(.20),ry(.93)),(rx(.20),ry(1.09)),(rx(.31),ry(1.09))],'#fff',2)
        for i in range(5): a.rect(rx(.25)-22,ry(1.05)+i*13,44,5,'#fff',r=2)
        engrave(t,a.im,(s*.878,.02,.95),n,UP,.70,.56,m=up,cut=7e-4)
        a=Art(700,560,6); a.text(rx(.235),ry(.835),'07',88,'#1d2124',STEN); a.text(rx(-.115),ry(.735),BRAND,34,'#1d2124'); a.poly([(rx(-.29),ry(.760)),(rx(-.25),ry(.772)),(rx(-.25),ry(.70)),(rx(-.29),ry(.70))],'#cf4d0c'); a.text(rx(.262),ry(1.13),'HV',26,'#cf4d0c'); t.decal(a.im,(s*.878,.02,.95),n,UP,.70,.56,m=up,rough=.45,wear=.40)
        a=Art(600,560,5); lx=lambda y:300+s*(y-.08)*1000; lz=lambda z:280-(z-.375)*1000; rim(a,lx(.08)-140 if s>0 else lx(.08)-140,lz(.60)-5,280,190,lw=1.8,c=14); a.line([(lx(-.10),lz(.30)),(lx(.04),lz(.30)),(lx(.07),lz(.27)),(lx(.07),lz(.13))],'#fff',1.8); engrave(t,a.im,(s*.878,.08,.375),n,UP,.60,.56,m=lo,cut=6e-4)
        t.decal(warnlabel(90,46,'CAUTION',['High voltage inside','Isolate bus A and B','before removing this','cover. Wait 5 min.']),(s*.878,-.055,.225),n,UP,.105,m=lo,rough=.35,height=1e-4,wear=.24)
        a=Art(200,30,8); a.text(100,9,'DATA',9,W); [a.text(100+s*q,24,z_,7,W) for q,z_ in((-60,'A1'),(0,'B1'),(60,'B2'))]; t.decal(a.im,(s*.878,.26,.567),n,UP,.20,.03,m=lo,rough=.5,wear=.2)
        t.decal(hazard(300,20,12),(s*.85,-.10,.045),n,UP,.30,.028,m=Pt('pylon_[rl]'),rough=.45,wear=.4)
    # knee panels, hatch, back
    kp=Pt('knee_panel'); a=Art(1500,420,4)
    for cx,w in((-495,340),(0,430),(495,340)): rim(a,750+cx-w/2,40,w,340,lw=1.8,c=16)
    for s in(-1,1): a.line([(750+s*495-150,230),(750+s*495+150,230)],'#fff',1.4); [a.circ(750+s*495-120+i*60,70,5,'#fff') for i in range(5)]
    engrave(t,a.im,(0,-.010,.34),FRONT,UP,1.5,.42,m=kp,cut=5e-4)
    a=Art(1500,420,5); a.text(750-495,95,'AIR INTAKE  A',22,'#22272b'); a.text(750+495,95,'AIR INTAKE  B',22,'#22272b'); a.text(750+495,380-12,'KEEP CLEAR 200 mm',11,'#22272b',MED); a.text(750-495,380-12,'FILTER CLASS H13',11,'#22272b',MED); a.text(750,62,'ACCESS 07-A',26,'#22272b',STEN); t.decal(a.im,(0,-.010,.34),FRONT,UP,1.5,.42,m=kp,rough=.5,wear=.34)
    a=Art(260,200,10); a.text(130,30,'BREAKERS',22,W); a.text(130,172,'PULL  -  TURN 90',12,W,MED); t.decal(a.im,(0,-.0155,.35),FRONT,UP,.26,.20,m=Pt('hatch$'),rough=.45,wear=.3)
    t.decal(warnlabel(80,40,'NOTICE',['Log every reset','with the watch','officer.'],'!',bar='#d9b01a'),(.176,-.010,.17),FRONT,UP,.10,m=kp,rough=.35,height=1e-4,wear=.24)
    bp=Pt('back_panel|back_door'); a=Art(1100,1100,4); a.line([(60,920),(400,920),(430,890),(670,890),(700,920),(1040,920)],'#fff',2); rim(a,60,640,480,430,lw=1.8,c=18); rim(a,560,640,480,430,lw=1.8,c=18); rim(a,285,90,530,440,lw=1.8,c=20); engrave(t,a.im,(0,.36,.70),BACK,UP,1.1,1.1,m=bp,depth=.09,cut=6e-4)
    a=Art(1100,1100,5); a.text(550,158,BRAND+'  SYSTEMS',34,'#20262a'); a.text(200,700,'FAN 1',24,'#20262a'); a.text(900,700,'FAN 2',24,'#20262a'); a.text(300,1035,'HOT AIR',18,'#cf4d0c'); a.text(780,860+10,'07',90,'#20262a',STEN); t.decal(a.im,(0,.36,.70),BACK,UP,1.1,1.1,m=bp,depth=.09,rough=.5,wear=.36)
    t.decal(warnlabel(100,48,'DANGER',['Rotating fans','Do not open the','back while running.'],'!',bar='#b3170f'),(-.10,.3515,.470),BACK,UP,.15,m=bp,rough=.35,height=1e-4,wear=.24)
    t.decal(plate(110,60,BRAND+' BRIDGE CONSOLE',[('MODEL','HV-CC 471'),('SERIAL','471-00718-B'),('SUPPLY','270 V DC  4.2 kW'),('MASS','212 kg')]),(.39,.3528,.20),BACK,UP,.108,.058,m=Pt('data_plate'),rough=.45,metal=.4,height=1e-4)
    a=Art(300,200,6); a.text(150,60,'DATA  PWR  EARTH',20,W); [a.text(45+i*42,175,f'W{i+1}',11,W,MONO) for i in range(6)]; a.warn(150,115,26,kind='bolt'); t.decal(a.im,(0,.415,.22),BACK,UP,.30,.20,m=Pt('trunk$'),rough=.5,wear=.3)
    # visor, desk front and housing seams
    vz=Pt('visor_[clr]'); a=Art(1600,140,4); [a.line([(x_,0),(x_,140)],'#fff',1.8) for x_ in(180,300,560,1040,1300,1420)]; a.line([(0,92),(1600,92)],'#fff',1.6); [a.rect(660+i*22,20,12,50,'#fff',r=4) for i in range(5)]; [a.rect(850+i*22,20,12,50,'#fff',r=4) for i in range(5)]; engrave(t,a.im,(0,.255,1.38),TOP,(0,1,0),1.6,.14,m=vz,depth=.12,cut=6e-4,cosmin=.6)
    a=Art(500,22,10); a.text(250,11,'KEEP FLUIDS CLEAR OF THE DECK',13,'#20262a'); t.decal(a.im,(-.5,-.17,.6215),(0,-.18,-.98),(0,1,0),.4,m=Pt('desk$'),depth=.03)
    hs=Pt('housing_'); ln=ss(.0014,.0007,np.abs(Z-.80))+ss(.0014,.0007,np.abs(Z-1.18)); ln=np.clip(ln,0,1)*hs*(np.abs(t.N[:,2])<.6); t.H-=ln*5e-4; t.lay(ln*.7,(.02,.02,.02),.8,name='panel_lines')
    t.decal(hazard(1300,52,40,ppm=4),(0,-.1955,.055),FRONT,UP,1.3,.052,m=Pt('kick_plate'),rough=.45,metal=0,wear=.44)
    a=Art(300,40,8); a.text(150,20,'CC-471 / BRIDGE',28,W,STEN); t.decal(a.im,(0,.09,.09),TOP,(0,1,0),.30,m=Pt('plinth$'),rough=.5,wear=.3)
    glow(t,M('strip_white'),(1.,.86,.66),.9,.3); glow(t,M('strip_cyan'),hexc(CY),.8,.3); glow(t,M('lamp_amber'),hexc('#ff9a1a'),.35,.15,ss(-.5,.5,np.sin(Z*900)))
print('base+decals %.1f'%(time.time()-t0),flush=True)
bias=0
if setn=='shell': bias=(1-ss(.02,.25,Z))*.10+np.exp(-((Y+.46)/.05)**2)*.07
wear(t,.52 if setn=='shell' else .44,rust=.30,bias=bias,streak=.32 if setn=='shell' else .0)
sc=M('screen'); lit=sc|M('strip.*','lamp.*','ball_glow','lens_glass','led_red')
if setn=='deck': handgrease(t,[((-.59,-.27,.78),.13),((0,-.30,.77),.2),((.35,-.29,.86),.08),((.62,-.32,.9),.09),((-.43,-.29,.79),.08)],1-lit,.35)
else: handgrease(t,[((s*.92,.18,.78),.10) for s in(-1,1)]+[((0,-.05,.35),.10)],1,.45); t.oil([((.18,.44,1.18),.03,.14),((-.18,.44,1.18),.025,.10)],1,.5)
dirt(t,lit*.92,.78,.26 if setn=='deck' else .55,low=.12 if setn=='shell' else 0)
if setn=='deck': screen(t,sc,.13,k=.85)
finish(t,out,'ControlConsole_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
