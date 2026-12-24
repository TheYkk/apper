import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common')); sys.path.insert(0,os.path.expanduser('~/kit'))
from streettex import *
from propkit import save_opacity
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=83,size={'glass':1.1,'ad':.80,'ground':.85,'frame':1.0}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; F=(0,-1,0); BK=(0,1,0); UP=(0,0,1); K='#141414'; mean1=lambda a:a/a.mean(0,keepdims=True); MK='--masks' in sys.argv
F2=lambda n:f'../fonts2/{n}'; G0=.120; YB,YF=.480,-.360; GRA=hexc('#2b3338'); TEAL=hexc('#0d6a70'); TE='#0d6a70'; OR='#f08a2c'; NM='BusStop_'+setn.capitalize()
def metals():
    for n,c,r,v in(('zinc',(.55,.53,.49),.34,.14),('stainless',(.60,.60,.59),.24,.08),('anchor',(.34,.33,.31),.42,.15),('aluminium',(.56,.57,.58),.36,.07)):
        m=M(n)
        if m.any(): t.base(m,c,r,1,var=v,part_var=.08,grain=1.5e-5)
    al=M('aluminium')
    if al.any(): br=t.noise(900,2,31,sq=(.03,.03,1)); t.R+=al*(br-.5)*.14; t.lay(al*ss(.52,.70,t.noise(24,4,32)+t.crev*.25)*.45,(.34,.34,.33),.70,.4,name='oxide')
    z_=M('zinc'); t.rust(ss(.50,.68,t.noise(30,5,45)+t.crev*.30+(t.rnd-.5)*.16)*z_*.88,.07); an=M('anchor'); t.rust(ss(.40,.60,t.noise(28,5,18)+t.crev*.25)*an*.92,.09,h=1.5e-4); t.edgewear(z_|an|M('stainless')|al,amt=.55)
def gum(L,m,z=None):
    for x,y,s_,c in L: nn=t.noise(100,3,int(abs(x)*1000)+9); t.lay(m*(t.up>.5)*(1-ss(.82,1,np.hypot(X-x,Y-y)/s_+(nn-.5)*.5))*.95,hexc(c)*.8,.75,0,add_h=1.2e-3,name='chewing_gum')
def droppings(L,m,up=.3):
    for x,y,s_,sd in L: nn=t.noise(80,4,sd); d=np.hypot(X-x,Y-y)+(nn-.5)*s_*1.2; t.lay(m*(1-ss(.70,1.,d/s_))*(t.N[:,2]>up)*.94,np.array((.64,.63,.58),f32)*(.70+.45*nn)[:,None],.75,0,add_h=3.5e-4,name='droppings')
if setn=='glass':
    g=M('glass'); po=M('polycarb'); fl=np.maximum(np.abs(t.N[:,1])*pt('pane_b'),np.abs(t.N[:,0])*pt('pane_s'))>.7; s_=np.where(pt('pane_s'),Y,X)
    t.base(g,(.035,.060,.052),.05,0,var=.02,grain=0); al=np.where(g,.075,0.).astype(f32); al=np.where(g&~fl,.85,al); t.C[g&~fl]=np.array((.05,.20,.15),f32)
    def put(im,c,n,w,op=1.,**k):
        global al; o=t.layers.pop('decals',None); t.decal(im,c,n,UP,w,m=f(g),**{**dict(rough=.4,depth=.02),**k}); a=t.layers.get('decals',np.zeros(t.n,f32)); al=np.maximum(al,a*op); t.layers['decals']=np.maximum(a,o) if o is not None else a
    # safety band: rows of dots, brand mark in each bay
    for x0,n_,w in((-1.0,F,.90),(0,F,.90),(1.0,F,.90)):
        a=Art(900,90,3); [a.circ(15+30*i+(j%2)*15,15+26*j,7.5-1.6*j,'#e9efec') for i in range(30) for j in range(3)]; put(a.im,(x0,YB-.005,1.02),n_,w,.80,rough=.6)
        a=Art(240,60,6); a.circ(30,30,22,None,'#e9efec',4); a.line([(16,34),(26,24),(34,32),(44,22)],'#e9efec',4); a.text(60,30,'MERIDIAN TRANSIT',24,'#e9efec',anchor='lm'); put(a.im,(x0+.22,YB-.005,.47),n_,.28,.8,rough=.6)
    a=Art(760,90,3); [a.circ(15+30*i+(j%2)*15,15+26*j,7.5-1.6*j,'#e9efec') for i in range(25) for j in range(3)]; put(a.im,(-1.505,.060,1.02),(-1,0,0),.76,.80,rough=.6)
    # stickers, posters taped to the inside, marker and scratched tags
    a=Art(210,297,5,'#f0ece0'); a.rect(8,8,194,90,TE); a.text(105,38,'SERVICE',38,'#fff'); a.text(105,72,'NOTICE',30,'#ffd27a'); a.text(105,122,'Route 14 diverted',19,K); a.text(105,146,'via Mill Lane until 9 Jan',14,K,MED); [a.line([(18,170+i*11),(192-(i%3)*22,170+i*11)],'#77736a',2) for i in range(8)]; a.text(105,276,'meridian transit 555-0100',11,TE); put(torn(a.im,4,.02),(-1.0,YB-.005,1.62),F,.210,1.,rough=.8,height=1.5e-4)
    for (x,z) in((-1.10,1.768),(-.90,1.768),(-1.10,1.472),(-.90,1.472)): put(Art(40,14,8,'#cdbb8a').im.rotate(40 if x<-1 else -40,expand=True),(x,YB-.005,z),F,.045,.75,rough=.4)
    for im_,c,n_,w,rt in(((lambda q:(q.circ(25,25,24,'#17181a'),q.circ(25,25,21,OR),q.text(25,18,'MIND',12,K),q.text(25,32,'THE GULLS',7.5,K),q.im)[-1])(Art(50,50,16)),(1.20,YB-.005,1.56),F,.075,8),((lambda q:(q.rect(0,0,74,34,'#c8371f',r=2),q.text(37,17,'NIGHT BUS',13,'#fff'),q.im)[-1])(Art(74,34,16)),(.86,YB-.005,1.44),F,.10,-7),((lambda q:(q.rect(0,0,60,60,'#8fd6c9',r=3),q.text(30,22,'TINY',16,K),q.text(30,40,'WHALES',12,K),q.im)[-1])(Art(60,60,14)),(-1.505,.26,1.35),(-1,0,0),.07,10)): put(im_.rotate(rt,expand=True,resample=Image.BICUBIC),c,n_,w,1.,rough=.35,height=1.2e-4,wear=.24)
    a=Art(300,110,6); a.text(150,55,'ORKA',84,'#dfe3e6',MARK); put(a.im.rotate(6,expand=True,resample=Image.BICUBIC),(1.0,YB+.005,1.72),BK,.46,.92,rough=.35); a=Art(200,80,6); a.text(100,40,'nine*',60,'#14161a',MARK); put(a.im,(-1.505,.03,1.72),(-1,0,0),.26,.9,rough=.3)
    a=Art(260,120,8); a.text(130,40,'KILO + SAM',36,'#cfd6d2',F2('ReenieBeanie')); a.text(130,86,'4 EVER',42,'#cfd6d2',F2('ReenieBeanie')); put(a.im,(.33,YB-.005,.72),F,.24,.42,rough=.7,wear=.2)
    # one pane took a stone: radial and ring cracks from the impact
    x0,z0=1.300,.640; u,v=X-x0,Z-z0; q=np.hypot(u,v)+1e-6; n1=t.noise(9,3,41); an=np.arctan2(v,u)+(n1-.5)*.9; nr=17; ph=(an*nr/(2*np.pi)+.13)%1; rad=np.abs(ph-.5)*2*np.pi/nr*q; idx=np.floor(an*nr/(2*np.pi)+.13); L=.16+.30*((np.sin(idx*12.9898)*43758.5453)%1); rc=(1-ss(.0005,.0016,rad))*(q<L)
    kr=q*(1+.10*np.abs(ph-.5)); rg=np.zeros(t.n,f32)
    for r_ in(.018,.034,.058,.090,.135): rg=np.maximum(rg,(1-ss(.0005,.0014,np.abs(kr-r_)))*(((np.sin(idx*78.233+r_*900)*43758.5453)%1)>.35))
    ck=np.maximum(np.maximum(rc,rg),1-ss(.006,.011,q))*pt('pane_b2')*fl; t.lay(ck,(.74,.82,.79),.30,0,add_h=-2e-4,name='cracks'); al=np.maximum(al,ck*.88); hz=pt('pane_b2')*fl*np.exp(-(q/.05)**2)*.30; al=np.maximum(al,hz); t.lay(hz*.8,(.65,.72,.69),.5)
    # etched scratches, wiped haze, rain runs, splash from the road, dust along the lower rail
    sc=t.scratches(520,3,7,.80,.018)*g*fl; t.lay(sc*.8,(.60,.65,.63),.5,name='scratches'); al=np.maximum(al,sc*.30)
    ha=ss(.42,.75,t.warp(5,.15,3,42).noise(9,4,43,sq=(1,1,.7))); wp=.5+.5*np.sin((s_*3+Z*2+t.noise(3,3,44)*3)*9); d1=ha*(.35+.65*wp)*.16*g*fl; low=1-ss(.33,.62,Z+(t.noise(9,4,45)-.5)*.22); d2=low*ss(.36,.62,t.noise(120,3,46)*.6+t.noise(16,4,47)*.4)*.72*g*fl; run=t.warp(12,.01,2,48).noise(100,3,49,sq=(1,1,.025)); d3=ss(.56,.72,run+(t.noise(6,3,50)-.5)*.4)*.24*g*fl; sp,si=t.cells(170,51); d4=(sp<.12+.14*si)*(si>.55)*(1-ss(.5,1.3,Z))*.65*g*fl; ed=np.zeros(t.n,f32)
    for i in range(3): c=(-1.0,0,1.0)[i]; ed=np.maximum(ed,pt(f'pane_b{i}')*ss(.415,.455,np.abs(X-c)+(t.noise(30,3,52)-.5)*.03))
    D=np.maximum.reduce([d1,d2,d3,d4,ed*.45*fl]); t.lay(np.clip(D*1.7,0,1)*(1-.7*(al>.5)),(.33,.30,.245),.85,name='glass_dirt'); al=np.maximum(al,D)
    # hand and forehead smears where people lean
    for x,z,w_,sd in((-.92,1.42,.11,60),(.30,1.38,.09,61),(-.20,1.33,.07,62)): m=g*fl*(1-ss(.5,1,np.hypot(X-x,(Z-z)*.8)/w_+(t.noise(14,4,sd)-.5)*.9))*ss(.35,.6,t.noise(70,3,sd+5,sq=(.3,1,1))); al=np.maximum(al,m*.20); t.lay(m*.5,(.45,.44,.41),.45,name='smears')
    # opal polycarbonate roof: twin walls, yellowing, silt and leaf mush in the low places, algae at the gutter
    t.base(po,(.56,.59,.55),.34,0,var=.05,grain=2e-5); ap=np.full(t.n,.60,f32); w_=np.abs(((X*1000/10.5)%1)-.5); t.H+=po*(ss(.42,.5,w_))*2.0e-4; t.lay(po*ss(.44,.5,w_)*.35,(.38,.41,.39),.4); ap+=po*ss(.44,.5,w_)*.15; t.lay(po*ss(.40,.72,t.noise(3,4,53))*.5,(.50,.47,.33),.45,name='yellowing')
    top=t.N[:,2]>0; sl=po*top*ss(.40,.68,t.noise(8,5,54)+.30*ss(.25,.62,Y)); t.lay(sl*.75,(.16,.135,.095),.9,add_h=1e-4,name='roof_silt'); ap=np.maximum(ap,sl*.93); xe=np.min(np.stack([np.abs(X-c) for c in(-1.66,-.83,0,.83,1.66)]),0); ag=po*ss(.52,.70,t.noise(16,4,55)+.35*ss(.05,.02,xe)+.25*ss(.35,.64,Y)); nf=t.noise(260,2,56); t.lay(ag*.85,np.stack([.06+.05*nf,.085+.07*nf,.025+.02*nf],1),.9,add_h=2e-4,name='algae'); ap=np.maximum(ap,ag*.95)
    ls,li=t.cells(24,57); lm=po*top*(ls<.16+.1*li)*(li>.55); t.lay(lm*.9,np.stack([.10+.12*li,.055+.04*li,.02+0*li],1),.75,add_h=5e-4,name='leaf_mush'); ap=np.maximum(ap,lm*.96)
    droppings([(-.4,.05,.030,300),(.55,-.3,.024,301),(1.25,.25,.035,302),(.1,.42,.022,303),(-.62,-.55,.018,304)],f(po)); ap=np.maximum(ap,t.layers.get('droppings',0)*.97); al=np.where(po,ap,al)
    t.save(out,NM,masks=MK); save_opacity(t,out,NM,np.clip(al,0,1)); print('glass done',flush=True); sys.exit()
def framepaint(seed,z=True):
    fp=M('frame_paint','cast_paint'); t.paint(f(fp),GRA,.38,var=.10,part_var=.04); t.lay(fp*ss(.40,.74,t.noise(3,3,8)+.18*t.up)*.45,hexc('#66727a'),.55,name='sun_fade'); t.H+=fp*((t.noise(420,2,10)-.5)*5e-5+(t.noise(14,3,11)-.5)*2.5e-4); low=1-ss(.13,.45,Z)
    t.enamel(f(fp),(hexc('#8b9490'),hexc('#7b2f1c')),.50,bias=low*.06,flat=.38,thick=1.3e-4,rust=.8,seed=seed); t.rust(ss(.50,.66,t.noise(24,5,17)+low*.22+t.crev*.16-.05)*fp*low*.9,.10,h=1.5e-4); return fp
if setn=='ad':
    metals(); fp=framepaint(0); fa=M('fascia'); ac=M('accent'); t.paint(f(fa),TEAL,.32,var=.06); t.lay(fa*ss(.40,.74,t.noise(3,4,12)+.2*t.up)*.45,hexc('#5b9c9c'),.5,name='sun_fade'); t.paint(f(ac),hexc(OR),.34); lw=M('letter_white'); t.base(lw,hexc('#ece9dd'),.36,0,var=.05); bp=M('black_poly'); t.base(bp,(.022,.022,.023),.5,0,var=.12,grain=9e-5,grain_f=520); t.base(M('rubber'),(.022,.021,.020),.8,0,grain=8e-5)
    zz=None; fz=float(np.median(Z[pt('fascia$')])); a=Art(1100,120,4); a.circ(60,60,40,None,'#f2efe4',7); a.line([(34,68),(52,48),(68,64),(88,44)],'#f2efe4',7); a.text(118,42,'MERIDIAN TRANSIT',44,'#f2efe4',anchor='lm'); a.text(118,86,'STOP 4 3 8    TOWARDS OLD FERRY QUAY',25,'#ffd27a',MED,'lm')
    [a.rect(740+i*118,26,104,68,c_,r=10) for i,c_ in enumerate((OR,'#f2efe4','#2f3f86'))]; [a.text(792+i*118,60,q,46,c_) for i,(q,c_) in enumerate((('14',K),('27',TE),('N3','#fff')))]; t.decal(a.im,(.72,-.8685,fz+.008),F,UP,1.42,m=f(fa),rough=.33,height=6e-5,wear=.12,depth=.01)
    a=Art(400,56,6); a.text(200,28,'HARBOUR ROAD   STOP 438',34,'#f2efe4'); t.decal(a.im,(0,-.832,fz),BK,UP,1.0,m=f(fa),rough=.33,wear=.2,depth=.01)
    # ---- light box posters: a film poster inside, a travel poster outside, glowing from behind
    po=M('poster'); bz,by,W_,H_=1.270,.060,.648,1.428
    def tubes(): return .62+.20*np.exp(-((Y-by+.17)/.08)**2)+.20*np.exp(-((Y-by-.17)/.08)**2)+.10*(t.noise(3,2,60)-.5)
    g_=lambda stops,h,w:(lambda A:Image.fromarray(np.ascontiguousarray(np.broadcast_to(A[:,None],(h,w,3)))).convert('RGBA'))(np.stack([np.interp(np.linspace(0,1,h),[s[0] for s in stops],[int(s[1][i:i+2],16) for s in stops]) for i in(1,3,5)],-1).astype(np.uint8))
    a=Art(650,1430,2.4); a.im=g_([(0,'#f6b24a'),(.30,'#ee6f45'),(.52,'#b23a5a'),(.70,'#3a2a5c'),(1,'#141a36')],a.im.height,a.im.width); a.d=ImageDraw.Draw(a.im); a.circ(325,560,190,'#ffe2a0'); r_=np.random.default_rng(2)
    for lay_,(y0,c_) in enumerate(((760,'#7a2f58'),(850,'#4a2456'),(950,'#241a3e'))): a.poly([(0,1430)]+[(x,y0+60*math.sin(x*.011+lay_*2)+34*math.sin(x*.031+lay_)+r_.uniform(-7,7)) for x in range(0,660,12)]+[(650,1430)],c_)
    a.poly([(300,985),(300,640),(312,612),(338,612),(350,640),(350,985)],'#141128'); a.rect(288,596,74,20,'#141128'); a.rect(300,552,50,46,'#ffe9b8'); a.poly([(290,552),(325,518),(360,552)],'#141128'); a.poly([(350,566),(650,470),(650,640),(350,588)],(255,233,184,90)); a.poly([(296,566),(0,500),(0,620),(296,588)],(255,233,184,70))
    a.text(325,120,'THE LAST',96,'#141a36',F2('Limelight')); a.text(325,232,'KEEPER',112,'#141a36',F2('Limelight')); a.text(325,1130,'A LIGHT THAT NEVER SLEEPS',36,'#ffe2a0'); a.text(325,1210,'IN CINEMAS 15 JANUARY',46,'#fff'); [a.line([(110,1280+i*18),(540,1280+i*18)],'#8a86ae',3) for i in range(3)]; a.text(325,1376,'ORBIT PICTURES',28,'#ffe2a0')
    b=Art(650,1430,2.4); b.im=g_([(0,'#8fd6d9'),(.45,'#d8efe2'),(.46,'#1f7f96'),(.75,'#0f4c68'),(1,'#0b2c44')],b.im.height,b.im.width); b.d=ImageDraw.Draw(b.im); b.poly([(0,660),(120,470),(210,560),(330,380),(470,590),(560,500),(650,660)],'#5b8f86'); b.poly([(330,380),(290,438),(330,452),(368,436)],'#f4f7f0'); b.poly([(120,470),(96,508),(122,518),(146,496)],'#f4f7f0'); b.rect(0,640,650,20,'#3f6f5c')
    b.poly([(130,820),(520,820),(480,900),(175,900)],'#d8432c'); b.rect(200,740,230,82,'#f6f2e4',r=8); [b.rect(218+i*42,760,28,26,'#1b4d63',r=4) for i in range(5)]; b.rect(330,680,50,62,'#f08a2c'); b.rect(330,694,50,12,'#17181a'); [b.line([(x_,930+k*34+6*math.sin(x_)),(x_+70,930+k*34)],'#7cc3cc',5) for k in range(5) for x_ in range(20+30*(k%2),600,130)]
    b.text(325,120,'ISLAND',130,'#0b2c44',F2('Shrikhand')); b.text(325,235,'IN AN HOUR',72,'#d8432c',F2('Shrikhand')); b.text(325,1190,'OLD FERRY LINE',72,'#ffd27a'); b.text(325,1262,'from pier 9, every 40 minutes',34,'#fff',MED); b.rect(190,1310,270,62,OR,r=30); b.text(325,1342,'RETURN 6.50',38,K)
    t.base(po,(.8,.8,.78),.12,0,var=.0,grain=0); xb=1.500; t.decal(a.im,(xb-.054,by,bz),(-1,0,0),UP,W_,H_,m=f(pt('adbox_poster_in')),depth=.02,rough=.12); t.decal(b.im,(xb+.054,by,bz),(1,0,0),UP,W_,H_,m=f(pt('adbox_poster_out')),depth=.02,rough=.12)
    fs_=po*(np.abs(t.N[:,0])>.7); wr=t.warp(4,.12,3,61).noise(5,3,62,sq=(1,1,.4)); t.H+=po*(wr-.5)*2.2e-3; t.lay(fs_*ss(.45,.8,t.noise(3,4,63))*.16,(.6,.66,.72),.14,name='poster_fade'); dm=fs_*ss(.09,.0,Z-(bz-H_/2)+(t.noise(10,4,64)-.5)*.10); t.lay(dm*.55,(.16,.11,.06),.3,name='damp'); t.Em+=t.C*(fs_*tubes()*.62*(1-.5*dm))[:,None]; t.lay(fs_*t.scratches(480,65,6,.815,.02)*.55,(.72,.74,.74),.45,name='scratches')
    v=Art(260,90,6); v.text(130,45,'zebo',70,'#f2f2ee',MARK); t.decal(v.im.rotate(9,expand=True,resample=Image.BICUBIC),(xb-.054,.18,.80),(-1,0,0),UP,.24,m=f(pt('adbox_poster_in')),depth=.02,rough=.3,opacity=.92)
    # ---- timetable: route map, departures, small print
    a=Art(562,702,5,'#f4f2ea'); a.rect(0,0,562,64,TE); a.text(18,34,'14   27   N3',40,'#fff',anchor='lm'); a.text(544,34,'HARBOUR ROAD',28,'#ffd27a',anchor='rm')
    a.rect(18,80,526,270,'#e4eee9',r=6); a.poly([(18,230),(120,210),(250,262),(380,240),(544,290),(544,350),(18,350)],'#b9dbe2'); 
    [a.line([(x_,84),(x_+30,346)],'#d3ddd6',2) for x_ in range(40,540,38)]; [a.line([(20,y_),(542,y_-14)],'#d3ddd6',2) for y_ in range(110,240,28)]
    R14=[(40,300),(110,250),(180,250),(240,200),(330,200),(390,150),(520,120)]; R27=[(60,100),(130,140),(240,200),(300,270),(420,280),(520,310)]; RN=[(200,90),(240,200),(260,320)]
    for P_,c_ in((R14,OR),(R27,TE),(RN,'#2f3f86')): a.line(P_,c_,8); [a.circ(x_,y_,6.5,'#fff',c_,3) for x_,y_ in P_]
    a.circ(240,200,14,'#fff',K,4); a.text(262,182,'YOU ARE HERE',15,K,anchor='lm'); [a.text(x_,y_,q,11,'#333',MED,'lm') for x_,y_,q in((50,316,'Old Ferry Quay'),(118,236,'Mill Lane'),(340,214,'Market Hall'),(398,138,'Hospital'),(440,104,'North Station'),(70,88,'Lido'),(428,266,'Dockyard'),(268,334,'Night Garage'))]
    for c in range(3):
        x_=18+c*180; a.rect(x_,366,166,24,(OR,TE,'#2f3f86')[c]); a.text(x_+83,378,('14 OLD FERRY','27 NORTH STN','N3 NIGHT')[c],15,('#141414','#fff','#fff')[c]); rr=np.random.default_rng(c)
        for h in range(16 if c<2 else 6): y_=402+h*14.2; a.rect(x_,y_-6,166,13,'#e9e6da' if h%2 else '#f4f2ea'); a.text(x_+14,y_,'%02d'%((6+h)%24 if c<2 else h),11,K,MONO); [a.text(x_+44+34*k,y_,'%02d'%((7+k*15+int(rr.integers(0,5)))%60),10.5,'#333',MONO) for k in range(4 if c<2 else 2)]
    a.text(18,650,'Times are a guide. Please signal the driver. Valid from 2 September.',12,'#444',MED,'lm'); a.text(18,672,'Lost property and travel help 555-0100',12,'#444',MED,'lm'); barcode(a,440,642,100,34,3)
    ts=M('timetable'); t.base(ts,(.80,.79,.74),.16,0,var=.02,grain=0); t.decal(a.im,(.02,YB-.0485,1.470),F,UP,.562,m=f(ts),depth=.008,rough=.16); a=Art(640,52,5); a.text(320,26,'TIMES AND MAP',32,'#f2efe4'); t.decal(a.im,(.02,YB-.062,1.902),F,UP,.62,m=f(pt('time_header')),depth=.01,wear=.15)
    a=Art(202,292,8,'#f4f2ea'); a.rect(0,0,202,40,TE); a.text(101,20,'NEXT AT THIS STOP',17,'#fff'); [ (a.rect(8,50+i*46,40,34,c_,r=4),a.text(28,67+i*46,q,22,'#fff' if i else K),a.text(56,60+i*46,d_,12,K,anchor='lm'),a.text(56,76+i*46,'every %d min'%n_,10.5,'#444',MED,'lm')) for i,(q,c_,d_,n_) in enumerate((('14',OR,'Old Ferry Quay',12),('27',TE,'North Station',15),('N3','#2f3f86','Night Garage',30)))]; a.text(101,206,'STOP 438',26,K); barcode(a,30,226,142,40,5); t2=M('timetable2'); t.base(t2,(.80,.79,.74),.2,0,grain=0); t.decal(a.im,(-1.835,-.6095,1.480),F,UP,.202,m=f(t2),depth=.006,rough=.18)
    tt=ts|t2; t.lay(tt*ss(.50,.75,t.noise(5,4,66))*.35,(.62,.55,.36),.3,name='sun_fade'); t.lay(ts*np.maximum(ss(.12,.0,Z-1.119+(t.noise(14,4,67)-.5)*.13),ss(.57,.63,t.noise(6,4,68))*.5)*.6,(.30,.24,.15),.3,name='damp'); t.lay(tt*t.scratches(520,69,6,.82,.02)*.5,(.66,.67,.66),.5)
    # ---- amber LED display, both faces, pixel dots
    sc_=M('led_screen'); zf_=float(np.median(Z[sc_])); im=Image.new('L',(190,46),0); d=ImageDraw.Draw(im); fo=font(F2('PressStart2P'),8)
    for i,(q,n_) in enumerate((('14 FERRY QUAY','2 min'),('27 NORTH STN','9 min'),('14 FERRY QUAY','DELAYED'),('N3 GARAGE','01:15'))): d.text((3,2+i*11),q,fill=255,font=fo); d.text((187,2+i*11),n_,fill=255,font=fo,anchor='ra')
    L_=np.asarray(im).astype(f32)/255; t.base(sc_,(.010,.010,.011),.14,0,grain=0); i=np.flatnonzero(sc_&(np.abs(t.N[:,1])>.7)); u=(X[i]+.80)*np.where(t.N[i,1]<0,1,-1); v=Z[i]-zf_; p=.0029; cu=np.floor(u/p); cv=np.floor(-v/p); px=(cu+95).astype(int); py=(cv+23).astype(int); ok=(px>=0)&(px<190)&(py>=0)&(py<46); lit=np.zeros(len(i),f32); lit[ok]=L_[py[ok],px[ok]]>.45; dd=np.hypot(u/p-cu-.5,-v/p-cv-.5); led=1-ss(.30,.48,dd); lit*=((np.sin(cu*12.9+cv*78.2)*43758.5)%1)>.025
    t.C[i]=np.array((.010,.010,.011),f32)+np.array((.045,.034,.020),f32)*(led*ok)[:,None]; t.Em[i]=np.array((1.,.42,.035),f32)[None]*(lit*(.22+1.25*led))[:,None]
    a=Art(200,26,10); a.text(100,13,'LUMARC  LIVE',17,'#b9bcbd'); t.decal(a.im,(-.58,YF-.0475,zf_-.083),F,UP,.11,m=f(bp),depth=.006,opacity=.8)
    # ---- stop flag: bus pictogram both sides, route tiles
    fg=M('flag'); ft=M('flag_tile'); xf=-2.040; a=Art(330,420,5,TE); a.rect(10,10,310,400,None,'#f2efe4',5,r=20); a.rect(70,58,190,150,'#f2efe4',r=22); a.rect(86,78,158,66,TE,r=8); a.rect(160,78,10,66,'#f2efe4'); a.circ(108,180,12,TE); a.circ(222,180,12,TE); a.rect(88,206,30,24,'#f2efe4',r=5); a.rect(212,206,30,24,'#f2efe4',r=5); a.rect(54,96,12,44,'#f2efe4',r=5); a.rect(264,96,12,44,'#f2efe4',r=5); a.text(165,278,'BUS',74,'#f2efe4'); a.text(165,338,'Harbour Road',36,'#ffd27a'); a.text(165,378,'STOP 438',26,'#f2efe4',MED)
    for s_,n_ in((-1,F),(1,BK)):
        t.decal(a.im,(xf,-.560+s_*.0025,2.690),n_,UP,.330,m=f(fg),depth=.003,rough=.30,height=6e-5,wear=.10)
        for zt,L2 in((2.425,(('14',OR,K),('27','#f2efe4',TE))),(2.305,(('N3','#2f3f86','#fff'),('ON REQUEST','#f2efe4',K)))): b=Art(300,106,5); [(b.rect(4+148*k,4,144,98,c_,r=6),fit(b,76+148*k,55,q,62,k2,BOLD,130,'mm')) for k,(q,c_,k2) in enumerate(L2)]; t.decal(b.im,(-2.025,-.560+s_*.0025,zt),n_,UP,.300,m=f(ft),depth=.003,rough=.30,height=6e-5,wear=.10)
    for m,c_ in((fg,TEAL),(ft,(.70,.68,.62))): i=m&(t.layers.get('decals',np.zeros(t.n))<.02); t.C[i]=np.asarray(c_,f32) if m is fg else (.5,.5,.5); t.R[i]=.4
    hx,hid=t.cells(420,30); t.lay((fg|ft)*.10,t.C*(.6+.8*hid)[:,None])
    a=Art(60,60,14); a.circ(30,30,29,'#17181a'); a.circ(30,30,26,'#f2c21a'); a.text(30,22,'HONK',13,K); a.text(30,38,'IF LATE',10,K); t.decal(a.im.rotate(-9,resample=Image.BICUBIC),(-2.135,-.5625,2.475),F,UP,.052,m=f(fg),depth=.004,rough=.35,height=1.3e-4,wear=.24)
    for x_,z_ in((-1.99,2.56),(-2.10,2.79)): dq=np.hypot(X-x_,Z-z_)+(t.noise(200,2,31)-.5)*.003; t.lay(fg*(1-ss(.0045,.0060,dq))*.97,(.02,.018,.016),.8,add_h=-1.5e-3,name='pellet_holes'); t.lay(fg*(ss(.0055,.007,dq)*(1-ss(.0110,.0135,dq)))*.9,(.50,.49,.47),.35,1,add_h=5e-4); t.rust(fg*ss(.0095,.012,dq)*(1-ss(.013,.019,dq))*.8,.05)
    t.lap('art')
    scr=f(po|tt|sc_); pn=f(fa|ac|lw|fg|ft); t.enamel(f(fa|lw),(hexc('#8b9490'),),.46,bias=0,flat=.38,thick=1.1e-4,rust=.35,seed=40,iron=(.55,.55,.55)); t.lay((fg|ft)*t.edge*.7,(.62,.62,.61),.3,1,name='edge_polish'); t.lay(t.scratches(430,1,6,.825,.02)*(pn+fp+bp).clip(0,1)*.5,t.C*1.4+.04,.55,add_h=-3e-5,name='scratches')
    al_=M('aluminium'); t.streaks(np.clip(pn+fp+al_+bp,0,1),(.034,.031,.025),.55,95,.028,.50,.70); t.streaks(f(fa),(.60,.62,.58),.16,120,.03,.6,.78,.8,seed=8,name='mineral_streaks'); t.bleed([(-1.835-.03,-.594,z_) for z_ in(2.83,2.53,2.355)]+[(x_,-.855,fz+.07) for x_ in(-1.5,-.7,.2,.9,1.4)],.007,.10,.7,seed=2,m=pn,blob=.010)
    t.lay((fp|fa|bp)*ss(.4,.9,t.up)*ss(.30,.6,t.noise(14,5,46))*.6,(.10,.088,.066),.92,add_h=5e-5,name='top_soot'); t.smudges(1-scr,.12); t.grime(1-.75*scr,.75,color=(.030,.026,.020)); t.dust(1-.85*scr,.32)
elif setn=='ground':
    metals(); mo=M('mortar'); pv=M('paver'); gr=M('granite'); ta=M('tactile'); cp=framepaint(60)
    # pavers: washed concrete, each stone its own tone, lichen, wear
    cc=t.tri('cracked_concrete_diff',.9,.13); cd=t.tri('cracked_concrete_disp',.9,.13)[:,0]; tone=(.70+.55*t.rnd)[:,None]; t.base(pv,(.215,.210,.195),.86,0,var=.12,grain=2.6e-4,grain_f=420); t.C[pv]=(t.C*mean1(cc)**.55*tone)[pv]; t.H+=pv*((cd-.5)*5e-4); d,ci=t.cells(230,5); ag=ss(.40,.28,d)*(ci>.40)*pv; t.lay(ag*.55,np.stack([.13+.24*ci,.125+.22*ci,.115+.18*ci],1),.7,add_h=1.6e-4,name='aggregate')
    rp=pv&(t.rnd>.93); t.lay(rp*.6,(.10,.10,.10),.8,name='replaced_paver')
    G=t.tri('gravel_concrete_03_diff',.5,.2); t.base(gr,(.30,.295,.285),.70,0,var=.12,part_var=.10,grain=2e-4,grain_f=300); d,ci=t.cells(330,6); d2,c2=t.cells(520,7); t.lay(gr*(ci>.62)*.75,(.10,.098,.098),.6,name='granite_flecks'); t.lay(gr*(c2>.75)*.6,(.55,.53,.50),.55); t.H+=gr*(t.noise(40,4,8)-.5)*1.4e-3
    # blister paving in warning yellow
    t.base(ta,hexc('#c79a22'),.80,0,var=.14,part_var=.10,grain=2.6e-4,grain_f=420); u=((X+1.95)%.30)-.15; v=((Y+.800)%.30)-.15; p=.054; du=u-np.clip(np.round(u/p),-2,2)*p; dv=v-np.clip(np.round(v/p),-2,2)*p; dd=np.hypot(du,dv); bl=ta*(t.up>.6)*(1-ss(.0100,.0165,dd)); t.H+=bl*4.8e-3; t.lay(bl*ss(.35,.60,t.noise(24,4,9)+.10)*.75,(.33,.30,.23),.72,name='blister_wear'); t.lay(ta*(t.up>.6)*ss(.017,.021,dd)*(1-ss(.021,.030,dd))*.45,(.10,.075,.035),.9,name='blister_dirt'); t.lay(ta*ss(.58,.66,t.warp(40,.02,2,10).noise(20,4,11))*.8,(.30,.28,.24),.85,add_h=-3e-4,name='tile_wear')
    t.base(mo,(.17,.155,.125),.95,0,var=.25,grain=9e-4,grain_f=160)
    st=f(pv|gr|ta); topf=st*(t.up>.6)
    a=Art(970,130,3); a.text(485,65,'BUS  ONLY  438',92,'#e9e4d0',STEN); t.decal(a.im,(.55,-.800,.060),(0,-1,0),UP,.0001,m=st) if 0 else None
    # chips on edges, cracks through some stones, oil and coffee, gum, footfall polish by the bench, rust from bolts
    ce=t.edge*ss(.52,.66,t.noise(34,4,12)); t.lay(st*ce*.8,(.30,.285,.255),.9,add_h=-1.2e-3,name='edge_chips'); w=t.warp(9,.10,3,13); cl=np.abs(w.noise(5,3,14)-.5); t.lay((1-ss(.0020,.0050,cl))*st*ss(.52,.58,t.noise(3,2,15))*.92,(.030,.026,.020),.95,add_h=-1.4e-3,name='cracks')
    for x,y,s_,c,sd in((.95,.34,.085,(.055,.030,.016),1),(-.10,-.25,.06,(.05,.028,.016),2),(-1.05,-.62,.05,(.035,.030,.026),3),(1.62,-.45,.07,(.03,.026,.022),4),(.35,.15,.045,(.06,.034,.02),5)): nn=t.noise(20,4,70+sd); t.lay(topf*(1-ss(.70,1,np.hypot(X-x,Y-y)/s_+(nn-.5)*1.0))*.70,c,.42,name='stains')
    r_=np.random.default_rng(6); gum([(float(x),float(y),float(s_),c) for x,y,s_,c in zip(r_.uniform(-1.8,1.8,26),r_.choice([1,1,1,0],26)*r_.uniform(-.75,.0,26)+.02,r_.uniform(.009,.014,26),r_.choice(['#6d6762','#8a8580','#5a5450','#b08d92','#4a4643'],26))],st)
    for x in(-1.5,-.5,.5,1.5): t.lay(topf*(1-ss(.08,.16,np.hypot(X-x,(Y-YB)*.9)+(t.noise(18,4,16)-.5)*.10))*.62,(.17,.075,.028),.86,name='rust_bleed')
    for x in(-1.5,1.5): t.lay(topf*(1-ss(.08,.16,np.hypot(X-x,Y-YF)+(t.noise(18,4,16)-.5)*.10))*.62,(.17,.075,.028),.86,name='rust_bleed')
    nf=t.noise(260,3,24); ms=ss(.54,.68,nf*.55+t.crev*.45+.35*ss(.25,.70,Y)*t.noise(9,4,25)+.10)*np.clip(st*(.35+.65*t.crev)+mo,0,1)*ss(.40,.56,t.noise(5,4,26)+.12); t.lay(ms*.9,np.stack([.050+.07*nf,.068+.095*nf,.016+.018*nf],1),.95,0,add_h=9e-4,name='moss'); wd=t.warp(20,.05,2,27).noise(55,3,28); lc,li=t.cells(34,29); t.lay(topf*(lc<.20+.18*li)*(li>.72)*ss(.35,.55,wd)*.6,np.stack([.36+.1*nf,.37+.1*nf,.29+.08*nf],1),.9,add_h=2e-4,name='lichen'); t.lay(topf*ss(.45,.70,t.noise(6,5,30))*.38,(.10,.088,.068),.88,name='foot_grime'); t.lay(gr*(t.N[:,1]<-.5)*ss(.35,.60,t.noise(60,3,33,sq=(.06,1,1)))*.6,(.030,.028,.026),.6,name='tyre_scuffs')
    # ---- bench slats: silvered hardwood, worn varnish, carved initials
    wo=M('wood'); i=np.flatnonzero(wo); Q=t.P.copy(); loc=np.zeros((t.n,2),f32)
    pd=loadtex('weathered_planks_disp'); ph=loadtex('weathered_planks_diff')
    fi=t.warp(3,.03,2,34); gn=fi.noise(150,4,35,sq=(.022,1,1)); fn=fi.noise(520,3,36,sq=(.015,1,1)); t.base(wo,(.235,.125,.058),.55,0,var=.10,part_var=.18,grain=0); t.lay(wo*ss(.42,.66,gn)*.75,(.120,.058,.026),.6,name='wood_grain'); t.lay(wo*ss(.55,.75,fn)*.5,(.33,.20,.105),.55); t.H+=wo*((gn-.5)*7e-4+(fn-.5)*2.6e-4)
    sil=ss(.42,.62,t.noise(7,5,37)+.20*t.up+.18*t.edge+.25*(gn-.5)); t.lay(wo*sil*.88,(np.array((.27,.255,.225),f32)*(.55+.9*gn)[:,None]),.88,name='silvered_wood'); ck=(1-ss(.012,.035,np.abs(fi.noise(95,2,38,sq=(.012,1,1))-.5)))*ss(.55,.68,t.noise(9,3,39)); t.lay(wo*ck*.9,(.035,.024,.016),.95,add_h=-1.1e-3,name='wood_splits'); t.lay(wo*(t.up>.6)*ss(.40,.65,t.noise(10,4,40))*np.exp(-((X+.05)/.45)**2)*.35,(.115,.068,.038),.36,name='seat_polish')
    sz=G0+.440; a=Art(260,80,8); a.text(130,40,'KILO + SAM',56,'#1a100a',F2('ReenieBeanie')); t.decal(a.im,(.18,.020,sz+.018),(0,0,1),(0,1,0),.26,m=f(wo),depth=.02,opacity=.85,rough=.9,height=-9e-4); a=Art(200,80,8); a.text(100,40,'ORKA',62,'#e4e6e4',MARK); t.decal(a.im,(-.30,.33,sz+.32),(0,-1,.2),UP,.22,m=f(wo),depth=.05,rough=.35,opacity=.9); a=Art(160,50,12,'#b98a3c'); a.rect(2,2,156,46,None,'#3a2610',1.4); a.text(80,17,'IN MEMORY OF ADA FENN',12,'#2a1a0a'); a.text(80,34,'who always missed the 14',10,'#2a1a0a',MED); t.decal(a.im,(BXc:=-.34,.318,sz+.213),(0,-1,.25),UP,.105,m=f(wo),depth=.05,rough=.30,metal=.9,height=6e-4)
    droppings([(.50,.12,.016,300),(-1.15,.20,.014,301)],f(wo))
    # ---- litter
    t.base(M('cup'),hexc('#e9e1cd'),.42,0,var=.03,grain=1e-5); t.base(M('cup_lid'),(.022,.021,.021),.3,0,grain=0)
    for c_,rot in(((.36,.06),0),((.86,.33),1)):
        m=M('cup')&(np.hypot(X-c_[0],Y-c_[1])<.16); zz_=(Z-sz-.018) if not rot else None
        if not rot: a=Art(270,60,8); [(a.circ(45+90*i_,30,24,'#7a2a1c'),a.text(45+90*i_,25,'FERRY',15,'#f0e6cf'),a.text(45+90*i_,39,'ROAST',12,'#f0e6cf')) for i_ in range(3)]; t.cyl(a.im,0,sz+.078,.037,.232,c=c_,m=f(m),depth=.02,rough=.4)
        else: t.lay(m*(np.sin(Y*2*np.pi/.02+X*300)>.0)*.9,hexc('#7a2a1c'),.4); t.lay(m*ss(.5,.65,t.noise(20,4,41))*.7,(.16,.10,.05),.6)
    um=M('umbrella'); t.base(um,hexc('#7c1f2b'),.72,0,var=.12,grain=3e-5); wv=np.sin(Z*2*np.pi/.0016)*np.sin((X+Y)*2*np.pi/.0016); t.H+=um*(wv*2e-5+(t.noise(70,3,42,sq=(1,1,.15))-.5)*7e-4); t.lay(um*ss(.22,.12,Z)*.6,(.10,.08,.06),.8); t.base(M('grip_wood'),(.16,.065,.028),.28,0,var=.2,grain=2e-5)
    nw=M('news'); t.base(nw,(.50,.475,.415),.9,0,var=.08,grain=3e-5); a=Art(300,210,7,'#bcb5a2')
    for q in(0,150): a.text(q+75,14,'MERIDIAN DAILY',15,K,F2('PlayfairDisplaySC')); a.line([(q+6,26),(q+144,26)],K,1); a.text(q+75,40,('FERRY DELAYED AGAIN','BUS 14 FOUND')[q>0],15,K); a.rect(q+8,54,80,60,'#6a665b'); a.poly([(q+12,110),(q+34,74),(q+52,98),(q+66,84),(q+84,110)],'#98937f'); [a.line([(q+94,57+i_*5),(q+142-(i_%4==3)*14,57+i_*5)],'#3a3833',1.2) for i_ in range(12)]; [a.line([(q+8+c*46,122+i_*5),(q+48+c*46-(i_*7+c)%5*3,122+i_*5)],'#3a3833',1.2) for i_ in range(17) for c in range(3)]
    t.decal(a.im,(-.36,.100,sz+.03),(0,0,1),(0,1,0),.300,m=f(nw),depth=.06,rough=.9); t.lay(nw*(np.abs(X+.36)<.0015)*.5,(.2,.19,.16),.9)
    tk=M('ticket'); t.base(tk,(.72,.70,.62),.8,0,grain=0)
    for x,y,rt in((-.42,-.31,24),(.72,-.52,-50)): a=Art(52,86,14,'#e8e3cf'); a.rect(0,0,52,14,OR); a.text(26,7.5,'SINGLE',9,K); a.text(26,28,'2.40',18,K); a.text(26,46,'ROUTE 14',8,K); barcode(a,6,58,40,18,7); q=math.radians(rt); t.decal(a.im,(x,y,.1215),(0,0,1),(-math.sin(q),math.cos(q),0),.052,m=f(tk),depth=.01,rough=.8)
    lf=M('leaf'); cols=[hexc(c) for c in('#b4651a','#8c3a15','#c08a22','#6d4a22','#a34e16')]
    for k in range(13):
        m=pt(f'leaf_{k:02d}'); ii=np.flatnonzero(m)
        if not len(ii): continue
        P_=t.P[ii,:2]; c0=P_.mean(0); _,v_=np.linalg.eigh(np.cov((P_-c0).T)); u_=(P_-c0)@v_[:,1]; w_=(P_-c0)@v_[:,0]; L=np.ptp(u_); u_=u_/L; w_=w_/L; mm=f(m); c=cols[k%5]; t.base(mm,c,.6,0,var=.18,grain=0); full=np.zeros(t.n,f32); full[ii]=np.maximum(1-ss(.006,.016,np.abs(w_)),.75*(1-ss(0,.10,np.abs((((u_-np.abs(w_)*.9)*9)%1)-.5)))*(np.abs(w_)>.01)); t.lay(full*.65,c*1.7+.03,.5,name='leaf_veins'); t.lay(mm*ss(.52,.64,t.noise(60,4,80+k))*.7,(.055,.026,.012),.75,name='leaf_spots')
    li_=f(lf|nw|tk|M('cup')); t.streaks(f(cp),(.034,.031,.025),.5,95,.03); t.smudges(1.,.10); t.grime(1-.5*li_,.80,color=(.030,.026,.020)); t.dust(1-.5*li_,.30,color=(.30,.26,.20))
else:
    metals(); fp=framepaint(0); t.base(M('rubber'),(.022,.021,.020),.8,0,grain=8e-5); t.base(M('black_poly'),(.022,.022,.023),.5,0,var=.12,grain=8e-5); al=M('aluminium')
    so=M('solar'); t.base(so,(.010,.016,.045),.10,0,var=.10,grain=0); an=math.radians(-13); u=X+1.20; v=(Y-.24)*math.cos(an)+0*Z; v=(Y-.24)/math.cos(an); px,py=.0862,.0975; gu=np.abs(((u+.345)/px)%1-.5); gv=np.abs(((v+.195)/py)%1-.5); t.lay(so*np.maximum(ss(.475,.487,gu),ss(.478,.490,gv)),(.34,.35,.36),.35,.5,name='solar_grid'); fg=np.abs(((v+.195)/.0032)%1-.5); t.lay(so*ss(.40,.48,fg)*.35,(.30,.31,.33),.3,.4); bb=np.abs(((u+.345)/px*2)%1-.5); t.lay(so*ss(.465,.485,bb)*.6,(.45,.46,.47),.3,.6)
    gl=M('lamp_glow'); t.base(gl,(.75,.74,.70),.3,0,grain=0); t.Em[gl]=np.array((1.,.93,.80),f32)*.9; bugs,bi=t.cells(90,20); bg=gl*(bugs<.13)*(bi>.75); t.lay(bg*.9,(.05,.04,.03),.8,name='dead_flies'); t.Em*=(1-.85*bg)[:,None]
    # stickers and tags on the posts, asset plates
    P=f(fp); S=lambda im,c,n,w,**k:t.decal(im,c,n,UP,w,m=P,**{**dict(rough=.36,height=1.3e-4,wear=.26,depth=.012),**k})
    a=Art(44,90,16,'#d9dbd6'); a.rect(1,1,42,88,None,K,.7); a.text(22,14,'STOP',9,K); a.text(22,34,'438',20,K); a.text(22,52,'MERIDIAN',7,K); a.text(22,62,'TRANSIT',7,K); barcode(a,5,70,34,14,2); S(a.im,(-1.50,YF-.035,1.55),F,.042)
    for (q1,q2,bg_,c1,c2),c,n,w,rt in((('SLOW','DOWN','#f2c21a',K,K),(1.50,YF-.035,1.42),F,.046,6),(('EAT','MORE PIE','#c8371f','#fff','#ffe3b0'),(-1.50,YF-.035,1.28),F,.046,-8),(('BIKE FIX','555-0128','#d9d6ca','#1c4686',K),(-.50,YB-.035,1.70),F,.048,4),(('WILD','GEESE','#16181c','#7fe0c8','#e9e6dc'),(.50,YB-.035,1.25),F,.046,-5),(('ROOM','TO RENT','#efeadb',K,'#a32018'),(1.50,YF-.035,1.72),F,.050,2)): a=Art(60,44,14,bg_); a.text(30,14,q1,15,c1); a.text(30,31,q2,11,c2); S(a.im.rotate(rt,expand=True,resample=Image.BICUBIC),c,n,w)
    for x,z,sd in((-1.50,.95,4),(1.50,1.10,5),(-.50,1.38,6),(.50,1.62,7)): S(torn(Art(50,60,8,'#cfcbbd').im,sd,.2),(x,(YF if abs(x)>1 else YB)-.035,z),F,.055,wear=.40,rough=.88)
    a=Art(60,190,8); a.text(30,95,' ',1); v_=Art(190,60,8); v_.text(95,30,'ORKA',46,'#c9ccd0',MARK); S(v_.im.transpose(Image.ROTATE_90),(1.50,YF-.035,.85),F,.056,rough=.3,height=0,wear=0,opacity=.88)
    t.cyl((lambda q:(q.text(35,24,'4',40,'#eceade'),q.text(35,66,'3',40,'#eceade'),q.text(35,108,'8',40,'#eceade'),q.im)[-1])(Art(70,132,10)),0,2.02,.026,.040,c=(-1.835,-.560),m=P,rough=.4,wear=.28,height=5e-5); t.cyl(torn((lambda q:(q.text(45,30,'LOST CAT',18,'#b3271e'),q.text(45,56,'BISCUIT',16,K),q.text(45,80,'555-0177',14,'#1c3f8a',MARK),q.im)[-1])(Art(90,100,10,'#efeadb')).copy(),4,.05),20,1.10,.026,.085,c=(-1.835,-.560),m=P,rough=.85,wear=.24,height=1.6e-4)
    t.lap('art')
    # rust from clamps and roof screws, wash marks, splash from passing cars
    rg=np.random.default_rng(4); t.bleed([(x+s_*.02,YB-.036,z) for x in(-1.5,-.5,.5,1.5) for z in(.50,1.92,2.30) for s_ in(-1,1)]+[(x+rg.uniform(-.02,.02),YF-.036,z) for x in(-1.5,1.5) for z in(2.32,1.86,.72,.30)]+[(-1.835+rg.uniform(-.02,.02),-.586,z) for z in(2.82,2.52,2.35,1.66,1.34)],.006,.16,.85,seed=1,m=P,blob=.010)
    t.streaks(f(fp|al),(.034,.031,.025),.55,95,.028,.50,.70); t.streaks(f(fp),(.45,.46,.43),.13,120,.03,.6,.78,.8,seed=8,name='mineral_streaks'); n2=t.noise(12,5,20); sp=(1-ss(.14,.85,Z+(n2-.5)*.40))*ss(.40,.64,.6*t.noise(130,3,21)+.4*n2)*(fp|al|M('anchor')); t.lay(sp*.6,(.19,.155,.11),.92,name='splash_dirt'); sl=(1-ss(.25,.60,Z+(n2-.5)*.2))*ss(.55,.7,t.noise(60,4,22,sq=(1,1,.12)))*fp; t.lay(sl*.25,(.50,.49,.44),.9,add_h=5e-5,name='road_salt')
    hi=(Z>2.2)*(t.up>.35); nf=t.noise(260,3,24); t.lay((fp|al)*hi*ss(.35,.62,t.noise(14,5,25))*.70,(.13,.112,.080),.92,add_h=8e-5,name='roof_silt'); t.lay((fp|al)*(Z>2.2)*ss(.55,.68,t.noise(16,4,26)+.32*t.crev)*.8,np.stack([.055+.05*nf,.078+.07*nf,.022+.02*nf],1),.92,0,add_h=3e-4,name='algae'); gt=pt('gutter$')*(t.up>.3); t.lay(gt*ss(.30,.5,t.noise(20,4,27))*.9,(.070,.052,.030),.9,add_h=9e-4,name='gutter_sludge')
    droppings([(-1.30,.18,.020,300),(-1.05,.33,.016,301),(.83,-.2,.013,302),(0.0,.3,.013,303)],f(so|al|fp)); t.lay(so*ss(.42,.68,t.noise(10,5,28)+.25*ss(.05,-.18,v))*.55,(.20,.175,.13),.8,name='solar_dust')
    t.lay(t.scratches(430,1,6,.825,.02)*fp*.5,t.C*1.5+.03,.55,add_h=-3e-5,name='scratches'); t.lay(t.scratches(330,7,4,.862,.018)*fp*(Z<1.6)*.5,(.42,.41,.39),.35,.9,add_h=-9e-5,name='deep_scratches'); t.smudges(1.-gl,.12); t.grime(1-.9*gl,.78,color=(.030,.026,.020)); t.dust(1-.9*gl,.34)
t.lap('done'); t.save(out,NM,masks=MK)
