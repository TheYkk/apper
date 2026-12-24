import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from streettex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=41,size={'bin':.70,'trash':.42}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; F=(0,-1,0); BK=(0,1,0); UP=(0,0,1); K='#141414'; Rxy=np.hypot(X,Y); TH=np.degrees(np.arctan2(X,-Y)); mean1=lambda a:a/a.mean(0,keepdims=True)
F2=lambda n:f'../fonts2/{n}'
if setn=='bin':
    sp=M('steel_paint'); bp=M('bonnet_paint'); P=sp|bp; GRN=hexc('#1d5a37'); con=M('concrete'); li=M('liner'); zn=M('zinc'); an=M('anchor'); br=M('brass'); sg=M('sign','sign2')
    t.paint(f(P),GRN,.33,var=.12,part_var=.05); t.lay(P*np.clip(ss(.40,.74,t.noise(3.5,4,5))*.45+.35*t.up**2*bp+.30*ss(.6,1.,Z)*ss(.35,.65,t.noise(7,4,6)),0,1)*.75,hexc('#5b8a66'),.52,name='sun_fade')
    t.H+=P*((t.noise(20,3,7)-.5)*2.6e-4+(t.noise(300,2,8)-.5)*4e-5); br_=t.noise(210,2,9,sq=(1,1,.06)); t.H+=sp*(br_-.5)*3e-5      # brush marks of the last repaint
    t.base(li,(.030,.031,.032),.60,0,var=.14,grain=9e-5); t.lay(li*t.scratches(380,3,6,.80,.02)*.6,(.11,.11,.11),.7)
    for m,c,r,v in((zn,(.55,.53,.49),.33,.14),(an,(.34,.33,.31),.42,.15),(br,(.55,.38,.14),.30,.12),(M('steel_bright'),(.60,.60,.59),.24,.08)): t.base(m,c,r,1,var=v,part_var=.1,grain=1.5e-5)
    # ---- enamelled sign plates
    t.base(M('sign'),hexc('#f0e6c8'),.20,0,var=.03,grain=1e-5); t.base(M('sign2'),hexc('#1d3f63'),.24,0,var=.03,grain=1e-5)
    a=Art(206,116,8,'#f0e6c8'); a.rect(3,3,200,110,None,'#1c4a30',3,r=5); a.text(128,28,'KEEP',25,'#1c4a30'); a.text(128,58,'MERIDIAN',29,'#b3271e'); a.text(128,88,'CLEAN',25,'#1c4a30')
    a.circ(37,30,8,'#1c4a30'); a.poly([(28,41),(46,41),(43,66),(31,66)],'#1c4a30'); a.poly([(29,64),(36,64),(33,94),(26,94)],'#1c4a30'); a.poly([(38,64),(45,64),(48,94),(41,94)],'#1c4a30'); a.line([(44,45),(58,56),(62,50)],'#1c4a30',5); a.rect(62,42,5,5,'#b3271e'); a.poly([(56,64),(76,64),(73,94),(59,94)],'#b3271e')
    t.cyl(a.im,0,.6425,.293,.206,m=f(pt('sign_plate')),rough=.20,height=1.2e-4,depth=.03)
    a=Art(154,116,8,'#1d3f63'); a.rect(3,3,148,110,None,'#f0e6c8',2.4,r=5); a.text(77,24,'BIN No.',18,'#f0e6c8'); a.text(77,60,'0429',48,'#f0e6c8',STEN); a.text(77,97,'FULL?  CALL 555-0142',13,'#f0e6c8'); t.cyl(a.im,180,.6425,.293,.151,m=f(pt('recycle_plate')),rough=.24,height=1.2e-4,depth=.03)
    n1=t.warp(60,.01,2,20).noise(42,4,21); e_=sg*np.maximum(ss(.655,.69,n1+.22*t.edge),0); t.lay(sg*ss(.62,.655,n1+.22*t.edge)*.9,(.055,.052,.050),.45,add_h=-1.6e-4,name='enamel_chips'); t.rust(e_*.95,.07,'chip_rust'); 
    # ---- stickers and prints on the bonnet
    B=f(bp); C_=lambda im,az,z,R,w,**k:t.cyl(im,az,z,R,w,m=B,**{**dict(depth=.05,cosmin=.10,rough=.36,height=1.3e-4,wear=.25),**k})
    a=Art(150,34,12); a.text(75,17,'LITTER ONLY',26,'#f0ead6'); C_(a.im,0,1.040,.291,.200,rough=.45,height=3e-5,wear=.24); a=Art(150,34,12); a.text(75,17,'NO HOT ASHES',24,'#f0ead6'); C_(a.im,180,1.040,.291,.200,rough=.45,height=3e-5,wear=.24)
    for im_,az,z,R,w,rt in(((lambda q:(q.circ(25,25,24,'#f2c21a'),q.circ(25,25,21,'#17181a'),q.text(25,18,'KOFI',11,'#f2c21a'),q.text(25,32,'& TOAST',7,'#f2c21a'),q.im)[-1])(Art(50,50,16)),58,1.048,.288,.056,9),((lambda q:(q.rect(0,0,74,40,'#c8371f',r=2),q.text(37,15,'NIGHT BUS',12,'#fff'),q.text(37,30,'live at Pier 9',7.5,'#ffe3b0',MED),q.im)[-1])(Art(74,40,16)),-62,1.045,.289,.080,-6),((lambda q:(q.rect(0,0,60,60,'#e9e4d2',r=2),q.text(30,20,'STOP',15,'#c8231c'),q.text(30,40,'SCROLLING',9.5,K),q.im)[-1])(Art(60,60,14)),118,1.046,.289,.058,12)): C_(im_.rotate(rt,expand=True,resample=Image.BICUBIC),az,z,R,w)
    a=Art(170,70,9); a.text(85,35,'ORKA',52,'#d9dce0',MARK); C_(a.im.rotate(5,expand=True,resample=Image.BICUBIC),-128,1.052,.286,.175,rough=.3,height=0,wear=0,opacity=.85)
    t.lap('art')
    # ---- paint: three coats deep, bare steel and rust where bins get hit
    low=1-ss(.13,.36,Z); lip=np.exp(-((Z-.873)/.022)**2)*sp
    ds=np.zeros(t.n,f32)
    for A,Z0,w,l in((-25,.42,24,.17),(118,.62,20,.16),(200,.36,18,.14)): u=((TH-A+180)%360-180)/w; ds=np.maximum(ds,np.exp(-((np.hypot(u,(Z-Z0)/l)-.35)/.35)**2))
    t.enamel(f(P&~pt('hoop')),(hexc('#c9c0a0'),hexc('#23394e'),hexc('#7b2f1c')),.55,bias=low*.05+lip*.07+ds*.05,flat=.36,thick=1.7e-4,rust=.8); t.enamel(f(P&pt('hoop')),(hexc('#c9c0a0'),hexc('#7b2f1c')),.60,bias=.03,flat=.36,thick=1.7e-4,rust=.85,seed=30)
    t.rust(ss(.50,.66,t.noise(24,5,22)+low*.17+.16*t.crev)*(sp*(Z<.24))*.92,.10,h=1.7e-4); t.rust(ss(.38,.58,t.noise(28,5,23)+t.crev*.25)*an*.92,.09); t.rust(ss(.50,.68,t.noise(30,5,45)+t.crev*.30+(t.rnd-.5)*.16)*zn*.90,.07); t.edgewear(zn|an|br|M('steel_bright'),amt=.6)
    t.lay(br*ss(.45,.66,t.noise(40,4,24)+.3*t.crev)*.7,(.12,.085,.045),.6,.5,name='tarnish')
    # rivet rust threads down every slat, wash from the lip and the bonnet bolts
    rg=np.random.default_rng(4); q=lambda a,r_,z:(r_*math.sin(math.radians(a)),-r_*math.cos(math.radians(a)),z)
    t.bleed([q(10*(i+.5),{.735:.300,.500:.281,.185:.271}[z],z-.004) for z in(.735,.500,.185) for i in range(36) if rg.random()<.62],.0040,.095,.85,seed=1,m=f(sp),blob=.008); t.bleed([q(a,.243,1.094) for a in(60,180,300)],.008,.085,.9,seed=2,m=B,blob=.012); t.bleed([q(rg.uniform(0,360),.372,.862) for _ in range(22)],.007,.09,.75,seed=3,m=f(sp),blob=.009)
    # coffee, sauce and old sweet drinks that ran over the lip
    for i,(a0,w_,c,L) in enumerate(((-38,9,(.075,.034,.012),.55),(-6,5,(.10,.030,.015),.30),(64,10,(.060,.030,.012),.62),(150,7,(.16,.13,.09),.42),(-118,8,(.070,.032,.012),.50))):
        u=((TH-a0+180)%360-180)/w_; nn=t.noise(120,2,70+i,sq=(1,1,.05)); k=(1-ss(.65,1.05,np.abs(u)+(nn-.5)*.9))*ss(.40,.58,nn)*(1-ss(.35,1.05,(.875-Z)/L+(nn-.5)*.7))*(Z<.88); t.lay(k*(sp|li|sg)*.82,c,.24,0,add_h=3e-5,name='drink_spills')
    # rubbed handling zone on the lip, shoe scuffs low down, bird droppings on the bonnet
    t.lay(lip*t.up*ss(.42,.62,t.noise(50,3,25))*.65,(.44,.43,.41),.28,1,name='hand_polish'); ti=t.warp(18,.02,2,26); t.lay(P*ss(.60,.72,ti.noise(90,3,27,sq=(.10,.10,1))+(t.noise(7,3,28)-.5)*.6)*ss(.55,.2,Z)*.6,(.030,.028,.027),.55,name='shoe_scuffs')
    for a0,r0,s_,L in((-32,.262,.018,.05),(95,.225,.014,.03),(-150,.275,.016,.06),(20,.205,.010,.02)):
        x0,y0=r0*math.sin(math.radians(a0)),-r0*math.cos(math.radians(a0)); nn=t.noise(80,4,int(abs(a0))+300); d=np.hypot(X-x0,Y-y0)+(nn-.5)*s_*1.2; u=((TH-a0+180)%360-180)*np.pi/180*r0; run=(np.abs(u+(nn-.5)*.008)<.0035)*(Rxy>r0)*(Rxy<r0+L*.55); w_=np.maximum(1-ss(.7,1.,d/s_),run)*bp*(t.N[:,2]>-.1); t.lay(w_*.94,np.array((.64,.63,.58),f32)*(.70+.45*nn)[:,None],.75,0,add_h=3.5e-4,name='droppings'); t.lay(bp*(1-ss(.2,.5,d/s_))*.7,(.06,.055,.04),.8)
    # ---- pad
    cc=t.tri('cracked_concrete_diff',.62,.13); cd=t.tri('cracked_concrete_disp',.62,.13)[:,0]; t.lay(f(con),np.array((.25,.24,.215),f32)*mean1(cc)**1.2*(.62+.75*t.noise(8,4,12))[:,None],.82,0); t.H+=con*(cd-.5)*1.2e-3; d_,ci=t.cells(150,5); ex=np.clip(ss(.05,.5,1-t.up)+ss(.58,.70,t.noise(12,4,13)),0,1); t.lay(con*ex*ss(.42,.30,d_)*(ci>.45)*.85,np.stack([.16+.22*ci,.15+.19*ci,.135+.15*ci],1),.62,add_h=5.5e-4,name='aggregate')
    t.lay(con*ss(.225,.200,Rxy+(t.noise(20,4,29)-.5)*.05)*.65,(.17,.075,.03),.86,name='rust_bleed'); w=t.warp(16,.05,3,30); cl=np.abs(w.noise(8,3,31)-.5); t.lay((1-ss(.0025,.006,cl))*con*ss(.42,.54,t.noise(5,2,32))*.9,(.030,.026,.020),.95,add_h=-9e-4,name='cracks')
    for x,y,s_,c in((-.215,.225,.06,(.05,.03,.018)),(.10,-.275,.05,(.055,.032,.02)),(.27,-.05,.035,(.04,.03,.022)),(-.26,-.06,.022,(.05,.035,.03))): nn=t.noise(26,4,int(s_*1e4)); t.lay(con*(t.up>.5)*(1-ss(.70,1,np.hypot(X-x,Y-y)/s_+(nn-.5)*.9))*.72,c,.42,name='drink_stains')
    for x,y,s_,c in((-.24,-.27,.011,'#b98a92'),(.02,-.29,.012,'#6d6762'),(.28,.13,.012,'#7f7a74'),(-.28,.10,.010,'#5a5450'),(.17,.27,.012,'#8a8580')): nn=t.noise(100,3,int(abs(x)*1000)+9); t.lay(con*(t.up>.5)*(1-ss(.82,1,np.hypot(X-x,Y-y)/s_+(nn-.5)*.5))*.95,hexc(c)*.8,.7,0,add_h=1.2e-3,name='chewing_gum')
    nf=t.noise(260,3,33); ms=ss(.55,.68,nf*.7+t.crev*.38+t.occ*.32)*con; t.lay(ms*.85,np.stack([.050+.07*nf,.068+.095*nf,.016+.018*nf],1),.95,0,add_h=6e-4,name='moss')
    # ---- dirt
    t.streaks(f(P),(.030,.027,.021),.60,95,.028,.50,.70); t.streaks(f(P|li),(.45,.45,.38),.13,120,.03,.6,.78,.8,seed=8,name='mineral_streaks'); t.lay(li*ss(.40,.65,t.noise(14,5,34))*.6,(.10,.075,.048),.8,name='liner_grime')
    n2=t.noise(14,5,40); sp_=(1-ss(.08,.42,Z+(n2-.5)*.25))*ss(.42,.64,.6*t.noise(140,3,41)+.4*n2)*(P|an); t.lay(sp_*.6,(.19,.150,.105),.92,add_h=5e-5,name='splash_mud')
    t.lay(t.scratches(430,1,7,.815,.020)*P*.55,t.C*1.7+.04,.5,add_h=-4e-5,name='scratches'); t.lay(t.scratches(320,7,4,.86,.016)*P*.6,(.42,.41,.39),.33,.95,add_h=-1.2e-4,name='deep_scratches'); t.smudges(1.,.13); t.grime(1.,.80,color=(.030,.025,.018)); t.dust(1.,.38)
else:
    N0=lambda *a,**k:t.base(M(*a),*k.pop('q'),**k)
    fold=lambda m,h,fr=26,sd=60:(t.warp(12,.05,2,sd).noise(fr,3,sd+1)-.5)*h
    crk=lambda fr,sd:np.abs(t.warp(20,.05,3,sd).noise(fr,2,sd+1)-.5)
    # bag: stretched black polythene with fine tension folds
    bg=M('bag'); t.base(bg,(.013,.013,.0145),.24,0,var=.25,grain=0); w1=crk(16,10); w2=crk(38,12); ra=t.noise(60,3,13,sq=(.35,.35,.35)); t.H+=bg*((.5-w1)*1.6e-3+(.5-w2)*8e-4+(ra-.5)*6e-4); t.lay(bg*(1-ss(.006,.035,w2))*.45,(.055,.055,.06),.30,name='bag_folds'); t.lay(bg*ss(.52,.72,t.noise(18,4,14))*.5,(.085,.068,.045),.7,name='bag_dirt')
    wb=M('bag_white'); t.base(wb,(.62,.62,.60),.32,0,var=.08,grain=0); t.H+=wb*((.5-w1)*1.6e-3+(.5-w2)*9e-4); t.lay(wb*(1-ss(.006,.03,w2))*.4,(.35,.35,.34),.4); t.lay(wb*ss(.50,.54,t.noise(9,2,15))*(1-ss(.60,.63,t.noise(9,2,15)))*.8,hexc('#c42a20'),.35)
    # paper, wrappers, foil
    pa=M('paper'); t.base(pa,(.60,.57,.50),.88,0,var=.10,grain=3e-5); c3=crk(30,20); t.H+=M('paper','wrap_red','foil')*((.5-c3)*1.8e-3+(.5-crk(70,22))*9e-4); ln=(np.sin((X*.5+Z*.8+Y*.3)*2*np.pi/.0062)>.55)*(t.noise(90,2,23,sq=(1,.2,1))>.42); t.lay(pa*ln*.65,(.10,.095,.09),.88,name='newsprint'); t.lay(pa*ss(.52,.68,t.noise(16,4,24))*.6,(.25,.15,.06),.55,name='grease_spots')
    wr=M('wrap_red'); t.base(wr,hexc('#c5281d'),.35,0,var=.08,grain=0); ch=((np.floor((X+Z*.6)/.009)+np.floor((Y-Z*.5)/.009))%2>0); t.lay(wr*ch*.95,(.72,.69,.62),.40,name='wrapper_check'); t.lay(wr*(1-ss(.006,.028,c3))*.6,(.75,.70,.64),.6); t.lay(wr*ss(.55,.7,t.noise(20,4,25))*.6,(.25,.11,.03),.25,name='sauce')
    fo=M('foil'); t.base(fo,(.74,.74,.75),.24,1,var=.10,grain=0); t.lay(fo*ss(.5,.7,t.noise(24,4,26))*.5,(.25,.16,.09),.5,.4)
    # cups with printed roast name, stained lid and sleeve
    def frame(rx):
        "local axis frame of a rotated round part"
        i=np.flatnonzero(pt(rx)); P=t.P[i]; c=P.mean(0); _,v=np.linalg.eigh(np.cov((P-c).T)); return i,P-c,v
    cu=M('cup'); t.base(cu,hexc('#e9e1cd'),.42,0,var=.03,grain=1e-5); t.base(M('cup_lid'),(.022,.021,.021),.30,0,var=.1,grain=0); t.base(M('card'),hexc('#9a6b3c'),.88,0,var=.10,grain=6e-5); t.H+=M('card')*np.sin((X*.3+Y*.3+Z)*2*np.pi/.0032)*1.2e-4
    def wrapart(rx,im,flip=False,k=1.,**kw):
        i,Q,v=frame(rx); ax=v[:,2]*(1 if v[2,2]>0 else -1); ax=-ax if flip else ax; e1=np.cross(ax,(0.3,-1,.4)); e1/=np.linalg.norm(e1); e2=np.cross(ax,e1); u=(np.arctan2(Q@e2,Q@e1)/(2*np.pi)*k)%1; w=Q@ax; w=(w-w.min())/np.ptp(w); a=np.asarray(im.convert('RGBA')).astype(f32)/255; ra_=np.abs(t.N[i]@ax)<.7; sm=lambda c:ndi.map_coordinates(a[...,c],[(1-w)*(a.shape[0]-1),u*(a.shape[1]-1)],order=1); al=np.zeros(t.n,f32); al[i]=sm(3)*ra_; C=np.zeros((t.n,3),f32); C[i]=srgb2lin(np.stack([sm(0),sm(1),sm(2)],1)); wn=t.warp(50,.01,2,90).noise(60,3,91); t.lay(al*ss(.30,.36,wn),C,**{**dict(rough=.4,name='prints'),**kw})
    for s_ in 'ab': a=Art(270,108,8); [(a.circ(45+90*i,44,24,'#7a2a1c'),a.text(45+90*i,39,'FERRY',15,'#f0e6cf'),a.text(45+90*i,53,'ROAST',12,'#f0e6cf')) for i in range(3)]; a.rect(0,92,270,16,'#7a2a1c'); wrapart(f'trash_cup_{s_}_body',a.im); a=Art(240,50,8); [a.text(60+120*i,25,'CAREFUL: HOT',13,'#4a2a14') for i in range(2)]; wrapart(f'trash_cup_{s_}_sleeve',a.im,rough=.88)
    t.lay((cu|M('card'))*ss(.55,.70,t.noise(18,4,27))*.7,(.16,.075,.028),.45,name='coffee_stain'); t.lay(M('cup_lid')*t.edge*.3,(.12,.115,.11),.5)
    # cans, bottle
    al=M('alu'); t.base(al,(.72,.72,.72),.26,1,var=.05,grain=0)
    for mt,c1,c2,n_,sb in(('can_blue','#1b4fa0','#e8edf2','FIZZIO','LEMON SODA'),('can_gold','#c08d1e','#3a1a10','OLD FERRY','LAGER 33 CL')):
        m=M(mt); t.base(m,(.72,.72,.72),.24,1,var=.04,grain=0); a=Art(210,121,8,c1)
        for i in range(2): x=52+105*i; a.poly([(x-50,84),(x+50,58),(x+50,72),(x-50,98)],c2); fit(a,x,42,n_,26,c2,F2('Bungee') if n_=='FIZZIO' else F2('Rye'),88,'mm'); a.text(x,63,sb,9,c2)
        a.rect(0,0,210,9,'#c9c9c9'); a.rect(0,112,210,9,'#c9c9c9')
        for rx in('trash_can_a$','trash_can_b$','trash_can_c$'):
            if (m&pt(rx)).any(): wrapart(rx,a.im,rough=.25,metal=.65)
    cn=M('can_blue','can_gold'); t.lay(cn*t.edge*ss(.4,.6,t.noise(60,3,28))*.7,(.72,.72,.70),.28,1,name='edge_polish'); t.lay(cn*t.scratches(500,2,6,.82,.02)*.6,(.7,.7,.7),.35,1)
    pe=M('pet'); t.base(pe,(.12,.27,.20),.10,0,var=.10,grain=0); t.base(M('cap_red'),hexc('#c8231c'),.38,0,grain=2e-5); a=Art(200,200,6); a.rect(0,78,200,50,'#e8efe6'); [a.text(50+100*i,103,'SPRINGWELL',17,'#1b6a4a') for i in range(2)]; wrapart('trash_bottle$',a.im)
    # newspaper: headline columns; pizza box
    nw=M('news'); t.base(nw,(.50,.475,.415),.90,0,var=.08,grain=3e-5); a=Art(200,240,7,'#bcb5a2')
    for q in(0,100):
        a.text(q+50,14,'MERIDIAN DAILY',11.5,K,F2('PlayfairDisplaySC')); a.line([(q+4,24),(q+96,24)],K,.8); a.text(q+50,36,'FERRY DELAYED',12,K); a.text(q+50,50,'AGAIN',12,K); a.rect(q+6,60,50,42,'#5d594f'); a.poly([(q+10,98),(q+24,74),(q+36,90),(q+46,80),(q+54,98)],'#8d8878'); [a.line([(q+62,62+i*3.4),(q+94-(i%4==3)*9,62+i*3.4)],'#3a3833',.9) for i in range(12)]; [a.line([(q+6+c*31,110+i*3.4),(q+33+c*31-(i*7+c)%5*2,110+i*3.4)],'#3a3833',.9) for i in range(36) for c in range(3)]
    wrapart('trash_news$',a.im,rough=.9); nl=pt('trash_news_leaf'); t.decal(a.im.crop((0,0,700,1680)),(.155,.165,.86),(-.5,-.75,.3),(0,.3,1),.11,m=f(nl),depth=.09,cosmin=-1.,rough=.9)
    pz=M('pizza'); t.base(pz,hexc('#c9b48a'),.82,0,var=.06,grain=4e-5); i=np.flatnonzero(pz); Q=t.P[i]-t.P[i].mean(0); a=Art(190,190,7); a.rect(8,8,174,174,None,'#a3231a',3); a.text(95,54,"NONNO'S",40,'#a3231a',F2('Lobster')); a.circ(95,115,38,'#a3231a'); a.circ(95,115,33,'#e8b65a'); [a.circ(95+22*math.cos(k*1.26),115+22*math.sin(k*1.26),6.5,'#a3231a') for k in range(5)]; a.text(95,170,'HOT PIZZA',13,'#a3231a')
    if len(i):
        _,v=np.linalg.eigh(np.cov(Q.T)); n_=v[:,0]; 
        for s_ in(1,-1): t.decal(a.im,tuple(t.P[i].mean(0)+n_*.016*s_),tuple(n_*s_),(.2,.2,1),.182,m=f(pz),depth=.008,rough=.7,wear=.2)
        t.lay(pz*ss(.54,.68,t.noise(11,4,29))*.75,(.20,.105,.035),.40,name='grease_spots'); t.lay(pz*t.edge*.5,hexc('#8f6d42'),.9)
    pl=M('peel'); t.base(pl,hexc('#d9a21c'),.55,0,var=.15,grain=4e-5); t.lay(pl*(t.N[:,2]<0)*.7,(.55,.47,.30),.8); t.lay(pl*ss(.46,.60,t.noise(45,4,30)+.2*t.edge)*.9,(.055,.028,.012),.6,name='peel_rot')
    mo=M('mound'); t.base(mo,(.030,.027,.024),.7,0,var=.5,grain=6e-4,grain_f=200); d,ci=t.cells(38,31); t.lay(mo*(ci>.6)*.8,np.stack([.1+.45*((ci*7)%1),.1+.35*((ci*13)%1),.08+.3*((ci*19)%1)],1),.7,add_h=9e-4)
    # ---- ash tray, sand, cigarette ends
    st=M('stainless'); t.base(st,(.60,.60,.59),.26,1,var=.08,grain=1e-5); bh=t.noise(700,2,32,sq=(.04,1,1)); t.R+=st*(bh-.5)*.2; t.lay(st*t.scratches(520,3,7,.79,.02)*.6,(.75,.75,.74),.35,1); t.lay(st*ss(.50,.70,t.noise(20,5,33)+.3*t.crev)*.8,(.050,.040,.030),.7,.2,name='tar_film'); sn=M('sand'); t.base(sn,(.40,.34,.245),.95,0,var=.18,grain=5e-4,grain_f=900); ash=ss(.48,.62,t.noise(26,5,34)); t.lay(sn*ash*.8,(.20,.195,.19),.95,add_h=2e-4,name='ash'); t.lay(sn*ss(.64,.70,t.noise(60,3,35))*.9,(.02,.019,.018),.95,name='ash')
    fl=M('cig_filter'); t.base(fl,hexc('#c08440'),.8,0,var=.20,part_var=.2); t.lay(fl*(t.noise(500,2,36)>.55)*.35,(.62,.42,.20),.8); cp=M('cig_paper'); t.base(cp,(.66,.64,.59),.85,0,var=.1); t.lay(cp*ss(.42,.6,t.noise(110,3,37))*.6,(.07,.06,.05),.9,name='burnt_paper')
    # ---- shared dirt
    allm=~(sn|M('stainless')); t.lay(allm*ss(.56,.72,t.noise(15,5,40))*.38,(.085,.055,.030),.45,name='wet_stains'); t.lay(allm*ss(.62,.68,t.noise(75,4,41))*.4,(.05,.035,.02),.6,name='specks'); t.smudges(1.,.10); t.grime(1.,.80,color=(.026,.020,.014)); t.dust(1.,.20)
t.lap('done'); t.save(out,'TrashCan_'+setn.capitalize(),masks='--masks' in sys.argv)
