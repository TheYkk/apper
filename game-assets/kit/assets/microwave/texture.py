import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../home_common'))
from homewear import *
t=start('Microwave',83,{'shell':2.2,'front':2.8,'glass':2.6}); setn=t.setn; M=t.mat; Pt=t.part; prep(t); X,Y,Z=t.P.T; rg=np.random.default_rng(8)
DX,DZ,YD=-.0615,.179,-.170; CX=.203; YP=-.168; Y1=.205; ZT=.338; CRM='#efe6d0'
# ======================================================================= glass with the perforated screen behind it
if setn=='glass':
    fr=np.abs(t.N[:,1])>.7; x=X-DX; z=Z-DZ-.006; t.base(np.ones(t.n,f32),(.012,.012,.013),.05,0); p=.0034; r=np.floor(z/(p*.866)+.5); q=x/p-.5*(r%2); d=np.hypot((q-np.floor(q+.5))*p,z-r*p*.866)
    web=ss(.00098,.00122,d); al=.13+.55*web; t.lay(web,(.016,.016,.017),.05,name='screen_mesh'); bd=np.minimum(.144-np.abs(x),.094-np.abs(z)); b=1-ss(.0085,.0092,bd); t.lay(b,(.010,.010,.011),.06,name='print_border'); al=np.maximum(al,b*.98)
    n=t.noise(22,5,2); g=(1-ss(.004,.030,bd*(.55+.9*n)))*fr; t.lay(g*.6,np.array([.12,.060,.020],f32)*(.5+n)[:,None],.45,name='baked_grease'); al=np.maximum(al,g*.45)
    qq,i_=t.cells(130,3); s=(1-ss(.08,.12+.2*i_,qq))*(i_>.72)*ss(.45,.62,t.noise(9,3,4)); t.lay(s*.9,(.20,.045,.012),.35,name='splatter'); al=np.maximum(al,s*.7)
    f=ss(.40,.80,t.noise(12,4,5))*.10; t.lay(f*fr,(.55,.53,.50),.4,name='haze'); al=np.maximum(al,f); prints(t,'glass_door',[((DX+rg.uniform(-.10,.13),YD-.0185,DZ+rg.uniform(-.06,.07)),FR) for _ in range(11)],2,.9,.0085)
    for k,(u,l) in enumerate(((-.12,.05),(.02,.07))): drip(t,'glass_door',0,u,.008,.262,l,(.18,.08,.025),.8,20+k,420,.35,'grease_runs')
    al=np.maximum(al,t.layers.get('grease_runs',0)*.6); s=t.scratches(520,4,4,.87); t.lay(s*fr*.5,(.45,.43,.40),.4,add_h=-1e-5,name='scratches'); al=np.maximum(al,s*fr*.10); al[~fr]=.9
    t.save(t.out,'Microwave_Glass',masks=t.MK); save_opacity(t,t.out,'Microwave_Glass',np.clip(al,0,1)); print('glass done'); sys.exit()
# ======================================================================= 1 base
metals(t,galv=((.56,.58,.59),.40,.10,(.44,.46,.48)),steel_brushed=((.63,.62,.60),.30,.04,None))
wg=M('woodgrain')
if wg.any():
    w=t.tri('dark_wood_diff',.80)*np.array([1.05,1.12,1.05],f32)*.8+t.tri('black_walnut_veneer_02_diff',.95)*np.array([.30,.19,.11],f32); gr=t.noise(420,2,20,sq=(.03,.03,1)); t.lay(wg,w*(1+.35*(gr-.5))[:,None],.34); t.H+=wg*(gr-.5)*2.6e-5; t.R+=wg*(gr-.5)*.12
t.paint(M('cavity'),hexc('#d9d3c2'),.22,peel=5e-5,var=.04)
plastics(t,dict(black=('#070708',.9),black_plastic=('#17171a',.42,4e-5),black_gloss=('#0d0d10',.09,0),rubber=('#171615',.8,6e-5),mica=('#a08d62',.35,1e-4),lamp=('#fff0c8',.2),plastic_clear=('#cfd0c6',.18,1e-5),ring_white=('#e4e0d4',.30,1e-5),glass_plate=('#9db0ad',.05,0),dish=('#ece6d6',.10,1e-5),mug=('#c8501e',.12,2e-5),coffee=('#1c0c05',.04,0),
    crust=('#c08040',.62,0),pizza=('#d98a22',.28,0),pepperoni=('#8f1c0e',.24,2e-5),olive_black=('#17131a',.2),glass=('#111',.05),vfd=('#050b0a',.07,0),led_red=('#5a0d0a',.15,0),key_cream=(CRM,.34,3e-5),key_orange=('#d8611c',.32,3e-5),paper=('#efe9d8',.85),cord_black=('#161617',.5,4e-5),plug_black=('#131314',.35,3e-5),
    book_cover=('#c2402a',.42,2e-5),book_pages=('#e9dfc4',.92),shaker_white=('#ece7da',.14,1e-5),shaker_brown=('#6a3416',.14,1e-5)))
brush(t,M('steel_brushed'),0 if setn=='front' else 0,1.); brush(t,M('galv'),0,.4); screws(t,'(door_scr|mica_scr)',.0013,.0003,'cross'); screws(t,'side_scr',.0028,.0006,'mix'); screws(t,'back_scr',.0023,.0005,'slot'); q,i_=t.cells(75,7); gv=M('galv'); t.C*=(1+gv*(i_-.5)*.34)[:,None]
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abfgcd','-':'g'}
def seg(a,x,y,w,h,ch,on,off):
    s=w*.17; H=h/2; P={'a':[(x+s*.7,y),(x+w-s*.7,y),(x+w-s*1.7,y+s),(x+s*1.7,y+s)],'d':[(x+s*.7,y+h),(x+w-s*.7,y+h),(x+w-s*1.7,y+h-s),(x+s*1.7,y+h-s)],'g':[(x+s*.9,y+H),(x+s*1.6,y+H-s/2),(x+w-s*1.6,y+H-s/2),(x+w-s*.9,y+H),(x+w-s*1.6,y+H+s/2),(x+s*1.6,y+H+s/2)],
      'f':[(x,y+s*.7),(x+s,y+s*1.7),(x+s,y+H-s*.7),(x,y+H-s*.2)],'e':[(x,y+H+s*.2),(x+s,y+H+s*.7),(x+s,y+h-s*1.7),(x,y+h-s*.7)],'b':[(x+w,y+s*.7),(x+w-s,y+s*1.7),(x+w-s,y+H-s*.7),(x+w,y+H-s*.2)],'c':[(x+w,y+H+s*.2),(x+w-s,y+H+s*.7),(x+w-s,y+h-s*1.7),(x+w,y+h-s*.7)]}
    for k,p in P.items(): a.poly(p,on if k in SEG[ch] else off)
# ======================================================================= 2 art
if setn=='shell':
    D(t,'back_rating',plate_art(105,66,'WAVECREST APPLIANCE CO.',(('MODEL','MINUTE CHEF 650'),('SERIAL No.','MC6-79-114207'),('INPUT','120 V~ 60 Hz 1.25 kW'),('OUTPUT','650 W  2450 MHz'),('MADE','WK 32 1979'))),(.120,Y1+.0022,.150),.105,.066,n=BK,rough=.4,metal=.5,height=-5e-5,wear=.12)
    D(t,'back_warning',warnlabel('HIGH VOLTAGE INSIDE',('Capacitor holds a charge.','No user serviceable parts.','Do not run when empty.'),120,52,kind='bolt'),(.120,Y1+.0022,.080),.120,.052,n=BK,rough=.45,wear=.10)
    a=img(150,205,'#c2402a',12); a.rect(6,6,138,193,None,'#f3e6c4',1.4,r=4); outline(a,75,35,'Zap!',34,'#f7d774',f2('Shrikhand'),'#6e1a10',1.2,shadow='#6e1a10',sh=(1.5,1.5)); a.text(75,62,'101 MICROWAVE SUPPERS',9.6,'#f3e6c4'); a.circ(75,116,42,'#f3e6c4'); a.circ(75,116,36,'#e9b13c'); [a.circ(75+r*C_(q),116+r*S_(q),5,'#a8281a') for r,q in((0,0),(20,.4),(21,1.7),(20,2.9),(21,4.1),(20,5.3))]; a.poly([(75,116),(128,96),(128,136)],'#c2402a'); [a.line([(110+i*9,108+4*S_(j)) if 0 else (108+i*8+2*S_(j*1.3),124-j*3) for j in range(7)],'#f3e6c4',1.1) for i in range(3)]; a.text(75,176,'by Dottie Marlowe',13,'#f3e6c4',HAND); a.text(75,190,'new & revised',7,'#f7d774',MED)
    an=math.radians(14); D(t,'mitt_book',a,(-.140,.030,ZT+.016),.150,.205,n=(0,0,1),up=(-math.sin(an),math.cos(an),0),rough=.34,height=1e-5,wear=.12,name='book_art'); a=img(200,16,'#8f2a1a',14); a.text(100,8,'ZAP!   101 MICROWAVE SUPPERS   MARLOWE',8.5,'#f3e6c4'); nx=(-math.cos(an),-math.sin(an),0); c0=np.array([-.140,.030,ZT+.008])+np.array(nx)*.075; D(t,'mitt_book',a,tuple(c0),.200,.016,n=nx,up=(0,0,1),rough=.4,name='book_art')
    bp=M('book_pages'); t.H+=bp*(t.noise(2600,1,21,sq=(.01,.01,1))-.5)*1.6e-4; t.C*=(1-bp*.35*t.noise(2600,1,21,sq=(.01,.01,1)))[:,None]
    for rx,c,ch in(('salt','#b3211c','S'),('pepper_','#f3e6c4','P')):
        a=img(110,40,(0,0,0,0),16); [a.text(x,20,ch,22,c,LOB) or a.line([(x-20,6),(x+20,6)],c,.8) or a.line([(x-20,36),(x+20,36)],c,.8) for x in(27,82)]; wrap(t,rx+'(_body|body)' if rx=='salt' else 'pepper_body',a.im,ZT+.006,ZT+.044,rot=.5,rough=.16,wear=.1,name='labels')
    for p in pids(t,'(salt|pepper)_cap'):
        s=t.order[t.starts[p]:t.starts[p+1]]; c=t.pc[p]
        for u,v in[(0,0)]+[(.0052*C_(k*1.047),.0052*S_(k*1.047)) for k in range(6)]: h=(np.hypot(t.P[s,0]-c[0]-u,t.P[s,1]-c[1]-v)<.0009)&(t.N[s,2]>.6); t.C[s[h]]=.01; t.M[s[h]]=0; t.H[s[h]]-=4e-4
    a=img(60,42,'#f4f0e4',16); a.rect(0,0,60,12,'#1d4a86'); a.text(30,6.5,'HARLAN & SONS TV',6,'#fff'); a.text(30,20,'SALES  SERVICE',5.4,'#111'); a.text(30,28,'Tel. 555 0142',6.4,'#b3211c'); a.text(30,36,'serviced  3/84',7,'#1b2f7a',HAND); D(t,'case_wrap',a,(.270,.080,.080),.055,n=(1,0,0),rough=.5,height=1e-4,wear=.24,rot=1)
if setn=='front':
    a=img(108,296,(0,0,0,0),18); y=lambda z:(.179-z)*1000+148; a.text(54,8,'WAVECREST',9.4,'#15151a',AUD); a.line([(6,14.2),(102,14.2)],'#d8611c',1.2)
    a.text(54,y(.2575),'',5,'#111'); [a.text(21+i*22,y(.2630),q,3.5,'#15151a') for i,q in enumerate(('COOK','DEFROST','HOLD','LOCK'))]
    a.text(54,y(.1185),'POWER LEVEL',5.6,'#15151a')
    for k in range(11): q=math.radians(-135+27*k); a.line([(54+25*S_(q),y(.088)-25*C_(q)),(54+28.5*S_(q),y(.088)-28.5*C_(q))],'#15151a',.7); k%2==0 and a.text(54+33.5*S_(q),y(.088)-32.5*C_(q),str(k),4.8,'#15151a')
    a.d.arc([(54-26.6)*18,(y(.088)-26.6)*18,(54+26.6)*18,(y(.088)+26.6)*18],-225+90+90,45-90+0,fill='#d8611c',width=16); D(t,'panel_plate',a,(CX,YP-.0055,.179),.108,.296,rough=.35,metal=.1,height=3e-5,wear=.09,name='panel_print')
    a=img(84,32,'#050b0a',24); [seg(a,10+x,7,9.6,18,ch,'#7dffe0','#0b1d1a') for x,ch in zip((3,15.5,33,45.5),'1247')]; a.circ(37.4,12.5,1.15,'#7dffe0'); a.circ(37.4,19.5,1.15,'#7dffe0'); a.text(76,10,'PM',4.6,'#7dffe0'); a.text(76,17,'COOK',4,'#0f2a26'); a.text(76,23.5,'DEF',4,'#0f2a26'); D(t,'display$',a,(CX,YP-.0072,.294),.084,.032,rough=.07,emis=1.4,name='display')
    for i,((x,z),q) in enumerate(zip(((CX-.0215,.2470),(CX+.0215,.2470),(CX-.0215,.2270),(CX+.0215,.2270)),('TIME COOK','DEFROST','CLOCK','MEMORY'))): a=img(38,15,ppm=26); a.text(19,7.8,q,5.4,'#1a1a1e'); D(t,f'fkey_{i}',a,(x,YP-.0098,z),.038,.015,rough=.35,wear=.12 if i else .30,name='key_print')
    for i in range(12):
        x,z=CX-.029+(i%3)*.029,.2020-(i//3)*.0215; q=('1','2','3','4','5','6','7','8','9','CLEAR','0','START')[i]; a=img(24.5,16.5,ppm=30); a.text(12.25,8.6,q,9.5 if len(q)==1 else 5.4,'#1a1a1e' if len(q)==1 else '#fff6e2'); D(t,f'nkey_{i:02d}',a,(x,YP-.0102,z),.0245,.0165,rough=.35,wear={0:.30,2:.34,10:.36,11:.34}.get(i,.13),name='key_print')
    a=img(86,23,ppm=22); a.text(43,11.8,'PUSH  TO  OPEN',7.4,'#1a1a1e'); a.line([(8,18),(78,18)],'#d8611c',.7); D(t,'open_button',a,(CX,YP-.0135,.048),.086,.023,rough=.35,wear=.27,name='key_print')
    a=img(110,16,ppm=22); fit(a,55,8.4,'MINUTE CHEF 650',8.6,'#15151a',AUD,98,'mm'); D(t,'door_brand',a,(DX,YD-.0248,.0475),.110,.016,rough=.5,metal=.2,height=-1e-4,wear=.08,name='badge_engraving'); a=img(180,14,ppm=16); a.text(90,7,'COOKS WITH TOUCH CONTROL ELECTRONICS',6.5,'#cfc8b4',MED); D(t,'door_face',a,(DX,YD-.0245,.3165),.180,.014,rough=.4,wear=.12)
    a=img(12,12,ppm=40); a.poly([(6,1),(8,6),(4,6)],'#d8611c'); D(t,'knob_cap',a,(CX+.004,YP-.0245,.0925),.010,up=(.72,0,.70),rough=.3)
    t.Em[M('lamp')]=(1.,.80,.42); lr=Pt('indicators')&(X<CX-.022); t.C[lr]=(.9,.08,.03); t.Em[lr]=(1.,.06,.02)
    # ---- pizza
    pz=M('pizza'); n=t.noise(70,4,30); n2=t.noise(230,3,31); mz=ss(.46,.56,n); t.lay(pz,np.array([.52,.055,.012],f32),.25,name='sauce'); t.lay(pz*mz,np.array([.83,.55,.18],f32)*(.85+.3*n2)[:,None],.30,add_h=7e-4,name='cheese'); t.lay(pz*ss(.62,.74,n2+.25*(n-.5))*mz*.85,(.36,.13,.03),.4,add_h=-1e-4,name='cheese_blister'); spots(t,pz,520,.80,(.05,.09,.015),.6,.9,2e-4,32,'oregano',.25)
    cu=M('crust'); t.lay(cu*ss(.35,.72,n+.3*t.up),(.42,.19,.055),.6,name='browning'); t.lay(cu*ss(.60,.72,n2+.2*t.up)*.8,(.10,.045,.018),.7,name='char'); t.lay(cu*ss(.60,.75,t.noise(44,3,33))*(t.up<.6)*.7,(.80,.66,.44),.85,name='flour'); t.H+=cu*(n2-.5)*1.4e-3
    pp=M('pepperoni'); q,i2=t.cells(620,34); t.lay(pp*(1-ss(.18,.3,q))*(i2>.45),(.52,.17,.09),.3,name='fat_flecks'); t.lay(pp*t.edge*.8,(.13,.020,.010),.3,name='char'); t.lay(pp*(t.up>.9)*ss(.4,.6,n)*.5,(.60,.16,.03),.07,name='oil_sheen')
    ds=Pt('plate$'); r=np.hypot(X+.072,Y+.012); an=np.arctan2(Y+.012,X+.072); t.lay(ds*(np.abs(r-.094)<.0016),hexc('#d8611c'),.12,name='china_pattern'); t.lay(ds*(np.abs(r-.090)<.0006),hexc('#7a4a1e'),.12,name='china_pattern'); fl=np.abs(((an/(2*np.pi)*20)%1)-.5); t.lay(ds*(1-ss(.0030,.0036,np.hypot(fl/20*2*np.pi*.080,r-.080)))*(t.up>.3),hexc('#d8a11c'),.12,name='china_pattern'); spots(t,ds,150,.70,(.55,.13,.02),.15,.7,3e-5,35,'sauce_drops',.22)
    mg=M('mug'); zz=(Z-.069)/.083; t.lay(mg*(np.abs(zz-.5)<.17),hexc('#efe0bc'),.12,name='china_pattern'); u=(np.arctan2(Y-.060,X-.052)/(2*np.pi)*14)%1-.5; t.lay(mg*(np.abs(zz-.5)<.17)*(1-ss(.25,.30,np.hypot(u,(zz-.5)*2.3))),hexc('#7a3a14'),.12,name='china_pattern'); drip(t,'mug$',0,.040,.012,.150,.05,(.10,.045,.018),.85,41,420,.2,'coffee_drips'); cf=M('coffee'); t.lay(cf*ss(.024,.029,np.hypot(X-.052,Y-.060)+(n-.5)*.006)*.7,(.32,.17,.07),.15,name='crema')
    # turntable: rings and cloudy wear
    tt=Pt('turntable'); r=np.hypot(X+.055,Y-.005); t.H+=tt*np.sin(r*2*np.pi/.0085)*(r>.10)*2e-4; t.lay(tt*(np.abs(r-.110)<.0007),(.75,.80,.78),.3); t.lay(tt*ss(.55,.75,t.noise(20,4,36))*.35,(.42,.30,.16),.35,name='baked_grease')
paperfibre(t,M('paper'))
# ======================================================================= 3 wear
cv=M('cavity'); n=t.noise(24,5,50)
if wg.any(): t.chips(wg,.36,primer=(.34,.24,.14),metal_c=(.46,.46,.45),rust=.35,flat=-.12,thick=2.2e-4); t.lay(t.scratches(330,2,5,.83)*wg*.35,(.42,.28,.17),.55,add_h=-2e-5,name='scratches'); t.lay(wg*t.up*ss(.5,.72,n)*.22,(.30,.24,.18),.55,name='cloudy_varnish')
enamel_wear(t,cv,.30,primer=(.30,.26,.20),metal_c=(.18,.10,.05),craze=.3); chrome_wear(t,M('chrome'),.79); wear_plastic(t,M('black_plastic','rubber','key_cream','key_orange','ring_white','cord_black','plug_black','book_cover','shaker_white','shaker_brown','black_gloss'),.40,.35); wear_metal(t,M('galv','zinc','screw','alu','steel','steel_brushed','steel_dark'),.35,.35,.84); rusty(t,M('galv','zinc','screw'),.62,.8)
bk=M('book_cover'); t.lay(bk*t.edge*ss(.35,.6,t.noise(60,4,51))*.9,(.80,.72,.58),.85,name='cover_wear'); kc=M('key_cream'); yellowing(t,kc,.35)
# ======================================================================= 4 use
HG=(.16,.10,.05)
if setn=='shell':
    bleed(t,'side_scr','case_wrap',.045,.005,.75); bleed(t,'back_scr','back_plate_cover',.05,.006,.8,seed=30); tp=wg*(t.N[:,2]>.8)
    t.lay(tp*ss(.40,.70,n)*.30,(.16,.11,.07),.30,name='grease_film'); spots(t,tp,95,.72,(.16,.075,.025),.25,.8,6e-5,60,'grease_splatter')
    for cx,cy,r in((.09,.105,.040),(.105,.075,.036)): t.lay(tp*(1-ss(.0012,.0032,np.abs(np.hypot(X-cx,Y-cy)-r)))*ss(.32,.58,t.noise(40,3,61))*.75,(.62,.52,.42),.6,name='cup_ring')
    for u,v in((.165,-.035),(.182,-.05),(.21,-.045)): q,i2=t.cells(900,62); t.lay(tp*(1-ss(.02,.035,np.hypot(X-u,Y-v)))*(1-ss(.2,.3,q))*(i2>.72),(.85,.85,.83),.4,add_h=2e-4,name='salt_grains')
    for sg in(-1,1):
        vt=wg*(np.sign(X)==sg)*(np.abs(X)>.26)*np.exp(-((Y-.10)/.075)**2)*np.exp(-((Z-.19)/.085)**2); t.lay(vt*ss(.3,.65,n)*.55,(.07,.045,.025),.6,name='vent_grime')
    lint=ss(.42,.64,t.noise(34,5,65)+.25*t.crev)*Pt('back_'); t.lay(lint*.5,(.34,.31,.27),.96,add_h=1.2e-4,name='lint'); prints(t,'case_wrap',[((-.270,rg.uniform(-.12,.1),rg.uniform(.08,.3)),(-1,0,0)) for _ in range(5)]+[((.270,rg.uniform(-.12,.1),rg.uniform(.08,.3)),(1,0,0)) for _ in range(5)],4,.6)
else:
    fc=Pt('door_face'); hd=np.exp(-((X-.125)/.035)**2)*np.exp(-((Z-.18)/.07)**2); t.lay(fc*hd*ss(.3,.6,n)*.45,(.13,.10,.075),.42,name='hand_grease'); prints(t,'door_face',[((DX+rg.uniform(.15,.19),YD-.0243,rg.uniform(.08,.28)),FR) for _ in range(9)]+[((DX+rg.uniform(-.18,.12),YD-.0243,rg.choice([.06,.302])+rg.uniform(-.01,.01)),FR) for _ in range(8)],5,1.,.008); prints(t,'door_handle',[((.125,-.224,z),FR) for z in(.14,.16,.18,.20,.22)],6,.8,.007)
    pl=Pt('panel_plate'); t.lay(pl*ss(.40,.68,n+t.crev*.2)*.35,HG,.45,.4,name='hand_grease'); t.lay(kc*ss(.45,.72,t.noise(60,4,66)+t.crev*.35)*.5,(.24,.14,.06),.42,name='hand_grease'); spots(t,Pt('(panel_plate|door_face|open_button)'),120,.88,(.20,.085,.025),.28,.8,5e-5,67,'grease_splatter',.2)
    # cavity: baked splashes, worst low down and on the back wall
    lo=1-ss(.06,.24,Z+(n-.5)*.10); t.lay(cv*(.25+.6*lo)*ss(.38,.66,n)*.7,(.42,.24,.085),.38,name='baked_grease'); spots(t,cv,85,.50,(.30,.085,.022),.32,.85,9e-5,68,'food_splatter',.24); spots(t,cv,210,.55,(.16,.06,.018),.4,.8,6e-5,69,'food_splatter',.2)
    for k,(u,l) in enumerate(((-.17,.09),(-.05,.12),(.06,.07))): drip(t,'cav_shell',0,u,.014,.255,l,(.34,.12,.035),.8,70+k,330,.3,'food_drips',FR)
    t.lay(M('mica')*ss(.45,.65,n)*.7,(.10,.055,.025),.6,name='mica_burn'); L=np.array((-.215,.02,.27),f32)-t.P; d=np.linalg.norm(L,axis=1); inn=Pt('(cav_|turntable|roller|coupler|plate|pizza|pepperoni|olive|mug|coffee|stirrer)')&~M('lamp')
    lit=inn*np.clip((t.N*L).sum(1)/np.maximum(d,1e-4)*.65+.42,0,1)/(1+(d/.20)**2)*(.35+.65*t.ao); t.Em+=(t.C+.008)*np.array((1.,.78,.48),f32)*(lit*1.75)[:,None]
food=M('pizza','pepperoni','crust','olive_black','dish','mug','coffee','lamp','vfd','paper','book_cover','led_red','glass_plate'); finish(t,food,.60,.30 if setn=='shell' else .08,0.,gcol=(.040,.024,.012))
