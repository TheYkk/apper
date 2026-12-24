import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from streettex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=59,size={'head':.80,'ped':.70,'pole':.95}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; F=(0,-1,0); BK=(0,1,0); UP=(0,0,1); K='#141414'; Rxy=np.hypot(X,Y); TH=np.degrees(np.arctan2(X,-Y))
YEL=hexc('#dfa012'); GRN=hexc('#27403a')
yp=M('yellow_poly'); ya=M('yellow_paint'); bk_=M('black_poly'); al=M('black_alu'); pp=M('pole_paint')
t.base(yp,YEL,.46,0,var=.07,grain=9e-5,grain_f=520); t.paint(f(ya),YEL*.96,.36,var=.07); t.base(bk_,(.022,.022,.023),.52,0,var=.12,grain=9e-5,grain_f=520); t.paint(f(al),(.020,.020,.021),.62); t.paint(f(pp),GRN,.34,var=.10)
t.lay(yp*ss(.35,.75,t.noise(3.5,3,5)+.25*t.up)*.50,hexc('#e9c062'),.62,name='sun_fade'); t.lay(bk_*ss(.40,.75,t.noise(4,3,6)+.30*t.up)*.60,(.085,.082,.078),.72,name='uv_chalk'); t.lay(al*ss(.45,.75,t.noise(3,3,7))*.35,(.050,.049,.047),.7); t.lay(pp*ss(.42,.75,t.noise(3,3,8))*.40,hexc('#4d645b'),.5,name='sun_fade')
for n,c,r,v in(('zinc',(.55,.53,.49),.34,.14),('stainless',(.60,.60,.59),.24,.08),('aluminium',(.58,.58,.58),.38,.08),('anchor_steel',(.34,.33,.31),.42,.15)): t.base(M(n),c,r,1,var=v,part_var=.10,grain=1.5e-5)
t.base(M('rubber'),(.022,.021,.020),.80,0,grain=8e-5); t.base(M('cable'),(.026,.026,.027),.55,0,var=.15,grain=3e-5); t.base(M('grey_poly'),hexc('#8f9694'),.50,0,var=.05,grain=8e-5); t.base(M('cam_white'),hexc('#d9d8d0'),.38,0,var=.05,grain=4e-5); t.base(M('cam_glass'),(.006,.008,.014),.05,0,grain=0); t.base(M('sign_blue'),hexc('#1d4f8f'),.38,0,var=.04,grain=1e-5); t.base(M('sign_white'),hexc('#eeece2'),.38,0,var=.03,grain=1e-5); t.base(M('ped_face'),(.012,.012,.013),.14,0,grain=0); t.base(M('led_red'),(.55,.02,.015),.15,0,grain=0); t.Em[M('led_red')]=np.array((1.,.05,.03),f32)
t.H+=(ya|pp)*((t.noise(16,3,10)-.5)*3e-4+(t.noise(280,2,11)-.5)*4e-5)
HZ={'r':3.420,'y':3.060,'g':2.700}
def wear_yellow(m,seed=0): t.enamel(f(m),(hexc('#9b9d98'),hexc('#6b2a17')),.52,bias=.02,flat=.38,thick=1.2e-4,rust=.75,seed=seed)
if setn=='head':
    # LED lenses: hexagonal optic cells, a ring of LEDs behind tinted polycarbonate
    for k,(c,e) in {'r':((.42,.018,.012),(1.,.045,.020)),'y':((.40,.20,.018),(1.,.42,.03)),'g':((.015,.24,.13),(.05,1.,.45))}.items():
        m=M('lens_'+k); i=np.flatnonzero(m)
        if not len(i): continue
        u=X[i]; v=Z[i]-HZ[k]; p=.0125; rr=np.hypot(u,v); a=np.round(v/(p*.866)); du=u-(np.round(u/p-(a%2)*.5)+(a%2)*.5)*p; dv=v-a*p*.866
        # exact nearest hex cell: test both candidate rows
        b=a+np.sign(v-a*p*.866); du2=u-(np.round(u/p-(b%2)*.5)+(b%2)*.5)*p; dv2=v-b*p*.866; sw=np.hypot(du2,dv2)<np.hypot(du,dv); du=np.where(sw,du2,du); dv=np.where(sw,dv2,dv); d=np.hypot(du,dv)
        on=1. if k=='r' else .0; cell=1-ss(.0045,.0062,d); dot=1-ss(.0012,.0030,d); inr=1-ss(.128,.136,rr)
        col=np.asarray(c,f32)[None]*(.35+.75*cell*inr)[:,None]; mm=np.zeros(t.n,f32); mm[i]=1; C=np.zeros((t.n,3),f32); C[i]=col+dot[:,None]*inr[:,None]*(np.array((.18,.17,.15),f32) if not on else 0); t.lay(mm,C,.12,0)
        h=np.zeros(t.n,f32); h[i]=np.sqrt(np.clip(1-(d/.0072)**2,0,1))*1.3e-3*inr; t.H+=h
        if on: E=np.asarray(e,f32)[None]*((.16+.55*cell+1.2*dot)*inr*(.85+.3*(1-rr/.145)))[:,None]; t.Em[i]=E
        t.lay(mm*ss(.50,.75,t.noise(8,4,20)+ss(-.02,-.14,Z-HZ[k])*.22)*.45,(.13,.105,.075),.62,name='lens_dirt'); t.lay(mm*t.scratches(500,21,4,.85,.02)*.4,t.C*1.6+.04,.35)
    # door castings: text under each hood, section data
    a=Art(120,20,16); a.text(60,10,'LUMARC  300 LED',12); 
    for k,z in HZ.items(): t.decal(a.im,(0,-.415,z-.161),F,UP,.105,m=f(bk_),emboss=6e-4,depth=.006); a2=Art(40,16,16); a2.text(20,8,{'r':'RED','y':'AMBER','g':'GREEN'}[k],10); t.decal(a2.im,(-.135,-.415,z-.158),F,UP,.034,m=f(bk_),emboss=5e-4,depth=.006)
    a=Art(100,60,18,'#ecebe2'); a.rect(0,0,100,60,outline='#222',lw=.6); a.rect(0,0,100,12,'#1f2a35'); a.text(50,6.4,'LUMARC TRAFFIC SYSTEMS',7,'#fff')
    for i,q in enumerate(('MODEL  LS-3 300/300/300','SUPPLY  230 V  50 Hz   3 x 14 W','SERIAL  TL 0471-3-2019','EN 12368   IP55   CLASS A2/1')): a.text(5,19+i*7.5,q,5,K,MONO,'lm')
    barcode(a,5,48,60,9,4); a.text(95,53,'QC 7',5,K,anchor='rm'); t.decal(a.im,(-.080,-.215,3.40),BK,UP,.115,m=f(yp),rough=.35,height=1e-4,wear=.24,depth=.008)
    a=Art(80,70,16,'#f1c216'); a.rect(1.2,1.2,77.6,67.6,outline=K,lw=1.3); a.warn(40,30,21,'#f1c216',K,'bolt'); a.text(40,51,'230 V',11,K); a.text(40,62,'ISOLATE BEFORE OPENING',5,K); t.decal(a.im,(.075,-.215,3.40),BK,UP,.085,m=f(yp),rough=.33,height=1e-4,wear=.26,depth=.008)
    for i,z in enumerate(HZ.values()): a=Art(60,30,14); a.text(30,15,('3','2','1')[i]+'-0471',20,'#22242a',STEN); t.decal(a.im,(.0,-.215,z-.115),BK,UP,.11,m=f(yp),rough=.55,wear=.36,depth=.008)
    # retro-reflective yellow border on the back plate
    e=np.maximum(np.abs(X)-.350,np.abs(Z-3.060)-.710); bd=al*(t.N[:,1]<-.7)*(np.abs(e+.0275)<.0225)*(Y<-.27); hx,hid=t.cells(420,30); t.lay(bd*ss(.20,.30,t.noise(30,4,31)+.12),hexc('#e6b01a')*(.88+.24*hid)[:,None],.30,0,add_h=1.5e-4,name='reflective_tape'); jn=bd*((np.abs(np.abs(X)-.21)<.0010)|(np.abs((Z-2.35)%.36-.18)<.0010)); t.lay(jn*.9,(.02,.02,.018),.7,add_h=-1.4e-4); ck=np.abs(t.warp(50,.02,2,32).noise(40,2,33)-.5); t.lay(bd*(1-ss(.006,.02,ck))*ss(.5,.62,t.noise(9,3,34))*.7,(.10,.08,.04),.7)
    t.lap('art')
    wear_yellow(ya); t.enamel(f(al),((.33,.33,.33),),.50,bias=0,flat=.40,thick=6e-5,rust=.0,seed=60,iron=(.50,.50,.50))
    # polycarbonate: no chips, but whitened edges, crazing and scratches
    pc=yp|bk_; t.lay(yp*t.edge*ss(.40,.62,t.noise(36,3,40))*.55,hexc('#efd9a0'),.6,name='edge_whitening'); t.lay(bk_*t.edge*ss(.40,.62,t.noise(36,3,41))*.55,(.16,.155,.15),.6,name='edge_whitening'); cz=np.abs(t.warp(80,.008,2,42).noise(120,2,43)-.5); t.lay(pc*(1-ss(.006,.018,cz))*ss(.58,.70,t.noise(6,3,44))*.6,t.C*.45,.8,add_h=-9e-5,name='crazing')
    t.lay(t.scratches(480,1,6,.835,.020)*pc*.5,t.C*1.4+.03,.6,add_h=-3e-5,name='scratches')
    z_=M('zinc'); t.rust(ss(.50,.68,t.noise(30,5,45)+t.crev*.30+(t.rnd-.5)*.16)*z_*.85,.07); t.edgewear(z_|M('stainless'),amt=.6)
    B=f(yp|ya|al|bk_); rg=np.random.default_rng(3); t.bleed([(sx*.178,-.39,z+dz-.018) for sx in(1,) for z in HZ.values() for dz in(-.105,.105)],.006,.08,.85,seed=1,m=B,blob=.010); t.bleed([(sx*.200,-.284,z-.004) for sx in(-1,1) for z in(2.62,2.90,3.22,3.50)],.006,.10,.8,seed=2,m=B,blob=.011)
    # soot and rain runs, water trails from every hood
    t.streaks(B,(.028,.026,.022),.70,95,.028,.50,.70); t.streaks(f(yp|ya),(.62,.58,.46),.18,120,.03,.6,.78,.8,seed=8,name='mineral_streaks'); t.lay(yp*ss(.4,.9,t.up)*ss(.30,.6,t.noise(14,5,46))*.75,(.075,.066,.050),.9,add_h=5e-5,name='top_soot'); top=pt('visor_')*(t.up>.35); t.lay(top*ss(.30,.60,t.noise(18,5,47))*.75,(.19,.165,.125),.92,add_h=5e-5,name='visor_dust')
    for x,y,z,s_ in((.03,-.52,3.60,.013),(-.05,-.50,3.60,.010),(.06,-.56,3.235,.011)):
        q=t.noise(80,4,int(abs(x)*1000)+300); d=np.hypot(X-x,(Y-y)*.9)+(q-.5)*s_*1.1; w_=(1-ss(.7,1.,d/s_))*pt('visor_')*(t.up>.2)*(np.abs(Z-z)<.12); t.lay(w_*.92,np.array((.62,.62,.57),f32)*(.75+.4*q)[:,None],.75,0,add_h=3e-4,name='droppings')
    ln=M('lens_r','lens_y','lens_g'); t.smudges(~ln,.12); t.grime(1-.9*ln,.85,color=(.030,.026,.020)); t.dust(1-.85*ln,.42)
elif setn=='ped':
    # pedestrian display: red hand lit in LEDs, countdown digits, ghost of the walking figure
    pf=M('ped_face'); px,pz=-.330,2.120
    a=Art(336,356,4,'#000'); hand=[(-34,58),(-44,20),(-66,-8),(-60,-18),(-44,-8),(-36,2),(-37,-52),(-27,-54),(-23,-10),(-19,-10),(-18,-66),(-7,-66),(-5,-10),(-1,-10),(4,-60),(14,-59),(13,-8),(17,-7),(26,-44),(35,-41),(29,2),(27,34),(18,58)]
    hx=lambda P,cx,cy,k:[(cx+x*k,cy+y*k) for x,y in P]
    a.poly(hx(hand,98,190,1.45),'#fff')
    seg={'1':'bc','4':'fgbc'}; 
    def dig(x,y,c,w=56,h=118,q=15):
        S={'a':[(x,y,w,q)],'b':[(x+w-q,y,q,h/2)],'c':[(x+w-q,y+h/2,q,h/2)],'d':[(x,y+h-q,w,q)],'e':[(x,y+h/2,q,h/2)],'f':[(x,y,q,h/2)],'g':[(x,y+h/2-q/2,w,q)]}
        for s_ in c: [a.rect(*r,'#fff',r=2) for r in S[s_]]
    dig(188,128,'bc'); dig(254,128,'fgbc'); im=np.asarray(a.im.convert('L')).astype(f32)/255
    i=np.flatnonzero(pf&(t.N[:,1]<-.7)); u=X[i]-px; v=Z[i]-pz; ok=(np.abs(u)<.168)&(np.abs(v)<.178); p=.0062; cu=np.round(u/p)*p; cv=np.round(v/p)*p; d=np.hypot(u-cu,v-cv); s_=ndi.map_coordinates(im,[(.5-cv/.356)*im.shape[0],(cu/.336+.5)*im.shape[1]],order=1,mode='constant')*ok; led=1-ss(.0013,.0024,d); lit=ss(.4,.6,s_)
    t.C[i]=np.array((.010,.010,.011),f32)+np.array((.045,.040,.036),f32)*(led*ok)[:,None]; t.R[i]=.16; red=np.array((1.,.12,.03),f32); t.Em[i]=red[None]*(lit*(.18+1.25*led))[:,None]; hh=np.zeros(t.n,f32); hh[i]=led*ok*2.5e-4; t.H+=hh
    t.lay(pf*ss(.50,.75,t.noise(8,4,20)+ss(-.05,-.17,Z-pz)*.2)*.35,(.10,.085,.065),.55,name='lens_dirt')
    a=Art(100,60,18,'#ecebe2'); a.rect(0,0,100,60,outline='#222',lw=.6); a.rect(0,0,100,12,'#1f2a35'); a.text(50,6.4,'LUMARC TRAFFIC SYSTEMS',7,'#fff'); [a.text(5,19+i_*7.5,q,5,K,MONO,'lm') for i_,q in enumerate(('MODEL  PC-400 COUNTDOWN','SUPPLY  230 V  50 Hz   11 W','SERIAL  PC 1187-2019','EN 12368   IP55'))]; barcode(a,5,48,60,9,9); t.decal(a.im,(px,.030,2.16),BK,UP,.13,m=f(yp),rough=.35,height=1e-4,wear=.25,depth=.008)
    a=Art(90,70,14); a.text(45,35,'PED 2',34,'#22242a',STEN); t.decal(a.im,(px,.030,2.02),BK,UP,.15,m=f(yp),rough=.55,wear=.36,depth=.008)
    a=Art(74,60,16,'#2a2d86'); a.text(37,18,'OUTER',16,'#f4e6b0'); a.text(37,36,'ORBIT',16,'#f4e6b0'); a.text(37,51,'NEW EP OUT NOW',6.5,'#f08a3c'); t.decal(a.im.rotate(7,expand=True,resample=Image.BICUBIC),(px-.200,-.03,2.05),(-1,0,0),UP,.095,m=f(yp),rough=.35,height=1.2e-4,wear=.27,depth=.008)
    # push button plate
    sz=1.234; a=Art(128,166,16,'#eeece2'); a.rect(2,2,124,162,outline=K,lw=1.4,r=4); a.text(64,15,'TO CROSS',16,K); a.line([(8,26),(120,26)],K,1); 
    a.circ(26,47,13,None,K,1.4); a.poly([(22,40),(30,40),(30,46),(35,46),(26,56),(17,46),(22,46)],K); a.text(48,41,'PUSH BUTTON',10.5,K,anchor='lm'); a.text(48,53,'WAIT FOR SIGNAL',8.6,K,anchor='lm')
    for y_,c_,q1,q2 in((78,'#1c8a45','START CROSSING','Watch for turning cars'),(103,'#d8691a','DO NOT START','Finish if you have begun'),(128,'#c8231c','DO NOT CROSS','')): a.rect(8,y_-10,27,20,c_,r=2); a.text(40,y_-4 if q2 else y_,q1,8.6,K,anchor='lm'); a.text(40,y_+5,q2,6,K,MED,'lm')
    a.poly([(22,69),(26,73),(23,76),(27,84),(23,85),(20,79),(17,85),(14,84),(18,75)],'#fff'); a.poly(hx(hand,22,104,.12),'#fff'); a.poly(hx(hand,22,128,.12),'#fff'); a.poly([(100,148),(118,153),(100,158),(100,155),(58,155),(58,151),(100,151)],K); a.text(32,153,'HARBOUR',8.5,K)
    t.decal(a.im,(0,-.0946,sz),F,UP,.128,m=f(pt('pb_sign$')),rough=.34,depth=.004,wear=.13)
    a=Art(60,40,18); a.poly([(46,20),(30,8),(30,15),(12,15),(12,25),(30,25),(30,32)],'#fff'); t.decal(a.im,(0,-.1420,1.080),F,UP,.034,m=f(pt('pb_button')),emboss=5e-4,depth=.02)
    st=pt('pb_(ring|button)'); q=np.arctan2(Z-1.084,X); t.H+=st*np.sin(np.hypot(X,Z-1.084)*2*np.pi/.0009)*4e-6
    # street name
    for s_,n_ in((-1,F),(1,BK)):
        a=Art(640,170,5); a.rect(9,16,622,138,outline='#fff',lw=4,r=14); fit(a,40,82,'HARBOUR RD',100,'#fff',BOLD,440); a.text(604,60,'400',40,'#fff',anchor='rm'); a.text(604,112,'WARD 3',26,'#fff',MED,'rm'); t.decal(a.im,(.400,s_*.00225,2.330),n_,UP,.640,m=f(pt('blade$')),rough=.33,depth=.002,height=6e-5,wear=.12)
    bl=pt('blade$'); hx_,hid=t.cells(520,30); t.lay(bl*.12,t.C*(.6+.8*hid)[:,None],None); dt=1-ss(.007,.011,np.hypot(X-.56,Z-2.300)); t.H-=bl*dt*3e-3*(Y<0); t.H+=bl*dt*3e-3*(Y>0)     # a stone hit it
    t.lay(bl*(1-ss(.0045,.0075,np.hypot(X-.56,Z-2.300)+(t.noise(200,2,31)-.5)*.004)),(.45,.44,.42),.35,1,name='stone_hit')
    a=Art(100,40,14); a.text(50,20,'zebo',28,'#e9e6dc',MARK); t.decal(a.im.rotate(6,expand=True,resample=Image.BICUBIC),(.40,.003,2.29),BK,UP,.16,m=f(bl),rough=.3,opacity=.8,depth=.004)
    a=Art(76,90,14,'#ecebe2'); a.rect(0,0,76,90,outline='#222',lw=.8); a.warn(38,28,19,'#f1c216',K,'bolt'); a.text(38,54,'TRAFFIC CONTROL',7.6,K); a.text(38,64,'DO NOT OPEN',7.6,K); a.text(38,76,'JB-0471',9,K,MONO); t.decal(a.im,(0,.129,1.645),BK,UP,.062,m=f(pt('jbox_lid')),rough=.35,height=1e-4,wear=.24,depth=.004)
    a=Art(80,24,16); a.text(40,12,'LUMARC  VISION 2',11,'#30343a'); 
    for s_ in(-1,1): t.decal(a.im,(s_*.037,-.03,3.906),(s_,0,0),UP,.075,m=f(M('cam_white')),rough=.4,wear=.2,depth=.012)
    t.lap('art')
    wear_yellow(ya); pc=yp|bk_|M('grey_poly')|M('cam_white'); t.lay(pc*t.edge*ss(.40,.62,t.noise(36,3,40))*.45,t.C*1.35+.06,.6,name='edge_whitening'); cz=np.abs(t.warp(80,.008,2,42).noise(120,2,43)-.5); t.lay(pc*(1-ss(.006,.018,cz))*ss(.58,.70,t.noise(6,3,44))*.6,t.C*.45,.8,add_h=-9e-5,name='crazing'); t.lay(t.scratches(480,1,6,.835,.020)*(pc|ya|bl|M('sign_white'))*.5,t.C*1.4+.03,.6,add_h=-3e-5,name='scratches')
    pb=t.near((0,-.11,1.084),.085); t.lay(ya*np.clip(pb*1.3,0,1)*ss(.45,.68,t.noise(45,4,50)+t.edge*.3)*.85,(.46,.45,.43),.26,1,add_h=-8e-5,name='hand_polish'); t.lay(st*t.scratches(900,10,6,.76,.03)*.6,(.72,.72,.70),.35,1,add_h=-1e-5); t.lay((ya|M('sign_white'))*ss(.42,.7,t.noise(18,4,51))*np.clip(t.near((0,-.10,1.12),.16),0,1)*.42,(.055,.045,.034),.42,name='hand_grease')
    z_=M('zinc'); t.rust(ss(.50,.68,t.noise(30,5,45)+t.crev*.30+(t.rnd-.5)*.16)*z_*.85,.07); t.edgewear(z_|M('stainless')|M('aluminium'),amt=.6); t.lay(M('aluminium')*ss(.5,.7,t.noise(40,4,46)+t.crev*.2)*.5,(.33,.33,.32),.7,.4,name='oxide')
    B=f(~(pf|M('cable')|M('cam_glass'))); t.bleed([(-.538,-.12,2.12+dz-.018) for dz in(-.13,.13)]+[(.0,-.095,1.156)]+[(sx*.045,.13,1.64+q*.065) for sx in(-1,1) for q in(-1,1)]+[(sx*.051,-.12,1.08+q*.058) for sx in(-1,1) for q in(-1,1)],.0045,.06,.8,seed=1,m=B,blob=.008)
    t.streaks(B,(.028,.026,.022),.60,95,.028,.50,.70); t.streaks(f(yp|ya),(.62,.58,.46),.16,120,.03,.6,.78,.8,seed=8,name='mineral_streaks'); t.lay(B*ss(.4,.9,t.up)*ss(.30,.6,t.noise(14,5,47))*.70,(.12,.105,.080),.92,add_h=5e-5,name='top_soot')
    c_=np.maximum(pf,M('cam_glass')); t.smudges(~pf,.12); t.grime(1-.9*c_,.80,color=(.030,.026,.020)); t.dust(1-.85*c_,.42)
else:
    con=M('concrete'); mort=M('mortar'); mean1=lambda a:a/a.mean(0,keepdims=True); cc=t.tri('cracked_concrete_diff',.62,.13); cd=t.tri('cracked_concrete_disp',.62,.13)[:,0]
    t.lay(f(con),np.array((.24,.23,.21),f32)*mean1(cc)**1.2*(.62+.75*t.noise(8,4,12))[:,None],.80,0); t.H+=con*(cd-.5)*1.2e-3; d_,ci=t.cells(150,5); ag=ss(.42,.30,d_)*(ci>.45); ex=np.clip(ss(.05,.5,1-t.up)+ss(.58,.70,t.noise(12,4,13)),0,1); t.lay(con*ex*ag*.85,np.stack([.16+.22*ci,.15+.19*ci,.135+.15*ci],1),.62,add_h=5.5e-4,name='aggregate'); t.base(mort,(.25,.24,.21),.88,0,var=.25,grain=8e-4,grain_f=70)
    cb=pt('base_'); t.H+=cb*((t.noise(48,4,14)-.5)*7e-4+(t.noise(300,3,15)-.5)*1.8e-4)
    # cast text on the base door, asset numbers, stickers wrapped on the pole
    al_=math.radians(6); n_=(0,-math.cos(al_),math.sin(al_)); u_=(0,math.sin(al_),math.cos(al_)); a=Art(90,90,14); a.text(45,18,'CITY',15); a.text(45,38,'TRAFFIC',15); a.text(45,57,'SIGNALS',15); a.line([(8,69),(82,69)],lw=1.4); a.text(45,79,'HALVORN 1994',8.5); t.decal(a.im,(0,-.1480,.212),n_,u_,.088,m=f(pt('base_door$')),emboss=1.4e-3,depth=.012)
    P=f(pt('pole$')); A_=lambda im,az,z,w,**k:t.cyl(im,az,z,.057,w,m=P,**k)
    a=Art(60,150,12); [a.text(30,25+i*42,c_,44,'#f0efe6',BOLD) for i,c_ in enumerate('471')]; A_(a.im,0,1.70,.055,rough=.4,wear=.28,height=5e-5); A_(a.im,180,1.42,.055,rough=.4,wear=.28,height=5e-5)
    a=Art(100,130,14,'#efeadb'); a.rect(3,3,94,124,outline='#222',lw=1); a.text(50,20,'ROOM',22,K); a.text(50,40,'FOR RENT',17,K); a.text(50,57,'Sunny, 4th floor, near tram',6.4,K,MED); a.text(50,66,'No smokers. Cats welcome.',6.4,K,MED); a.text(50,82,'555-0193',15,'#a32018',MARK); [a.line([(3+i*13.4,98),(3+i*13.4,127)],'#777',.4) for i in range(1,7)]; b=np.asarray(a.im).copy(); k_=14
    for i in(1,2,5): b[int(98*k_):,int((3+i*13.4)*k_):int((3+(i+1)*13.4)*k_),3]=0
    A_(torn(Image.fromarray(b),3,.03),-28,1.485,.100,rough=.85,height=1.6e-4,wear=.24)
    for im_,az,z,w,wr in(((lambda q:(q.circ(25,25,24,'#e9e4d2'),q.circ(25,25,21,'#c8371f'),q.text(25,19,'EAT',12,'#fff'),q.text(25,32,'MORE PIE',7,'#fff'),q.im)[-1])(Art(50,50,16)),38,1.36,.060,.24),((lambda q:(q.rect(0,0,70,34,'#16181c',r=2),q.text(35,13,'STATIC',14,'#7fe0c8'),q.text(35,26,'BLOOM',10,'#e9e6dc'),q.im)[-1])(Art(70,34,16)),12,.735,.075,.26),((lambda q:(q.rect(0,0,60,60,'#f2c21a',r=3),q.text(30,22,'SLOW',18,K),q.text(30,42,'DOWN',18,K),q.im)[-1])(Art(60,60,14)),120,1.18,.065,.25),((lambda q:(q.rect(0,0,60,44,'#d9d6ca',r=2),q.text(30,14,'BIKE FIX',12,'#1c4686'),q.text(30,30,'555-0128',9,K),q.im)[-1])(Art(60,44,14)),-110,1.05,.070,.28),((lambda q:(q.rect(0,0,80,50,'#2f7d54',r=2),q.text(40,18,'PARK(ING)',14,'#fff'),q.text(40,35,'DAY 20 SEPT',9,'#fff'),q.im)[-1])(Art(80,50,14)),-60,.83,.080,.29)): t.cyl(im_.rotate((az%13)-6,expand=True,resample=Image.BICUBIC),az,z,.057,w,m=P,rough=.36,height=1.3e-4,wear=wr)
    for az,z,sd in((70,1.55,4),(-80,1.30,5),(15,.96,6),(160,.90,7),(-150,1.62,8),(-10,1.22,9),(100,.72,10)): a=Art(60,44,10,'#cfcbbd'); t.cyl(torn(a.im,sd,.2),az,z,.057,.07,m=P*ss(.42,.60,t.noise(28,4,sd)),rough=.88,height=9e-5)
    a=Art(60,160,10); a.text(30,80,'x',1,'#fff'); v=Art(170,60,9); v.text(85,30,'ORKA',46,'#c9ccd0',MARK); A_(v.im.transpose(Image.ROTATE_90),-45,1.13,.066,rough=.3,opacity=.85); v=Art(150,60,9); v.text(75,30,'nine*',42,'#101114',MARK); A_(v.im.transpose(Image.ROTATE_90),75,.88,.060,rough=.3,opacity=.8)
    # yellow band of old tape and staples, tape residue
    tp=P*(np.abs(Z-1.905-.003*np.sin(np.radians(TH)*2))<.024); t.lay(tp*ss(.30,.36,t.noise(22,4,16)),hexc('#b9b4a4'),.55,0,add_h=1.5e-4,name='duct_tape'); wv=np.sin(Z*2*np.pi/.0016)*np.sin(np.radians(TH)*.057*2*np.pi/.0016); t.H+=tp*wv*3e-5
    t.lap('art')
    low=1-ss(.06,.50,Z); 
    t.enamel(f(pp),(hexc('#8a9088'),hexc('#b98f1d'),hexc('#7b2f1c')),.55,bias=low*.05+pt('(base_plate|base_ribs)')*.05,flat=.40,thick=1.4e-4,rust=.8)
    t.rust(ss(.50,.66,t.noise(22,5,17)+low*.20+t.crev*.16)*(pt('base_plate')|(pt('base_cast')&(Z<.14)))*.9,.10,h=1.5e-4); an=M('anchor_steel'); t.rust(ss(.40,.60,t.noise(28,5,18)+t.crev*.25)*an*.92,.09,h=1.5e-4); t.rust(ss(.54,.70,t.noise(30,5,19)+t.crev*.3+(t.rnd-.5)*.15)*M('zinc')*.85,.07); t.edgewear(an|M('zinc')|M('stainless'),amt=.6)
    B=f(pp); rg=np.random.default_rng(4); q=lambda a,r_,z:(r_*math.sin(math.radians(a)),-r_*math.cos(math.radians(a)),z)
    t.bleed([q(rg.uniform(0,360),.060,z) for z in(1.01,1.26,1.99,2.23,2.41,2.50,2.60,3.62,3.74) for _ in(0,1,2)],.006,.16,.85,seed=1,m=B,blob=.010); t.bleed([(rg.uniform(-.07,.07),-.15,.125) for _ in range(5)]+[(rg.uniform(-.06,.06),-.14,.295) for _ in range(4)],.008,.05,.85,seed=2,m=B,blob=.012); t.bleed([q(rg.uniform(0,360),.088,.395) for _ in range(9)],.009,.14,.8,seed=3,m=B,blob=.012)
    t.streaks(B,(.035,.032,.026),.50,100,.025); t.streaks(B,(.42,.42,.38),.10,120,.03,.6,.78,.8,seed=8,name='mineral_streaks')
    # dogs and road salt at the bottom
    n2=t.noise(14,5,20); sp=(1-ss(.10,.62,Z+(n2-.5)*.35))*ss(.40,.64,.6*t.noise(130,3,21)+.4*n2)*(pp|an); t.lay(sp*.6,(.19,.155,.11),.92,name='splash_dirt'); sl=(1-ss(.25,.55,Z+(n2-.5)*.2))*ss(.55,.7,t.noise(60,4,22,sq=(1,1,.12)))*pp; t.lay(sl*.22,(.50,.49,.44),.9,add_h=5e-5,name='road_salt')
    g=con|mort; ft=np.maximum(np.abs(X),np.abs(Y)); t.lay(g*ss(.250,.205,ft+(t.noise(18,4,23)-.5)*.06)*.5,(.17,.075,.03),.86,name='rust_bleed'); nf=t.noise(260,3,24); ms=ss(.54,.68,n2*.8+t.crev*.35+t.occ*.25)*g; t.lay(ms*.85,np.stack([.050+.07*nf,.068+.095*nf,.016+.018*nf],1),.95,0,add_h=6e-4,name='moss'); t.H+=ms*(nf-.5)*1.1e-3; w=t.warp(16,.05,3,25); cl=np.abs(w.noise(10,3,26)-.5); t.lay((1-ss(.0025,.006,cl))*g*ss(.42,.54,t.noise(5,2,27))*.9,(.030,.026,.020),.95,add_h=-9e-4,name='cracks')
    t.lay(t.scratches(420,1,6,.83,.022)*pp*.5,t.C*1.5+.03,.55,add_h=-3e-5,name='scratches'); t.lay(t.scratches(330,7,4,.862,.018)*pp*(Z<1.4)*.45,(.40,.39,.37),.35,.9,add_h=-9e-5,name='deep_scratches'); t.smudges(B,.13); t.grime(1.,.80,color=(.032,.028,.021)); t.dust(1.,.36)
t.lap('done'); t.save(out,'TrafficLight_'+setn.capitalize(),masks='--masks' in sys.argv)
