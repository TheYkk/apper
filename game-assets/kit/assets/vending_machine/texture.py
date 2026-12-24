import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from art import *
from propkit import _fbm
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=21); prep(t); K={'cabinet':.9,'door':1.1,'inside':2.2,'glass':1.2}[setn]; t.rescale(K); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; MK=['--masks'] if '--masks' in sys.argv else []
RU=(.17,.062,.02); GR=(.075,.065,.048); F=FR; RX=.315
def D(rx,im,x,y,z,w,h=None,n=FR,up=UP,**k): dec(t,rx,im,(x,y,z),n,up,w,h,**k)
# ======================================================================= glass
if setn=='glass':
    t.lay(np.ones(t.n,f32),(.55,.62,.60),.06); al=np.full(t.n,.035,f32); front=t.N[:,1]<-.5; back=t.N[:,1]>.5; rim=~(front|back); al[rim]=.6; t.C[rim]=(.05,.16,.13)
    e=np.minimum(np.minimum(X+.396,.151-X),np.minimum(Z-.624,1.591-Z)); n=t.noise(14,5,1); n2=t.noise(70,4,2)
    g=(1-ss(0,.050,e*(.55+.9*n)))*front; t.lay(g,(.10,.085,.06),.7,name='grime'); al=np.maximum(al,g*.62)
    # wiped cloth arcs, dust film and dried drops
    arc=np.zeros(t.n,f32)
    for i,(cx,cz,r) in enumerate(((-.30,.80,.28),(.05,.95,.34),(-.2,1.25,.30))):
        r_=np.hypot(X-cx,Z-cz); Q=np.stack([r_*420,np.full(t.n,i*9.,f32),np.arctan2(Z-cz,X-cx)*2],1).astype(f32); arc=np.maximum(arc,ss(.52,.75,_fbm(np.ascontiguousarray(Q),1.,1.,1.,2,40+i,.5))*ss(r,r*.8,r_)*ss(r*.45,r*.6,r_))
    f=front*(arc*.13+ss(.35,.8,n)*.055+ss(.62,.72,n2)*.04); t.lay(front*ss(.02,.10,f),(.62,.60,.55),.45,name='wipe_marks'); al=np.maximum(al,f)
    # hand and finger smears at grab height, one full hand print
    for hx,hz,rot in((-.05,1.02,.3),(-.27,.86,-.25)):
        for k,(dx,dz,a,b) in enumerate(((0,0,.036,.040),(-.034,.062,.0085,.026),(-.012,.074,.009,.029),(.011,.072,.009,.028),(.033,.058,.008,.024),(-.056,.012,.010,.024))):
            x=(X-hx)*math.cos(rot)+(Z-hz)*math.sin(rot)-dx; z=-(X-hx)*math.sin(rot)+(Z-hz)*math.cos(rot)-dz; q=np.hypot(x/a,z/b); rid=.55+.45*np.sin(np.hypot(x,z+.02)*2*np.pi/.0013); m=front*(1-ss(.75,1.02,q))*(.35+.65*rid)*ss(.32,.6,t.noise(60,3,50+k))
            t.lay(m*.9,(.66,.63,.57),.5,name='hand_print'); al=np.maximum(al,m*.26)
    s=t.scratches(330,4,4,.86); t.lay(s*front,(.8,.8,.78),.4,add_h=-2e-5,name='scratches'); al=np.maximum(al,s*front*.15)
    # key scratched tag
    a=img(120,60); a.d.line([(120,560),(260,150),(420,560)],fill='#fff',width=9); a.d.line([(190,380),(370,360)],fill='#fff',width=7); a.d.line([(560,140),(550,560)],fill='#fff',width=9); a.d.line([(560,150),(740,300),(560,340),(760,560)],fill='#fff',width=8); a.text(100,34,'99',22,'#fff',PEN)
    b=np.zeros(t.n,f32); L0=dict(t.layers); D('glass',a.im,.045,-.389,.735,.12,rough=.6,name='tag',opacity=.8); b=t.layers.get('tag',b); al=np.maximum(al,b*.55)
    st=lambda im,x,z,w,**k:D('glass',im,x,-.389,z,w,rough=.38,height=1e-4,name='stickers',**k)
    a=img(120,46,'#ffd23b',14); a.rect(1.5,1.5,117,43,None,'#8a1030',1.2); a.text(60,14,'NO REFUND WITHOUT RECEIPT',8,'#8a1030'); a.text(60,27,'Sold out? Pick another code.',8,'#1a1020',MED); a.text(60,38,'Tilting may cause injury',7,'#1a1020',MED); st(a.im,-.315,.665,.125,wear=.22)
    a=img(60,60,ppm=16); a.circ(30,30,29,'#1b7f3f'); a.circ(30,30,25,'#f5f2e6'); a.text(30,21,'FRESH',11,'#1b7f3f'); a.text(30,33,'REFILLED',8,'#111'); a.text(30,43,'14 Nov',10,'#1b2f7a',HAND); st(a.im,.105,1.545,.062,wear=.25,rot=9)
    a=img(150,40,'#c5101f',14); a.text(75,14,'SMILE!',16,'#fff',f2('Bangers')); a.text(75,31,'CAMERA RECORDING 24 H',8.5,'#fff'); st(a.im,-.318,1.565,.12,wear=.2)
    if 'stickers' in t.layers: al=np.maximum(al,t.layers['stickers']); 
    # torn sticker remains
    q=np.maximum(np.abs(X-.09)-.030,np.abs(Z-.90)-.02); m=front*(q<0)*ss(.50,.53,t.noise(34,4,60)); t.lay(m,(.74,.71,.63),.9,add_h=1e-4,name='glue_residue'); al=np.maximum(al,m*.92)
    al[back]=.02; al=np.clip(al,0,1); t.save(out,'VendingMachine_Glass',masks=bool(MK)); save_opacity(t,out,'VendingMachine_Glass',al); print('glass done %.1f'%(time.time()-t0)); sys.exit()
# ======================================================================= 1 base coats
NAVY=hexc('#143a52'); RED=hexc('#b9161f')
t.paint(M('cab_paint'),NAVY,.36,peel=7e-5,var=.05); t.paint(M('door_paint'),RED,.30,peel=7e-5,var=.045); t.paint(M('pay_black'),hexc('#17191c'),.42,peel=5e-5)
metals(t,trim_alu=((.66,.66,.65),.34,.05,None),galv=((.55,.56,.56),.42,.07,None),fins=((.52,.52,.50),.5,.12,None),key_steel=((.60,.60,.58),.30,.05,None),can_alu=((.74,.74,.74),.24,.03,None))
cr,cid=t.cells(60,3); t.lay(M('galv')*.55,np.array([.54,.56,.58],f32)*(.72+.55*cid)[:,None],.30+.25*cid)
plastics(t,dict(black_plastic=('#17181a',.46,6e-5),grey_plastic=('#83878a',.5,5e-5),rubber=('#151515',.8,5e-5),label_white=('#e8e5da',.38),liner=('#c9ccc8',.45),motor_white=('#d9d6c8',.5),tray_white=('#d4d6d2',.35),rail_grey=('#b9bcbc',.42),cable_black=('#161617',.55),
    smoke=('#0d0f11',.13,0),push_plate=('#c9ccd0',.35),key_red=('#b3170f',.35),key_green=('#0e7a35',.35),card_blue=('#1660c0',.3),card_lcd=('#07131f',.1,0),display=('#050607',.08,0),lightbox=('#e8dcc0',.16,0),led_white=('#f6f8ff',.3,0),led_green=('#1be05a',.2,0),bill_green=('#1f9a4a',.25,0),
    money=('#b9c39a',.8,2e-5),cap_blue=('#1a62c0',.4),cap_white=('#e8e6de',.4),cap_red=('#c01420',.4),pet_water=('#bcdcec',.09,0),pet_tea=('#a8480c',.09,0),pet_cola=('#1a0a05',.08,0),foil=('#c8c8c8',.3,0)))
brush(t,M('steel','key_steel','trim_alu'),0,.45); t.Em[M('led_white')]=(1.,.98,.9); t.Em[M('led_green')]=(.05,1.,.2); t.Em[M('bill_green')]=(.04,.75,.2)
for q in('top_screws','side_bolts','back_screws'): pass
screws(t,'(top_screws|bin_screws|kick_screws)',.0030,kind='cross'); screws(t,'(win_|header_|note_|coin_|cup_)screws',.0022,kind='mix'); screws(t,'pay_screws',.0026,.0008,'torx')
# ======================================================================= 2 artwork
if setn=='cabinet':
    s=sideart()
    for sg in(-1,1): D('cab_(shell|side_ribs|belt)',s,sg*.46,.0325,.950,.60,1.44,(sg,0,0),rough=.30,height=1.0e-4,wear=.27,depth=.012,name='side_graphic')
    for sg in(-1,1):
        a=img(96,60,'#efeee6'); a.rect(0,0,96,60,outline='#141414',lw=.8); a.rect(0,0,96,13,'#c9200f'); a.text(48,6.7,'WARNING',9.5,'#fff'); a.text(54,22,'TIP OVER HAZARD',8,'#141414'); [a.text(30,33+i*8,q,6,'#141414',MED,'lm') for i,q in enumerate(('Never rock or tilt.','Machine can fall and','cause serious injury.'))]; a.warn(15,42,12); D('cab_shell',a.im,sg*.46,-.255,1.58,.075,n=(sg,0,0),rough=.33,height=1e-4,wear=.24,depth=.006)
    a=img(110,70,'#c8c9c6',16); a.rect(1,1,108,68,outline='#1a1a1a',lw=.6,r=1.5); a.rect(1,1,108,12,'#1a1a1a',r=1.5); a.text(55,7,'HALDEN VEND  HV-540',7.5,'#dcdcd6')
    for i,(k,v) in enumerate((('MODEL','HV-540 COMBI'),('SERIAL','540-0088213'),('SUPPLY','230 V~ 50 Hz 3.1 A'),('COOLANT','R290  0.145 kg'),('MASS','286 kg'),('BUILT','2016 / wk 34'))): a.text(6,20+i*8,k,5.6,'#1a1a1a',MED,'lm'); a.text(36,20+i*8,v,6,'#1a1a1a',MONO,'lm')
    BK=(0,1,0); D('back_upper',a.im,-.24,.383,1.62,.13,n=BK,rough=.4,metal=.6,height=2e-4,wear=.1)
    a=img(100,100); a.warn(50,56,52,kind='bolt'); D('back_plate',a.im,.28,.383,1.17,.085,n=BK,rough=.33,height=9e-5,wear=.25)
    a=img(180,110,'#f0c419',10); a.rect(2,2,176,106,None,'#141414',1.2); a.text(90,18,'KEEP 15 CM CLEAR',15,'#141414'); a.text(90,40,'Compressor intake. Do not block',9.5,'#141414',MED); a.text(90,54,'or store anything behind machine.',9.5,'#141414',MED); a.text(90,78,'CLEAN COIL EVERY 6 MONTHS',9.5,'#141414'); a.text(90,94,'last: 03/23  K.B.',12,'#1b2f7a',HAND); D('back_plate',a.im,.02,.383,1.075,.18,n=BK,rough=.35,height=1e-4,wear=.24)
    a=img(200,60); a.text(100,30,'UNIT 0413',44,'#1a1c1c','SairaStencilOne'); D('back_upper',a.im,.08,.383,1.46,.34,n=BK,rough=.6,wear=.42)
    a=img(240,60); a.text(120,30,'fan noisy, belt ordered',34,'#1c1c20','PermanentMarker'); D('back_plate',a.im,-.12,.383,.62,.30,n=BK,rough=.5,wear=.3)
    a=img(120,40); a.text(60,20,'230 V~  10 A',14,'#d9d9d4'); D('inlet',a.im,.32,.396,.352,.055,n=BK,rough=.5)
if setn=='door':
    D('header_panel',header(),0,-.385,1.722,.840,.158,rough=.16,depth=.004,name='header_art'); hp=Pt('header_panel')&(t.N[:,1]<-.5); lamp=.62+.38*np.exp(-((Z-1.722)/.05)**2)-.18*ss(.33,.42,np.abs(X)); t.Em[hp]=(t.C*lamp[:,None]*.85)[hp]
    # door stripes and slogans
    a=img(900,230,ppm=5); 
    for i,c in enumerate(('#fff0c0','#ffd95c','#ffb52e','#ff8a24')): a.poly([(0,40+i*30),(560,40+i*30),(700,0+i*30-60),(900,0+i*30-60),(900,18+i*30-60),(706,18+i*30-60),(566,60+i*30),(0,60+i*30)],c)
    D('door_main',a.im,0,-.3945,.560,.92,.235,rough=.30,height=8e-5,wear=.30,depth=.004)
    a=img(190,46,ppm=16); a.text(95,24,'PUSH',34,'#9c1018'); a.poly([(14,12),(34,12),(24,34)],'#9c1018'); a.poly([(156,12),(176,12),(166,34)],'#9c1018'); D('bin_push',a.im,-.130,-.3925,.415,.180,rough=.35,wear=.40,height=-1.2e-4)
    # vacuum fluorescent display
    a=img(178,46,ppm=16); 
    for r_,s_ in enumerate(('MAKE SELECTION','CREDIT    2.50')): [a.text(8+i*11.7,14+r_*19,c,14,'#54ffd2',f2('VT323')) for i,c in enumerate(s_)]
    D('display_lcd',a.im,RX,-.4035,1.508,.178,.046,rough=.08,emis=1.0,name='display'); m=Pt('display_lcd'); gx=np.minimum(np.abs(((X-RX+.089)/.0117)%1-.5),1)
    t.Em+=(m*(t.N[:,1]<-.5)*.012)[:,None]*np.array([.2,1,.8],f32)
    for i,ch in enumerate('123456789'):
        a=img(38,28,ppm=22); a.text(19,14,ch,17,'#101214'); D('keys_num_%d$'%i,a.im,RX-.069+(i%3)*.046,-.410,1.4335-(i//3)*.039,.034,rough=.5,height=-1.5e-4,wear=(.42 if ch in'124' else .2),depth=.004,cosmin=.8)
    def key(p,tx,x,z,c='#101214',s=17): a=img(38,28,ppm=22); a.text(19,14,tx,s,c); D(p,a.im,x,-.410,z,.034,rough=.5,height=-1.5e-4,wear=.24,depth=.004,cosmin=.8)
    key('keys_num_9$','0',RX-.023,1.3165); [key('keys_let_%d$'%i,c,RX+.069,1.4335-i*.039) for i,c in enumerate('ABC')]; key('key_e$','D',RX+.069,1.3165); key('key_clr$','CLR',RX-.069,1.3165,'#fff',11); key('key_ok$','OK',RX+.023,1.3165,'#fff',13)
    a=img(236,905,ppm=8); wy=lambda z:(1.115+.4525-z)*1000; W_='#e9e4d4'; a.text(118,wy(1.5475),'SELECT  >  PAY  >  ENJOY',9.5,W_); a.text(118,wy(1.281),'1  enter code    2  pay',7.5,'#ffb52e'); a.rect(9,wy(1.560),218,wy(.655)-wy(1.560),None,'#ffb52e',.7,r=6)
    a.text(118,wy(1.006),'NOTES  5  10  20      COINS  0.10 to 2.00',7,W_,MED); a.text(118,wy(.814),'COIN RETURN',9.5,W_); a.poly([(110,wy(.800)),(126,wy(.800)),(118,wy(.789))],'#ffb52e'); a.text(118,wy(.676),'HALDEN VEND',7,'#8c8d8a'); D('pay_plate',a.im,RX,-.398,1.115,.236,.905,rough=.42,height=4e-5,wear=.24,depth=.004)
    a=img(72,38,ppm=20,bg='#07131f'); a.text(36,10,'TAP CARD',10,'#e8f4ff'); a.text(36,26,'READY',12,'#46e07a'); [a.d.arc([(6-r)*20,(24-r)*20,(6+r)*20,(24+r)*20],-45,45,fill='#e8f4ff',width=24) for r in(3,6,9)]; D('card_screen',a.im,RX-.042,-.4214,1.224,.072,.038,rough=.08,emis=.9,name='display')
    a=img(110,30,ppm=16); a.text(36,8,'PAYLO',8,'#e9e4d4'); a.poly([(76,6),(90,6),(83,16)],'#ffb52e'); D('card_body',a.im,RX-.042,-.4205,1.180,.090,rough=.4,wear=.2,depth=.012)
    a=img(74,104,'#e8e5da',16); [a.rect(6,6+i*24,62,20,c,r=3) for i,c in enumerate(('#1b4fa0','#d9561a','#1a8a55','#2b2b30'))]; [fit(a,37,16+i*24,q,10,'#fff',f,54,'mm') for i,(q,f) in enumerate((('PAYLO',f2('Righteous')),('ORBICARD',f2('Audiowide')),('KASHA',f2('Bungee')),('TAP + GO',BOLD)))]; D('logo_plate',a.im,RX+.067,-.4005,1.205,.074,.104,rough=.3,wear=.17)
    a=img(108,30,ppm=16); a.text(54,9,'INSERT NOTE FACE UP',7,'#e9e4d4'); a.rect(38,15,32,13,None,'#e9e4d4',.6); a.circ(54,21.5,4,None,'#e9e4d4',.6); D('bill_body',a.im,RX-.036,-.4365,1.097,.094,rough=.4,wear=.15,depth=.01)
    a=img(65,140,ppm=16,bg='#b9c39a'); a.rect(3,3,59,134,None,'#3f5a30',.9); a.circ(32,70,21,'#97a878','#3f5a30',.8); a.text(32,70,'20',22,'#2c4420',f2('AbrilFatface')); [a.line([(6+i*3.4,8),(6+i*3.4,34)],'#6d8258',.35) for i in range(16)]; [a.circ(32,70,24+i*1.6,None,'#6d8258',.25) for i in range(5)]; a.text(32,20,'20',12,'#2c4420'); a.text(32,120,'TWENTY MARKEN',5.6,'#2c4420'); D('bill_note',a.im,RX-.036,-.430,1.071,.065,.075,n=(0,0,1),up=(0,1,0),rough=.85,depth=.02)
    a=img(62,102,ppm=16); a.text(31,8,'COINS',9,'#17191c'); a.text(31,96,'PRESS TO RETURN',5,'#17191c'); a.poly([(12,42),(18,37),(18,47)],'#17191c'); a.poly([(50,42),(44,37),(44,47)],'#17191c'); D('coin_plate',a.im,RX+.070,-.4035,1.075,.062,.102,rough=.4,metal=.1,height=-6e-5,wear=.2)
    a=img(96,150,'#e8e5da',14); a.rect(0,0,96,18,'#8a1030'); a.text(48,9.5,'NEED HELP?',10.5,'#fff'); [a.text(48,28+i*9.5,q,6.6,'#17191c',MED) for i,q in enumerate(('Lost money or stuck','product? Call or text','the operator, quote'))]; a.text(48,58,'MACHINE 0413',10,'#17191c'); a.text(48,72,'555 0142',17,'#8a1030'); r=np.random.default_rng(4); a.rect(27,84,42,42,'#ffffff'); 
    for i in range(19):
        for j in range(19):
            if r.random()<.5 or (i in(0,6) and j<7): a.rect(29+i*2,86+j*2,2,2,'#111')
    for u,v in((29,86),(53,86),(29,110)): a.rect(u,v,14,14,'#111'); a.rect(u+2,v+2,10,10,'#fff'); a.rect(u+4,v+4,6,6,'#111')
    a.text(48,137,'scan for refund',6.5,'#17191c',MED); D('info_plate',a.im,RX+.058,-.3995,.915,.096,.150,rough=.34,wear=.17)
    a=img(236,330,ppm=9); a.rect(6,6,224,318,'#12344a','#ffd95c',1,r=6); burst(a,118,150,10,200,24,'#1c4a66'); a.rect(6,6,224,318,None,'#ffd95c',1.4,r=6)
    c=canart('cola').crop((0,0,800,960)).resize((620,1050)); g=np.asarray(c).astype(f32); sh_=.45+.75*np.sin(np.linspace(.25,2.9,620))**.8; g[...,:3]=np.clip(g[...,:3]*sh_[None,:,None],0,255); c=Image.fromarray(g.astype(np.uint8)).rotate(-8,expand=True,resample=Image.BICUBIC); a.im.alpha_composite(c,(690,660)); outline(a,118,40,'ICE COLD',38,'#fff8e6',f2('Bangers'),'#c5101f',2.5,shadow='#07131f'); a.circ(48,226,33,'#ffd23b'); a.text(48,216,'ONLY',12,'#8a1030'); a.text(48,235,'1.80',23,'#8a1030'); outline(a,118,298,'KOLVO',30,'#ffffff',f2('Lobster'),'#5a0610',1.6)
    D('note_panel',a.im,RX,-.397,.455,.236,.330,rough=.28,wear=.24,depth=.004,height=6e-5)
    a=img(60,22,ppm=16); a.text(30,11,'LOCKED',9,'#17191c'); D('lock_dish',a.im,RX-.05,-.4005,.8495,.05,rough=.5,metal=.2,wear=.3)
    a=img(150,100,'#f4e27a',12); a.text(75,24,'B4 is EMPTY',24,'#1b2f7a',HAND); a.text(75,52,'refill on friday',20,'#1b2f7a',HAND); a.text(100,80,'- Tom',20,'#1b2f7a',PEN); D('door_main',a.im,.40,-.3945,.255,.055,rough=.85,height=2e-4,wear=.0,depth=.004,rot=-6) if False else None
    a=img(80,80,ppm=12); a.circ(40,40,39,'#111'); a.circ(40,40,36,'#ff5fa8'); star(a,40,40,26,'#fff',5,.45); a.text(40,43,'WOW',12,'#111',f2('Bangers')); D('door_main',a.im,-.405,-.3945,.560,.052,rough=.35,height=1e-4,wear=.27,depth=.004,rot=14)
if setn=='inside':
    P4=[-.39+.0669+i*.13375 for i in range(4)]; P7=[-.39+.0382+i*.07643 for i in range(7)]; TZ=[1.415,1.232,1.052,.828,.640]
    # flexible foil bags: planar art front and back plus crimps, wrinkles
    B=dict(red=('KRONK','SEA SALT CHIPS','#e01f26','#8a0c14','#ffd23b',2,f2('Bangers'),'chips','CRUNCH!'),yel=('PUFFLO','CHEESE PUFFS','#ffb400','#d96a00','#ff4a1a',3,f2('Shrikhand'),'chips','CHEESY'),grn=('KRONK','DILL PICKLE','#3aa53a','#125a1c','#e8ff5a',9,f2('Bangers'),'chips','SOUR!'),blu=('PUFFLO','SEA SALT','#1e62d0','#0c2c7a','#ffe23a',11,f2('Shrikhand'),'chips','LIGHT'),
        pop=('POPKO','BUTTER POPCORN','#2456c8','#122a6e','#ffd23b',4,f2('Bungee'),'pop','FRESH'),coo=('CRUMBO','CHOCO COOKIES','#6b3a1c','#3a1c0c','#ffc46b',5,f2('Lobster'),'cookie','NEW'),nut=('NUTTZ','ROASTED PEANUTS','#1f8a4a','#0c4a26','#ffd23b',6,f2('Bangers'),'nut','CRUNCH!'),gum=('GUMZ','FRUIT GUMS','#d62f8a','#7a1452','#7affd0',7,f2('Bungee'),'gum','YUM'))
    def foilbag(p,front_,back_,w,h,z0,tl=None):
        """p: exact part id name; local frame from part centre"""
        i=pids(t,p)
        if not i: return
        c=t.pc[i[0]]; up=UP; nn=np.array([0,-1.,0],f32)
        if tl: 
            rx=math.radians(17); nn=np.array([.10,-math.cos(rx),-math.sin(rx)],f32); up=(.07,-math.sin(rx),math.cos(rx))
        else: c=np.array([c[0],c[1],z0+h/2],f32)
        dec(t,p,back_,c,-nn,up,w*1.02,h*1.01,depth=.05,cosmin=.0,rough=.26); dec(t,p,front_,c,nn,up,w*1.02,h*1.01,depth=.05,cosmin=-.02,rough=.26)
        s=texels(t,p); u=(t.P[s]-c)@(np.asarray(up,f32)/np.linalg.norm(up)); e=ss(h/2-.018,h/2-.010,np.abs(u)); r=t.R[s]
        t.H[s]+=e*np.sin(t.P[s,0]*2*np.pi/.0022)*7e-5*1.0; t.R[s]=r+(.32-r)*e
        d=(t.P[s,0]-c[0])/w; rad=np.maximum(0,ss(.10,.5,np.abs(u)/h))*(1-e); wr=_fbm(np.ascontiguousarray(np.stack([(d*9+i[0]*3.1),np.full(len(s),i[0],f32),u*22],1).astype(f32)),1.,1.,1.,3,5,.55)-.5; wr2=1-np.abs(_fbm(np.ascontiguousarray(np.stack([d*16+i[0],np.full(len(s),i[0]*2.,f32),u*70],1).astype(f32)),1.,1.,1.,2,8,.5)*2-1)
        t.H[s]+=(wr*2.6e-3+wr2**4*9e-4*(.4+rad))*(1-e*.8); t.C[s]*=(1-.22*ss(.55,.9,wr2)*(1-e))[:,None]; t.M[s]=.35
    for k,(nm,sub,c0,c1,ac,sd,fo,kd,tg) in B.items():
        f_=bagart(nm,sub,c0,c1,ac,sd,fo,kd,tg); b_=bagback(c0,c1,nm,sd); a4=k in('red','yel','grn','blu'); w,h,z=((.114,.152,TZ[0]+.006) if a4 else(.106,.136,TZ[1]+.006))
        for j in range(3): foilbag(f'bag_{k}_{j}$',f_,b_,w,h,z,tl=(k=='yel' and j==0))
    for k,q in dict(a=('MOOBLE','#5a1fb0','#2c0c62','#ffd23b',1),b=('KRUNCHO','#d01c1c','#6a0a0a','#ffffff',2),c=('CARMELLO','#e08a12','#7a3d04','#fff6d8',3),d=('MINTIK','#0f9a86','#04473e','#e8fff6',4),e=('NOUGO','#1c4fc0','#0a1f5a','#ffd23b',5),f=('BERRYX','#c81c74','#5e0836','#c8ffe6',6)).items():
        im=barart(*q); [foilbag(f'bar_{k}_{j}$',im,im,.054,.128,TZ[2]+.005) for j in range(3)]
    rr=lambda j:(j*.37+.03)%1*.16-.08+.25
    for k in('cola','lime','oran','ener'):
        wrap(t,f'can_{k}_',canart(k),TZ[4]+.0145,TZ[4]+.1200,rot=rr,rough=.24,metal=.55); wrap(t,f'can_{k}_',grad(200,9,[(0,{'cola':'#5a0610','lime':'#064a22','oran':'#a83200','ener':'#0a0b12'}[k]),(1,{'cola':'#7d0a14','lime':'#0a6a34','oran':'#d64a00','ener':'#0a0b12'}[k])]).im,TZ[4]+.1200,TZ[4]+.1290,nmax=.9,rough=.24,metal=.6)
    for k in('water','tea','cola'): wrap(t,f'bot_{k}_',botart(k),TZ[3]+.0465,TZ[3]+.0980,rot=rr,rough=.30,height=1e-4)
    # liquid level, ribs and highlights painted into the PET
    zz=Z-TZ[3]; w=M('pet_water'); t.lay(w*(zz>.128),(.72,.84,.90),.06); t.lay(M('pet_tea','pet_cola')*(zz>.132),(.55,.50,.42),.07); lv=(np.abs(zz-.130)<.0012); t.lay(M('pet_.*')*lv*.8,(.85,.88,.9),.1)
    cp=M('cap_.*'); s=np.flatnonzero(cp); an=np.arctan2(Y[s]-t.pc[t.pid[s],1],X[s]-t.pc[t.pid[s],0]); t.H[s]+=np.sin(an*40)*2.5e-4*(np.abs(t.N[s,2])<.5); co=ss(.50,.75,t.noise(90,3,70)); t.lay(M('pet_.*')*ss(.60,.68,t.noise(190,2,71))*.35,t.C*1.2+.1,.05,add_h=1.2e-4,name='condensation')
    # price rails: coloured strip, code and price for each column
    pr=[('A',4,(2.2,2.2,2.4,2.0)),('B',4,(1.9,2.5,2.1,1.6)),('C',7,(1.2,1.2,1.4,1.1,1.3,1.2,1.5)),('D',7,(1.5,1.5,1.8,1.6,2.0,1.8,2.0)),('E',7,(1.8,1.8,1.6,1.6,1.7,2.6,2.6))]; nr=(0,-.988,-.15)
    for r_,(L_,n_,ps) in enumerate(pr):
        px=P4 if n_==4 else P7
        for i,p_ in enumerate(ps):
            a=img(52,24,'#fbf7ea',22); a.rect(0,0,19,24,'#8a1030'); a.text(9.5,12.5,f'{L_}{i+1}',14,'#ffffff'); a.text(35,12.5,f'{p_:.2f}',14,'#141414'); 
            if (r_,i) in((1,3),(3,5)): a=img(52,24,'#ffe23a',22); a.rect(0,0,19,24,'#141414'); a.text(9.5,12.5,f'{L_}{i+1}',14,'#ffe23a'); a.text(35,8,'NEW',7,'#c01020'); a.text(35,17,f'{p_:.2f}',10,'#141414')
            D(f'price_rail_{r_}$',a.im,px[i],-.3085,TZ[r_]+.0115,.050,.0215,n=nr,depth=.006,rough=.3,height=1.2e-4,cosmin=.6,rot=0 if (i+r_)%5 else 2)
    pv=Pt('tray')*(t.up>.8); q=np.hypot((X+.38)%.03-.015,(Y)%.03-.015); t.lay(pv*(1-ss(.0045,.0052,q))*(Z>.7),(.012,.012,.012),.9,add_h=-5e-4)
print('base+art %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 3 wear
low=1-ss(.10,.45,Z)
if setn!='inside':
    pd=M('cab_paint','door_paint'); hot=np.exp(-(((X-.13)/.30)**2+((Z-.41)/.16)**2))*(Y<-.38)
    t.chips(pd,.50,primer=(.38,.37,.34),rust=.6,flat=.05,bias=low*.10+hot*.04); t.chips(M('pay_black'),.42,primer=(.30,.30,.29),rust=.2,flat=-.05)
    t.lay(t.scratches(230,1,6,.82)*(pd|M('pay_black'))*.5,t.C*1.35+.06,.55,add_h=-2.5e-5,name='scratches')
    # long gouges from trolleys on the sides
    if setn=='cabinet':
        for i,(z,y0,y1,sl) in enumerate(((.62,-.2,.2,.05),(.655,-.12,.27,.03),(.34,-.28,.05,-.04),(1.12,.05,.33,.02))):
            zc=z+sl*(Y-y0)+(t.noise(9,2,80+i)-.5)*.01; m=pd*(1-ss(.0009,.0022,np.abs(Z-zc)*(.5+t.noise(80,2,90+i))))*ss(y0,y0+.05,Y)*ss(y1,y1-.08,Y)*(np.abs(t.N[:,0])>.8)*((X>0)==(i%2==0)); t.lay(m,(.42,.41,.39),.4,.9,add_h=-1.6e-4,name='gouges')
    hd=np.clip(sum(np.exp(-(((X-a)/.05)**2+((Z-b)/.05)**2)) for a,b in((.315,1.375),(.279,1.07),(.385,1.06),(.265,.915),(-.13,.415),(.315,.74))),0,1)*(Y<-.38)
    t.lay(hd*M('pay_black','black_plastic')*ss(.35,.65,t.noise(26,4,30))*.35,t.C*1.7+.02,.26,name='hand_polish')
wear_plastic(t,M('.*plastic','rubber','cable_black','label_white','push_plate','key_red','key_green','smoke','rail_grey','tray_white','motor_white','card_blue'),.5,.55 if setn=='door' else .3)
wear_metal(t,M('steel','key_steel','trim_alu','galv','zinc','steel_dark','screw','brass','chrome','copper','alu','fins'))
sm=M('smoke'); t.lay(sm*t.scratches(300,8,5,.80)*.45*(Z<.6),(.20,.20,.20),.5,add_h=-2e-5,name='scratches')
r=ss(.62,.76,t.noise(24,5,22)+t.crev*.16+low*.14+(t.rnd-.5)*.2); t.rust(r*M('zinc','screw','steel_dark')*.8,.09)
if setn=='cabinet':
    t.lay(M('galv')*ss(.55,.72,t.noise(14,5,24)+t.crev*.1)*.5,(.68,.68,.65),.85,.15,add_h=2e-5,name='white_rust'); t.rust(ss(.66,.78,t.noise(12,5,25)+t.crev*.15+low*.12)*M('galv')*.8,.12)
    for sg in(-1,1):
        for y in(-.300,.355):
            for i,z in enumerate((.42,1.02,1.62)): drip(t,'cab_shell',1,y,.006,z-.003,.14,RU,.8,i+int(y*10)+sg*7,420,nrm=(sg,0,0))
        for i in range(4): drip(t,'cab_shell',1,-.24+i*.18,.085,1.812,.42,GR,.38,20+i+sg,130,nrm=(sg,0,0))
        t.rust(Pt('cab_shell')*(t.N[:,0]*sg>.6)*(1-ss(.055,.135,Z+(t.noise(18,5,33)-.5)*.13))*.85,.12)
    for i in range(7): drip(t,'back_plate',0,-.3+i*.1,.045,1.24,.35,GR,.4,40+i,130)
    for x in(-.385,.385):
        for i,z in enumerate((.68,.95,1.23,1.73)): drip(t,'(back_plate|back_upper)',0,x,.009,z-.006,.12,RU,.7,60+i,380)
    t.lay(M('fins')*1.,t.C*(.55+.45*np.sign(np.sin(X*2*np.pi/.0024)))[:,None]); t.lay(M('fins','steel_dark','copper')*Pt('(cond|grille)')*ss(.42,.66,t.noise(26,5,36))*.85,(.24,.22,.19),.95,0,add_h=2e-4,name='lint')
    tp=Pt('cab_(top_cap|shell)')*(t.up>.7)*(Z>1.8)
    for x,y,r_ in((-.2,.12,.045),(.18,-.05,.040)): q=np.hypot(X-x,Y-y); t.lay(tp*(1-ss(.0015,.0035,np.abs(q-r_)))*ss(.4,.6,t.noise(30,3,37))*.7,(.09,.06,.035),.5,name='cup_rings')
if setn=='door':
    for i,(x,w_) in enumerate(((-.3,.09),(0,.12),(.3,.10))): drip(t,'door_main',0,x,w_,.292,.16,GR,.45,10+i,150,nrm=FR)
    drip(t,'door_main',0,-.12,.27,.603,.09,GR,.4,14,130,nrm=FR); drip(t,'pay_plate',0,.279,.05,1.02,.09,GR,.35,15,200)
    # dried soda spill down the front under the bin and window
    for i,(x,z,l) in enumerate(((-.31,.60,.32),(-.292,.60,.24),(.045,.60,.27))): xc=x+.004*np.sin(Z*38+i); m=Pt('(door_main|bin_trim|kick$)')*(t.N[:,1]<-.6)*(1-ss(.0028,.0042,np.abs(X-xc)))*(Z<z)*(Z>z-l); t.lay(m*.72,(.05,.014,.006),.14,add_h=5e-5,name='soda_drips'); q=np.hypot(X-xc,(Z-(z-l))*.8); t.lay(Pt('(door_main|kick$)')*(t.N[:,1]<-.6)*(1-ss(.0045,.006,q))*.85,(.04,.010,.005),.12,add_h=9e-5,name='soda_drips')
    # chewing gum and shoe scuffs low down
    kf=(Z<.30)*(t.N[:,1]<-.5)
    for i,(x,z) in enumerate(((.21,.262),(-.40,.275),(.395,.30))): q=np.hypot(X-x,Z-z)/(.009*(.8+.5*t.noise(80,2,60+i))); m=(q<1)*(Y<-.38); t.lay(m,((.62,.30,.36),(.55,.56,.50),(.62,.30,.36))[i],.45); t.H+=m*np.sqrt(np.clip(1-q*q,0,1))*2.4e-3
    sc=t.warp(12,.03,2,66).noise(16,3,67,sq=(.6,1,5)); t.lay(kf*ss(.66,.76,sc)*ss(.50,.62,t.noise(7,3,68))*M('steel','door_paint')*.5,(.018,.017,.016),.55,name='shoe_scuffs')
    t.rust(Pt('(kick|door_main)')*(1-ss(.100,.150,Z+(t.noise(20,5,34)-.5)*.10))*.8,.10); t.lay(M('smoke')*Pt('bin')*hd*0,(0,0,0))
    fingerprints(t,[((RX-.069+i%3*.046+.006*math.sin(i*7),-.410,1.4335-i//3*.039+.005*math.cos(i*5)),FR) for i in range(9)],'keys_',1,.5,.009); rg=np.random.default_rng(9)
    fingerprints(t,[((RX+rg.uniform(-.08,.08),-.4035,1.508+rg.uniform(-.015,.015)),FR) for i in range(6)]+[((-.13+rg.uniform(-.2,.2),-.388,.42+rg.uniform(-.07,.07)),FR) for i in range(14)],'(display_lcd|bin_flap)',2,.8,.011)
if setn=='inside':
    t.lay(M('liner','tray_white')*ss(.5,.75,t.noise(8,4,30))*.25,(.62,.54,.38),name='yellowing'); t.lay(M('tray_white')*(t.up>.7)*(1-ss(.014,.034,np.hypot(X-.0,Y+.27)*(.6+.8*t.noise(30,4,31))))*(Z<.7)*.8,(.10,.03,.012),.2,name='soda_spill')
print('wear %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 4 dirt
keep=M('display','card_lcd','lightbox','led.*','foil','can_alu','pet_.*','label_white'); t.smudges(1-.6*keep,.10); t.grime(1-.8*keep,.72 if setn!='inside' else .32); t.dust(1-.75*keep,.55 if setn!='inside' else .28,low=.16 if setn!='inside' else 0)
hp=Pt('header_panel'); t.lay(hp*(1-ss(.0,.02,np.minimum(Z-1.647,1.797-Z)*(.5+t.noise(40,4,50))))*.6,(.05,.04,.03),.6,name='grime'); 
if setn=='door':     # dead insects gathered in the lit header
    rg=np.random.default_rng(12); bug=np.zeros(t.n,f32)
    for i in range(16): x=rg.uniform(-.40,.40); z=1.648+abs(rg.normal())*.007; a_=rg.uniform(0,3); u=(X-x)*math.cos(a_)+(Z-z)*math.sin(a_); v=-(X-x)*math.sin(a_)+(Z-z)*math.cos(a_); bug=np.maximum(bug,hp*(np.hypot(u/.0034,v/.0016)<1))
    t.lay(bug,(.02,.013,.008),.6); t.Em*=(1-.95*bug)[:,None]*np.where(hp,1-.55*(1-ss(.0,.02,np.minimum(Z-1.647,1.797-Z)*(.5+t.noise(40,4,50)))),1)[:,None]
if setn=='inside':   # fake bounce of the LED strips so the shelves read lit in any engine
    f_=np.clip(-t.N[:,1],0,1)*.55+.30+.35*np.clip(np.abs(t.N[:,0]),0,1); fall=np.exp(-np.clip(Y+.31,0,1)/.20); side=.75+.5*np.exp(-np.minimum(np.abs(X+.41),np.abs(X-.165))/.07)
    glow=.40*f_*fall*side*np.clip(t.ao*1.3-.1,0,1); m=~M('led_white'); t.Em[m]+=(t.C*np.array([1.,.97,.9],f32)*glow[:,None])[m]
t.save(out,'VendingMachine_'+setn.capitalize(),masks=bool(MK)); print('done %.1f'%(time.time()-t0))
