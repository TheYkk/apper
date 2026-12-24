import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from streettex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=67,size={'head':.75,'mid':.80,'column':1.05}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; F=(0,-1,0); BK=(0,1,0); UP=(0,0,1); K='#141414'; Rxy=np.hypot(X,Y); TH=np.degrees(np.arctan2(X,-Y)); mean1=lambda a:a/a.mean(0,keepdims=True)
F2=lambda n:f'../fonts2/{n}'; R=lambda z:.0980-.0420*(z-.10)/5.20
NAVY=hexc('#26313f'); pp=M('pole_paint')
def pole_paint(low):
    t.paint(f(pp),NAVY,.36,var=.10); t.lay(pp*ss(.42,.75,t.noise(3,3,8)+.10*t.up)*.45,hexc('#5b6774'),.52,name='sun_fade'); t.H+=pp*((t.noise(16,3,10)-.5)*3e-4+(t.noise(280,2,11)-.5)*4e-5)
    we=pt('(arm_weld|base_gusset|base_shoe)'); bead=np.sin(t.noise(30,2,12)*60)*.5; t.H+=pt('arm_weld')*(t.noise(240,2,13)-.5)*8e-4
    return lambda bias,am,sd:t.enamel(f(pp),(hexc('#8d9a93'),hexc('#c9a13a'),hexc('#7b2f1c')),am,bias=bias,flat=.40,thick=1.5e-4,rust=.8,seed=sd)
def small_metals():
    for n,c,r,v in(('zinc',(.55,.53,.49),.34,.14),('stainless',(.60,.60,.59),.24,.08),('anchor',(.34,.33,.31),.42,.15),('copper',(.72,.33,.17),.3,.1),('terminal',(.60,.47,.22),.3,.12)):
        m=M(n)
        if m.any(): t.base(m,c,r,1,var=v,part_var=.10,grain=1.5e-5)
def zinc_wear():
    z_=M('zinc'); t.rust(ss(.50,.68,t.noise(30,5,45)+t.crev*.30+(t.rnd-.5)*.16)*z_*.88,.07); t.edgewear(z_|M('stainless'),amt=.6)
def plastics():
    for n,c,r in(('black_poly','#17181a',.52),('rubber','#121212',.8),('cell_blue','#2f5f9c',.34),('clear_poly','#a7aba6',.30),('cable','#191a1b',.55),('lock_blue','#1f4fa3',.38),('fuse_grey','#7d8488',.45),('fuse_red','#b3261c',.40),('fibre_white','#d6d4ca',.48),('wire_brown','#5a2c14',.4),('wire_blue','#2a63b8',.4),('wire_green','#3d8a34',.4),('wire_black','#161617',.4)):
        m=M(n)
        if m.any(): t.base(m,hexc(c),r,0,var=.08,grain=4e-5)
def splat(L,m):
    for x,y,s_,sd in L:
        nn=t.noise(80,4,sd); d=np.hypot(X-x,Y-y)+(nn-.5)*s_*1.2; t.lay(m*(1-ss(.70,1.,d/s_))*(t.N[:,2]>.15)*.94,np.array((.64,.63,.58),f32)*(.70+.45*nn)[:,None],.75,0,add_h=3.5e-4,name='droppings'); r_=m*(np.abs(X-x+(nn-.5)*.012)<.0035)*(np.sign(Y)==np.sign(y+1e-6))*(np.abs(Y)>abs(y))*(np.abs(Y)<abs(y)+s_*3); t.lay(r_*.85,(.58,.57,.52),.75,add_h=2e-4,name='droppings')
if setn=='head':
    al=M('head_alu'); ln=M('lens'); hx=1.24; hz=5.316
    small_metals(); plastics(); coat=pole_paint(0)
    # luminaire: die-cast alloy with a chalked grey powder coat
    t.paint(f(al),hexc('#8e969b'),.44,var=.07); t.H+=al*(t.noise(60,4,14)-.5)*2.6e-4; t.lay(al*ss(.38,.72,t.noise(4,4,15)+.28*t.up)*.60,hexc('#b7bcbb'),.68,name='uv_chalk')
    # LED engine behind prismatic glass: 5 x 9 emitters, square prisms
    u=(X-hx-.390); v=Y; px,py=.040,.030; du=u-np.round(u/px)*px; dv=v-np.round(v/py)*py; d=np.hypot(du,dv); on=(np.abs(u)<.180)&(np.abs(v)<.077); pr=np.maximum(np.abs(((u*1000/6)%1)-.5),np.abs(((v*1000/6)%1)-.5))*2
    t.base(ln,(.66,.66,.60),.12,0,var=.03,grain=0); t.H+=ln*(1-pr)*5e-4; cell=np.exp(-(d/.0085)**2)*on; hal=np.exp(-(u/.17)**2-(v/.075)**2); E=np.array((1.,.80,.50),f32)[None]*(ln*(.24*hal*(1.15-.5*pr)+1.30*cell+.05))[:,None]; t.Em+=E
    bug=t.cells(120,16); by=ss(.02,.07,-(t.N[:,2]+.9))+0; t.lay(ln*ss(.50,.70,t.noise(18,4,17)+.22*ss(.12,.20,np.abs(u))+.2*ss(.05,.085,np.abs(v)))*.50,(.16,.13,.085),.6,name='lens_dirt'); fly=ln*(bug[0]<.16)*(bug[1]>.80); t.lay(fly*.9,(.03,.022,.015),.8,add_h=2e-4,name='dead_flies'); t.Em*=(1-.55*np.clip(t.layers['lens_dirt']+fly*.9,0,1))[:,None]
    # cast and printed marks
    a=Art(200,40,10); a.text(100,20,'LUMARC  CX-120',24)
    for s_ in(-1,1): t.decal(a.im,(hx+.36,s_*.139,hz+.012),(0,s_,.25),UP,.19,m=f(pt('head_hull')),emboss=9e-4,depth=.03)
    a=Art(100,60,16,'#ecebe2'); a.rect(0,0,100,60,outline='#222',lw=.6); a.rect(0,0,100,12,'#1f2a35'); a.text(50,6.4,'LUMARC STREET LIGHTING',7,'#fff'); [a.text(5,19+i*7.5,q,5,K,MONO,'lm') for i,q in enumerate(('MODEL  CX-120 LED  3000 K','INPUT  230 V  50 Hz   118 W','SERIAL  CX 0426-8-2021','EN 60598   IP66   IK09'))]; barcode(a,5,48,60,9,4); t.decal(a.im,(hx+.085,-.0650,hz+.010),(-.35,-1,.15),UP,.075,m=f(pt('head_hull')),rough=.35,height=1e-4,wear=.24,depth=.03)
    a=Art(60,60,12,'#f1c216'); a.rect(2,2,56,56,None,K,2); a.text(30,31,'118',30,K); t.decal(a.im,(hx+.50,0,hz-.0275),(0,0,-1),(1,0,0),.05,m=f(pt('head_hull')),rough=.4,wear=.25,depth=.03)
    a=Art(150,40,12); a.text(75,20,'4 2 6',34,'#d8dad6',STEN); t.decal(a.im,(.55,-.028,5.243),(.0,-1,0),UP,.13,m=f(pt('arm_top')),rough=.5,wear=.30,depth=.03)
    t.lap('art'); coat(.02,.55,0); t.enamel(f(al),(hexc('#4a5055'),),.50,bias=0,flat=.38,thick=1.1e-4,rust=0,seed=70,iron=(.62,.62,.62)); t.lay(al*ss(.50,.66,t.noise(40,4,18)+.25*t.crev)*.45,(.55,.55,.52),.85,0,add_h=6e-5,name='white_oxide'); zinc_wear()
    t.lay(M('cell_blue')*ss(.4,.7,t.noise(5,3,19)+.3*t.up)*.6,hexc('#8fa9c6'),.65,name='uv_chalk'); t.base(M('cell_window'),(.03,.04,.05),.1,0,grain=0)
    B=f(pp|al); rg=np.random.default_rng(5); t.bleed([(hx-.045+d_,s_*.040,hz-.004) for s_ in(-1,1) for d_ in(-.018,.018)]+[(x,s_*.027,5.02+.30*(1-(1-x/1.18)**2.2)-.0) for x in(.20,.41,.59,.75,1.0) for s_ in(-1,1)]+[(-.075,s_*.014,z+d_) for z in(5.035,4.635) for s_ in(-1,1) for d_ in(-.035,.025)],.006,.075,.85,seed=1,m=B,blob=.011)
    t.streaks(B,(.030,.028,.023),.60,95,.028,.50,.70); t.streaks(f(al),(.70,.69,.64),.20,120,.03,.6,.78,.8,seed=8,name='mineral_streaks'); t.lay(B*ss(.3,.9,t.up)*ss(.30,.6,t.noise(14,5,46))*.62,(.085,.078,.062),.92,add_h=5e-5,name='top_soot')
    lic=al*(t.up>.25)*ss(.60,.66,t.noise(46,4,47)+.10*(t.noise(6,3,48)-.5)); t.lay(lic*.8,np.stack([.30+.18*t.noise(200,2,49),.32+.16*t.noise(200,2,49),.17+.08*t.noise(200,2,49)],1),.95,0,add_h=4e-4,name='lichen')
    splat([(hx+.30,.035,.020,300),(hx+.44,-.055,.016,301),(hx+.22,-.045,.013,302),(hx+.52,.030,.014,303),(.50,.004,.014,304),(.84,-.006,.012,305)],B)
    t.lay(t.scratches(430,1,6,.83,.02)*B*.45,t.C*1.4+.04,.55,add_h=-3e-5,name='scratches'); t.smudges(~ln,.12); t.grime(1-.9*ln,.80,color=(.030,.026,.020)); t.dust(1-.9*ln,.38)
elif setn=='mid':
    small_metals(); plastics(); coat=pole_paint(0); al=M('head_alu'); t.paint(f(al),hexc('#8e969b'),.44,var=.07); bn=M('banner'); sg=M('sign'); bz0,bz1=2.62,3.92; r_=R(3.2); xc=-r_-.3225; W_=.545
    # ---- woven vinyl banner, printed both sides
    t.base(bn,hexc('#14304f'),.46,0,var=.03,grain=0)
    a=Art(535,1300,2.6,'#14304f'); im=a.im; gy=np.linspace(0,1,im.height); stops=np.array([[0x12,0x24,0x46],[0x2b,0x3f,0x74],[0xb2,0x4a,0x4c],[0xef,0x9a,0x4a],[0xf6,0xc9,0x6d]],f32); g=np.stack([np.interp(gy,[0,.30,.52,.66,.74],stops[:,c]) for c in range(3)],-1).astype(np.uint8); a.im=Image.fromarray(np.ascontiguousarray(np.broadcast_to(g[:,None],(im.height,im.width,3)))).convert('RGBA'); a.d=ImageDraw.Draw(a.im)
    rg=np.random.default_rng(3); [a.circ(rg.uniform(10,525),rg.uniform(40,420),rg.uniform(.8,2.6),'#fff3cf') for _ in range(70)]; a.circ(267,800,92,'#fbe3a0')
    a.poly([(0,905),(60,890),(60,850),(95,850),(95,880),(150,880),(150,820),(170,800),(190,820),(190,885),(250,885),(250,905)],'#1a2136'); a.poly([(330,905),(330,860),(375,860),(375,790),(383,770),(391,790),(391,860),(440,860),(440,880),(535,870),(535,905)],'#1a2136')
    a.rect(0,900,535,400,'#122a4a')
    for k in range(9): y=915+k*17; [a.line([(x-26+(k%2)*28,y),(x+(k%2)*28,y-5),(x+26+(k%2)*28,y)],['#e58a48','#c65c4a','#35558a'][min(2,k//3)],4) for x in range(-10,560,56)]
    a.poly([(180,872),(355,872),(330,908),(205,908)],'#0d1626'); a.poly([(262,770),(262,862),(196,862)],'#f4ead0'); a.poly([(272,745),(272,862),(345,862)],'#e2562f')
    for i in range(11): x=20+i*49.5; y=60+26*math.sin(i*.9)**2; a.circ(x,y,9,['#ffd873','#ff8a5c','#8fd6c9'][i%3])
    a.line([(0,46)]+[(20+i*49.5,50+26*math.sin(i*.9)**2) for i in range(11)]+[(535,50)],'#0a1220',3)
    a.text(267,150,'HARBOUR',96,'#fff1cf',F2('Righteous')); a.text(267,248,'LIGHTS',118,'#ffd873',F2('Righteous')); a.text(267,335,'FESTIVAL',62,'#fff1cf',F2('Righteous')); a.text(267,1105,'18 NOV to 6 JAN',46,'#ffd873'); a.text(267,1165,'PIER 9  /  OLD FERRY QUAY',30,'#fff1cf',MED); a.text(267,1235,'CITY OF MERIDIAN',30,'#8fd6c9')
    for s_,n_ in((-1,F),(1,BK)): t.decal(a.im,(xc,0,(bz0+bz1)/2),n_,UP,W_,1.300,m=f(pt('banner$')),depth=.12,cosmin=.0,rough=.46)
    pb=pt('banner$'); we=np.sin(X*2*np.pi/.0030)*np.sin(Z*2*np.pi/.0030); t.H+=bn*we*5e-5; hem=pb*((np.abs(Z-(bz1-.040))<.0022)|(np.abs(Z-(bz0+.040))<.0022)|(np.abs(X-(xc+W_/2-.022))<.0020)|(np.abs(X-(xc-W_/2+.022))<.0020)); st=(np.sin((X+Z)*2*np.pi/.012)>-.2); t.lay(hem*st*.8,(.62,.60,.52),.7,add_h=1.6e-4,name='stitching')
    wn=t.warp(9,.10,3,20); cr=np.abs(wn.noise(7,3,21,sq=(1,1,.4))-.5); t.H+=pb*((.5-cr)*2.0e-3); t.lay(pb*(1-ss(.004,.018,cr))*.35,t.C*1.4+.05,.62,name='banner_creases')
    fd=np.clip(ss(.30,.75,t.noise(2.4,4,22)+.25*(Z-3.27)),0,1); t.lay(pb*fd*.42,t.C*.45+np.array((.36,.33,.29),f32),.60,name='sun_fade'); t.lay(pb*ss(.665,.70,t.warp(60,.02,2,23).noise(50,4,24)+.12*ss(.06,.0,np.minimum(Z-bz0,bz1-Z)))*.9,(.55,.54,.50),.7,add_h=-9e-5,name='ink_cracks')
    t.streaks(f(bn),(.10,.085,.06),.55,80,.020,.50,.72); t.lay(bn*ss(.10,.0,Z-bz0+(t.noise(12,4,25)-.5)*.10)*.60,(.09,.075,.05),.8,name='banner_grime')
    # ---- parking sign
    sz=2.33; r=R(sz); a=Art(300,450,6,'#f1efe6'); a.rect(9,9,282,432,None,'#1b7a46',5,r=16); a.circ(150,96,62,'#1b7a46'); a.text(150,99,'P',96,'#fff'); a.text(150,196,'2 HOUR',52,'#1b7a46'); a.text(150,248,'PARKING',44,'#1b7a46'); a.line([(26,284),(274,284)],'#1b7a46',4); a.text(150,312,'MON to SAT  8 to 18',25,'#1b7a46'); a.text(150,344,'PAY BY PLATE  ZONE 426',18,'#1b7a46',MED); a.poly([(40,398),(78,372),(78,389),(222,389),(222,372),(260,398),(222,424),(222,407),(78,407),(78,424)],'#1b7a46')
    t.base(sg,(.55,.55,.55),.42,.85,var=.08,grain=1e-5); fr=sg*(t.N[:,1]<-.4); t.decal(a.im,(0,-r-.0213,sz),F,UP,.300,m=f(sg),depth=.006,rough=.32,height=7e-5,wear=.10,metal=0)
    hx,hid=t.cells(420,30); t.lay(fr*.10,t.C*(.6+.8*hid)[:,None]); a=Art(90,40,10); a.text(45,20,'nine*',30,'#17181c',MARK); t.decal(a.im.rotate(8,expand=True,resample=Image.BICUBIC),(.055,-r-.0213,2.175),F,UP,.12,m=f(sg),depth=.006,rough=.3,opacity=.9)
    a=Art(60,60,14); a.circ(30,30,29,'#17181a'); a.circ(30,30,26,'#8fd6c9'); a.text(30,22,'FREE',13,K); a.text(30,38,'HUGS',13,K); t.decal(a.im.rotate(-9,resample=Image.BICUBIC),(-.085,-r-.0213,2.455),F,UP,.062,m=f(sg),depth=.006,rough=.35,height=1.3e-4,wear=.24)
    for x,z in((.062,2.40),(-.035,2.235)): 
        d=np.hypot(X-x,Z-z)+(t.noise(200,2,31)-.5)*.003; ho=fr*(1-ss(.0045,.0060,d)); t.lay(ho*.97,(.02,.018,.016),.8,add_h=-1.5e-3,name='pellet_holes'); t.lay(fr*(ss(.0055,.007,d)*(1-ss(.0110,.0135,d)))*.9,(.50,.49,.47),.35,1,add_h=5e-4); t.rust(fr*ss(.0095,.012,d)*(1-ss(.013,.019,d))*.8,.05)
    # ---- hatch interior: warning label on the door, fuse text, dust and spider silk
    a=Art(76,100,14,'#f1c216'); a.rect(1.4,1.4,73.2,97.2,None,K,1.4); a.warn(38,34,24,'#f1c216',K,'bolt'); a.text(38,62,'DANGER',14,K); a.text(38,76,'230 VOLTS',10,K); a.text(38,88,'POLE 426',9,K,MONO); an=math.radians(17); t.decal(a.im,(-.075,-.1385,.560),(0,-.996,-.09),(math.sin(an),0,math.cos(an)),.066,m=f(pt('door$')),depth=.03,rough=.36,height=1.2e-4,wear=.23)
    a=Art(44,24,20); a.text(22,8,'FUSE 6A',9,'#e8e6da'); a.text(22,18,'HALVORN',6.4,'#e8e6da'); t.decal(a.im,(0,-.057,.812),F,UP,.034,m=f(M('fuse_grey')),depth=.004,wear=.12); [t.decal((lambda q:(q.text(10,10,s,14,'#f3f0e4'),q.im)[-1])(Art(20,20,20)),(-.018+.012*i,-.045,.7335),F,UP,.007,m=f(M('terminal')),depth=.004) for i,s in enumerate('LNE4')]
    t.lap('art'); coat(.02,.55,0); t.enamel(f(al),(hexc('#4a5055'),),.50,flat=.38,thick=1.1e-4,rust=0,seed=70,iron=(.62,.62,.62)); zinc_wear(); t.lay(sg*t.edge*.7,(.62,.62,.61),.3,1,name='edge_polish')
    bl=M('bulb'); cols=[hexc(c) for c in('#c8331c','#d99a1c','#2c7f49','#2d5fb0')]; q=((t.pid*7)%4)
    for i in range(4): t.base(bl&(q==i),cols[i],.16,0,var=.1,grain=0)
    t.lay(bl*ss(.5,.62,t.noise(80,3,32)+.2*t.edge)*.6,(.62,.60,.55),.4,name='bulb_paint_loss')
    B=f(pp|al|sg|M('fibre_white')); rg=np.random.default_rng(4); t.bleed([(0,-r-.022,sz+d-.004) for d in(-.185,.185)],.006,.11,.9,seed=1,m=f(sg),blob=.010); t.bleed([(x,0,z-.012) for z in(bz0,bz1) for x in(-r_-.06,-r_-.02)]+[(rg.uniform(-.05,.05),-.112,rg.uniform(.66,.92)) for _ in range(8)],.006,.07,.85,seed=2,m=B,blob=.010)
    t.streaks(f(pp|al|sg|M('fibre_white')|M('black_poly')),(.032,.029,.023),.50,95,.028,.50,.70); lk=M('lock_blue'); t.lay(lk*ss(.60,.68,t.noise(60,4,33)+.2*t.edge)*.9,(.05,.05,.05),.7,add_h=-2e-4,name='sheath_wear')
    inn=pt('hatch_(rail|fuse|wire|term)'); t.lay(inn*ss(.30,.62,t.noise(30,4,34)+.35*t.up)*.55,(.20,.17,.13),.94,add_h=6e-5,name='hatch_dust'); t.lay(t.scratches(450,1,6,.825,.020)*(pp|sg|al|M('black_poly'))*.5,t.C*1.4+.04,.55,add_h=-3e-5,name='scratches'); t.smudges(1.,.12); t.grime(1.-.4*bn,.80,color=(.030,.026,.020)); t.dust(1.-.6*bn,.36)
else:
    small_metals(); plastics(); coat=pole_paint(1); con=M('concrete'); mort=M('mortar'); cc=t.tri('cracked_concrete_diff',.62,.13); cd=t.tri('cracked_concrete_disp',.62,.13)[:,0]
    t.lay(f(con),np.array((.24,.23,.21),f32)*mean1(cc)**1.2*(.62+.75*t.noise(8,4,12))[:,None],.80,0); t.H+=con*(cd-.5)*1.2e-3; d_,ci=t.cells(150,5); ex=np.clip(ss(.05,.5,1-t.up)+ss(.58,.70,t.noise(12,4,13)),0,1); t.lay(con*ex*ss(.42,.30,d_)*(ci>.45)*.85,np.stack([.16+.22*ci,.15+.19*ci,.135+.15*ci],1),.62,add_h=5.5e-4,name='aggregate'); t.base(mort,(.25,.24,.21),.88,0,var=.25,grain=8e-4,grain_f=70)
    t.H+=pt('base_shoe')*((t.noise(48,4,14)-.5)*7e-4+(t.noise(300,3,15)-.5)*1.8e-4)
    a=Art(150,30,12); a.text(75,15,'HALVORN 1998',22); [t.decal(a.im,(0,s_*.1195,.215),(0,s_,.12),UP,.105,m=f(pt('base_shoe')),emboss=1.3e-3,depth=.02) for s_ in(-1,1)]
    P=f(pt('pole$')); C_=lambda im,az,z,w,**k:t.cyl(im,az,z,float(R(z)),w,m=P,**{**dict(rough=.36,height=1.3e-4,wear=.26),**k})
    a=Art(70,190,10); [a.text(35,34+i*58,c_,62,'#eceade') for i,c_ in enumerate('426')]; C_(a.im,0,1.86,.075,rough=.4,wear=.28,height=5e-5); C_(a.im,180,1.70,.075,rough=.4,wear=.28,height=5e-5)
    # posters: a lost cat, a gig, torn residue in layers
    a=Art(140,190,9,'#efeadb'); a.rect(4,4,132,182,None,'#222',1.4); a.text(70,24,'LOST CAT',30,'#b3271e'); a.rect(24,44,92,72,'#c9c2ae'); a.poly([(48,112),(44,78),(50,60),(60,70),(80,70),(90,60),(96,78),(92,112)],'#2a2622'); a.circ(60,84,4.5,'#e4c94a'); a.circ(80,84,4.5,'#e4c94a'); a.poly([(67,92),(73,92),(70,96)],'#c98a86'); a.text(70,132,'BISCUIT',24,K); a.text(70,152,'Black, one white paw. Very loud.',8.4,K,MED); a.text(70,171,'555-0177',20,'#1c3f8a',MARK); C_(torn(a.im,5,.03),-22,1.445,.140,rough=.86,height=1.8e-4,wear=.20,depth=.05)
    a=Art(150,210,8,'#e2562f'); a.text(75,36,'STATIC',44,'#17181a',F2('Bungee')); a.text(75,78,'BLOOM',44,'#17181a',F2('Bungee')); a.circ(75,126,30,'#17181a'); a.circ(75,126,20,'#f4ead0'); a.circ(75,126,7,'#17181a'); a.text(75,172,'FRI 12 / PIER 9',16,'#f4ead0'); a.text(75,192,'DOORS 20:00',13,'#f4ead0'); C_(torn(a.im,9,.05),62,1.36,.135,rough=.80,height=1.8e-4,wear=.29,depth=.05)
    for az,z,sd in((-70,1.62,4),(100,1.70,5),(150,1.30,6),(-120,1.35,7),(20,1.22,8),(-55,1.18,9),(170,1.05,10),(35,1.66,11)): t.cyl(torn(Art(70,54,8,'#cfcbbd').im,sd,.2),az,z,float(R(z)),.10,m=P*ss(.42,.60,t.noise(26,4,sd)),rough=.88,height=1e-4,depth=.05)
    for im_,az,z,w in(((lambda q:(q.circ(25,25,24,'#e9e4d2'),q.circ(25,25,21,'#2d6b8f'),q.text(25,19,'TINY',12,'#fff'),q.text(25,32,'WHALES',9,'#fff'),q.im)[-1])(Art(50,50,16)),22,1.60,.062),((lambda q:(q.rect(0,0,70,34,'#16181c',r=2),q.text(35,17,'zebo was here',10,'#7fe0c8',MARK),q.im)[-1])(Art(70,34,16)),-30,1.245,.085),((lambda q:(q.rect(0,0,60,44,'#d9d6ca',r=2),q.text(30,14,'BIKE FIX',12,'#1c4686'),q.text(30,30,'555-0128',9,K),q.im)[-1])(Art(60,44,14)),-100,1.52,.075),((lambda q:(q.rect(0,0,60,60,'#f2c21a',r=3),q.text(30,22,'LOOK',18,K),q.text(30,42,'UP',22,K),q.im)[-1])(Art(60,60,14)),128,1.55,.065)): C_(im_.rotate((az%13)-6,expand=True,resample=Image.BICUBIC),az,z,w)
    v=Art(190,64,8); v.text(95,32,'ORKA',50,'#c9ccd0',MARK); C_(v.im.transpose(Image.ROTATE_90),-52,.93,.080,rough=.3,opacity=.88,wear=0,height=0,depth=.05); v=Art(150,60,8); v.text(75,30,'KILO 7',40,'#d2452c',MARK); C_(v.im.transpose(Image.ROTATE_90),58,.90,.070,rough=.3,opacity=.85,wear=0,height=0,depth=.05)
    tp=P*(np.abs(Z-2.02-.003*np.sin(np.radians(TH)*2))<.026); t.lay(tp*ss(.30,.36,t.noise(22,4,16)),hexc('#b9b4a4'),.55,0,add_h=1.5e-4,name='duct_tape')
    st,si=t.cells(75,17); t.lay(P*(np.abs(Z-1.42)<.30)*(st<.045)*(si>.5),(.45,.44,.42),.35,1,add_h=5e-4,name='staples'); t.lap('art')
    low=1-ss(.10,.55,Z); coat(low*.05+pt('(base_plate|base_guss)')*.05,.55,0)
    t.rust(ss(.50,.66,t.noise(22,5,17)+low*.20+t.crev*.16)*(pt('base_(plate|guss)')|(pt('base_shoe')&(Z<.17)))*.9,.10,h=1.5e-4); an=M('anchor'); t.rust(ss(.40,.60,t.noise(28,5,18)+t.crev*.25)*an*.92,.09,h=1.5e-4); zinc_wear(); t.edgewear(an,amt=.6)
    B=f(pp); rg=np.random.default_rng(4); q=lambda a,r,z:(r*math.sin(math.radians(a)),-r*math.cos(math.radians(a)),z)
    t.bleed([q(rg.uniform(0,360),float(R(z))+.003,z) for z in(4.57,4.97,3.95,3.88,2.66,2.58,2.46,2.18,3.24,5.28,1.9) for _ in(0,1,2)],.006,.18,.85,seed=1,m=B,blob=.010); t.bleed([(rg.uniform(-.05,.05),-.10,.650) for _ in range(5)]+[q(rg.uniform(0,360),.114,.345) for _ in range(10)],.008,.13,.85,seed=2,m=B,blob=.012)
    t.streaks(B,(.032,.029,.024),.50,100,.025); t.streaks(B,(.42,.43,.41),.12,120,.03,.6,.78,.8,seed=8,name='mineral_streaks')
    n2=t.noise(14,5,20); sp=(1-ss(.10,.70,Z+(n2-.5)*.35))*ss(.40,.64,.6*t.noise(130,3,21)+.4*n2)*(pp|an); t.lay(sp*.6,(.19,.155,.11),.92,name='splash_dirt'); sl=(1-ss(.25,.60,Z+(n2-.5)*.2))*ss(.55,.7,t.noise(60,4,22,sq=(1,1,.12)))*pp; t.lay(sl*.25,(.50,.49,.44),.9,add_h=5e-5,name='road_salt')
    g=con|mort; ft=np.maximum(np.abs(X),np.abs(Y)); t.lay(g*ss(.225,.180,ft+(t.noise(18,4,23)-.5)*.06)*.5,(.17,.075,.03),.86,name='rust_bleed'); nf=t.noise(260,3,24); ms=ss(.54,.68,n2*.8+t.crev*.35+t.occ*.25)*g; t.lay(ms*.85,np.stack([.050+.07*nf,.068+.095*nf,.016+.018*nf],1),.95,0,add_h=6e-4,name='moss'); w=t.warp(16,.05,3,25); cl=np.abs(w.noise(10,3,26)-.5); t.lay((1-ss(.0025,.006,cl))*g*ss(.42,.54,t.noise(5,2,27))*.9,(.030,.026,.020),.95,add_h=-9e-4,name='cracks')
    t.lay(t.scratches(420,1,6,.83,.022)*pp*.5,t.C*1.5+.03,.55,add_h=-3e-5,name='scratches'); t.lay(t.scratches(330,7,4,.862,.018)*pp*(Z<1.5)*.5,(.40,.39,.37),.35,.9,add_h=-9e-5,name='deep_scratches'); t.smudges(B,.13); t.grime(1.,.80,color=(.032,.028,.021)); t.dust(1.,.36)
t.lap('done'); t.save(out,'Streetlight_'+setn.capitalize(),masks='--masks' in sys.argv)
