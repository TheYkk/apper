import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=31); t.rescale(1.0); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
s28,c28=.46947,.88295; YN=Y*c28-(Z-.36)*s28; ZN=Y*s28+(Z-.36)*c28                   # native pod frame
PF=(0,-c28,s28); PB=(0,c28,-s28); PU=(0,s28,c28); pp=lambda x,y,z:(x,y*c28+z*s28,.36-y*s28+z*c28)
TEAL='#156b73'; INK='#1d2124'; W='#e4e1d5'
bases(t,dict(paint_light=('#cfd1cc',.36),liner=('#8d9899',.55),bottle=('#b9c9cc',.34),accent=('#cf5a0d',.40)))
def frost(m,lo,hi,seed=0,amt=1.,f=26):
    n=t.noise(f,5,70+seed); c1,_=t.cells(230,71+seed); k=ss(lo,hi,n)*(.62+.38*(1-ss(.2,.8,c1)))*np.clip(np.asarray(m,f32),0,1)*amt
    t.lay(k,(.74,.82,.86),.82,0,add_h=9e-5,name='frost'); t.H+=k*(t.noise(900,2,72+seed)-.5)*7e-5; return k
if setn=='glass':
    t.base(M('glass'),(.10,.17,.19),.07); g=t.noise(9,4,1); fine=t.noise(60,4,2); c1,cid=t.cells(120,3); fern=1-np.abs(t.warp(20,.05,3,5).noise(34,5,4)*2-1)
    edge=np.maximum.reduce([1-ss(0,.22,ZN-.86),1-ss(0,.16,1.86-ZN),1-ss(0,.12,-.045-YN),1-ss(.0,.07,np.abs(ZN-1.372))*1.0-.35])
    w=np.hypot((X+.03+.05*np.sin(ZN*20))/.20,(ZN-1.60)/.13)+(t.noise(14,3,6)-.5)*.5; wipe=1-ss(.85,1.1,w)              # someone rubbed the frost off to look at the face
    f=ss(.42,1.05,edge*.95+(g-.5)*1.0+(fine-.5)*.35+(fern-.5)*.30); f*=1-.85*wipe; f=np.clip(f,0,1)
    run=t.warp(8,.02,2,9).noise(85,3,10,sq=(1,.10,.10)); streak=ss(.60,.72,run)*ss(.5,.9,g+.25)*(1-wipe)*.35
    ring=ss(.80,.95,w)*(1-ss(1.05,1.25,w))*.30*ss(.35,.6,fine); al=np.clip(.05+.86*f+streak*.4+ring,0,.93)
    t.lay(np.clip(f+streak+ring,0,1),(.72,.81,.86),.72); t.H+=f*(t.noise(420,3,11)-.5)*1.6e-4+f*(1-ss(.1,.6,c1))*8e-5
    a=Art(760,1000,5); a.line([(60,110),(60,60),(110,60)],W,2.2); a.line([(700,110),(700,60),(650,60)],W,2.2); a.line([(60,890),(60,940),(110,940)],W,2.2); a.line([(700,890),(700,940),(650,940)],W,2.2)
    [a.line([(60,160+i*24),(74 if i%5 else 86,160+i*24)],W,1.3) for i in range(29)]; a.text(380,925,'DO NOT OPEN BELOW 4 C',26,W); a.text(690,870,'04',62,W,STEN,'rm')
    k=amask(t,a.im,pp(0,-.236,1.36),PF,PU,.76,1.0,m=M('glass')*(t.N@np.array(PF,f32)>.4),depth=.03,wear=.30); t.lay(k,hexc(W),.5); al=np.maximum(al,k*.95)
    s=t.scratches(300,1,5,.86); t.lay(s*.6,(.6,.66,.68),.5,add_h=-1.5e-5,name='scratches'); al=np.maximum(al,s*.34); d=t.up*.16*t.noise(18,4,12); al=np.maximum(al,d); t.smudges(1,.06)
    t.layers['frost']=f; os.makedirs(out,exist_ok=True); finish(t,out,'CryoPod_Glass'); save_opacity(t,al,out,'CryoPod_Glass'); print('done %.1f'%(time.time()-t0)); sys.exit()
# weave, quilting and tread relief
fa=M('fabric'); q=np.minimum(np.abs(((X+ZN)/.052)%1-.5),np.abs(((X-ZN)/.052)%1-.5)); gq=(1-ss(0,.10,q))*fa*(t.N@np.array(PF,f32)>.3); t.H-=gq*9e-4; t.lay(gq*.55,(.035,.042,.044),.95); st=(1-ss(.035,.05,q))*(np.abs(((ZN)/.006)%1-.5)<.3)*fa; t.lay(st*(t.N@np.array(PF,f32)>.5)*.22,(.30,.29,.27),.9,add_h=1.5e-4)
t.H+=fa*(np.sin(X*6.283/.0022)*np.sin(ZN*6.283/.0022))*5e-5; stp=M('strap'); t.base(stp,hexc('#22272a'),.82,grain=4e-5); t.H+=stp*np.sin((X+ZN)*6.283/.004)*9e-5; t.lay(stp*(np.abs(np.sin((X-ZN)*6.283/.030))>.93)*.6,hexc('#cf5a0d'),.8)
li=M('liner'); gl=(1-ss(.0,.055,np.abs((ZN/.075)%1-.5)))*li; t.H-=gl*8e-4; t.lay(gl*.6,(.03,.035,.036),.9); hol=t.cells(70,8)[0]; t.lay(li*(1-ss(.10,.13,hol))*(1-gl)*.0,(.02,.02,.02))
tr=M('tread'); t.base(tr,(.33,.34,.35),.40,1,var=.12,hue=(.25,.24,.23)); u=((X+Y)/.030)%2; v=((X-Y)/.030)%2; loz=np.where((u<1)^(v<1),(1-ss(.5,.8,np.hypot((u%1-.5)*1.15,(v%1-.5)*3.6)*2)),(1-ss(.5,.8,np.hypot((u%1-.5)*3.6,(v%1-.5)*1.15)*2)))*tr*(t.N[:,2]>.7); t.H+=loz*9e-4; t.lay(loz*.55,(.60,.61,.61),.26,1)
t.base(M('gauge_face'),(.78,.77,.72),.3)
if setn=='pod':
    lid=Pt('lid_lower|lid_upper'); sp=Pt('lid_spine'); tub=Pt('tub$')
    a=Art(900,860,5); zz=lambda z:860-z*1000; xx=lambda x:450+x*1000
    for s in(-1,1): a.line([(xx(s*.145),zz(.05)),(xx(s*.145),zz(.80))],'#fff',2); a.line([(xx(s*.145),zz(.62)),(xx(s*.30),zz(.62)),(xx(s*.35),zz(.57)),(xx(s*.35),zz(.22)),(xx(s*.26),zz(.10)),(xx(s*.145),zz(.10))],'#fff',2); a.line([(xx(s*.35),zz(.40)),(xx(s*.45),zz(.40))],'#fff',2); [a.rect(xx(s*.265)-28,zz(.215)+i*12,56,5,'#fff',r=2.4) for i in range(5)]; [a.circ(xx(s*.325),zz(z),4,'#fff') for z in(.59,.25)]
    engrave(t,a.im,pp(0,-.25,.43),PF,PU,.90,.86,m=lid,depth=.10,cut=7e-4)
    a=Art(900,860,6); a.rect(xx(-.365),zz(.775),215,34,TEAL); a.rect(xx(.150),zz(.775),215,34,TEAL); a.text(xx(-.258),zz(.758),'CRYO UNIT',27,W); a.text(xx(.258),zz(.758),BRAND,27,W); a.text(xx(-.255),zz(.592),'04',84,INK,STEN); a.text(xx(-.29),zz(.683),'BAY C',22,INK); a.text(xx(.265),zz(.620),'-196',50,TEAL); a.text(xx(.265),zz(.576),'DEG C  LN2',19,INK); a.text(xx(.262),zz(.683),'STASIS',22,INK)
    t.decal(a.im,pp(0,-.25,.43),PF,PU,.90,.86,m=lid,depth=.10,rough=.42,wear=.35)
    t.decal(warnlabel(120,60,'CAUTION',['Cryogen under pressure','Wear gloves. Vent before','opening the lid.'],'!'),pp(.262,-.25,.150),PF,PU,.125,m=lid,rough=.34,height=1e-4,wear=.24,depth=.08)
    a=Art(220,740,6); rim(a,8,8,204,724,lw=1.8,c=14); a.line([(8,330),(212,330)],'#fff',1.6); engrave(t,a.im,pp(0,-.268,.43),PF,PU,.22,.74,m=sp,cut=5e-4,depth=.03)
    a=Art(220,740,8); a.text(110,368,'EMERGENCY RELEASE',16,W); a.text(110,498,'PULL AND TURN 90',12,W,MED); a.text(110,702,'EXHAUST',13,W); a.text(56,430,'LOCK',11,W); a.text(166,430,'OPEN',11,'#ff8a2b'); t.decal(a.im,pp(0,-.268,.43),PF,PU,.22,.74,m=sp,rough=.45,wear=.25,depth=.03)
    a=Art(112,112,14,'#e0a80c'); [a.poly([(56,56),(56+80*math.cos(i*math.pi/6),56+80*math.sin(i*math.pi/6)),(56+80*math.cos((i+.5)*math.pi/6),56+80*math.sin((i+.5)*math.pi/6))],'#15181a') for i in range(12)]; a.circ(56,56,42,'#e0a80c'); t.decal(a.im,pp(0,-.284,.40),PF,PU,.112,m=Pt('release$'),rough=.42,depth=.02)
    a=Art(420,170,8); a.text(210,55,'04',80,INK,STEN); a.line([(20,120),(400,120)],TEAL,8); t.decal(a.im,pp(0,-.236,1.985),PF,PU,.32,.13,m=lid,rough=.42,wear=.35,depth=.05)
    # vitals screen
    a=scr(264,154,12); a.rect(0,0,264,16,'#0a2a31'); a.text(6,8.5,'SUBJECT 04  /  STASIS',10,CY,BOLD,'lm'); a.text(258,8.5,'STABLE',10,GR,BOLD,'rm'); 
    for i,(nm,v,c) in enumerate((('HEART','3 bpm',GR),('CORE','-196.2 C',CY),('EEG','delta',OR))): y=22+i*30; wave(a,6,y,150,24,50+i,c,1.0,(3,9,14) if i else (1,2,40),True); a.text(166,y+7,nm,8,'#7fb6bd',MED,'lm'); a.text(166,y+18,v,11,c,MONO,'lm')
    box(a,6,114,150,34,'ELAPSED',s=6.5); a.text(80,136,'41 y 118 d 06:22',13,'#eaffff',MONO); box(a,162,114,96,34,'REVIVE',s=6.5); a.text(210,136,'LOCKED',13,RE)
    t.decal(a.im,pp(0,-.2775,.660),PF,PU,.264,.154,m=Pt('lid_disp$'),depth=.012)
    a=Art(300,16,12); [a.text(150+(i-3)*34,2.5,s,4.6,W) for i,s in enumerate(('VITAL','TEMP','GAS','LID','LOG','ALM','ACK'))]; t.decal(a.im,pp(0,-.284,.5845),PF,PU,.30,.016,m=Pt('lid_disp_fr'),rough=.4,depth=.01)
    # tub flanks
    for s in(-1,1):
        n=(s,0,0); a=Art(2000,300,4); [a.line([(x_,40),(x_,260)],'#fff',2) for x_ in(330,520,980,1160,1500)]; a.line([(330,150),(520,150)],'#fff',2); a.line([(980,110),(1160,110)],'#fff',2)
        uv=np.array(PU); t_=(s,0,0); engrave(t,a.im,pp(s*.45,.17,1.0),t_,(0,-c28*s,s28*s) if 0 else (0,-c28,s28),2.0,.30,m=tub,depth=.05,cut=6e-4)
        a=Art(1200,200,5); a.text(600,60,BRAND+'  CRYOGENICS',64,INK); a.rect(150,110,900,16,TEAL); a.text(600,155,'HV-CP 472   LIFT ONLY AT THE CRADLE',26,INK,MED)
        t.decal(a.im,pp(s*.45,.19,1.20),t_,(0,-c28,s28),.80,.133,m=tub,depth=.05,rough=.44,wear=.33)
    bp=tub; a=Art(800,500,4); rim(a,20,20,760,460,lw=2,c=30); a.line([(20,250),(780,250)],'#fff',1.8); engrave(t,a.im,pp(0,.30,1.0),PB,PU,.80,.50,m=tub,depth=.03,cut=6e-4)
    fr_=Pt('rim_frame'); a=Art(980,2200,2); [a.text(490+s*470,2200-z*1000,str(i+1),13,W) for s in(-1,1) for i,z in enumerate((.36,.92,1.48))]; t.decal(a.im,pp(0,-.026,1.05),PF,PU,.98,2.2,m=fr_,rough=.45,depth=.01)
    a=Art(90,16,20,'#cf4d0c'); a.text(45,8,'REMOVE BEFORE USE',7,W); t.decal(a.im,pp(.125,.110,1.415),PF,PU,.05,m=Pt('strap_clips'),depth=.02)
    bt=Pt('buckle_btn'); a=Art(36,36,20); a.text(18,18,'PRESS',9,W); t.decal(a.im,pp(0,.107,1.15),PF,PU,.036,m=bt,depth=.01)
    glow(t,M('strip_cyan'),hexc('#7fe6f2'),1.,.3); glow(t,M('strip_white'),(.85,.95,1.),1.,.3); glow(t,M('lamp_green'),hexc(GR),.7,.2)
else:
    b=Pt('base_body'); a=Art(1160,180,6); [a.line([(x_,10),(x_,170)],'#fff',2) for x_ in(120,300,860,1040)]; engrave(t,a.im,(0,-.42,.15),FRONT,UP,1.16,.18,m=b,cut=6e-4,depth=.02)
    a=Art(1160,180,8); a.text(215,75,'04',56,INK,STEN); a.text(950,75,'BAY C',36,INK,STEN); t.decal(a.im,(0,-.42,.15),FRONT,UP,1.16,.18,m=b,rough=.45,wear=.33,depth=.02)
    a=Art(520,70,8); a.text(110,35,'SERVICE KIT',22,W,BOLD); a.text(410,35,'O2  /  THAW',22,W,BOLD); t.decal(a.im,(0,-.432,.10),FRONT,UP,.52,.07,m=Pt('drawer$'),rough=.45,wear=.28)
    for s in(-1,1):
        a=Art(1200,180,6); [a.line([(x_,10),(x_,170)],'#fff',2) for x_ in(160,360,840,1060)]; engrave(t,a.im,(s*.68,.35,.15),(s,0,0),UP,1.2,.18,m=b,cut=6e-4,depth=.02)
        a=Art(1200,180,6); a.text(260,80,'AIR IN',30,INK); a.text(950,80,'KEEP DRY',30,INK); t.decal(a.im,(s*.68,.35,.15),(s,0,0),UP,1.2,.18,m=b,rough=.45,wear=.33,depth=.02)
        ck=Pt('cradle$'); a=Art(500,300,6); a.warn(380,110,46,kind='!'); a.text(270,150,'45 kN',40,W); a.text(270,195,'LIFT POINT',24,W); t.decal(a.im,(s*.434,.15,.36),(s,0,0),UP,.42,.25,m=ck,rough=.45,wear=.33,depth=.03)
        q=Pt('spine_side'); a=Art(500,900,4); a.line([(60,700),(440,700)],'#fff',2); a.line([(150,300),(440,300)],'#fff',2); [a.rect(200+i*28,360,12,120,'#fff',r=5) for i in range(7)]; engrave(t,a.im,(s*.227,.80,.75),(s,0,0),UP,.5,.9,m=q,cut=7e-4)
        t.decal(warnlabel(120,60,'DANGER',['Cold burn hazard','Surfaces reach -196 C','Do not touch pipes'],'!',bar='#b3170f'),(s*.227,.80,.56),(s,0,0),UP,.17,m=q,rough=.34,height=1e-4,wear=.25)
        a=Art(130,400,8); a.rect(0,40,130,46,TEAL); a.text(65,63,'LN2',36,W); a.text(65,160,'150 bar',20,INK); a.warn(65,230,26,kind='!'); a.text(65,300,'UN 1977',18,INK,MONO); t.decal(a.im,pp(s*.571,.195,.43),(s,0,0),PU,.10,.31,m=Pt('bottles'),rough=.36,wear=.3,depth=.03)
    dw=Pt('dewar$'); a=Art(300,300,8); a.rect(0,20,300,56,TEAL); a.text(150,48,'LIQUID N2',42,W); a.text(150,130,'DEWAR 7',40,INK,STEN); a.warn(80,215,40,kind='!'); a.text(200,200,'-196 C',32,INK); a.text(200,245,'36 L',28,INK,MED); t.decal(a.im,(-.62,.80,.455),LEFT,UP,.17,m=dw,rough=.36,wear=.3,depth=.08); t.decal(a.im,(-.50,.68,.455),FRONT,UP,.17,m=dw,rough=.36,wear=.3,depth=.08)
    a=Art(56,56,24,'#e6e2d2'); [a.line([(28+20*math.cos(v),28+20*math.sin(v)),(28+(25 if i%5 else 26)*math.cos(v),28+(25 if i%5 else 26)*math.sin(v))],'#141414',.7) for i,v in enumerate(np.linspace(2.4,7.0,26))]; a.line([(28,28),(43,18)],'#c01810',1.4); a.circ(28,28,3,'#141414'); a.text(28,42,'bar',7,'#141414'); t.decal(a.im,(-.5,.739,.782),FRONT,UP,.055,m=Pt('dewar_dial'),rough=.25,depth=.01)
    bp=Pt('back_plate'); t.decal(plate(200,110,BRAND+' CRYO POD',[('MODEL','HV-CP 472'),('SERIAL','472-00104-C'),('SUPPLY','270 V DC  3.1 kW'),('MASS','640 kg')]),pp(0,.314,1.60),PB,PU,.20,.11,m=bp,rough=.42,metal=.6,height=2e-4)
    a=Art(560,500,5); a.text(280,60,'UMBILICAL PORT',34,W); a.line([(30,95),(530,95)],W,2); a.text(80,140,'A',34,W); a.text(480,140,'B',34,W); t.decal(a.im,pp(0,.314,1.70),PB,PU,.56,.50,m=bp,rough=.45,wear=.3)
    Q=lambda u,v,w:(.612+u*.9703+(v*.61566-w*.78801)*.24192,-.2-u*.24192+(v*.61566-w*.78801)*.9703,1.09+v*.78801+w*.61566); QN=np.array(Q(0,0,1))-np.array(Q(0,0,0)); QU=np.array(Q(0,1,0))-np.array(Q(0,0,0))
    a=scr(264,146,12); a.rect(0,0,264,16,'#0a2a31'); a.text(6,8.5,'POD 04 CONTROL',10,CY,BOLD,'lm'); a.text(258,8.5,'LINK OK',10,GR,BOLD,'rm'); box(a,6,22,84,118,'',s=6)
    a.circ(48,40,8,'#0b3b46',CY,1); a.poly([(36,51),(60,51),(64,86),(58,86),(57,132),(50,132),(48,96),(46,132),(39,132),(38,86),(32,86)],'#0b3b46'); a.line([(36,51),(60,51),(64,86),(58,86),(57,132),(50,132),(48,96),(46,132),(39,132),(38,86),(32,86),(36,51)],CY,1); a.circ(52,62,3,RE); [a.line([(8,y),(88,y)],'#1b5560',.5) for y in range(28,140,10)]
    for i,s in enumerate(('COOL','HOLD','THAW')): a.rect(96,22+i*28,50,24,'#0d4650' if i==1 else '#06181d',CY,.9,3); a.text(121,34.5+i*28,s,11,'#fff' if i==1 else CY)
    a.rect(96,108,50,32,'#4a1210',RE,1,3); a.text(121,124.5,'ABORT',12,'#fff'); box(a,152,22,106,60,'CHAMBER',s=7); wave(a,156,38,98,40,77,CY,1,(1,3,8),True); table(a,154,94,102,[('O2','0.4 %'),('N2','99.6 %',GR),('SEAL','OK',GR),('LN2','71 %',OR)],9,CY,1.35); t.decal(a.im,Q(0,.016,.0095),QN,QU,.264,.146,m=Pt('panel_scr'),depth=.008)
    a=Art(300,30,10); a.text(20,6,BRAND,8,W,anchor='lm'); t.decal(a.im,Q(0,.094,.014),QN,QU,.29,.022,m=Pt('panel_case'),rough=.4,depth=.01)
    pb=M('btn_lit'); 
    for i,c in enumerate((GR,CY,CY,OR,RE)): glow(t,pb&(np.linalg.norm(t.P-np.array(Q((i-2)*.038,-.081,.016),f32),axis=1)<.016),hexc(c),.5,.3)
    cg=Pt('corner_guards'); a=((X*np.sign(X)*.8+Y*.6+Z)*1000/26)%2; t.lay(cg*(a<1),(.012,.013,.015),.45); glow(t,M('strip_cyan'),hexc(CY),.9,.3)
    a=Art(700,120,6); a.text(350,60,'STAND CLEAR',84,'#e0a80c',STEN); t.decal(a.im,(0,-.27,.2432),TOP,(0,1,0),.62,m=Pt('base_deck'),rough=.55,metal=0,wear=.47,cosmin=.7)
print('base+decals %.1f'%(time.time()-t0),flush=True)
bias=(1-ss(.05,.35,Z))*.09 if setn=='base' else 0
wear(t,.46 if setn=='base' else .40,rust=.22,bias=bias,streak=.28,sc=.35,paints=PAINTS+('bottle',))
lit=M('screen','strip.*','lamp.*','btn_lit','gauge_face')
if setn=='pod': handgrease(t,[(pp(s*.18,-.29,.40),.10) for s in(-1,1)]+[(pp(0,-.28,.40),.07),(pp(0,-.28,.57),.10)],1-lit,.35)
else: t.oil([((.49,.70,.27),.07,.03),((.49,.645,.40),.03,.08)],1,.7)
dirt(t,np.maximum(lit*.92,.5*M('fabric','liner')),.66,.36 if setn=='pod' else .52,low=.10 if setn=='base' else 0)
# frost settles where the cryogen runs
if setn=='pod':
    gz=np.minimum(np.abs(ZN-.84),np.abs(ZN-1.88)); frost(Pt('hoop|lid_rail|seal|rim_frame')*(.25+.75*np.clip(t.crev*1.4,0,1)),.46,.74,1,.55,60); frost(Pt('lid_(lower|upper)')*(1-ss(0,.10,gz)),.44,.70,2,.85); frost(Pt('nozzles|wall_ports|tub_liner')*1.,.44,.66,3,.85); frost(Pt('pad_|bed|arm|head|harness|belt|strap')*(.35+.65*t.crev),.52,.76,4,.55,55); frost(Pt('lid_vents|lid_spine')*(1-ss(.05,.22,ZN-.05)),.48,.70,5,.9)
else:
    frost(Pt('bottle_(valves|lines|wheels)|dewar_(neck|pipe|pipe2)|pump_pipe'),.36,.58,1,.95); frost(Pt('dewar$')*ss(.50,.72,Z),.42,.62,2,.95); frost(Pt('bottles')*ss(.36,.62,ZN),.42,.64,3,.95); frost(Pt('base_deck')*np.maximum(t.near((-.6,.62,.25),.22),t.near((0,-.1,.25),.30)*.8),.40,.62,4,.85); frost(Pt('back_hoses|back_cuffs')*ss(.9,1.6,Z),.46,.66,5,.7)
screen(t,M('screen'),.14,k=.9)
if setn=='pod':      # light spill of the wall strips on everything inside
    ins=Pt('tub_liner|pad_|bed|arm_|head_w|harness|belt|strap_clips|buckle|mask|iv_|nozzles|wall_ports')*(np.abs(X)<.38); d=np.minimum(np.hypot(X-.364,YN-.046),np.hypot(X+.364,YN-.046)); t.Em+=t.C*np.array([.45,.85,1.],f32)*(ins*(.10+.55*np.exp(-d/.10))*(.35+.65*t.ao))[:,None]*.55
finish(t,out,'CryoPod_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
