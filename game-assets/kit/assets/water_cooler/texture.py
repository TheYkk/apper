import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../home_common'))
from homewear import *
t=start('WaterCooler',131,{'body':1.4,'parts':2.4,'glass':2.0}); setn=t.setn; M=t.mat; Pt=t.part; prep(t); X,Y,Z=t.P.T; rg=np.random.default_rng(9)
F=-.155; B=.165; YM=.005; ZB=.952; WL=ZB+.285; NV='#143a6b'
# ======================================================================= bottle, cup tube and puddle (opacity map)
if setn=='glass':
    bt=Pt('bottle_shell'); sf=Pt('bottle_surface'); bb=M('bubble'); cp=M('cap_blue'); tb=Pt('disp_tube'); pd=Pt('floor_puddle'); r=np.hypot(X,Y-YM); an=np.arctan2(Y-YM,X); n=t.noise(14,4,2); n2=t.noise(70,4,3)
    t.base(np.ones(t.n,f32),hexc('#5aa9dc'),.06,0,var=.03); al=np.full(t.n,.20,f32); wet=bt&(Z<WL); t.lay(wet,hexc('#2f86c4'),.05); al[wet]=.40; edge_=bt*(1-ss(.0008,.0030,np.abs(Z-WL))); t.lay(edge_,hexc('#c8e6f6'),.05,name='waterline'); al=np.maximum(al,edge_*.62)
    rib=np.zeros(t.n,f32)
    for k in range(4): rib=np.maximum(rib,1-ss(.004,.012,np.abs(Z-ZB-.166-k*.068)))
    t.lay(bt*rib*.5,hexc('#1f6ca8'),.06); al=np.maximum(al,bt*rib*(.34+.16*wet)); al=np.maximum(al,bt*ss(.0,.05,ZB+.05-Z)*.65); base=bt*(Z>ZB+.44); al=np.maximum(al,base*.42)
    # printed label, two panels round the bottle
    a=img(845,176,(0,0,0,0),6)
    for x in(211,634):
        a.rect(x-150,4,300,168,'#eef6fb',NV,2.4,r=14); a.poly([(x-146,120),(x-92,58),(x-62,88),(x-14,30),(x+34,86),(x+66,56),(x+146,120)],'#2b74b4'); a.poly([(x-14,30),(x-34,54),(x-20,50),(x-10,60),(x+2,48),(x+12,58)],'#ffffff'); a.poly([(x-92,58),(x-106,74),(x-94,72),(x-84,80),(x-78,70)],'#ffffff'); a.poly([(x+66,56),(x+54,70),(x+66,68),(x+76,76),(x+82,68)],'#ffffff'); a.rect(x-147,112,294,42,NV); outline(a,x,130,'FJORDLY',34,'#ffffff',RIG,NV,.6); a.text(x,163,'NATURAL SPRING WATER    18.9 L',11,NV)
        a.circ(x+118,30,19,'#d8342a'); a.text(x+118,25,'BPA',10,'#fff'); a.text(x+118,37,'FREE',10,'#fff')
    wrap(t,'bottle_shell',a.im,ZB+.182,ZB+.182+.176,rot=.25,rough=.28,height=3e-5,wear=.09,name='label'); lb=t.layers['label']; al=np.maximum(al,lb*.97)
    a=img(422,40,(0,0,0,0),6); a.text(211,14,'RETURNABLE  -  RINSE  -  REFILL',14,'#d8eefa'); a.text(211,31,'BOTTLED 11 NOV    BEST WITHIN 24 MONTHS   LOT F-3307',9,'#17324f',MONO); wrap(t,'bottle_shell',a.im,ZB+.372,ZB+.412,rot=.05,rep=2,rough=.3,wear=.10,name='label_small'); al=np.maximum(al,t.layers['label_small']*.85)
    # droplets above the water, scuffs from delivery trucks, fine scratches
    q,i_=t.cells(150,4); dr=(1-ss(.10,.16+.22*i_,q))*(i_>.45)*bt*(Z>WL+.004)*(1-lb); t.lay(dr*.8,hexc('#d6eefa'),.02,add_h=5e-4,name='condensation'); al=np.maximum(al,dr*.50); q,i_=t.cells(330,5); d2=(1-ss(.10,.24,q))*(i_>.6)*bt*(Z>WL+.004)*(1-lb); t.lay(d2*.6,hexc('#d6eefa'),.03,add_h=2.4e-4,name='condensation'); al=np.maximum(al,d2*.36)
    pr=bt*(1-rib)*ss(.126,.134,r); sc=pr*ss(.58,.76,t.noise(60,4,6,sq=(1,1,.18))+(n-.5)*.5); t.lay(sc*.45,hexc('#cfe3ee'),.62,add_h=-2e-5,name='scuffs'); al=np.maximum(al,sc*.30); s=t.scratches(360,4,5,.86)*(bt|tb); t.lay(s*.5,hexc('#e2eef4'),.5,add_h=-2e-5,name='scratches'); al=np.maximum(al,s*.24)
    prints(t,'bottle_shell',[((.1345*math.cos(q),YM+.1345*math.sin(q),z),(math.cos(q),math.sin(q),0)) for q,z in zip(rg.uniform(-3.1,0,12),rg.uniform(1.03,1.38,12))],3,.9,.010); dst=base*ss(.3,.65,n); t.lay(dst*.8,(.45,.43,.40),.85,name='dust'); al=np.maximum(al,dst*.60)
    t.lay(sf,hexc('#9fd3ee'),.03); al[sf]=.34; t.H+=sf*np.sin(r*2*np.pi/.022+n*5)*3e-4; t.lay(bb,hexc('#d9f0fb'),.03); al[bb]=.42; al[bb&(t.edge>.5)]=.6; t.lay(cp,hexc('#1d5fa8'),.32); al[cp]=1
    t.lay(tb,(.055,.060,.068),.10); al[tb]=.42; tw=tb*ss(.45,.75,t.noise(40,4,7,sq=(1,1,.15))); t.lay(tw*.4,(.55,.55,.55),.45,name='haze'); al=np.maximum(al,tw*.52); cr_=tb*(1-ss(.0004,.0012,np.abs(t.warp(20,.03,2,8).noise(12,2,9)-.5)))*ss(.55,.62,t.noise(8,2,10)); t.lay(cr_*.9,(.8,.82,.84),.3,add_h=-6e-5,name='cracks'); al=np.maximum(al,cr_*.7)
    a=img(60,140,(0,0,0,0),14); a.rect(0,0,60,140,'#eef3f6',NV,1.4,r=4); a.text(30,24,'CUPS',19,NV,RIG); a.poly([(18,48),(42,48),(38,92),(22,92)],None or '#2b74b4'); a.poly([(26,98),(34,98),(34,108),(40,108),(30,122),(20,108),(26,108)],'#d8342a'); a.text(30,131,'PULL DOWN',8,NV); D(t,'disp_tube',a,(.2425,-.050,.690),.034,.080,n=(1,0,0),depth=.02,cosmin=.2,rough=.35,wear=.1,name='label_cups'); al=np.maximum(al,t.layers.get('label_cups',0)*.97)
    t.lay(pd,(.10,.13,.15),.02); al[pd]=.30; t.H+=pd*(t.noise(30,2,11)-.5)*3e-4
    t.save(t.out,'WaterCooler_Glass',masks=t.MK); save_opacity(t,t.out,'WaterCooler_Glass',np.clip(al,0,1)); print('glass done'); sys.exit()
# ======================================================================= 1 base
metals(t,galv=((.56,.58,.59),.40,.10,(.44,.46,.48)),steel_brushed=((.60,.60,.59),.28,.05,None),badge=((.62,.62,.62),.24,.04,None))
sw=M('steel_white'); t.paint(sw,hexc('#dfe3e2'),.30,peel=4.5e-5,var=.03); t.paint(M('coil_black'),hexc('#17181a'),.42,peel=9e-5,var=.12)
plastics(t,dict(plastic_grey=('#8b97a0',.40,0),plastic_dark=('#33393f',.42,0),plastic_white=('#e6e6df',.30,2e-5),alcove_plastic=('#47525b',.44,0),black=('#080808',.9),rubber=('#1b1a19',.8,6e-5),tap_red=('#c62a22',.26,2e-5),tap_red_dark=('#7d1712',.3,2e-5),tap_blue=('#1f68b5',.26,2e-5),cap_blue=('#1d5fa8',.32),water_solid=('#bfe0ee',.03,0),water_dirty=('#6f7f80',.05,0),
    led_off=('#1c2422',.14,0),led_red=('#5a0d0a',.12,0),led_green=('#0c3a16',.12,0),paper=('#f0ede2',.86,0),tape=('#d8c796',.30,0),sticker=('#2c8a55',.34,0),paper_cup=('#f1efe8',.60,2e-5),label=('#efece2',.42),plug_black=('#141415',.35,3e-5),cord_grey=('#6d7072',.5,4e-5)))
pg=M('plastic_grey','plastic_dark','alcove_plastic'); abs_grain(t,pg,6e-5,520); brush(t,M('steel_brushed'),0,1.); brush(t,M('galv'),0,.4); screws(t,'side_scr',.0028,.0005,'cross'); screws(t,'splash_scr',.0020,.0004,'cross'); screws(t,'back_scr',.0022,.0005,'slot'); q,i_=t.cells(70,7); gv=M('galv'); t.C*=(1+gv*(i_-.5)*.34)[:,None]
yellowing(t,M('plastic_white','steel_white'),.30,(.58,.50,.34))
# ======================================================================= 2 art
if setn=='body':
    a=img(105,148,'#f4f1e6',14); a.rect(4,4,97,140,None,'#b3211c',1); a.text(52.5,17,'HOUSE RULES',13,'#b3211c'); [a.text(10,33+i*12.5,q,8.2,'#1c1c20',MED,'lm') for i,q in enumerate(('1. Empty it? Change it.','2. Bottles are 19 kg.','    Lift with a friend.','3. No soup in the','    drip tray. AGAIN.'))]; a.text(10,100,'who puts SOUP in it??',11,'#1b2f7a',PEN,'lm'); a.text(18,113,'Greg.',13,'#b01818',PEN,'lm'); a.text(40,127,'it was ONE time  - G',11,'#1f6b3a',PEN,'lm'); [a.line([(rg.uniform(44,96),rg.uniform(108,117)) for _ in range(5)],'#1b2f7a',.4)]
    D(t,'door_notice',a,(-.045,F-.0176,.440),.105,.148,up=(.026,0,1),rough=.84,name='notice'); tp=M('tape'); t.lay(tp*ss(.45,.7,t.noise(90,3,20)),t.C*.8,.45,name='tape_age')
    a=img(60,60,'#2c8a55',18); a.circ(30,30,27.5,None,'#f3f1ea',1); a.text(30,24,'SIP',17,'#f3f1ea',f2('Bungee')); a.text(30,40,'SIP',17,'#f3f1ea',f2('Bungee')); a.text(30,51,'8 cups a day',5,'#f3f1ea'); D(t,'door_sticker',a,(.090,F-.0174,.500),.060,.060,rough=.34,wear=.13,name='sticker')
    a=img(200,60,ppm=8); outline(a,100,24,'FJORDLY',34,NV,RIG,NV,.1); a.text(100,50,'WATER SERVICE',10,NV); D(t,'door_skin',a,(.0,F-.017,.215),.150,rough=.30,height=3e-5,wear=.15,name='logo'); a=img(100,60,ppm=12); a.poly([(2,58),(28,22),(40,38),(58,6),(78,36),(86,28),(98,58)],'#2b74b4'); a.poly([(58,6),(49,22),(56,20),(62,26),(68,21)],'#fff'); D(t,'door_skin',a,(0,F-.017,.285),.080,rough=.30,height=3e-5,wear=.15,name='logo')
    D(t,'back_rating',plate_art(90,58,'FJORDLY WATER SERVICE',(('MODEL','FW-19 HOT & COLD'),('SERIAL','FW19-04-118820'),('INPUT','230 V~ 50 Hz 620 W'),('CHARGE','R134a  32 g'),('TANK','HOT 1.5 L  COLD 3 L')),bg='#efece2'),(.060,B+.0016,.372),.090,.058,n=BK,rough=.42,wear=.07,name='labels'); D(t,'back_warn',warnlabel('HOT TANK 92 C',('Drain before moving.','Keep upright.'),80,36,kind='hot'),(-.050,B+.0016,.372),.080,.036,n=BK,rough=.4,wear=.09,name='labels')
    a=img(110,60,'#efece2',14); a.rect(0,0,110,12,NV); a.text(55,6.4,'SANITISED ON',7.5,'#fff'); [a.text(8,20+i*10,q,8.6,'#1b2f7a',PEN,'lm') for i,q in enumerate(('14 / 2     Moe','20 / 5     Moe','9 / 9       Lena','- - -'))]; D(t,'cab_shell',a,(-.155,.015,.800),.075,n=(-1,0,0),rough=.5,height=1e-4,wear=.14,rot=1,name='labels')
    a=img(80,50,ppm=14); a.rect(1,1,78,48,'#f0c419','#111',1.2,r=3); a.warn(19,26,13,kind='hot'); a.text(53,17,'HOT WATER',9,'#111'); a.text(53,31,'side panel',7,'#111',MED); D(t,'cab_shell',a,(.155,.110,.560),.055,n=(1,0,0),rough=.4,height=1e-4,wear=.17,name='labels')
    paperfibre(t,M('paper'))
else:
    a=img(190,30,(0,0,0,0),18); [a.text(25+i*25,24-.0,q,4.4,'#dfe5e8') for i,q in enumerate(('HOT','COLD','EMPTY'))]; [a.text(25+i*25,8.6,q,4.0,'#8fa0aa',MED) for i,q in enumerate(('READY','READY','CHANGE'))]; D(t,'ind_panel',a,(0,F-.0026,.890),.190,.030,rough=.4,height=2e-5,wear=.07,name='panel_print'); a=img(90,20,ppm=22); fit(a,45,10.2,'FJORDLY  FW-19',11,NV,RIG,80,'mm'); D(t,'ind_logo',a,(.042,F-.0036,.890),.090,.020,rough=.4,metal=.3,height=-1.2e-4,wear=.06,name='badge_engraving')
    t.Em[M('led_red')]=(1.,.07,.03); t.Em[M('led_green')]=(.05,1.,.18); yb=F+.147
    for x,q,s,c in((-.052,'HOT','92 C','#c62a22'),(.052,'COLD','6 C','#1f68b5')): a=img(50,30,ppm=20); a.text(25,9,q,11,c); a.text(25,22,s,7.5,'#23282c',MED); D(t,'splash_plate',a,(x,F+.146,.732),.044,rough=.35,height=2e-5,wear=.10,name='panel_print')
    a=img(150,24,ppm=18); a.text(75,12,'CAUTION  HOT WATER: PUSH RED TAB, THEN PRESS',6.2,'#23282c'); D(t,'splash_plate',a,(0,F+.146,.8325),.160,rough=.35,wear=.08,name='panel_print')
    # paper cups: wave print and seam
    a=img(180,70,(0,0,0,0),14); 
    for k,(c,h) in enumerate((('#bcdcef',34),('#5aa3d6',44),('#1f5f9e',54))): a.poly([(0,70)]+[(x,h+5*math.sin(x/180*2*math.pi*3+k*1.1)+2*math.sin(x/180*2*math.pi*5+k)) for x in range(0,181,3)]+[(180,70)],c)
    [a.circ(x,y,r,None,'#5aa3d6',.7) for x,y,r in((20,22,3),(27,14,1.8),(84,24,2.4),(90,15,3.4),(150,20,2.6),(143,12,1.6))]
    for rx,z in(('cup_filling$',.6788),('stack_cup_00',.488)): wrap(t,rx,a.im,z+.004,z+.074,rot=.2,rough=.5,name='cup_print')
    fc=Pt('floor_cup$'); p=pids(t,'floor_cup$')
    if p: 
        th=math.radians(81.3); ph=math.radians(52); ax=np.array([S_(th)*S_(ph),-S_(th)*C_(ph),C_(th)],f32); u=np.cross(ax,(0,0,1.)); u/=np.linalg.norm(u); v=np.cross(ax,u); o=np.array([-.105,F-.115,.0236],f32); d=t.P-o; hh=d@ax; A_=np.arctan2(d@v,d@u)/(2*np.pi)+.5; outw=((d-hh[:,None]*ax)*t.N).sum(1)>0; im=np.asarray(a.im,f32)/255; H_,W_=im.shape[:2]; i=np.flatnonzero(fc&outw&(hh>.004)&(hh<.074)); px_=im[np.clip(((1-(hh[i]-.004)/.070)*H_).astype(int),0,H_-1),np.clip((A_[i]*W_).astype(int),0,W_-1)]; al=np.zeros(t.n,f32); al[i]=px_[:,3]; c=np.zeros((t.n,3),f32); c[i]=srgb2lin(px_[:,:3]); t.lay(al,c,.5,name='cup_print'); t.lay(fc*ss(.45,.65,t.noise(50,4,21))*.5,(.42,.36,.28),.8,name='floor_dirt'); fold=np.abs(t.warp(30,.02,2,22).noise(26,2,23)-.5); t.lay(fc*(1-ss(.004,.02,fold))*.5,(.62,.60,.56),.8,add_h=-3e-4,name='creases')
    cu=M('paper_cup'); t.lay(cu*ss(.55,.75,t.noise(24,3,24))*.12,(.62,.55,.42),.7,name='cup_stain'); ws=Pt('(cup_filling_water|water_drop)'); t.Em+=0
# ======================================================================= 3 wear
n=t.noise(20,5,50); low=1-ss(.06,.24,Z)
enamel_wear(t,sw,.42,bias=.12*low,primer=(.33,.32,.30),metal_c=(.40,.38,.35),craze=0); enamel_wear(t,M('coil_black'),.42,primer=(.10,.055,.03),metal_c=(.20,.14,.10),craze=0); wear_plastic(t,M('plastic_grey','plastic_dark','plastic_white','alcove_plastic','tap_red','tap_blue','rubber','cord_grey','plug_black'),.40,.38); wear_metal(t,M('galv','zinc','screw','steel','steel_brushed','nickel','copper','badge'),.4,.35,.83); rusty(t,M('galv','zinc','screw','steel'),.60,.8); t.lay(M('copper')*ss(.45,.72,t.noise(40,4,58)+t.crev*.3)*.6,(.10,.12,.07),.6,.5,name='tarnish')
# ======================================================================= 4 use: limescale, splashes, scuffs
LS=(.78,.76,.70); HG=(.17,.125,.075)
if setn=='body':
    bleed(t,'side_scr','cab_shell',.06,.006,.8); bleed(t,'back_scr','back_panel',.05,.006,.8,seed=30); bleed(t,'door_hinges','(cab_shell|door_skin)',.06,.006,.6,seed=60)
    for k,(u,l) in enumerate(((-.09,.20),(-.02,.30),(.055,.24),(.105,.14))): drip(t,'(door_skin|cab_shell)',0,u,.012,.652,l,(.50,.44,.34),.55,20+k,300,.6,'limescale_runs',FR)
    for k,(u,l) in enumerate(((.03,.12),(-.06,.09))): drip(t,'door_skin',0,u,.010,.575,l,(.20,.13,.07),.5,26+k,300,.5,'grime_runs',FR)
    for sg in(-1,1):
        for k,(u,l) in enumerate(((-.08,.30),(.04,.18),(.12,.26))): drip(t,'cab_shell',1,u,.016,.915,l,(.30,.26,.20),.5,40+k+5*sg,260,.5,'dirt_runs',(sg,0,0))
        vt=Pt('cab_shell')*(np.sign(X)==sg)*np.exp(-((Y-.035)/.05)**2)*np.exp(-((Z-.165)/.07)**2)*(np.abs(X)>.15); t.lay(vt*ss(.3,.65,n)*.5,(.10,.085,.07),.75,name='vent_grime')
    ds=Pt('door_skin'); hz=np.exp(-(X/.075)**2)*np.exp(-((Z-.585)/.03)**2); t.lay(ds*hz*ss(.3,.62,n)*.6,HG,.42,name='hand_grease'); prints(t,'door_skin',[((rg.uniform(-.1,.1),F-.017,rg.uniform(.50,.60)),FR) for _ in range(12)],3,.7); scuffs(t,Pt('(cab_base_band|door_skin|cab_shell)')*(Z<.19),.85,(.035,.033,.033)); kk=np.exp(-((X-.02)/.07)**2-((Z-.075)/.05)**2); t.lay(Pt('(cab_base_band|door_skin|cab_shell)')*kk*ss(.48,.62,t.noise(60,4,62,sq=(.3,1,1)))*.75,(.03,.028,.028),.6,name='shoe_scuffs')
    fo=Pt('(cab_base_band|cab_shell|feet)')*(1-ss(.03,.085,Z+(n-.5)*.06)); t.rust(fo*sw*ss(.50,.64,t.noise(40,4,63))*.85,.08); t.lay(fo*ss(.4,.65,n)*.55,(.22,.18,.13),.9,name='mop_line')
    tp=Pt('cab_top')*(t.N[:,2]>.7); q,i2=t.cells(80,64); t.lay(tp*(np.abs(q-.26)<.035)*(i2>.6)*.5,LS,.7,add_h=3e-5,name='water_spots'); lint=ss(.42,.64,t.noise(30,5,65)+.25*t.crev)*M('coil_black','galv'); t.lay(lint*.6,(.34,.31,.27),.96,add_h=1.5e-4,name='lint')
else:
    al_=Pt('(alcove$|splash_plate|tray_|hot_|cold_)'); wt=ss(.76,.66,Z+(n-.5)*.05); t.lay(Pt('alcove$')*wt*ss(.46,.74,t.noise(40,4,60))*.38,LS,.75,add_h=5e-5,name='limescale'); sp=Pt('splash_plate'); q,i2=t.cells(170,61); t.lay(sp*(np.abs(q-.22)<.045)*(i2>.5)*.6,LS,.6,.2,add_h=3e-5,name='water_spots')
    for k,(u,l) in enumerate(((-.052,.05),(.052,.06),(.02,.04))): drip(t,'splash_plate',0,u,.010,.785,l,LS,.65,30+k,420,.6,'limescale_runs',FR)
    t.lay(Pt('(tray_box|tray_lip|tray_grille)')*ss(.52,.78,t.noise(50,4,62)+t.crev*.3)*.42,LS,.8,.1,add_h=8e-5,name='limescale'); t.lay(Pt('(hot|cold)_nozzle')*(1-ss(.752,.768,Z+(n-.5)*.012))*.85,LS,.85,add_h=1.2e-4,name='limescale'); tw=Pt('tray_water'); t.lay(tw*ss(.5,.7,n)*.5,(.22,.17,.08),.05,name='scum'); q,i2=t.cells(140,63); t.lay(tw*(1-ss(.10,.2,q))*(i2>.75),(.55,.30,.08),.3,add_h=3e-4,name='soup_bits')
    t.lay(M('tap_red','tap_blue')*ss(.45,.72,t.noise(60,4,64)+t.crev*.35)*.4,HG,.4,name='hand_grease'); prints(t,'(ind_panel|disp_cap|disp_collar)',[((rg.uniform(-.09,.09),F-.003,.89),FR) for _ in range(5)],4,.7,.008); t.lay(M('plastic_white')*ss(.5,.75,t.crev+.4*(n-.3))*.55,(.35,.29,.19),.7,name='grime_film')
keep=M('paper_cup','water_solid','water_dirty','paper','sticker','led_red','led_green','label'); finish(t,keep,.60,.30 if setn=='body' else .06,.09 if setn=='body' else 0.,gcol=(.050,.044,.034),dcol=(.36,.34,.30))
