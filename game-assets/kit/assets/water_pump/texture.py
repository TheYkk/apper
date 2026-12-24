import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from streettex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=71,size={'base':.85,'motor':.62,'pump':.55}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; F=(0,-1,0); BK=(0,1,0); UP=(0,0,1); K='#141414'; S=.400; mx=-.330; vx=.345; bt=.174; gX=.450; dz=.670
BLUE=hexc('#2f6f96'); GREY=hexc('#6f7a7d'); ORG=hexc('#d8661a'); vp=M('valve_paint'); bl=M('pump_paint'); mo=M('motor_paint'); gp=M('guard_paint'); pi_=M('pipe_paint'); wh=M('wheel_red')
t.paint(f(bl),BLUE,.33,var=.10); t.paint(f(mo),GREY,.38,var=.08); t.paint(f(gp),ORG,.36,var=.07); t.paint(f(vp),hexc('#23272a'),.40,var=.12); t.paint(f(pi_),hexc('#7d8380'),.45,var=.10); t.paint(f(wh),hexc('#b01c16'),.30,var=.08,peel=1e-5)
for n,c,r,v in(('zinc',(.57,.55,.50),.33,.14),('steel',(.54,.53,.51),.24,.08),('anchor_steel',(.34,.33,.31),.42,.15),('galv',(.52,.53,.53),.42,.08),('alu_plate',(.60,.60,.59),.34,.05),('gauge_chrome',(.70,.70,.69),.16,.04)): t.base(M(n),c,r,1,var=v,part_var=.12,grain=1.5e-5)
t.base(M('brass'),(.64,.44,.17),.32,1,var=.14,hue=(.36,.23,.10),part_var=.10); t.base(M('copper'),(.78,.36,.20),.34,1,var=.12); t.cast(M('cast_iron'),(.22,.21,.20),.52)
for n,h,r in(('rubber','#19191a',.8),('gasket','#4c4a44',.88),('cable','#1c1c1e',.55),('black_plastic','#1c1d1f',.5),('spider_yellow','#d9b21c',.45),('blue_cap','#2358a8',.42),('earth_wire','#d8bd18',.42),('gauge_face','#f0ede0',.10),('needle_black','#15161a',.35)): t.base(M(n),hexc(h),r,0,var=.06,grain=4e-5 if r>.4 else 0)
t.base(M('oil_glass'),(.24,.11,.018),.06,0,grain=0); t.H+=(bl|mo|vp|pi_)*((t.noise(15,3,10)-.5)*2.2e-4)
def cast_relief(m,k=1.): 
    t.H+=m*((t.noise(48,4,14)-.5)*5.5e-4+(t.noise(300,3,15)-.5)*1.5e-4)*k; sg=t.noise(62,2,16,sq=(1,1,.10)); sag=ss(.58,.74,sg+(t.noise(12,2,17)-.5)*.35)*t.side*m; t.H+=sag*2.4e-4; t.lay(sag*.14,t.C*.8,.25,name='paint_sags')
n2=t.noise(14,5,20)
if setn=='base':
    con=M('concrete'); mort=M('mortar'); mean1=lambda a:a/a.mean(0,keepdims=True); cc=t.tri('cracked_concrete_diff',.62,.13); cd=t.tri('cracked_concrete_disp',.62,.13)[:,0]
    t.lay(f(con),np.array((.25,.24,.22),f32)*mean1(cc)**1.2*(.62+.75*t.noise(8,4,12))[:,None],.80,0); t.H+=con*(cd-.5)*1.2e-3; d_,ci=t.cells(150,5); ag=ss(.42,.30,d_)*(ci>.45); ex=np.clip(ss(.05,.5,1-t.up)*ss(.4,.6,t.noise(9,3,11))+ss(.60,.72,t.noise(12,4,13)),0,1); t.lay(con*ex*ag*.85,np.stack([.16+.22*ci,.15+.19*ci,.135+.15*ci],1),.62,add_h=5.5e-4,name='aggregate'); t.base(mort,(.26,.25,.22),.88,0,var=.25,grain=8e-4,grain_f=70)
    # safety stripe painted on the plinth edge
    st=con*(t.N[:,1]<-.55)*ss(-.001,.001,.074-Z)*ss(-.001,.001,Z-.012); u=(X+Z)%.110; t.lay(st*ss(.30,.40,t.noise(30,4,18)+(1-t.edge)*.10),np.where((u<.055)[:,None],hexc('#dfae14'),hexc('#1b1b1c')),.55,0,add_h=8e-5,name='hazard_stripe')
    a=Art(200,40,8); a.text(100,20,'PUMP P-101 B',32,'#eceade',STEN); t.decal(a.im,(-.18,-.200,.132),F,UP,.235,m=f(bl),rough=.45,wear=.33,depth=.02); a=Art(200,40,8); a.text(100,20,'COOLING WATER',28,'#eceade',STEN); t.decal(a.im,(.0,.200,.132),BK,UP,.30,m=f(bl),rough=.45,wear=.35,depth=.02)
    pl=f(M('alu_plate')); a=Art(104,56,24); a.rect(1.2,1.2,101.6,53.6,outline='#fff',lw=.7,r=2); a.text(52,8.5,'HALVORN PUMPS',9); a.line([(4,14.5),(100,14.5)],lw=.5)
    for i,(k_,v_) in enumerate((('TYPE','ES 80-65-200'),('Q','75 m3/h'),('H','38 m'),('n','2930 /min'),('No','118-40772'),('YEAR','2009'))): x=6+(i%2)*50; y=21+(i//2)*9; a.text(x,y,k_,5.4,f=MED,anchor='lm'); a.text(x+13,y,v_,5.6,f=MONO,anchor='lm')
    a.text(52,49.5,'KEEP CASING FILLED. DO NOT RUN DRY.',4.6); b=np.asarray(a.im).copy(); b[...,:3]=20; p_=(.200,-.2018,.132); t.decal(a.im,p_,F,UP,.104,m=pl,emboss=2e-4,depth=.004); t.decal(Image.fromarray(b),p_,F,UP,.104,m=pl,opacity=.85,metal=.1,rough=.6,depth=.004)
    wl=pt('base_welds'); t.H+=wl*np.abs(np.sin(X*np.pi/.0045+t.noise(60,2,13)*2.5))*6e-4
    t.lap('art'); top=ss(.170,.174,Z)*t.up*bl
    t.enamel(f(bl),(hexc('#9a9d94'),hexc('#7b2f1c')),.56,bias=top*.05+pt('base_lugs')*.10+wl*.06,flat=.40,thick=1.4e-4,rust=.85)
    # leak under the seal and drain: wet film, lime crust, rust field
    tr=M('galv'); lk=t.near((.245,-.02,.18),.20)+.8*t.near((.250,-.20,.17),.12); q=t.noise(18,5,21); t.rust(np.clip(ss(.42,.70,lk*.75+(q-.5)*.9),0,1)*(top+f(bl)*(Y<-.15))*.95,.10,h=1.6e-4); t.rust(tr*ss(.46,.62,q+.18*(Z<.184)+t.crev*.15)*.92,.09,h=1.2e-4)
    lime=ss(.50,.70,t.noise(40,4,22)+lk*.16-.06)*np.clip(lk,0,1)*(bl|tr); t.lay(lime*.75,(.55,.52,.43),.9,0,add_h=2e-4,name='mineral'); wet=tr*(t.up>.7)*(Z<.185)*(Z>.170)*ss(.36,.44,t.noise(9,3,23)); t.lay(wet*.88,(.050,.034,.020),.05,0,name='standing_water'); t.H*=1-.9*wet
    dn=np.maximum(0,1-ss(.25,1.,np.hypot(X-.245,(Y+.235)*.55)/.055*(.6+.9*q)))*(con|mort|bl)*(Y<-.15); t.lay(dn*.75,(.045,.036,.026),.14,0,name='wet_stain'); t.lay(np.clip(t.near((.245,-.24,.05),.11)*ss(.35,.6,t.noise(70,3,24,sq=(1,1,.15))),0,1)*con*.7,(.17,.075,.028),.85,name='rust_bleed')
    A_=[(x,s_*.225,.103) for x in(-.52,0,.52) for s_ in(-1,1)]; t.rust(ss(.40,.60,t.noise(28,5,25)+t.crev*.25)*M('anchor_steel')*.92,.09,h=1.4e-4); g=con|mort; fr=np.min(np.stack([np.hypot(X-a_[0],Y-a_[1]) for a_ in A_]),0); t.lay(g*ss(.085,.030,fr+(q-.5)*.05)*.55,(.17,.075,.03),.86,name='rust_bleed'); rg=np.random.default_rng(6)
    t.bleed([(rg.uniform(-.6,.6),s_*.200,.170) for s_ in(-1,1) for _ in range(12)],.008,.055,.85,seed=1,m=f(bl),blob=.010); t.bleed([(x+rg.uniform(-.02,.02),s_*.262,.088) for x in(-.52,0,.52) for s_ in(-1,1)],.012,.07,.7,seed=2,m=f(con),blob=.016)
    ol=1-ss(.10,1,np.hypot(X-.10,(Y+.03)*.9)/.12*(.55+.9*n2)); t.oilfilm(ss(.3,.7,ol)*top*.9,.85); t.lay(ss(.2,.7,1-np.hypot(X+.33,Y)/.33*(.6+.8*n2))*top*.4,(.06,.052,.04),.6,name='grime')
    w=t.warp(16,.05,3,26); cl=np.abs(w.noise(8,3,27)-.5); t.lay((1-ss(.0025,.006,cl))*g*ss(.44,.56,t.noise(5,2,28))*.9,(.030,.026,.020),.95,add_h=-9e-4,name='cracks'); nf=t.noise(260,3,29); ms=ss(.56,.70,n2*.8+t.crev*.35+t.occ*.25)*g; t.lay(ms*.8,np.stack([.050+.06*nf,.064+.08*nf,.018+.018*nf],1),.95,0,add_h=5e-4,name='moss')
    t.edgewear(M('anchor_steel')|M('zinc'),amt=.6); t.lay(t.scratches(420,1,6,.83,.022)*bl*.5,t.C*1.45+.03,.55,add_h=-3e-5,name='scratches'); t.lay(t.scratches(330,7,4,.862,.018)*bl*.9,(.36,.35,.33),.35,.9,add_h=-9e-5,name='deep_scratches'); t.smudges(bl,.13); t.grime(1-wet,.80,color=(.034,.028,.021)); t.dust(1-.95*wet,.62,low=.05)
elif setn=='motor':
    cast_relief(pt('(motor_bell|motor_feet|tbox)')*1.,.7); fin=pt('motor_(fins|core)')
    pl=f(M('alu_plate')); a=Art(108,74,24); a.rect(1.2,1.2,105.6,71.6,outline='#fff',lw=.7,r=2); a.text(6,8,'KORDELL',10,anchor='lm'); a.text(102,8,'3~ MOTOR  IE3',6.5,anchor='rm'); a.line([(3,14),(105,14)],lw=.5)
    for i,q in enumerate((('V','Hz','kW','/min','A'),('400 D','50','15.0','2930','27.4'),('690 Y','50','15.0','2930','15.9'),('460 D','60','17.3','3530','27.0'))): [a.text(12+j*20.5,20+i*7.2,w_,5,f=BOLD if i==0 else MONO) for j,w_ in enumerate(q)]; a.line([(3,23.8+i*7.2),(105,23.8+i*7.2)],lw=.3)
    a.text(5,51,'TYPE KM 160 L-2   No 0944711   2009',4.6,f=MONO,anchor='lm'); a.text(5,58,'IP 55   ISO CL F   S1   cos 0.89',4.6,f=MONO,anchor='lm'); a.text(5,65.5,'DE 6309 2Z   NDE 6209 2Z   121 KG',4.6,f=MONO,anchor='lm')
    b=np.asarray(a.im).copy(); b[...,:3]=20; p_=(mx,-.1232,S); t.decal(a.im,p_,F,UP,.108,m=pl,emboss=2e-4,depth=.004); t.decal(Image.fromarray(b),p_,F,UP,.108,m=pl,opacity=.85,metal=.1,rough=.6,depth=.004)
    tx,tz=mx-.030,S+.158; a=Art(90,68,16); a.text(45,22,'KORDELL',15); a.text(45,42,'400 / 690 V',10); a.text(45,56,'EN 60034',8); t.decal(a.im,(tx,0,tz+.066),(0,0,1),BK,.080,m=f(pt('tbox_plate')),emboss=5e-4,depth=.004)
    a=Art(100,100); a.warn(50,56,54,kind='bolt'); t.decal(a.im,(tx+.030,.066,tz+.008),BK,UP,.050,m=f(pt('tbox$')),rough=.33,height=1e-4,wear=.22,depth=.004); t.decal(a.im,(tx+.076,0,tz+.008),(1,0,0),UP,.050,m=f(pt('tbox$')),rough=.33,height=1e-4,wear=.20,depth=.004)
    co=f(pt('cowl$')); 
    def cowl(im,ang,x,w,**k):    # wrap round the X axis: ang = 0 at front, + upward
        P,N=t.P,t.N; y,z=P[:,1],P[:,2]-S; th=np.arctan2(z,-y); a_=(th-math.radians(ang)+np.pi)%(2*np.pi)-np.pi; r_=np.hypot(y,z); R_=.142; sn,cs=np.sin(th),np.cos(th)
        t.P=np.stack([P[:,0],R_-r_,a_*R_],1).astype(f32); t.N=np.stack([N[:,0],-(-N[:,1]*cs+N[:,2]*sn),N[:,1]*sn+N[:,2]*cs],1).astype(f32); t.decal(im,(x,0,0),(0,-1,0),UP,w,depth=.03,**k); t.P,t.N=P,N
    a=Art(120,50,14); a.poly([(12,25),(38,6),(38,17),(96,17),(96,33),(38,33),(38,44)],'#e9e6da'); a.text(66,25,'ROTATION',10,'#6f1a14'); cowl(a.im,38,-.548,.095,m=co,rough=.42,wear=.28)
    a=Art(90,60,16,'#f1c216'); a.rect(1.2,1.2,87.6,57.6,outline=K,lw=1.3); a.warn(20,33,16,'#f1c216',K,'hot'); a.text(60,17,'HOT',14,K); a.text(60,34,'SURFACE',11,K); a.text(60,48,'DO NOT TOUCH',6,K); cowl(a.im,8,-.548,.075,m=co,rough=.33,height=1e-4,wear=.26); cowl(a.im,172,-.548,.075,m=co,rough=.33,height=1e-4,wear=.26)
    a=Art(60,60,14,'#eeece2'); a.rect(0,0,60,60,outline='#222',lw=1); a.text(30,11,'BEARINGS',8,K); a.text(30,21,'GREASED',8,K); a.text(30,36,'06 / 23',11,'#1b2f7a',MARK); a.text(30,50,'M. Orr',9,'#1b2f7a',MARK); cowl(torn(a.im.rotate(3,expand=True),3,.03),-32,-.545,.045,m=co,rough=.7,height=1.3e-4,wear=.22)
    gx=-.052; a=Art(120,84,14,'#f2efe4'); a.rect(1.2,1.2,117.6,81.6,outline=K,lw=1.2); a.rect(1.2,1.2,117.6,20,'#d8691a'); a.text(60,11.6,'WARNING',16,K); a.text(60,34,'ROTATING PARTS',12.5,K); a.text(60,50,'Do not remove guard.',8.5,K,MED); a.text(60,62,'Lock out before service.',8.5,K,MED); a.text(60,75,'EN ISO 13857',5,K,MED)
    for i,s_ in enumerate((-1,1)): t.decal(torn(a.im,4+i,.02),(gx,s_*.086,.247),(0,s_,0),UP,.070,m=f(gp)*1.,rough=.35,height=1.2e-4,wear=.22,depth=.004)
    ew=M('earth_wire'); t.lay(ew*(np.sin(t.noise(3,2,5)*8+np.arctan2(t.N[:,2],t.N[:,1])*1.)>.45),hexc('#1c7a34'),.42)
    a=Art(170,8,22); a.text(85,4,'KORDELL-FLEX  4 G 6 mm2  0.6/1 kV  2009',5,'#cfcabb',MED); t.cyl(a.im.transpose(Image.ROTATE_90),-30,.44,.0098,.008,c=(tx-.050,-.190),m=f(M('cable')),wear=.3,rough=.6,depth=.02)
    t.lap('art')
    t.enamel(f(mo),(hexc('#a7aaa2'),hexc('#7b2f1c')),.53,bias=pt('motor_feet')*.10+pt('(motor_bell|cowl$)')*.05+fin*.02,flat=.38,thick=1.2e-4,rust=.75); t.enamel(f(gp),(hexc('#d9d4c4'),hexc('#7b2f1c')),.54,bias=pt('guard_feet')*.08+.02,flat=.38,thick=1.2e-4,rust=.8,seed=40)
    t.rust(ss(.44,.62,t.noise(24,5,30)+t.crev*.25)*M('cast_iron')*.9,.08,h=1.2e-4); zs=M('zinc')|M('steel'); t.rust(ss(.52,.70,t.noise(30,5,31)+t.crev*.30+(t.rnd-.5)*.18)*zs*.85,.07); t.edgewear(zs|M('brass')|M('copper')|M('alu_plate'),amt=.8)
    t.lay((M('brass')|M('copper'))*ss(.48,.68,t.noise(36,4,32)+t.crev*.3)*.7,(.10,.22,.16),.8,.1,add_h=4e-5,name='verdigris'); t.lay(M('spider_yellow')*ss(.45,.7,t.noise(30,4,33)+t.crev*.2)*.5,(.08,.065,.04),.8,name='grime')
    # packed dust and lint between the fins and on the fan grille
    zf=fin*np.clip(t.occ*1.2+t.up*.7-.35,0,1)*ss(.30,.58,t.noise(26,5,34)+.2); t.lay(zf*.9,np.array((.175,.150,.115),f32)*(.7+.6*t.noise(200,3,35))[:,None],.95,0,add_h=3e-4,name='packed_dust'); gl=pt('(cowl_grille|fan)')|(pt('cowl$')&(X<-.585)); t.lay(gl*ss(.38,.62,t.noise(40,4,36)+t.crev*.35)*.8,(.13,.115,.09),.95,add_h=1.5e-4,name='lint')
    g_=t.near((-.17,0,S),.10)*0+ss(.0,.10,X+.19)*0; ho=pt('motor_bell_de')*(1-ss(.055,.105,np.hypot(Y,Z-S)+(n2-.5)*.06)); t.lay(ho*.85,(.030,.022,.014),.28,0,name='grease'); 
    B=f(mo|gp); rg=np.random.default_rng(4); t.bleed([(-.330+dx,s_*.142,.194) for s_ in(-1,1) for dx in(-.095,.095)],.010,.03,.85,seed=1,m=B,blob=.016); t.bleed([(tx+a_*.064,b_*.066,tz+.046) for a_ in(-1,1) for b_ in(-1,1)],.007,.06,.85,seed=2,m=B,blob=.010); t.bleed([(gx+rg.uniform(-.07,.07),s_*.087,rg.uniform(.28,.45)) for s_ in(-1,1) for _ in range(9)],.005,.08,.8,seed=3,m=B,blob=.008); t.bleed([(rg.uniform(-.59,-.50),s_*.142,rg.uniform(.36,.42)) for s_ in(-1,1) for _ in range(5)],.006,.10,.75,seed=5,m=B,blob=.009)
    t.streaks(B,(.050,.042,.032),.50,95,.03); t.streaks(B,(.45,.45,.42),.16,120,.03,.6,.78,.8,seed=8,name='mineral_streaks'); t.lay(B*ss(.40,.65,t.noise(20,4,37))*np.clip(t.near((tx,-.05,tz),.12),0,1)*.45,(.045,.037,.028),.38,name='hand_grease')
    t.lay(t.scratches(480,1,6,.83,.022)*(mo|gp)*.5,t.C*1.4+.03,.55,add_h=-3e-5,name='scratches'); t.lay(t.scratches(380,7,4,.864,.018)*(mo|gp)*.9,(.42,.41,.39),.35,.9,add_h=-8e-5,name='deep_scratches'); t.smudges(mo|gp,.13); t.grime(1.,.85,color=(.032,.026,.019)); t.dust(1.,.62)
else:
    cast_relief(pt('(volute|casing|bearing|lantern|gland_box|neck|suction_neck|suction_flange|valve_)')*1.)
    # cast lettering on the volute, size marks on valve and flanges
    a=Art(200,60,10); a.text(100,30,'HALVORN',44); 
    fr=(math.sin(math.radians(28)),-math.cos(math.radians(28)),0); vm=f(pt('volute'))
    t.decal(a.im,(vx+.030,-.165,.415),(.42,-.90,0),UP,.085,m=vm,emboss=1.2e-3,depth=.06,cosmin=.3)
    a=Art(200,100,10); a.poly([(20,60),(20,40),(130,40),(130,22),(180,50),(130,78),(130,60)],'#fff'); t.decal(a.im.transpose(Image.ROTATE_90),(vx,.170,.42),BK,UP,.035,m=vm,emboss=1.4e-3,depth=.05,cosmin=.3); a=Art(200,60,10); a.text(100,30,'80-65-200',36); t.decal(a.im,(vx-.012,.175,.345),BK,UP,.075,m=vm,emboss=1.1e-3,depth=.06,cosmin=.3)
    vz=.775; a=Art(100,60,12); a.text(50,18,'DN 65',20); a.text(50,42,'PN 16  GGG40',12); 
    for n_,y_ in((BK,.055),): t.decal(a.im,(vx,y_,vz),n_,UP,.070,m=f(pt('valve_body')),emboss=9e-4,depth=.03,cosmin=.3)
    # gauge
    a=Art(76,76,30); a.circ(38,38,37,'#f0ede0'); g=lambda v:math.radians(-135+270*v/10); P=lambda v,r:(38+r*math.sin(g(v)),38-r*math.cos(g(v)))
    for i in range(41): a.circ(*P(8+2*i/40,32.6),1.1,'#d0201a')
    for i in range(41): a.circ(*P(3+2.2*i/40,32.6),1.1,'#1c8a45')
    for i in range(51): v=i/5; a.line([P(v,34.4),P(v,28.8 if i%5==0 else 31.6)],K,.7 if i%5==0 else .3)
    for i in range(0,11,2): a.text(*P(i,22.6),str(i),7,K)
    a.text(38,49,'bar',8.5,K); a.text(38,28,'HALVORN',4.6,'#1c4686'); a.text(38,62,'EN 837-1  CL 1.6',3.5,K,MED); t.decal(a.im,(gX,-.0894,dz),F,UP,.0745,m=f(M('gauge_face')),rough=.10,depth=.006)
    gf=M('gauge_face'); t.lay(gf*ss(.72,.96,np.hypot(X-gX,Z-dz)/.0362)*.5*t.noise(40,3,8),(.10,.08,.05),.6); t.lay(gf*ss(.55,.75,t.noise(14,4,7))*.3,(.45,.36,.20),.3,name='dial_yellowing')
    og=M('oil_glass'); t.lay(og*ss(-.0004,.0004,Z-(S-.0095)),(.40,.36,.26),.05); a=Art(24,24,20); a.circ(12,12,4,None,'#c8231c',.8); t.decal(a.im,(.150,-.059,S-.012),F,UP,.022,m=f(og),depth=.004)
    # flow band and tags
    pp=f(pi_); a=Art(130,34,12); a.poly([(4,17),(22,4),(22,30)],'#fff'); a.text(78,17,'WATER',22,'#fff')
    sp=pt('suction_pipe$'); t.lay(sp*ss(-.0005,.0005,.022-np.abs(X-.583)),hexc('#1d7a4a'),.38,0,add_h=1e-4,name='flow_band'); up=pt('pipe_up'); t.lay(up*ss(-.0005,.0005,.016-np.abs(Z-.928)),hexc('#1d7a4a'),.38,0,add_h=1e-4,name='flow_band')
    a=Art(100,26,14); a.text(50,13,'WATER',20,'#fff'); t.decal(a.im,(.583,-.050,S),F,UP,.040,m=f(sp),rough=.4,wear=.2,depth=.02,cosmin=.4); t.cyl(a.im,-12,.928,.038,.048,c=(vx,0),m=f(up),rough=.4,wear=.2)
    wd=wh&(np.hypot(X-vx,Z-vz)<.018); a=Art(60,60,16); arctext(a,30,30,22,'OPEN',9,0,'#fff'); arctext(a,30,30,22,'SHUT',9,180,'#fff',flip=True); t.decal(a.im,(vx,-.2215,vz),F,UP,.036,m=f(wh),emboss=5e-4,depth=.01)
    t.lap('art')
    leak=np.clip(t.near((.245,0,.39),.10)+t.near((.29,0,.29),.09),0,1); jt=np.zeros(t.n,f32)
    for z0 in(.668,.865): jt=np.maximum(jt,1-ss(.002,.016,np.abs(Z-z0)))
    jt=jt*(np.hypot(X-vx,Y)>.05)*(X<.44); jt=np.maximum(jt,(1-ss(.002,.016,np.abs(X-.5015)))*(X>.47))
    t.enamel(f(bl),(hexc('#9a9d94'),hexc('#7b2f1c')),.56,bias=leak*.12+jt*.08+pt('casing_feet')*.08,flat=.40,thick=1.5e-4,rust=.85); t.enamel(f(vp),(hexc('#7b2f1c'),),.55,bias=jt*.10,flat=.40,thick=1.4e-4,rust=.8,seed=40); t.enamel(pp,(hexc('#7b2f1c'),),.55,bias=jt*.08,flat=.40,thick=1.2e-4,rust=.85,seed=60)
    rm=np.hypot(X-vx,Z-vz); t.enamel(f(wh),(hexc('#a5a69e'),hexc('#7b2f1c')),.60,bias=ss(.06,.072,rm)*.12,flat=.42,thick=1.0e-4,rust=.5,seed=80); t.lay(wh*ss(.066,.076,rm)*t.edge*0+wh*ss(.074,.081,rm)*ss(.45,.62,t.noise(30,4,38))*.85,(.50,.49,.47),.22,1,name='hand_polish')
    q=t.noise(22,5,30); zs=M('zinc')|M('steel'); wt=np.clip(leak+jt*.6,0,1); t.rust(ss(.48,.66,q+t.crev*.25+(t.rnd-.5)*.22+wt*.14)*zs*.9,.07,h=1e-4); t.edgewear(zs|M('brass'),amt=.8); sh=pt('shaft_pump'); t.H+=sh*np.sin(X*2*np.pi/.0009)*5e-6
    t.lay(M('brass')*ss(.44,.66,t.noise(36,4,31)+t.crev*.3+wt*.12)*.75,(.10,.23,.17),.8,.1,add_h=5e-5,name='verdigris')
    B=f(bl|vp|pi_); rg=np.random.default_rng(9); pol=lambda n,r_,z,ph=0:[(vx+r_*math.sin(ph+2*math.pi*i/n),-r_*math.cos(ph+2*math.pi*i/n),z) for i in range(n)]
    t.bleed(pol(8,.066,.862,.39),.007,.09,.9,seed=1,m=B,blob=.012); t.bleed(pol(8,.066,.668,.39),.007,.12,.9,seed=2,m=B,blob=.012); t.bleed([(.29,-.121*math.sin(a_),S+.121*math.cos(a_)) for a_ in np.radians([18,54,90,126,-18,-54,-90,-126])],.007,.06,.9,seed=3,m=B,blob=.012); t.bleed([(.50,y_,S+z_) for y_,z_ in((-.088,.02),(-.07,-.05),(.088,.02),(.07,-.05),(-.04,-.08),(.03,-.085))],.007,.05,.9,seed=4,m=B,blob=.013); t.bleed([(vx+a_*.042,-.090,vz+b_*.030) for a_ in(-1,1) for b_ in(-1,1)],.005,.05,.85,seed=5,m=B,blob=.009); t.bleed([(vx,-.128,S-.112)],.010,.12,.95,seed=6,m=B,blob=.018)
    # lime crust and wet film from the packing gland and flange joints
    cr=ss(.46,.68,t.noise(46,4,32)+wt*.22-.08)*wt; t.lay(cr*(~M('oil_glass'))*(~gf)*.85,np.array((.58,.55,.46),f32)*(.75+.5*t.noise(150,3,33))[:,None],.9,0,add_h=2.6e-4,name='mineral'); wtf=leak*(Z<.40)*ss(.40,.58,t.noise(75,3,34,sq=(1,1,.08)))*(X>.20); t.lay(wtf*.7,(.040,.030,.020),.08,0,name='wet_film')
    br=pt('bearing'); gr=np.clip(t.near((.052,0,S),.075)+t.near((.150,-.055,S-.02),.030)*.8+t.near((.078,0,S+.07),.030),0,1); t.oilfilm(ss(.30,.65,gr*(.5+q))*br,.85); t.runs(br*(Y<-.03)*(np.abs(X-.150)<.022)*(Z<S-.015)*1.,(.020,.013,.008),.9,95,.04,rough=.2,name='oil_runs')
    t.streaks(B,(.050,.042,.032),.45,95,.03); t.streaks(B,(.50,.49,.44),.24,110,.03,.58,.76,.8,seed=8,name='mineral_streaks'); t.lay(t.scratches(480,1,6,.83,.022)*(bl|vp|pi_|wh)*.5,t.C*1.4+.03,.55,add_h=-3e-5,name='scratches'); t.smudges(B,.13); k_=np.maximum(gf,og); t.grime(1-.9*k_,.85,color=(.032,.026,.019)); t.dust(1-.8*k_,.52)
t.lap('done'); t.save(out,'WaterPump_'+setn.capitalize(),masks='--masks' in sys.argv)
