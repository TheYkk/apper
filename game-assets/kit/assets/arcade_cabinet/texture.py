import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from art import *
from propkit import _fbm
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=31); prep(t); t.rescale({'cabinet':.9,'front':1.6,'glass':1.4}[setn]); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; MK='--masks' in sys.argv
RU=(.17,.062,.02); GR=(.075,.065,.048); BK=(0,1,0); rad=math.radians
ca,sa=math.cos(rad(25.46)),math.sin(rad(25.46)); cb,sb_=math.cos(rad(18.9)),math.sin(rad(18.9))
def D(rx,im,p,w,h=None,n=FR,up=UP,**k): dec(t,rx,im,p,n,up,w,h,**k)
cp=lambda x,s,n=0:(x,-.445+s*ca-n*sa,.930+s*sa+n*ca); CN=(0,-sa,ca); CU=(0,ca,sa); CS=(Y+.445)*ca+(Z-.930)*sa       # control panel frame
bz=lambda x,s,n=0:(x,-.2150+s*sb_-n*cb,1.0420+s*cb+n*sb_); BN=(0,-cb,sb_); BU=(0,sb_,cb); BS=(Y+.215)*sb_+(Z-1.042)*cb        # bezel frame
# ======================================================================= glass
if setn=='glass':
    front=(t.N@np.array(BN,f32))>.5; back=(t.N@np.array(BN,f32))<-.5; t.lay(np.ones(t.n,f32),(.5,.5,.52),.05); al=np.full(t.n,.03,f32); al[~(front|back)]=.6
    e=np.minimum(np.minimum(X+.32,.32-X),np.minimum(BS-.001,.401-BS)); n=t.noise(14,5,1); g=(1-ss(0,.035,e*(.5+n)))*front; t.lay(g,(.10,.085,.06),.7,name='grime'); al=np.maximum(al,g*.5)
    f=front*(ss(.35,.8,n)*.05+ss(.62,.72,t.noise(70,4,2))*.03); t.lay(front*ss(.02,.06,f),(.6,.58,.55),.45,name='dust_film'); al=np.maximum(al,f)
    rg=np.random.default_rng(3)
    for i in range(15):      # pointing finger smears, mostly over the high score and the boss
        x0,s0=rg.normal(.02,.12),.20+rg.normal()*.08; an=rg.uniform(-1,1); u=(X-x0)*math.cos(an)+(BS-s0)*math.sin(an); v=-(X-x0)*math.sin(an)+(BS-s0)*math.cos(an); L=rg.uniform(.010,.045); q=np.hypot(u/.0075,np.maximum(np.abs(v)-L,0)/.010); rid=.6+.4*np.sin(u*2*np.pi/.0011); m=front*(1-ss(.6,1.1,q))*rid*ss(.25,.6,t.noise(50,3,20+i)); t.lay(m*.8,(.66,.63,.58),.5,name='finger_smears'); al=np.maximum(al,m*.16)
    s=t.scratches(380,4,4,.86); t.lay(s*front,(.8,.8,.78),.4,add_h=-2e-5,name='scratches'); al=np.maximum(al,s*front*.14)
    a=img(120,34,'#ffe23a',14); a.rect(1.2,1.2,117.6,31.6,None,'#111',.8); a.text(60,11,'PLAYERS UNDER 12 NEED A HIGH FIVE',6.0,'#111'); a.text(60,23,'1 TOKEN = 1 PLAY    NO REFUNDS',6.6,'#c01020'); D('glass',a.im,bz(-.215,.366,.002),.125,n=BN,up=BU,rough=.38,height=1e-4,wear=.22,name='stickers',rot=1); al=np.maximum(al,t.layers['stickers'])
    al[back]=.02; t.save(out,'ArcadeCabinet_Glass',masks=MK); save_opacity(t,out,'ArcadeCabinet_Glass',np.clip(al,0,1)); print('glass done'); sys.exit()
# ======================================================================= 1 base
t.base(M('side_black','lam_black'),hexc('#141318'),.42,0,var=.08,grain=5e-5,grain_f=800); t.base(M('ply_black'),hexc('#19181a'),.62,0,var=.14,grain=9e-5,grain_f=300)
metals(t,anod_black=((.035,.035,.038),.38,.08,None),diamond=((.55,.55,.54),.34,.06,None),token=((.62,.44,.18),.32,.14,(.36,.22,.09)),cp_steel=((.40,.40,.40),.4,.08,None))
t.paint(M('coin_black'),hexc('#1a1b1e'),.42,peel=1.6e-4)
plastics(t,dict(black_plastic=('#151517',.45,5e-5),rubber=('#161616',.8,5e-5),cable_black=('#161617',.55),tmold=('#14c8b4',.34,2e-5),label_white=('#e8e5da',.4),bezel_art=('#0a0a10',.6),cp_art=('#0c0620',.30),marquee=('#d8c0d8',.14,0),crt=('#07080a',.10,0),lens_red=('#b80e10',.12,0),
    btn_red=('#c4141c',.24,1e-5),btn_blue=('#1450c8',.24,1e-5),btn_white=('#e9e6dc',.26,1e-5),btn_yellow=('#f0b010',.26,1e-5),btn_start=('#f4f1e6',.26,1e-5),ball_red=('#c8101a',.14,0),ball_blue=('#1048c4',.14,0)))
brush(t,M('steel'),2,.5); screws(t,'(marq_|kick_|bez_|back_v)screws',.0022,kind='mix'); screws(t,'(door_rivets)',.0,.0) if False else None
w=M('tmold'); t.H+=w*np.sin(X*2*np.pi/.0045)*6e-5
dk=M('diamond'); u=(X+Z)/.018; v=(X-Z)/.018; ch=(np.floor(u)+np.floor(v))%2; fu,fv=u%1-.5,v%1-.5; d1=np.where(ch>0,np.hypot(fu/.42,fv/.14),np.hypot(fu/.14,fv/.42)); t.H+=dk*(1-ss(.7,1.05,d1))*7e-4; t.lay(dk*(1-ss(.5,1.,d1))*.5,(.72,.72,.70),.24)
if setn=='cabinet': wood=t.tri('plywood_diff',.6)*np.array([.9,.8,.66],f32)
# ======================================================================= 2 art
if setn=='cabinet':
    for sg in(-1,1): D('side_',sideart(sg<0),(sg*.3395,-.033,.9025),.870,1.745,n=(sg,0,0),rough=.28,height=9e-5,depth=.004,wear=.24,name='side_art',cosmin=.8)
    # logo stencil and paperwork on the back
    a=img(110,70,'#c8c9c6',16); a.rect(1,1,108,68,outline='#1a1a1a',lw=.6,r=1.5); a.rect(1,1,108,12,'#1a1a1a',r=1.5); a.text(55,7,'PIXELFORGE AMUSEMENTS',7.5,'#dcdcd6')
    for i,(k,v) in enumerate((('GAME','COSMO KRAIT'),('MODEL','PF-07 UPRIGHT'),('SERIAL','07-003118'),('SUPPLY','230 V~ 50 Hz 1.4 A'),('MASS','118 kg'),('BUILT','1986 / wk 41'))): a.text(6,20+i*8,k,5.6,'#1a1a1a',MED,'lm'); a.text(36,20+i*8,v,6,'#1a1a1a',MONO,'lm')
    D('back_plate_id',a.im,(.145,.3942,.995),.108,.068,n=BK,rough=.4,metal=.5,height=-6e-5,wear=.12)
    a=img(150,90,'#f0ede2',12); a.rect(0,0,150,90,outline='#111',lw=1); a.rect(0,0,150,20,'#c9200f'); a.text(75,10.5,'DANGER',15,'#fff'); a.warn(22,55,17,'#f0ede2',kind='bolt'); [a.text(44,33+i*11,q,8,'#111',MED,'lm') for i,q in enumerate(('Picture tube holds 25 000 V','after power is removed.','Service staff only. Unplug','before opening this door.'))]; D('back_door',a.im,(-.10,.393,.985),.15,n=BK,rough=.35,height=1e-4,wear=.25)
    a=img(200,140,'#ece4cc',10); a.text(100,16,'SERVICE LOG',14,'#222'); rg=np.random.default_rng(2)
    for i,q in enumerate(('12/4/88  new joystick P1','3/9/89  coin mech L jammed','20/1/91  monitor recap','7/7/94  fuse 2A','15/2/03  P2 button 3','2/11/19  full clean, lives!')): a.line([(8,38+i*18),(192,38+i*18)],'#9aa3b8',.3); a.text(12,31+i*18+rg.uniform(-1,1),q,13,'#1b2f7a' if i%2 else '#26262a',HAND,'lm')
    D('back_door',a.im,(.02,.393,.70),.20,n=BK,rough=.85,height=1.4e-4,wear=.14,rot=-2)
    a=img(260,60); a.text(130,30,'NO. 7   LIFT HERE',40,'#cfc9b8','SairaStencilOne'); D('carcass',a.im,(0,.392,1.382),.30,n=BK,rough=.7,wear=.44)
if setn=='front':
    D('marquee$',marquee(),(0,-.326,1.632),.634,.186,n=(0,-.998,-.066),rough=.14,depth=.01,name='marquee_art'); m=Pt('marquee$')&(t.N[:,1]<-.5); lamp=.60+.40*np.exp(-((Z-1.632)/.055)**2)-.22*ss(.24,.31,np.abs(X)); t.Em[m]=(t.C*lamp[:,None]*.68)[m]
    D('crt',pixscreen(),bz(0,.196,-.03),.398,.294,n=BN,up=BU,rough=.10,depth=.05,cosmin=.4,emis=1.,name='screen')
    # bezel artwork: instructions left and right, framed with coils
    a=space(642,404,6,12,None); a.rect(0,0,642,404,'#07031c50')
    gridfloor(a,642,372,404,321); outline(a,41,30,'COSMO',12,'#ffd23b',f2('RacingSansOne'),'#0a0418',1.5); outline(a,41,46,'KRAIT',12,'#ff7ad0',f2('RacingSansOne'),'#0a0418',1.5)
    for i,q in enumerate(('STICK steers ship','A  plasma shot','B  hold to charge','C  shield, 3 per life','','Cut the KRAIT link','by link. Hit the','EYE for 5000')): a.text(41,72+i*13,q,7.2,'#9dfcff' if i<4 else '#ffffff',MED)
    a.text(601,30,'SCORING',11,'#ffd23b',f2('RacingSansOne'))
    for i,(q,c) in enumerate((('Skimmer  50','#50ffc0'),('Hopper  80','#ff50c8'),('Warden  150','#ffc83c'),('Krait link  500','#16c7b0'),('KRAIT EYE  5000','#ff4040'),('Bonus ship at','#ffffff'),('30 000','#ffffff'))): a.text(601,52+i*15,q,7.6,c)
    krait(a,[(20,330),(60,300),(30,250),(48,205)],6,12,hs=1.1); ship(a,600,250,15,-1.2); a.text(601,300,'2 PLAYERS',8,'#ffffff'); a.text(601,312,'take turns',7,'#9dfcff',MED)
    a.rect(76,8,490,378,None,'#16c7b0',2.2,r=16); a.rect(80,12,482,370,None,'#ff4fd8',1.2,r=14); D('bez_board',a.im,bz(0,.202,-.009),.642,.404,n=BN,up=BU,rough=.5,depth=.006)
    # control panel overlay
    a=space(634,224,9,21,None); a.im=Image.alpha_composite(a.im,Image.new('RGBA',a.im.size,(8,3,30,120))); a.d=ImageDraw.Draw(a.im); gridfloor(a,634,150,224,317); planet(a,317,70,30,'#ff9a5c','#a02a8c')
    krait(a,[(0,205),(60,190),(110,206),(170,196),(225,208),(268,196)],5,10,hs=1.2); f=lambda x:(x+.317)*1000; g=lambda s:(.228-s)*1000
    for x0,c,pl in((-.232,'#ff3c5c','PLAYER 1'),(.068,'#2f8cff','PLAYER 2')):
        a.circ(f(x0),g(.098),36,None,c,2.2); [a.poly([(f(x0)+43*C_(q),g(.098)+43*S_(q)),(f(x0)+36.5*C_(q+.13),g(.098)+36.5*S_(q+.13)),(f(x0)+36.5*C_(q-.13),g(.098)+36.5*S_(q-.13))],c) for q in(0,1.5708,3.1416,4.712)]
        a.rect(f(x0+.054),g(.156),122,104-.0,None,c,1.6,r=12); outline(a,f(x0+.113),g(.171),pl,10,'#ffffff',f2('Audiowide'),'#0a0418',1.2)
        for (ox,oy),q in zip(((.076,.076),(.112,.090),(.150,.090),(.076,.116),(.112,.130),(.150,.130)),('SHOT','CHARGE','SHIELD','WARP','BOMB','TAUNT')): a.circ(f(x0+ox),g(oy),19.4,'#0a0418',c,1.2); 
        [a.text(f(x0+ox),g(oy-.0235),q,4.6,'#ffd23b') for (ox,oy),q in zip(((.076,.076),(.112,.090),(.150,.090)),('SHOT','CHARGE','SHIELD'))]; [a.text(f(x0+ox),g(oy+.0215)+1,q,4.6,'#ffd23b') for (ox,oy),q in zip(((.076,.116),(.112,.130),(.150,.130)),('WARP','BOMB','TAUNT'))]
    for x,q in((-.04,'1P START'),(.04,'2P START')): a.circ(f(x),g(.188),19,'#0a0418','#ffd23b',1.2); a.text(f(x),g(.163),q,5,'#ffffff')
    paste(a,logo(260,60,9,False),317,192,150); D('cp_overlay',a.im,cp(0,.116),.634,.224,n=CN,up=CU,rough=.30,depth=.004,name='panel_art')
    a=space(634,66,8,22,None); a.im=Image.alpha_composite(a.im,Image.new('RGBA',a.im.size,(8,3,30,90))); a.d=ImageDraw.Draw(a.im); gridfloor(a,634,42,66,317); paste(a,logo(400,120,8,False),317,30,170); [outline(a,x,33,q,11,'#9dfcff',f2('Audiowide'),'#0a0418',1.2) for x,q in((95,'HIGH SCORE WINS'),(545,'TILT = GAME OVER'))]; D('cp_front',a.im,(0,-.4447,.886),.634,.066,rough=.30,depth=.004,name='panel_art')
    for x,ch in((-.04,'1'),(.04,'2')): a=img(20,20,ppm=30); a.text(10,10.4,'%sP'%ch,9,'#10101a',f2('Audiowide')); D('btn_start_%s'%ch,a.im,cp(x,.188,.006),.019,n=CN,up=CU,rough=.3,depth=.006,wear=.18)
    # lit coin reject lenses
    for x in(-.072,.072):
        a=grad(52,78,[(0,'#a00a0c'),(.5,'#e0201c'),(1,'#a00a0c')],16); a.rect(3,3,46,72,None,'#ffd8c8',.8,r=3); a.text(26,15,'INSERT',8.5,'#fff4e0'); a.text(26,37,'1',30,'#fff4e0',f2('Bungee')); a.text(26,57,'TOKEN',9.5,'#fff4e0'); a.text(26,68,'push to reject',4.6,'#fff4e0',MED); D('coin_lens',a.im,(x,-.3385,.576),.052,.078,rough=.13,depth=.012,cosmin=.1); 
    q=Pt('coin_lens')&(t.N[:,1]<-.2); lit=np.where(X<0,.9,.34); t.Em[q]=(t.C*(lit*np.exp(-((Z-.576)/.05)**2))[:,None])[q]
    a=img(150,50,ppm=14); a.rect(1,1,148,48,'#111318','#e9e4d4',.8,r=3); a.text(75,14,'STEREO',13,'#e9e4d4',f2('Audiowide')); a.text(75,29,'PIXELFORGE SOUND SYSTEM',8.5,'#ffd23b'); a.text(75,40,'2 x 8 W',7,'#e9e4d4',MED); D('spk_label',a.im,(0,-.222,1.469),.15,.05,n=(0,-.378,-.926),up=(0,-.926,.378),rough=.4,depth=.02,wear=.15)
    a=img(120,60,'#f0c419',14); a.rect(1.5,1.5,117,57,None,'#111',1); a.text(60,14,'EMPTIED DAILY',13,'#111'); a.text(60,30,'No cash kept overnight',8.5,'#111',MED); a.text(60,46,'Operator 555 0177',10,'#111'); D('cash_door',a.im,(-.062,-.331,.352),.105,rough=.36,height=1e-4,wear=.27,rot=-3)
    a=img(70,70,ppm=14); a.circ(35,35,34,'#111'); a.circ(35,35,31,'#16c7b0'); a.text(35,29,'NO',13,'#111',f2('Bangers')); a.text(35,45,'CHEATS',12,'#111',f2('Bangers')); D('front_panel',a.im,(-.245,-.329,.60),.062,rough=.35,height=1e-4,wear=.30,rot=16)
    a=img(100,70,'#ff5fa8',12); a.text(50,22,'MIRA',26,'#fff',f2('Bungee')); a.text(50,50,'991200',11,'#111',f2('PressStart2P')) ; D('front_panel',a.im,(.245,-.329,.69),.075,rough=.35,height=1e-4,wear=.26,rot=-8)
    a=img(320,70,ppm=8); a.text(160,34,'cosmo krait rulez  M+J 87',34,'#c9c4b4',PEN); D('front_panel',a.im,(.02,-.329,.705),.28,rough=.7,height=-6e-5,opacity=.7,wear=.05)
    # speaker perforation in rings
    def spu(p): return p
    c_,s_=math.cos(rad(-22.2)),math.sin(rad(-22.2)); ly=(Y+.222)*c_+(Z-1.47)*s_; k_=Pt('spk_grille')&(t.N[:,2]<-.6)
    for xc in(-.185,.185):
        r_=np.hypot(X-xc,ly); an=np.arctan2(ly,X-xc); ri=np.rint(r_/.0062); nn=np.maximum(np.rint(ri*6.283),1); da=(an/(2*np.pi)*nn+.5)%1-.5; h=np.hypot(r_-ri*.0062,da/nn*2*np.pi*r_); t.lay(k_*(1-ss(.0018,.0022,h))*(r_<.057),(.004,.004,.004),.95,0,add_h=-6e-4)
    # token faces
    a=img(25,25,ppm=30); a.circ(12.5,12.5,11.4,None,'#fff',.7); a.text(12.5,13,'CK',10,'#fff',f2('RacingSansOne'));  [a.circ(12.5+9.6*C_(q*.5236),12.5+9.6*S_(q*.5236),.5,'#fff') for q in range(12)]
    for i in range(4): D(f'tokens_{i}$',a.im,tuple(t.pc[pids(t,f'tokens_{i}$')[0]]),.0248,n=(0,-.454,.891),up=(0,.891,.454),depth=.004,emboss=3e-4,color=False)
    D('token_b',a.im,cp(.280,.059,.0055),.0248,n=CN,up=CU,depth=.0012,emboss=3e-4,color=False)
print('base+art %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 3 wear
low=1-ss(.05,.35,Z)
lam=M('side_black','lam_black','ply_black')
if setn=='cabinet':      # laminate and vinyl chip away to raw plywood at corners and the bottom edge
    n1=t.warp(60,.006,2,40).noise(34,4,41); n2=t.noise(150,3,42); prox=np.zeros(t.n,f32)
    for y,z,r_ in((-.468,.945,.045),(-.468,.85,.05),(-.345,1.535,.03),(-.33,1.76,.04),(.40,.03,.09),(-.30,.03,.10),(.31,1.775,.03),(.40,1.62,.03),(-.345,.12,.05)): prox=np.maximum(prox,1-ss(.25,1.1,np.hypot(Y-y,Z-z)/r_))
    prox=np.maximum(prox,(1-ss(.03,.062,Z))*.85); f=prox*.75+t.edge*.42+(n1-.5)*.9+(n2-.5)*.25; sd=M('side_black','lam_black','ply_black')
    a_=ss(.60,.63,f)*sd; b_=ss(.70,.73,f)*sd; t.lay(a_,(.30,.27,.25),.8,add_h=-1.5e-4,name='vinyl_chip'); t.lay(b_,wood*(.7+.5*n2)[:,None],.86,add_h=-5e-4,name='bare_wood'); t.lay(sd*(1-ss(.02,.075,Z+(t.noise(18,5,44)-.5)*.07))*.55,(.05,.035,.022),.9,name='damp_swelling'); t.H+=sd*(1-ss(.03,.08,Z))*(t.noise(60,4,45)-.5)*1.2e-3
    # sun bleached upper rear, peel bubbles
    t.lay(M('side_black')*ss(.35,.75,t.noise(2.2,3,46))*ss(.9,1.6,Z)*.16,(.62,.56,.60),.5,name='sun_fade'); bl,_=t.cells(26,47); t.H+=M('side_black')*(1-ss(.05,.22,bl))*ss(.60,.72,t.noise(5,3,48))*6e-4
    for i,(z,y0,y1,sl) in enumerate(((.42,-.25,.25,.10),(.47,-.1,.33,.06),(.23,-.2,.1,-.05),(.98,.0,.3,.03),(.70,-.3,-.05,.2))): zc=z+sl*(Y-y0)+(t.noise(9,2,80+i)-.5)*.012; m=M('side_black')*(1-ss(.0007,.002,np.abs(Z-zc)*(.5+t.noise(80,2,90+i))))*ss(y0,y0+.05,Y)*ss(y1,y1-.08,Y)*((X>0)==(i%2==0)); t.lay(m,(.42,.36,.30),.8,add_h=-1.6e-4,name='gouges')
    t.lay(t.scratches(230,1,6,.83)*M('side_black')*.45,t.C*1.35+.07,.5,add_h=-2.5e-5,name='scratches')
if setn=='front':
    # vinyl overlay rubbed through where the hands rest
    pal=np.zeros(t.n,f32); 
    for x0,s0,rx,rs in((-.140,.030,.055,.032),(.160,.030,.055,.032),(-.232,.035,.035,.024),(.068,.035,.03,.02)): pal=np.maximum(pal,1-ss(.35,1.15,np.hypot((X-x0)/rx,(CS-s0)/rs)))
    pal=np.maximum(pal,(1-ss(.0,.012,CS))*.85*(Z>.9)); n1=t.noise(34,4,41); n2=t.noise(140,3,42); ov=M('cp_art'); f=pal*.72+(n1-.5)*.75+(n2-.5)*.22+t.edge*.25
    t.lay(ov*ss(.36,.52,f)*.75,(.42,.38,.42),.55,name='ink_rub'); t.lay(ov*ss(.54,.565,f),(.52,.51,.49),.36,1,add_h=-1.8e-4,name='bare_steel'); t.rust(ov*ss(.66,.80,f+(t.noise(80,3,43)-.5)*.3)*.7,.05)
    for i,(x,s) in enumerate(((-.305,.13),(-.296,.165),(.015,.045),(.298,.150),(-.010,.115),(.305,.10))): # cigarette burns
        an=.8*i; u=(X-x)*math.cos(an)+(CS-s)*math.sin(an); v=-(X-x)*math.sin(an)+(CS-s)*math.cos(an); q=np.hypot(u/.0045,v/.010)*(.8+.4*t.noise(90,3,60+i)); m=ov*(Z>.92); t.lay(m*(1-ss(.8,1.7,q))*.8,(.16,.07,.02),.6,name='cig_burns'); t.lay(m*(1-ss(.55,1.,q)),(.012,.009,.007),.9,add_h=-4e-4,name='cig_burns')
    q=np.hypot(X+.010,CS-.075); t.lay(ov*(Z>.92)*(1-ss(.0012,.003,np.abs(q-.036)*(.6+.8*t.noise(40,3,66))))*ss(.35,.55,t.noise(26,3,67))*.8,(.06,.03,.015),.22,name='cup_ring')
    t.chips(M('coin_black'),.52,primer=(.30,.30,.29),rust=.35,flat=.0,bias=.10*np.exp(-((np.abs(X)-.115)/.02)**2)*(np.abs(Z-.576)<.04)); t.lay(t.scratches(420,9,6,.70)*M('coin_black')*np.exp(-(((np.abs(X)-.118)/.018)**2+((Z-.576)/.03)**2))*.9,(.42,.41,.39),.4,.8,add_h=-4e-5,name='slot_scratches')
    lb=M('lam_black'); f=t.edge*.5+(n1-.5)*.9+low*.18; t.lay(lb*ss(.44,.47,f),t.tri('plywood_diff',.6)*np.array([.9,.8,.66],f32),.86,add_h=-3e-4,name='bare_wood'); t.lay(t.scratches(240,1,6,.80)*lb*.5,(.16,.15,.15),.6,add_h=-2.5e-5,name='scratches')
    sc=t.warp(12,.03,2,66).noise(26,4,68,sq=(1.,1,2.6)); t.lay(lb*(1-ss(.30,.60,Z))*ss(.62,.76,sc)*ss(.42,.60,t.noise(300,2,69,sq=(.12,1,1)))*.34,(.20,.19,.18),.62,name='shoe_scuffs')
    # buttons: glossy worn centres, grime ring in the gap
    bt=M('btn_red','btn_blue','btn_white','btn_start'); t.lay(bt*ss(.5,.75,t.noise(60,4,70))*.35*(t.N@np.array(CN,f32)>.8),t.C*.72,.12,name='button_polish'); t.lay(M('btn_white','btn_start')*ss(.35,.7,t.noise(20,3,71))*.45,(.66,.52,.28),name='yellowing'); bl=M('ball_red','ball_blue'); t.lay(bl*t.scratches(500,7,6,.74)*.5,t.C*1.4+.05,.42,add_h=-2e-5,name='scratches'); t.R+=bl*(t.noise(40,4,72)-.4)*.35
wear_plastic(t,M('black_plastic','rubber','cable_black','tmold','btn_.*','label_white'),.6,.45); wear_metal(t,M('steel','diamond','token','anod_black','steel_dark','zinc','chrome','screw','cp_steel','alu'))
tm=M('tmold'); t.lay(tm*ss(.55,.75,t.noise(30,4,24)+low*.2)*.5,(.05,.12,.11),.6,name='grime')
r=ss(.62,.76,t.noise(24,5,22)+t.crev*.16+low*.14+(t.rnd-.5)*.2); t.rust(r*M('zinc','screw','steel_dark')*.8,.09); t.lay(M('token')*ss(.45,.7,t.noise(50,4,25)+t.crev*.15)*.55,(.14,.075,.035),.55,.7,name='tarnish'); t.rust(ss(.62,.75,t.noise(20,5,26)+low*.16+t.crev*.12)*M('diamond')*.7,.08)
print('wear %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 4 dirt
if setn=='cabinet':
    for sg in(-1,1): 
        for i in range(4): drip(t,'side_',1,-.25+i*.18,.08,1.75,.5,GR,.30,20+i+sg,130,nrm=(sg,0,0))
    drip(t,'back_door',0,0,.17,1.17,.35,GR,.5,31,150); t.lay(Pt('back_(door|vent|dark)')*ss(.45,.70,t.noise(40,5,33)+t.crev*.3)*(np.abs(Z-1.22)<.10)*.8,(.23,.21,.18),.95,0,add_h=2e-4,name='lint')
    hd=np.exp(-((Y+.12)/.07)**2-((Z-1.12)/.12)**2)*M('side_black'); t.lay(hd*ss(.35,.65,t.noise(30,4,39))*.35,(.05,.045,.04),.35,name='hand_grease')
if setn=='front':
    for x in(-.072,.072): drip(t,'(coin_door|cash_door)',0,x,.03,.447,.12,RU,.55,int(40+x*100),260)
    for i,(x,z,l) in enumerate(((.10,.80,.33),(.118,.80,.22),(-.20,.80,.27))):
        xc=x+.004*np.sin(Z*38+i); m=Pt('(front_panel|coin_frame)')*(t.N[:,1]<-.6)*(1-ss(.0026,.004,np.abs(X-xc)))*(Z<z)*(Z>z-l); t.lay(m*.8,(.045,.012,.006),.13,add_h=5e-5,name='soda_drips'); q=np.hypot(X-xc,(Z-(z-l))*.8); t.lay(Pt('front_panel')*(t.N[:,1]<-.6)*(1-ss(.0042,.0055,q))*.9,(.035,.010,.005),.12,add_h=9e-5,name='soda_drips')
    for i,(x,z) in enumerate(((.27,.255),(-.22,.285),(.23,.30))): q=np.hypot(X-x,Z-z)/(.009*(.8+.5*t.noise(80,2,60+i))); m=(q<1)*(Y<-.325); t.lay(m,((.62,.30,.36),(.55,.56,.50),(.35,.52,.48))[i],.45); t.H+=m*np.sqrt(np.clip(1-q*q,0,1))*2.4e-3
keep=M('crt','marquee','lens_red'); t.smudges(1-.7*keep,.12); t.grime(1-.85*keep-.25*M('btn_.*','ball.*'),.78); t.dust(1-.8*keep,.50 if setn=='cabinet' else .34,low=.12)
if setn=='front': m=Pt('(bez_board|bez_mold|bez_ret)')*(1-ss(.0,.05,BS)); t.lay(m*ss(.3,.6,t.noise(40,4,80))*.55,(.30,.26,.21),.95,name='dust')
t.save(out,'ArcadeCabinet_'+setn.capitalize(),masks=MK); print('done %.1f'%(time.time()-t0))
