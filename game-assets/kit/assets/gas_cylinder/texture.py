import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from streettex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=33,size=.70 if setn=='body' else .30); M,pt=t.mat,t.part; X,Y,Z=t.P.T; Rxy=np.hypot(X,Y); TH=np.degrees(np.arctan2(X,-Y))
GREY=hexc('#8d9391'); GRN=hexc('#28783a'); YEL=hexc('#e6b412'); K='#141414'
t.base(M('brass'),(.66,.46,.18),.30,1,var=.14,hue=(.38,.24,.10),part_var=.10,grain=1.5e-5); t.base(M('steel'),(.56,.55,.53),.26,1); t.base(M('steel_dark'),(.24,.235,.23),.40,1,var=.15); t.base(M('zinc'),(.58,.56,.51),.33,1,var=.12,hue=(.60,.50,.33),part_var=.15)
t.base(M('yellow_plastic'),YEL,.42,0,var=.05,grain=2e-5); t.base(M('black_plastic'),(.020,.020,.021),.46,0,grain=5e-5)
if setn=='body':
    bd=pt('(body|weld|foot|base)'); gd=M('shoulder_paint'); bot=ss(-.0007,.0007,1.137-Z+(t.noise(40,3,4)-.5)*.003); 
    t.paint(f(bd),GREY,.36,var=.08); t.paint(f(gd),GRN,.34,var=.08); over=bd*(1-bot); t.lay(over,GRN*(.92+.16*t.noise(6,3,5))[:,None],.33,0,add_h=8e-5,name='shoulder_coat')
    dr=bd*ss(.60,.68,t.noise(48,2,6,sq=(1,1,0)))*ss(1.098+.03*t.noise(30,2,7,sq=(1,1,0)),1.104+.03*t.noise(30,2,7,sq=(1,1,0)),Z)*bot; t.lay(dr,GRN*.95,.30,0,add_h=1.6e-4,name='paint_runs')
    t.lay(bd*bot*ss(.42,.75,t.noise(4,3,8))*.35,hexc('#a9aca2'),.5,name='sun_fade'); t.lay(gd*ss(.45,.75,t.noise(5,3,9))*.35,hexc('#5ba25c'),.5)
    t.H+=(bd|gd)*((t.noise(16,3,10)-.5)*3e-4+(t.noise(300,2,11)-.5)*4e-5+(t.noise(70,3,12,sq=(.25,.25,1))-.5)*7e-5)
    wl=pt('(weld|foot_weld|guard_welds)'); an=np.radians(TH)*.11; t.H+=wl*np.abs(np.sin(an*np.pi/.0036+t.noise(60,2,13)*2.5))*4.5e-4; hz=np.maximum(np.exp(-((Z-.090)/.011)**2),np.exp(-((Z-1.148)/.011)**2)); t.lay(bd*hz*.22,t.C*.55,.45); t.H+=bd*ss(.80,.86,t.noise(420,1,14))*hz*3e-4      # weld ripple, spatter
    t.base(M('neck_steel'),(.36,.35,.33),.38,1,var=.15); t.base(M('alu_plate'),(.60,.60,.59),.36,1,var=.06)
    # stamped shoulder text (steel stamps, pressed in)
    a=Art(330,62,11); a.text(165,9,'NORDAX  DE 4417-09233  EN ISO 9809-1',9.5); a.text(165,24,'PW 200 BAR   PH 300 BAR   V 50.0 L',9.5); a.text(165,39,'TARE 57.4 KG   T 5.8 MM   2014/06',9.5); a.text(165,54,'2019/06    2024/05',9.5)
    for az in(8,188): t.cyl(a.im,az,1.189,.101,.245,h=.050,m=f(bd),emboss=-7e-4,depth=.05,cosmin=.2)
    for az in(8,188): t.cyl(a.im,az,1.189,.101,.245,h=.050,m=f(bd),opacity=.32,depth=.05,cosmin=.2,rough=.7)if 0 else None
    # printed art
    a=Art(250,420,9); w='#f2f0e6'; a.d.text((125*9,200*9),'NORDAX',fill='#1f5e2a',font=font(BOLD,int(135*9)),anchor='mm') if 0 else None
    v=Art(520,96,9); v.text(2,48,'NORDAX',74,'#1c5426',anchor='lm'); v.poly([(338,16),(372,48),(338,80),(355,80),(389,48),(355,16)],'#2f8a3a'); v.poly([(364,16),(398,48),(364,80),(381,80),(415,48),(381,16)],'#2f8a3a'); v.text(424,34,'WELDING',20,'#1c5426',anchor='lm'); v.text(424,62,'GASES',20,'#1c5426',anchor='lm')
    for az in(-5,175): t.cyl(v.im.transpose(Image.ROTATE_90),az,.530,.110,.0960,m=f(pt('body$')),rough=.42,height=3e-5,wear=.34)
    lb=Art(150,115,16,'#f1efe6'); lb.rect(0,0,150,115,outline='#222',lw=.7); lb.rect(0,0,150,17,'#2f8a3a'); lb.text(6,8.8,'NORDAX  MIX 18',11,'#fff',anchor='lm'); lb.text(144,8.8,'M21',11,'#fff',anchor='rm')
    lb.text(6,26,'ARGON / CARBON DIOXIDE, COMPRESSED',7,K,anchor='lm'); lb.text(6,34,'82% Ar   18% CO2     Shielding gas for MIG / MAG',5.2,K,MED,'lm'); lb.line([(5,39),(145,39)],K,.4)
    x=26; lb.poly([(x,42),(x+21,63),(x,84),(x-21,63)],'#1d7a34'); lb.poly([(x,44.5),(x+18.5,63),(x,81.5),(x-18.5,63)],'#fff'); lb.poly([(x,45.5),(x+17.5,63),(x,80.5),(x-17.5,63)],'#1d7a34'); lb.poly([(x-10,62),(x-8,58.5),(x+5,55),(x+9,56.5),(x+9,60),(x+6,62),(x-8,66)],'#fff'); lb.text(x,73,'2',8,'#fff'); ghs(lb,68,63,18,'gas')
    lb.text(94,46,'WARNING',8,K,anchor='lm')
    for i,q in enumerate(('Contains gas under pressure;','may explode if heated.','Asphyxiant in high concentration.','Protect from sunlight. Store in a','well ventilated place. Keep upright','and secured against falling.')): lb.text(94,53+i*4.8,q,3.6,K,MED,'lm')
    lb.line([(5,87),(145,87)],K,.4); lb.text(6,93,'UN 1956  COMPRESSED GAS, N.O.S.  2.2 (E)',4.5,K,anchor='lm'); lb.text(6,100.5,'NORDAX INDUSTRIEGASE  HAFENWEG 12',4,K,MED,'lm'); lb.text(6,107,'EMERGENCY  0800 555 0142',4.6,K,anchor='lm'); barcode(lb,103,91,40,15,5); lb.text(123,110,'4417 09233 7',4,K,MONO)
    for az,sd in((-12,3),(168,6)): t.cyl(torn(lb.im,sd,.03),az,.865,.110,.150,m=f(pt('body$')),rough=.38,height=1.4e-4,wear=.20)
    a=Art(70,46,18,'#f3f1e8'); a.rect(0,0,70,46,outline='#c8171c',lw=1.6); a.text(35,10,'FILLED',9,'#c8171c'); a.text(5,22,'DATE',5,K,MED,'lm'); a.text(20,22,'14.11.23',8,'#1b2f7a',MARK,'lm'); a.text(5,32,'LOT',5,K,MED,'lm'); a.text(20,32,'NX-7731',6,K,MONO,'lm'); a.text(5,40,'BY',5,K,MED,'lm'); a.text(20,40,'R.H.',7,'#1b2f7a',MARK,'lm'); t.cyl(torn(a.im.rotate(-3,expand=True,fillcolor=(0,0,0,0)),4,.03),72,.79,.110,.070,m=f(pt('body$')),rough=.6,height=1.2e-4,wear=.22)
    a=Art(120,40); a.text(60,20,'BAY 7',34,'#23272a',STEN); t.cyl(a.im,-8,.235,.110,.115,m=f(pt('body$')),rough=.55,wear=.38); t.cyl(a.im,172,.235,.110,.115,m=f(pt('body$')),rough=.55,wear=.42)
    # guard plate, date ring, tag
    a=Art(66,26,26); a.rect(1,1,64,24,outline='#fff',lw=.5,r=1.5); a.text(33,6.8,'PROPERTY OF NORDAX',4.4); a.text(33,13,'No 4417-09233',5.6,f=MONO); a.text(33,20,'DO NOT REMOVE  DO NOT REFILL',3.4); t.decal(a.im,(0,.0898,1.323),(0,1,0),(0,0,1),.066,m=f(pt('guard_plate')),emboss=1.6e-4,depth=.003); a2=np.asarray(a.im).copy(); a2[...,:3]=18; t.decal(Image.fromarray(a2),(0,.0898,1.323),(0,1,0),(0,0,1),.066,m=f(pt('guard_plate')),opacity=.8,metal=.1,rough=.6,depth=.003)
    a=Art(26,20,40); a.text(13,6,'2029',8,K); a.text(13,14.5,'TEST DUE',4.2,K); q=math.radians(122); t.decal(a.im,(.050*math.sin(q),-.050*math.cos(q),1.3038),(0,0,1),(-math.sin(q),math.cos(q),0),.026,m=f(pt('date_tab')),depth=.003,emboss=2e-4); t.decal(a.im,(.050*math.sin(q),-.050*math.cos(q),1.3038),(0,0,1),(-math.sin(q),math.cos(q),0),.026,m=f(pt('date_tab')),depth=.003)
    tg=M('tag_card'); t.base(tg,hexc('#e9e2cc'),.80,0,var=.05,grain=2e-5); cx,sx,cy,sy=math.cos(math.radians(-7)),math.sin(math.radians(-7)),math.cos(math.radians(6)),math.sin(math.radians(6)); Rm=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]); n_,u_=Rm@np.array([0,-1,0]),Rm@np.array([0,0,1])
    a=Art(52,98,24,'#ece5cf'); a.circ(26,8,5.4,'#b98a3a'); a.text(26,20,'CYLINDER STATUS',6,K)
    for i,(s_,c_) in enumerate((('FULL','#2b8a3e'),('IN USE','#e6a912'),('EMPTY','#c8231c'))): a.rect(3,26+i*21,46,19,c_,r=1); a.text(26,35.5+i*21,s_,12.5,'#fff')
    a.line([(5,30),(47,42)],K,1.1); a.line([(5,43),(46,29)],K,1.1); a.text(26,93,'NORDAX  FORM 22-B',3.6,K,MED)
    for s_ in(1,-1): t.decal(a.im,(-.0700,-.0985,1.2060),n_*s_,u_,.052,m=f(tg),depth=.004,rough=.7)
    t.lay(tg*ss(.52,.7,t.noise(24,4,15))*.45,(.20,.14,.075),.85,name='tag_stains'); cr=np.abs(t.warp(40,.01,2,16).noise(18,2,17)-.5); t.lay(tg*(1-ss(.006,.02,cr))*.5,(.75,.70,.58),.9,add_h=-6e-5)
    t.lap('art')
    # wear
    low=1-ss(.02,.16,Z); hose=np.exp(-((Z-1.02)/.05)**2); rim=pt('guard_rim'); fr=pt('foot_ring'); dm=f(pt('body$'))*ss(.0015,.004,.110-Rxy)*(Z<1.12)
    t.enamel(f(bd)*bot,(hexc('#c0b9a4'),hexc('#3c5a7c'),hexc('#6b2a17')),.54,bias=low*.13+fr*.12+wl*.06+dm*.14+.03,flat=.40,thick=1.1e-4,rust=.8)
    t.enamel(np.clip(f(gd)+over,0,1),(hexc('#c0b9a4'),hexc('#8d9391'),hexc('#6b2a17')),.54,bias=rim*.16+pt('guard_(rivets|welds)')*.08,flat=.38,thick=1.1e-4,rust=.65,seed=40)
    n=t.noise(34,4,18); wr=(rim*ss(.3,.9,t.up+.3*t.edge)+fr*ss(.1135,.1165,Rxy)*(Z<.012))*ss(.40,.60,n); t.lay(np.clip(wr,0,1),np.array((.46,.44,.42),f32)*(.75+.5*n)[:,None],.28,1,add_h=-1.0e-4,name='rim_wear')
    r=ss(.48,.66,t.noise(22,5,19)+low*.20+t.crev*.18)*(fr|pt('(base|foot_weld|weld_0)')); t.rust(r*.95,.10,h=1.5e-4)
    t.rust(ss(.45,.64,t.noise(28,5,20)+t.crev*.3)*M('neck_steel')*.9,.08,h=1e-4); t.edgewear(M('neck_steel')|M('brass')|M('alu_plate')); t.lay(M('alu_plate')*t.scratches(500,3,4,.82,.02)*.6,(.72,.72,.70),.25,1,add_h=-2e-5)
    # scuffs: rolled on its foot ring, dragged against others
    t.lay(t.scratches(420,1,6,.82,.022)*(bd|gd)*.5,t.C*1.35+.03,.5,add_h=-3e-5,name='scratches'); t.lay(t.scratches(170,7,3,.865,.02)*(bd|gd)*.9,(.34,.32,.30),.35,.9,add_h=-9e-5,name='deep_scratches')
    t.rubs(f(bd)*ss(.55,.72,t.noise(5,3,60)),(.040,.040,.038),.38,seed=2,f_=110,name='rubber_scuffs')
    B=f(bd|gd); rg=np.random.default_rng(5); q=lambda a,r_,z:(r_*math.sin(math.radians(a)),-r_*math.cos(math.radians(a)),z)
    t.bleed([q(a,.112,1.142) for a in rg.uniform(0,360,13)],.006,.10,.8,seed=1,m=B,blob=.010); t.bleed([q(a,.112,.60+rg.uniform(-.25,.25)) for a in rg.uniform(0,360,9)],.006,.13,.75,seed=2,m=B,blob=.010); t.bleed([q(a,.090,1.232) for a in(45,135,225,315,20,200)],.009,.09,.8,seed=3,m=B,blob=.014); t.bleed([q(a,.113,.086) for a in rg.uniform(0,360,12)],.009,.05,.85,seed=4,m=B,blob=.012)
    t.streaks(f(bd|gd),(.060,.052,.040),.50,110,.03); t.streaks(f(bd|gd),(.44,.43,.38),.14,130,.03,.6,.78,.8,seed=8,name='mineral_streaks')
    hz_=f(bd)*ss(.40,.62,t.noise(18,4,21))*np.exp(-((Z-.70)/.11)**2)*.45; t.lay(hz_,(.055,.045,.034),.40,name='hand_grease')
    t.smudges(bd|gd,.13); t.grime(1-.75*tg,.80,color=(.034,.028,.021)); t.dust(1-.6*tg,.50,low=.11)
else:
    ho=M('hose'); t.base(ho,(.024,.024,.025),.55,0,var=.15,grain=3e-5,grain_f=900); a_=np.arctan2(t.N[:,2],np.hypot(t.N[:,0],t.N[:,1]))
    wv=np.maximum(ss(.35,.9,np.sin((np.radians(TH)*.117+Z*.9)*2*np.pi/.0034+a_*3)),ss(.35,.9,np.sin((np.radians(TH)*.117-Z*.9)*2*np.pi/.0034-a_*3))); t.H+=ho*wv*7e-5; t.lay(ho*wv*.25,(.05,.05,.05),.65)
    t.lay(ho*(np.abs(a_-.55)<.10)*ss(.34,.48,t.noise(60,3,3)),GRN,.5,name='hose_stripe'); ck=np.abs(t.warp(50,.01,2,4).noise(75,2,5)-.5); t.lay(ho*(1-ss(.008,.02,ck))*ss(.52,.66,t.noise(8,3,6)),(.011,.011,.010),.9,add_h=-1.1e-4,name='rubber_cracks')
    # little text printed along the hose turns
    a=Art(150,6,30); a.text(75,3,'NORDAX FLEX  6.3 x 3.5  20 BAR  EN ISO 3821  AR/CO2  09-22',3.8,'#cfcabb',MED)
    for az,z in((8,1.012),(150,1.03),(-90,1.04)): 
        i=np.flatnonzero(ho&(np.abs((TH-az+180)%360-180)<6)&(np.abs(Z-z)<.026)); 
        if len(i): zz=float(np.median(Z[i])); t.cyl(a.im,az,zz,.123,.11,m=f(ho),wear=.3,rough=.6,depth=.02)
    st=M('strap'); t.base(st,(.030,.030,.033),.92,0,var=.15); t.H+=st*(np.sin(Z*2*np.pi/.0016)*np.sin((X*.94+Y*.34)*2*np.pi/.0016))*1.6e-4; t.lay(st*(np.abs(np.abs(X*math.cos(math.radians(-20))+Y*math.sin(math.radians(-20)))-.0085)<.0006)*(np.sin(Z*2*np.pi/.004)>-.2),(.35,.33,.28),.8)
    t.paint(M('arrestor_red'),hexc('#a81d16'),.32); t.paint(M('reg_paint'),hexc('#2a6b38'),.30,peel=1e-5); t.paint(M('wheel_paint'),hexc('#1b1c1e'),.40,peel=4e-5)
    t.base(M('gauge_chrome'),(.70,.70,.69),.16,1,var=.04); t.base(M('gauge_face'),hexc('#f0ede0'),.10,0,var=.02,grain=0); t.base(M('needle_red'),hexc('#c8171c'),.3,0,grain=0)
    # turned marks on brass and knob print
    br=M('brass'); t.H+=br*np.sin((np.hypot(X,Z-1.352)+Y*.3)*2*np.pi/.0007)*2.2e-6
    RZ=1.352
    def dial(x,mx,step,sub,unit,red,name):
        a=Art(54,54,34); a.circ(27,27,26,'#f0ede0'); n=int(mx/step); g=lambda v:math.radians(-135+270*v/mx); P=lambda v,r:(27+r*math.sin(g(v)),27-r*math.cos(g(v)))
        for i in range(41): v0=red+(mx-red)*i/40; a.circ(*P(v0,23.6),.9,'#d0201a')
        for i in range(n*sub+1): v=mx*i/(n*sub); a.line([P(v,24.6),P(v,20.8 if i%sub==0 else 22.6)],K,.55 if i%sub==0 else .25)
        for i in range(n+1): a.text(*P(i*step,16.6),str(int(i*step)),4.6,K)
        a.text(27,33.5,unit,5.6,K); a.text(27,20,'NORDAX',3.6,'#1c5426'); a.text(27,46.5,name,2.9,K,MED); a.text(27,42.5,'CL 2.5',2.6,K,MED); t.decal(a.im,(x,-.1025,RZ+.080),(0,-1,0),(0,0,1),.0535,m=f(M('gauge_face')),depth=.01,rough=.10)
    dial(-.0340,315,50,5,'bar',200,'EN 562  CYLINDER'); dial(.0340,30,5,5,'L/min',24,'FLOW AR/CO2')
    gf=M('gauge_face'); t.lay(gf*ss(.55,.75,t.noise(16,4,7))*.25,(.45,.36,.20),.30,name='dial_yellowing'); t.lay(gf*ss(.75,.95,np.minimum(np.hypot(X+.034,Z-RZ-.08),np.hypot(X-.034,Z-RZ-.08))/.0262)*.45*t.noise(40,3,8),(.10,.08,.05),.6,name='grime')
    a=Art(60,60,20); arctext(a,30,30,24.5,'NORDAX',6.6,0,'#e9e6da'); arctext(a,30,30,24.5,'P2 MAX 10 BAR',4.6,180,'#e9e6da',flip=True); t.decal(a.im,(0,-.1330,RZ),(0,-1,0),(0,0,1),.0650,m=f(pt('reg_bonnet')),depth=.022,cosmin=.25,wear=.25)
    a=Art(46,46,20); a.text(23,11,'-   +',9,'#e9e6da'); arctext(a,23,23,15,'INCREASE',4.4,180,'#e9e6da',flip=True); t.decal(a.im,(0,-.1890,RZ),(0,-1,0),(0,0,1),.040,m=f(pt('reg_knob')),depth=.006,wear=.2)
    a=Art(40,24,24,'#e9e6da'); a.rect(0,0,40,24,outline='#1c5426',lw=1); a.text(20,7,'FLASHBACK',5.4,K); a.text(20,13,'ARRESTOR  FA-3',4.2,K); a.text(20,19,'EN 730-1',4,K,MED); t.cyl(a.im,0,1.294,.0125,.020,c=(.0460,-.0920),m=f(pt('arrestor')),wear=.18,depth=.004,height=5e-5)
    a=Art(40,40,20); a.text(20,14,'NDX',11); a.text(20,28,'CW617N',7.5); t.decal(a.im,(.0179,0,1.352),(1,0,0),(0,0,1),.026,m=f(pt('valve_body')),emboss=-2.5e-4,depth=.004); a=Art(40,40,20); a.text(20,14,'DIN 477',9); a.text(20,28,'No 6',9); t.decal(a.im,(-.0179,0,1.352),(-1,0,0),(0,0,1),.026,m=f(pt('valve_body')),emboss=-2.5e-4,depth=.004)
    t.lap('art')
    t.enamel(f(M('wheel_paint')),(hexc('#8a8d8c'),),.62,bias=.06,flat=.42,thick=8e-5,rust=.4); t.enamel(f(M('reg_paint')|M('arrestor_red')),(hexc('#a5a69e'),),.52,bias=0,flat=.36,thick=7e-5,rust=.0,seed=50,iron=(.60,.43,.18))
    t.rust(ss(.52,.70,t.noise(30,5,9)+t.crev*.30+(t.rnd-.5)*.16)*(M('zinc')|M('steel_dark'))*.85,.07); t.edgewear(M('zinc')|M('steel_dark')|M('brass')|M('gauge_chrome'),(.70,.64,.50),amt=.7)
    t.lay(br*ss(.46,.68,t.noise(30,4,10)+t.crev*.35)*.75,(.13,.085,.035),.55,.7,name='brass_tarnish'); t.lay(br*ss(.58,.74,t.noise(42,4,11)+t.crev*.35)*.75,(.10,.24,.18),.85,.1,add_h=4e-5,name='verdigris')
    pl=M('black_plastic'); t.lay(pl*t.edge*ss(.4,.6,t.noise(50,3,12))*.6,(.10,.10,.10),.6,name='plastic_wear'); t.lay(t.scratches(620,1,5,.84,.022)*~ho*.5,t.C*1.4+.05,.4,add_h=-2e-5,name='scratches')
    t.lay(ho*ss(.50,.70,t.noise(16,4,13))*.5,(.12,.11,.095),.85,name='rubber_bloom'); t.smudges(~gf,.12); t.grime(1-.8*gf,.80,color=(.030,.024,.017)); t.dust(1-.75*gf,.48)
t.lap('done'); t.save(out,'GasCylinder_'+setn.capitalize(),masks='--masks' in sys.argv)
