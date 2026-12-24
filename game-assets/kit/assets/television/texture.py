import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../home_common'))
from homewear import *
from homewear import _fbm
t=start('Television',97,{'cabinet':1.25,'front':1.9}); setn=t.setn; M=t.mat; Pt=t.part; prep(t); X,Y,Z=t.P.T; rg=np.random.default_rng(5)
F=-.19; FY=-.178; ZB=.30; ZT=.80; ZC=.55; B=.17; CX=.247; SX=-.110; SZ=ZC+.006
# ======================================================================= 1 base
metals(t,brass=((.74,.53,.23),.22,.10,(.42,.27,.10)),brass_brushed=((.70,.52,.26),.30,.08,(.45,.31,.13)),steel_brushed=((.60,.58,.54),.32,.05,None),foil=((.78,.78,.78),.22,.04,None))
wd=M('walnut','walnut_dark','walnut_leg')
if wd.any():
    # grain runs around the cabinet: horizontal on top and front edge, vertical on the sides, along the legs
    side=np.abs(t.N[:,0])>.72; Q=getattr(t,'Q',t.P); ob=t.warp(3,.05,2,20).P; P0=np.where(side[:,None],np.stack([Q[:,2],Q[:,1],Q[:,0]],1),Q); lg=M('walnut_leg'); P0[lg]=np.stack([Q[lg,2],Q[lg,0],Q[lg,1]],1); v=P0[:,1]+P0[:,2]*.8
    from texkit import loadtex,_tri
    A=_tri(np.stack([P0[:,0],v,np.zeros(t.n)],1).astype(f32),np.tile(np.array([0,0,1],f32),(t.n,1)),loadtex('dark_wood_diff'),.62,.13); W2=_tri(np.stack([P0[:,0],v,np.zeros(t.n)],1).astype(f32),np.tile(np.array([0,0,1],f32),(t.n,1)),loadtex('black_walnut_veneer_02_diff'),.80,.4)
    G=np.ascontiguousarray(np.stack([P0[:,0]*6,v*520,np.zeros(t.n)],1).astype(f32)); pore=_fbm(G,1.,1.,1.,2,77,.5); col=A*np.array([.80,.92,.88],f32)*.55+W2*np.array([.40,.26,.155],f32)*.55; col*=(.75+.5*ss(.3,.7,t.noise(4,3,21)))[:,None]; t.lay(wd,col,.20); t.lay(wd*ss(.60,.72,pore)*.55,col*.35,.34,add_h=-3.5e-5,name='wood_pores')
    t.lay(M('walnut_dark'),col*.6,.30)
t.base(M('hardboard'),hexc('#6b4a2e'),.82,0,var=.12,grain=1.4e-4,grain_f=500); hb=M('hardboard'); t.lay(hb*ss(.55,.70,t.noise(420,2,22,sq=(1,1,.4)))*.5,(.30,.20,.12),.88,name='hardboard_fibre')
t.paint(M('front_cream'),hexc('#e6dbc0'),.24,peel=2.4e-5,var=.03)
plastics(t,dict(black=('#060606',.9),mask_grey=('#b9b29e',.42,3e-5),crt=('#0a0c0d',.045,0),dial_black=('#141312',.18,1e-5),knob_cream=('#efe5cb',.20,1e-5),mark_red=('#b3211c',.22),speaker_cloth=('#8a6a3a',.92),led_red=('#7a0d0a',.12,0),rubber=('#171514',.8,5e-5),bakelite=('#1b110c',.24,1e-5),paper=('#efe6cf',.85),cord_brown=('#4a3320',.6,3e-5),plug_black=('#1c1410',.32,2e-5),felt=('#2c5a3c',.95),lace=('#efe8d6',.92),photo=('#c9b48e',.15,0),magazine=('#e9dfc6',.30,0)))
brush(t,M('steel_brushed'),2,1.); brush(t,M('brass_brushed'),0,.9); screws(t,'(ctl_scr|leg_scr)',.0020,.0004,'slot'); screws(t,'back_scr',.0025,.0005,'slot')
# ======================================================================= 2 art
if setn=='cabinet':
    a=img(120,78,'#efe6cf',16); a.rect(1.2,1.2,117.6,75.6,None,INK,.5); a.text(60,9,'LUMINETTE TELEVISION',8.4,INK); a.line([(6,14.5),(114,14.5)],INK,.5)
    for i,(k,v) in enumerate((('CHASSIS','21-KD Galaxie'),('SERIAL','L21-63-07745'),('TUBE','21CBP4  110 deg'),('MAINS','117 V 60 Hz 165 W'),('VALVES','6BZ7 6U8 12AU7 6DQ6'),('FUSE','3 A slow blow'))): a.text(6,20.5+i*8.8,k,5.4,INK,MED,'lm'); fit(a,36,20.5+i*8.8,v,6,INK,MONO,78)
    a.d.ellipse([88*16,50*16,114*16,72*16],outline='#2c4f9c',width=14); a.text(101,58,'PASSED',5,'#2c4f9c'); a.text(101,65,'K. Orr',7,'#2c4f9c',HAND); D(t,'back_label',a,(.245,B-.0054,ZC-.020),.120,.078,n=BK,rough=.8,name='paper_label')
    D(t,'back_warn',warnlabel('SHOCK HAZARD',('Mains cord unplugs with the back.','Tube can implode if struck.','Refer service to a dealer.'),150,62,kind='bolt',bg='#e8c23a'),(.235,B-.0054,ZC-.115),.150,.062,n=BK,rough=.6,wear=.14,name='paper_label')
    a=img(120,16,ppm=16); a.text(60,8,'VHF  300 OHM          UHF',7,'#d8c9a4'); D(t,'back_board',a,(.236,B-.006,ZC+.107),.100,n=BK,rough=.7,wear=.18); a=img(120,14,ppm=16); [a.text(16+i*29,7,q,6.2,'#d8c9a4') for i,q in enumerate(('V HOLD','H HOLD','HEIGHT','LIN'))]; D(t,'back_board',a,(.238,B-.006,ZC+.044),.098,n=BK,rough=.7,wear=.18)
    a=img(80,60,'#f3ead0',14); a.text(40,11,'BENNET RADIO & TV',7.4,'#8d1a12'); [a.text(6,23+i*8.6,q,8.6,'#1b2f7a',HAND,'lm') for i,q in enumerate(('6/66 new 6DQ6','2/69 tuner cleaned','11/71 flyback, $14'))]; a.rect(1.2,1.2,77.6,57.6,None,'#8d1a12',.6); D(t,'back_board',a,(-.255,B-.006,ZC+.010),.085,n=BK,rough=.85,height=1.2e-4,wear=.18,rot=3,name='paper_label')
if setn=='front':
    # ---- broadcast: space serial title card, black and white
    W_,H_=428,328; rr_=np.random.default_rng(12); a=grad(W_,H_,[(0,'#10141a'),(.55,'#3b424c'),(.72,'#8b939c'),(1,'#5a6068')],5)
    for _ in range(170): x,y=rr_.uniform(0,W_),rr_.uniform(0,H_*.66); a.circ(x,y,rr_.choice([.5,.7,1.1]),'#dfe6ec')
    a.circ(332,92,58,'#c9ced2'); a.circ(332,92,58,None,'#eef2f4',1.5); [a.circ(332+u,92+v,r,'#9aa1a8','#e2e6e8',1.1) for u,v,r in((-22,-16,13),(18,10,17),(-10,28,9),(28,-26,8),(-36,12,6),(4,-36,5))]
    a.poly([(0,262),(36,236),(66,250),(104,214),(140,244),(186,226),(230,254),(282,222),(330,248),(380,218),(428,244),(428,328),(0,328)],'#2b3036'); a.poly([(0,286),(80,262),(170,284),(260,266),(350,288),(428,268),(428,328),(0,328)],'#767d84'); [a.d.ellipse([(x-r*2.2)*5,(y-r*.6)*5,(x+r*2.2)*5,(y+r*.6)*5],fill='#50565d',outline='#a6acb2',width=6) for x,y,r in((70,304,9),(182,300,6),(330,310,12),(400,296,5))]
    # rocket
    def T(u,v,cx=128,cy=168,q=math.radians(28)): return (cx+u*C_(q)-v*S_(q),cy+u*S_(q)+v*C_(q))
    for L,w,c in((92,20,'#b9c0c6'),(66,13,'#e9edf0'),(40,7,'#ffffff')): a.poly([T(-w,58),T(-w*.6,58+L*.5),T(0,58+L),T(w*.6,58+L*.5),T(w,58)],c)
    a.poly([T(-24,20),T(-50,66),T(-44,74),T(-16,52)],'#5d646c'); a.poly([T(24,20),T(50,66),T(44,74),T(16,52)],'#3b4148'); body=[(0,-84),(9,-68),(18,-44),(24,-14),(24,18),(18,46),(12,60)]; a.poly([T(-u,v) for u,v in body]+[T(u,v) for u,v in body[::-1]],'#dfe4e7'); a.poly([T(u*.25,v) for u,v in body]+[T(u,v) for u,v in body[::-1]],'#969da4'); a.poly([T(0,-84),T(9,-68),T(16,-50),T(-16,-50),T(-9,-68)],'#33393f'); a.circ(*T(0,-18),10,'#20262c','#ffffff',2.4); a.circ(*T(-2,-20),3.4,'#c9ced2'); a.poly([T(-23.5,24),T(23.5,24),T(21.5,33),T(-21.5,33)],'#33393f'); a.poly([T(-3,22),T(3,22),T(3,72),T(-3,72)],'#20262c')
    outline(a,262,196,'CAPTAIN',34,'#f4f6f7',f2('RacingSansOne'),'#14181c',2.2,shadow='#14181c',sh=(3,3)); outline(a,280,236,'COMET',50,'#f4f6f7',f2('RacingSansOne'),'#14181c',2.6,shadow='#14181c',sh=(3.5,3.5)); a.rect(168,276,250,24,'#14181cdd',r=3); a.text(293,288.5,'Episode 12:  The Silent Crater',14,'#f4f6f7')
    im=a.im.convert('L'); g=np.asarray(im.filter(ImageFilter.GaussianBlur(3.2)),f32)/255; h_,w_=g.shape; yy,xx=np.mgrid[0:h_,0:w_].astype(f32); g=g+.16*np.roll(g,46,1); g=np.roll(g,0,0); bend=(3+26*np.exp(-((yy/h_-.16)/.018)**2)*np.sin(yy*.11)).astype(np.int32); g=np.take_along_axis(g,(xx.astype(np.int32)+bend)%w_,1)
    ln=.62+.38*np.cos(yy*2*np.pi/(h_/240)); sn=rr_.random((h_//4+1,w_//10+1)).astype(f32); sn=np.repeat(np.repeat(sn,4,0),10,1)[:h_,:w_]; g=g*ln*(.90+.22*sn)+.05*sn*ln; g*=1+.22*np.exp(-((yy/h_-.62)/.10)**2); g*=np.clip(1.12-.75*((xx/w_-.5)**2+(yy/h_-.5)**2)*1.6,0,1); g=np.clip(g,0,1); im=Image.fromarray((np.stack([g*.86,g*.96,g*1.0,np.ones_like(g)],-1)*255).astype(np.uint8),'RGBA')
    D(t,'crt',im,(SX,FY-.004,SZ),.424,.324,depth=.06,cosmin=.2,rough=.05,emis=1.05,name='screen'); mk=M('mask_grey'); Ls=(1-ss(-.012,.012,Y-FY)); t.Em+=(t.C*np.array((.55,.62,.66),f32))*(mk*.16)[:,None]
    # ---- control plate
    a=img(168,396,(0,0,0,0),14); y=lambda z:(ZC+.006-z)*1000+198; a.text(26,16,'VHF',9,'#1d1712',RIG); a.text(26,y(ZC+.046)-30,'UHF',9,'#1d1712',RIG); a.text(142,16,'SOLID STATE',0.1,'#1d1712')
    for x,q in zip((-.056,-.0187,.0187,.056),('VOL','BRIGHT','CONT','TONE')): a.text(84+x*1000,y(ZC-.0200)+17.5,q,5.4,'#1d1712'); a.d.arc([(84+x*1000-14.5)*14,(y(ZC-.02)-14.5)*14,(84+x*1000+14.5)*14,(y(ZC-.02)+14.5)*14],150,390,fill='#1d1712',width=9)
    a.rect(4,4,160,388,None,'#1d1712',.5,r=9); D(t,'ctl_plate',a,(CX,FY-.0025,ZC+.006),.168,.396,rough=.4,metal=.1,height=3e-5,wear=.10,name='panel_print')
    for n_,z,R,labs in(('vhf',ZC+.138,.031,[str(k) for k in range(2,14)]),('uhf',ZC+.046,.023,['14','20','30','40','50','60','70','83'])):
        q0=R*1.35*1000; a=img(2*q0,2*q0,(0,0,0,0),26); m=len(labs)
        for i,q in enumerate(labs): an=2*math.pi*i/m; r=q0*.875; a.text(q0+r*S_(an),q0-r*C_(an),q,5.4 if n_=='vhf' else 3.9,'#efe5cb'); 
        for i in range(m*2): an=math.pi*(i+.5)/m; i%1==0 and a.circ(q0+q0*.875*S_(an),q0-q0*.875*C_(an),.38,'#c08a2a') if i%2==0 and n_=='uhf' else None
        D(t,n_+'_dial',a,(CX,FY-.0065,z),2*R*1.35,rough=.2,height=3e-5,depth=.006,wear=.08,name='dial_print')
    a=img(92,18,ppm=24); a.text(46,9,'Luminette',13,'#1d1206',LOB); D(t,'badge',a,(SX,FY-.0032,ZC-.204),.092,.018,rough=.5,metal=.3,height=-2e-4,wear=.05,name='badge_engraving'); a=img(90,14,ppm=18); a.text(45,7,'GALAXIE  21',8.4,'#3a2c1c',RIG); D(t,'front_board',a,(.075,FY-.0002,ZC-.204),.080,rough=.3,height=2e-5,wear=.10)
    a=img(40,10,ppm=20); a.text(20,5,'PULL ON',5.6,'#3a2c1c'); D(t,'front_board',a,(-.243,FY-.0002,ZC-.204),.036,rough=.3,wear=.12); t.Em[Pt('pilot')&(t.N[:,1]<-.2)]=(1.,.10,.03)
    # speaker cloth weave
    sc=M('speaker_cloth'); u=np.sin(X*2*np.pi/.0016)*np.sin(Z*2*np.pi/.0016); t.C*=(1+sc*u*.35)[:,None]; t.H+=sc*u*1.5e-4; t.lay(sc*(ss(.6,.7,t.noise(260,1,23,sq=(1,1,.02)))),(.62,.50,.26),.6,.3,name='gold_thread')
    # ---- photo, magazine, doily
    a=img(92,122,'#cbb78f',16); a.rect(6,6,80,110,'#e4d6b4'); a.poly([(6,74),(30,60),(58,68),(86,56),(86,116),(6,116)],'#9a8560'); a.rect(12,40,30,34,'#a8946c'); a.poly([(9,42),(27,26),(45,42)],'#6e5a3c')
    for x,h,c in((52,50,'#3f3222'),(66,44,'#efe4c8'),(76,28,'#6e5a3c'),(40,24,'#5a4930')): a.circ(x,112-h,5.2,'#d9c39a','#4a3a24',.5); a.poly([(x-5.5,112-h+6),(x+5.5,112-h+6),(x+7,112),(x-7,112)],c); a.circ(x-1.7,112-h-.4,.6,'#2e2316'); a.circ(x+1.7,112-h-.4,.6,'#2e2316')
    an=math.radians(-14); nn=np.array([math.sin(an)*C_(math.radians(12)),-math.cos(an)*C_(math.radians(12)),S_(math.radians(12))]); D(t,'frame_photo',a,tuple(t.pc[pids(t,'frame_photo')[0]]),.092,.122,n=tuple(nn),rough=.14,depth=.02,name='photo')
    a=img(135,190,'#e9dfc6',14); a.rect(0,0,135,40,'#b3211c'); outline(a,67,22,'TUBE TIMES',14,'#fff6df',f2('Shrikhand'),'#5e0c0a',.7); a.rect(8,48,119,98,'#2f6196'); a.circ(67,100,30,'#f0c39a'); a.d.pieslice([37*14,62*14,97*14,122*14],180,360,fill='#4b2a14'); a.circ(57,102,3,'#1a1a1a'); a.circ(78,102,3,'#1a1a1a'); a.d.arc([54*14,100*14,82*14,122*14],20,160,fill='#8d1a12',width=26); a.poly([(48,132),(86,132),(98,146),(36,146)],'#efe5cb'); a.text(67,156,'WHO IS CAPTAIN COMET?',10,'#1a1a1a'); a.text(67,168,'fall listings, all 9 channels',7,'#1a1a1a',MED); a.text(16,181,'15c',11,'#b3211c'); a.text(108,181,'SEPT 14-20',7,'#1a1a1a')
    an=math.radians(-17); D(t,'guide_mag',a,(.250,-.040,ZT+.0045),.135,.190,n=(0,0,1),up=(-math.sin(an),math.cos(an),0),rough=.26,wear=.06,name='magazine_art'); gm=M('magazine'); xl=(X-.25)*C_(an)+(Y+.04)*S_(an); yl=-(X-.25)*S_(an)+(Y+.04)*C_(an); t.lay(gm*(1-ss(.0006,.0022,np.abs(xl+.03+.35*yl)))*.5,(.85,.82,.74),.6,add_h=-1.5e-4,name='crease'); t.C*=(1-gm*(t.up<.5)*.45*(np.sin(Z*2*np.pi/.0009)>0))[:,None]
    lc=M('lace'); u,v=X+.200,(Y+.010)*1.21; r=np.hypot(u,v)/.119; an=np.arctan2(v,u)
    if lc.any():
        w9=np.abs(np.sin(an*18)); hol=np.zeros(t.n,f32)
        for r0,k,s in((.90,36,.030),(.78,30,.034),(.62,24,.038),(.46,18,.038),(.30,12,.036),(.15,6,.036)): da=((an/(2*np.pi)*k+(.5 if k%12 else 0))%1-.5)*2*np.pi/k*r; hol=np.maximum(hol,1-ss(s*.75,s,np.hypot(da,(r-r0)*1.1)))
        t.lay(lc*hol*(t.up>.5),(.10,.055,.03),.4,add_h=-7e-4,name='lace_holes'); th=np.sin(r*2*np.pi/.022)*np.sin(an*90*np.maximum(r,.2)); t.H+=lc*th*1.4e-4; t.C*=(1+lc*th*.10)[:,None]; t.lay(lc*ss(.55,.75,t.noise(20,3,24))*.35,(.60,.46,.26),.9,name='tea_stain')
    fo=M('foil'); q=np.abs(t.warp(60,.01,2,25).noise(75,3,26)-.5); t.H+=fo*(t.noise(90,3,27)-.5)*4e-3; t.lay(fo*(1-ss(.004,.02,q)),(.95,.95,.95),.15,1,add_h=3e-4,name='foil_creases')
paperfibre(t,M('paper','lace'))
# ======================================================================= 3 wear
n=t.noise(20,5,50)
if wd.any():
    ed=t.edge*(.4+1.1*t.noise(34,4,51)); low=1-ss(ZB,ZB+.07,Z)*(Z>ZB); a=ss(.62,.72,ed+.10*low+(t.noise(6,3,52)-.5)*.5)*wd; t.lay(a*.9,np.array([.40,.225,.105],f32),.62,add_h=-6e-5,name='bare_wood'); b=ss(.86,.95,ed+(t.noise(6,3,52)-.5)*.5)*wd; t.lay(b,np.array([.56,.38,.21],f32),.78,add_h=-1.4e-4,name='wood_dents')
    t.lay(t.scratches(300,2,5,.84)*wd*.35,(.34,.20,.11),.5,add_h=-3e-5,name='scratches'); cz=np.abs(t.warp(20,.012,2,53).noise(42,3,54)-.5); t.lay(wd*(1-ss(.002,.006,cz))*ss(.52,.68,t.noise(5,3,55))*.6,(.05,.026,.012),.45,add_h=-1.5e-5,name='varnish_crazing'); t.R+=wd*(t.noise(14,4,56)-.4)*.24
    tp=Pt('cab_wrap')*(t.N[:,2]>.85); fade=tp*(1-((np.hypot((X+.2)/.125,(Y+.01)/.105)<1)|(np.hypot(X-.03,Y-.06)<.064))*1.)*.28*ss(.25,.65,n); t.lay(fade,(.46,.29,.15),.34,name='sun_fade')
    for cx,cy,r in((.140,-.110,.037),(.330,.095,.042),(.118,-.088,.037)): k=1-ss(.0014,.0042,np.abs(np.hypot(X-cx,Y-cy)-r)); t.lay(tp*k*ss(.34,.55,t.noise(36,3,57))*.7,(.62,.50,.38),.5,name='water_rings')
    for x,l in((-.02,.030),(.05,.024)): q=np.hypot(np.maximum(np.abs(Y+.176)-.002,0),X-x-.34)
    for x in(.302,.335): k=np.exp(-((X-x)/.0045)**2)*np.exp(-((Y+.172)/.014)**4); t.lay(tp*k*.95,(.018,.010,.006),.7,add_h=-3e-4*k,name='cigarette_burns')
    spots(t,Pt('cab_wrap'),42,.88,(.045,.022,.010),.3,.8,-5e-5,58,'veneer_marks',.12); scuffs(t,Pt('leg_wood')*(Z<.18),.7)
fb_=M('front_cream'); enamel_wear(t,fb_,.27,primer=(.34,.24,.13),metal_c=(.22,.13,.07),craze=.5); yellowing(t,M('front_cream','knob_cream','mask_grey'),.45); chrome_wear(t,M('chrome'),.76); br=M('brass','brass_brushed'); wear_metal(t,M('brass','brass_brushed','steel_brushed','steel','screw','zinc','foil'),.4,.35,.83); t.lay(br*ss(.46,.80,t.noise(46,4,59)+t.crev*.40)*.55,(.22,.13,.05),.5,.7,name='tarnish'); t.lay(br*ss(.76,.84,t.noise(170,3,60)+t.crev*.16)*.6,(.09,.16,.11),.75,.1,add_h=3e-5,name='verdigris')
wear_plastic(t,M('knob_cream','dial_black','bakelite','plug_black','cord_brown','mask_grey','rubber'),.4,.35); rusty(t,M('screw','zinc','steel'),.60,.8)
# ======================================================================= 4 use
HG=(.17,.10,.045)
if setn=='front':
    cr=Pt('crt'); rx=np.maximum(np.abs(X-SX)/.212,np.abs(Z-SZ)/.162); t.lay(cr*ss(.80,1.0,rx+(n-.5)*.22)*.45,(.20,.17,.13),.6,name='screen_dust'); t.Em*=(1-cr*ss(.86,1.02,rx+(n-.5)*.22)*.7)[:,None]; t.R+=cr*ss(.4,.75,t.noise(14,4,61))*.16; prints(t,'crt',[((SX+rg.uniform(-.15,.17),FY-.004,SZ+rg.uniform(-.12,.10)),FR) for _ in range(14)],3,1.,.009); s=cr*t.scratches(420,4,4,.88); t.lay(s*.4,(.4,.4,.4),.35,add_h=-1e-5,name='scratches')
    pl=Pt('ctl_plate'); dd=np.min([np.hypot(X-CX,Z-z)/r for z,r in((ZC+.138,.055),(ZC+.046,.045),(ZC-.02,.07))],axis=0); t.lay(pl*(1-ss(.7,1.2,dd*(.6+.8*n)))*.5,HG,.45,.35,name='hand_grease'); t.lay(M('knob_cream')*ss(.42,.72,t.noise(60,4,62)+t.crev*.45)*.55,(.24,.13,.045),.42,name='hand_grease'); t.lay(fb_*ss(.42,.75,n+t.crev*.5)*.40,(.26,.17,.08),.4,name='nicotine')
    t.lay(M('mask_grey')*ss(.4,.7,n+.35*t.up)*.6,(.13,.10,.07),.8,name='mask_dust'); prints(t,'front_board',[((rg.uniform(-.34,.12),FY,rg.choice([ZC-.205,ZC+.212])),FR) for _ in range(10)],5,.7,.008); cl=np.hypot(X-CX-.02,Z-ZC+.02); 
    for k,(x,l) in enumerate(((-.33,.12),(.13,.18),(.36,.10))): drip(t,'front_board',0,x,.012,ZT-.03,l,(.20,.12,.05),.5,30+k,300,.35,'stains',FR)
else:
    bk_=Pt('back_'); lint=ss(.40,.62,t.noise(26,5,63)+.3*t.crev+.25*t.up)*bk_; t.lay(lint*.55,(.33,.29,.24),.96,add_h=1.5e-4,name='lint'); ht=np.exp(-((X+.09)/.12)**2)*ss(ZC+.03,ZC+.16,Z)*Pt('(back_board|back_hump)'); t.lay(ht*ss(.3,.6,n)*.65,(.035,.020,.012),.85,name='heat_scorch'); bleed(t,'back_scr','back_board',.04,.005,.7); q,i2=t.cells(30,64); t.lay(Pt('back_board')*ss(.60,.72,t.noise(7,4,65))*.5,(.055,.030,.016),.8,name='damp_stain')
    prints(t,'cab_wrap',[((s*.39,rg.uniform(-.15,.1),rg.uniform(.5,.76)),(s,0,0)) for s in(-1,1) for _ in range(6)],4,.6)
keep=M('crt','photo','paper','magazine','lace','foil','led_red'); finish(t,keep,.62,.42,.05 if setn=='cabinet' else 0.,gcol=(.034,.022,.013))
