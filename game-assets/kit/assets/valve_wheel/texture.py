import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from roadtex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=61,size={'wheel':.46,'valve':.55,'pipework':.75}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; NM='ValveWheel_'+setn.capitalize(); ZP=.300; ZW=.780
GRN=hexc('#23523d'); RED=hexc('#9c1f17')
if setn=='wheel':
    metals(t); w=M('wheel'); q=np.hypot(X,Y); AZ=np.arctan2(Y,X); t.paint(f(w),RED,.34,var=.10); t.H+=w*((t.noise(60,4,8)-.5)*5e-4+(t.noise(300,3,9)-.5)*1.6e-4); rim=pt('wheel_(rim|grips)'); hub=pt('wheel_(hub|open|shut|arrow)')
    t.lay(w*ss(.40,.74,t.noise(4,4,10)+.2*t.up)*.45,hexc('#c0604f'),.55,name='sun_fade')
    # raised hub text picked out in white by hand, a little over the edge
    tx=pt('wheel_(open|shut|arrow)'); t.lay(tx*(Z>ZW+.0010)*ss(.30,.36,t.noise(40,3,11)+.25),hexc('#e6e2d4'),.45,name='letter_paint')
    # hands polish the rim: paint gone to iron on the outer top, over yellow, grey, primer
    hand=rim*(.45+.55*ss(-.2,.9,(q-.185)/.02+t.N[:,2]*.6)); t.enamel(f(w),(hexc('#c79a2c'),hexc('#7c8482'),hexc('#6b2a1a')),.58,bias=hand*.30+hub*.03,flat=.40,thick=1.6e-4,rust=.55,seed=0)
    b=np.clip(t.layers['bare_metal'],0,1)*rim; t.lay(b*ss(.35,.6,t.noise(30,4,12))*.9,(.46,.44,.41),.22,1,name='hand_polish'); t.lay(rim*ss(.45,.7,t.noise(12,4,13)+.10*np.sin(AZ*3))*(1-b)*.35,(.05,.018,.012),.22,name='hand_grease')
    zinc_wear(t); t.oilfilm(ss(.034,.018,q+(t.noise(40,4,14)-.5)*.02)*(Z>ZW),.8); t.bleed([(.045*math.cos(a),.045*math.sin(a),ZW-.012) for a in np.linspace(0,6,9)],.006,.03,.8,seed=1,m=f(w),blob=.012)
    t.lay(w*(t.N[:,2]<-.2)*ss(.4,.7,t.noise(20,4,15))*.5,(.05,.04,.03),.85,name='under_dirt'); finish(t,out,NM,scr=.6)
elif setn=='valve':
    metals(t); c=M('cast_paint'); t.paint(f(c),GRN,.36,var=.10); t.H+=c*((t.noise(50,4,8)-.5)*8e-4+(t.noise(260,3,9)-.5)*2.4e-4)     # sand cast skin under thick paint
    seam=c*(np.abs(Y)<.0018)*pt('(body_barrel|bonnet_dome)'); t.H+=seam*9e-4; t.lay(c*ss(.40,.74,t.noise(3.5,4,10)+.2*t.up)*.45,hexc('#6a8f7a'),.55,name='sun_fade')
    tx=pt('txt|body_arrow'); t.lay(tx*(np.abs(Y)>.1135)*ss(.28,.36,t.noise(40,3,11)+.18),hexc('#e6e2d4'),.45,name='letter_paint')
    for n,cl,r in(('gasket','#4a4038',.85),('packing','#2b2a28',.7)): t.base(M(n),hexc(cl),r,0,var=.2,grain=1.5e-4)
    t.base(M('red_tip'),hexc('#b3261c'),.4,0)
    # scale plate for the stem, engraved numbers
    s=M('tagplate'); t.base(s,(.55,.55,.53),.35,1); a=Art(16,90,18); [a.line([(1,5+8*i),(9 if i%5 else 13,5+8*i)],K,.7) for i in range(11)]; a.text(12,8,'O',6,'#1b7a46'); a.text(12,83,'S',6,'#b3261c'); [t.decal(a.im,(.0755+d*.0013,0,.632),(d,0,0),UP,.016,m=f(s),depth=.004,rough=.5,metal=0,height=-1e-4) for d in(-1,1)]
    tg=M('tag'); t.base(tg,hexc('#d9b21a'),.42,0,var=.05); a=Art(62,88,16,'#e0b51c'); a.rect(1,1,60,86,None,K,1); a.circ(31,8,3,'#4b4335',K,.8); a.rect(4,15,54,15,K); a.text(31,22.5,'DO NOT OPERATE',6.6,'#e0b51c'); a.text(31,38,'LINE 4',13,K); a.text(31,50,'ISOLATED FOR WORK',4.8,K,MED); [a.line([(6,60+8*i),(56,60+8*i)],'#55502f',.5) for i in range(3)]; a.text(22,57,'R. Oakes',7,'#1c3f8a',F2('ReenieBeanie')); a.text(30,65,'12 / 11  shift B',7,'#1c3f8a',F2('ReenieBeanie')); a.text(31,81,'HALVORN GAS WORKS',4.6,K)
    P0=t.P[tg]; c0=P0.mean(0); n0=np.linalg.eigh(np.cov((P0-c0).T))[1][:,0]; n0=n0*(-1 if n0[1]>0 else 1); [t.decal(a.im,c0,n0*d,UP,.062,m=f(tg),depth=.006,rough=.4,wear=.14,height=3e-5) for d in(1,-1)]
    t.lap('art'); low=1-ss(.20,.34,Z); fl=pt('(body_flange|bonnet_flange|flange_valve)'); t.enamel(f(c),(hexc('#8d9a93'),hexc('#8a3a20')),.56,bias=low*.06+fl*.04,flat=.42,thick=1.8e-4,rust=.9,seed=0)
    t.rust(c*ss(.54,.70,t.noise(20,5,17)+low*.22+t.crev*.20)*.9,.10,h=2e-4); zinc_wear(t)
    # seat of the gland: grease, water weep, lime; stem greased
    st=M('stem'); r_=np.hypot(X,Y); th=ss(.0132,.0118,r_); t.lay(st*th*.85,(.035,.026,.014),.30,.2,name='stem_grease'); t.lay(st*(1-th)*t.noise(60,3,18)*.6,(.62,.61,.58),.18,1,name='thread_polish'); t.oilfilm(c*(Z>.55)*(Z<.60)*ss(.40,.6,t.noise(26,4,19)+.3*t.crev),.7)
    t.lay(c*(Z<.57)*(Z>.45)*ss(.52,.64,t.warp(12,.01,2,20).noise(90,3,21,sq=(1,1,.04)))*ss(.095,.03,r_)*.75,(.56,.55,.50),.85,0,add_h=1.2e-4,name='lime_scale')
    rg=np.random.default_rng(4); t.bleed([(x,y,.430) for x,y in((.074,-.04),(-.074,-.04),(.05,-.107),(-.05,-.107),(.05,.107),(-.05,.107))]+[(s*.155,-.1235*math.cos(a),ZP+.1235*math.sin(a)) for s in(-1,1) for a in np.radians([22,67,112,157,-22,-67])]+[(rg.uniform(-.04,.04),-.112,.292) for _ in range(5)],.008,.10,.9,seed=1,m=f(c),blob=.013)
    t.streaks(f(c),(.030,.028,.023),.55,95,.028,.50,.70); t.lay(c*(t.N[:,2]<-.3)*ss(.35,.6,t.noise(16,4,22))*.6,(.045,.040,.032),.6,name='damp_dirt'); moss(t,c*ss(.60,.72,t.noise(14,5,23)+.40*t.crev*t.up),.8)
    finish(t,out,NM)
else:
    metals(t); p=M('pipe'); t.paint(f(p),hexc('#c9920f'),.36,var=.10); t.H+=p*(t.noise(22,4,8)-.5)*7e-4; sp=M('steel_paint'); t.paint(f(sp),hexc('#33393d'),.42,var=.1); t.base(M('gasket'),hexc('#4a4038'),.85,0,var=.2,grain=1.5e-4); t.base(M('red_tip'),hexc('#b3261c'),.4,0)
    w=M('weld'); an=np.arctan2(Z-ZP,Y); bead=np.abs(((an*34/np.pi+.4*t.noise(20,2,9))%1)-.5); t.H+=w*(bead*1.5e-3+(t.noise(200,2,10)-.5)*5e-4); t.lay(p*(1-ss(.262,.292,np.abs(X))*1)*(np.abs(X)>.24)*ss(.35,.6,t.noise(26,4,11))*.6,(.10,.06,.035),.7,.3,name='weld_heat')
    t.lay(p*ss(.40,.74,t.noise(3.5,4,12)+.25*t.up)*.45,hexc('#d9bd74'),.6,name='sun_fade')
    # wrapped flow bands and stencils on the pipe
    def wrapx(im,x,ang,w_,**k):      # decal wrapped round a pipe along X; ang from front(-Y) toward top
        Pn,Nn=t.P,t.N; dy,dz=Y,Z-ZP; th=np.arctan2(dz,-dy); r=np.hypot(dy,dz); a=(th-math.radians(ang)+np.pi)%(2*np.pi)-np.pi; c_,s_=np.cos(th),np.sin(th); t.P=np.stack([X,.0842-r,a*.0842],1).astype(f32); t.N=np.stack([Nn[:,0],Nn[:,1]*c_-Nn[:,2]*s_,Nn[:,1]*s_+Nn[:,2]*c_],1).astype(f32)
        t.decal(im,(x,0,0),F,UP,w_,m=f(pt('pipe_')),**{**dict(depth=.02,rough=.42,wear=.22,height=8e-5),**k}); t.P,t.N=Pn,Nn
    a=Art(150,60,10,'#f0ede0'); a.rect(0,0,150,60,None,K,2); a.poly([(6,30),(26,10),(26,21),(52,21),(52,39),(26,39),(26,50)],K); a.text(98,22,'NATURAL GAS',17,K); a.text(98,43,'LINE 4   16 BAR',12.5,K,MED); wrapx(a.im,.424,30,.118,wear=.2); wrapx(a.im,-.440,-24,.110,wear=.26)
    a=Art(90,40,10); a.text(45,20,'V-0426',26,K,STEN); wrapx(a.im,.425,-18,.10,rough=.5,wear=.30,height=3e-5); a=Art(60,60,14); a.im=badge(60,60,14,'#e4dfcf',[(16,'TESTED',11,'#1b5fa8'),(32,'09 / 26',13,K),(47,'H. WORKS',8,K,MED)],r=4,edge='#1b5fa8'); wrapx(a.im,-.300,58,.045,wear=.24)
    # gauge
    d=M('dial'); gx=-.385; gc=ZP+.0842+.222; t.base(d,(.72,.71,.66),.10,0,var=.03); a=Art(90,90,20,'#efece0'); 
    for i in range(51): an_=math.radians(225-270*i/50); r1,r2=40,(33 if i%5==0 else 37); a.line([(45+r1*math.cos(an_),45-r1*math.sin(an_)),(45+r2*math.cos(an_),45-r2*math.sin(an_))],'#b3261c' if i>40 else K,.9 if i%5==0 else .4)
    for i in range(0,11,2): an_=math.radians(225-27*i); a.text(45+27*math.cos(an_),45-27*math.sin(an_),str(i*25//10),6.4,K)
    a.text(45,60,'bar',7,K,MED); a.text(45,30,'HALVORN',4.8,K); t.decal(a.im,(gx,-.0152,gc),F,UP,.0886,m=f(d),depth=.004); r_=np.hypot(X-gx,Z-gc); t.lay(d*ss(.030,.046,r_+(t.noise(40,4,13)-.5)*.02)*.45,(.25,.18,.08),.35,name='dial_yellowing'); t.lay(d*ss(.60,.68,t.noise(60,4,14))*.35,(.3,.28,.24),.6,name='dial_dust'); t.base(M('needle'),(.02,.02,.02),.35,0)
    t.lap('art'); low=1-ss(.02,.12,Z); under=ss(.0,-.8,t.N[:,2]); t.enamel(f(p),(hexc('#d8d2c0'),hexc('#7f2f1c')),.54,bias=under*.05+pt('flange')*.04,flat=.45,thick=1.8e-4,rust=.9,seed=0); t.enamel(f(sp),(hexc('#7f2f1c'),),.56,bias=low*.10,flat=.40,thick=1.4e-4,rust=.9,seed=40)
    # corrosion under the clamps and in the saddles, open pipe ends rusted inside
    cl=p*np.exp(-((np.abs(X)-.330)/.034)**2)*ss(.30,.6,t.noise(26,4,15)+.3*t.crev); t.rust(cl*.9,.10,h=2e-4); ins=p*(np.hypot(Y,Z-ZP)<.079); t.rust(f(ins),.10,h=2e-4); t.lay(p*(np.abs(X)>.5015)*.85,(.36,.35,.33),.4,1,name='cut_face'); t.rust(p*(np.abs(X)>.5015)*ss(.45,.6,t.noise(40,4,16))*.9,.07)
    t.rust((sp*ss(.52,.68,t.noise(20,5,17)+low*.30+t.crev*.2)+p*ss(.60,.74,t.noise(18,5,18)+under*.15+t.crev*.2))*.9,.10,h=1.8e-4); zinc_wear(t)
    rg=np.random.default_rng(4); t.bleed([(s*.330+d_,-.085*math.cos(a),ZP+.085*math.sin(a)) for s in(-1,1) for d_ in(-.013,.013) for a in(.2,.7,-.1)]+[(s*.185,-.1235*math.cos(a),ZP+.1235*math.sin(a)) for s in(-1,1) for a in np.radians([22,67,-22])]+[(s*.33+rg.uniform(-.04,.04),rg.choice((-.05,.05)),.215) for s in(-1,1) for _ in range(4)],.008,.10,.9,seed=1,m=f(p|sp),blob=.013)
    t.streaks(f(p|sp),(.030,.028,.023),.55,95,.028,.50,.70); t.lay(sp*ss(.10,.0,Z+(t.noise(20,4,19)-.5)*.05)*ss(.35,.6,t.noise(90,3,20))*.6,(.20,.165,.12),.92,name='splash_dirt'); moss(t,(p|sp)*ss(.62,.74,t.noise(14,5,23)+.40*t.crev*t.up),.8)
    finish(t,out,NM)
