import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from roadtex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=111,size={'pole':1.6,'ground':1.0,'equipment':1.1,'top':1.1}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; NM='PowerPole_'+setn.capitalize(); G0=.140; TOP=9.0
R_=lambda z:.1650-.0560*(z-G0)/(TOP-G0); BX=lambda z:.030*np.sin(z*.55); BY=lambda z:.018*np.sin(z*.42+1)-.012
def on(az,z,off=.003): r=float(R_(z))+off; a=math.radians(az); return (float(BX(z))+r*math.sin(a),float(BY(z))-r*math.cos(a),z),(math.sin(a),-math.cos(a),0)
def grain(m,along,dark,light,grey,g_amt=.6,k=1.):
    "weathered timber: long fibres, raised late wood, silver-grey skin, checks. along = 0 x, 2 z"
    sq=(.018,1,1) if along==0 else (1,1,.018); w=t.warp(3*k,.05,3,200); a=w.noise(150*k,4,201,sq=sq); b=w.noise(38*k,3,202,sq=sq); c=t.noise(420*k,2,203,sq=sq); g=np.clip(.55*a+.35*b+.20*(c-.5)+.02,0,1)
    t.lay(f(m),np.asarray(dark,f32)+(np.asarray(light,f32)-np.asarray(dark,f32))*ss(.30,.72,g)[:,None],.82,0); t.H+=m*((a-.5)*2.4e-3+(c-.5)*7e-4+(b-.5)*1.6e-3)
    t.lay(m*ss(.35,.68,t.noise(4*k,4,204)+.25*(a-.5))*g_amt,np.asarray(grey,f32)*(.55+.9*g)[:,None],.9,name='silver_grey')
    ck=np.abs(w.noise(30*k,2,205,sq=tuple(.05 if q<.1 else 1 for q in sq))-.5); q=m*(1-ss(.008,.028,ck))*ss(.50,.62,t.noise(5*k,3,206,sq=tuple(.3 if q<.1 else 1 for q in sq))); t.lay(q*.92,(.018,.014,.010),.95,add_h=-3.2e-3,name='checks'); return g
if setn=='pole':
    metals(t); w=M('wood'); TH=np.degrees(np.arctan2(X-BX(Z),-(Y-BY(Z)))); side=np.sqrt(np.clip(1-t.N[:,2]**2,0,1))
    g=grain(w,2,(.050,.031,.019),(.215,.150,.095),(.255,.240,.215),.62); n=t.noise(4,5,8); low=1-ss(.5,2.1,Z+(n-.5)*1.3)
    t.lay(w*low*.62,(.030,.021,.015),.62,name='creosote'); t.lay(w*ss(.55,.70,t.warp(10,.01,2,9).noise(46,3,10,sq=(1,1,.02)))*ss(.4,.6,t.noise(2,3,11))*.75,(.017,.012,.009),.38,name='tar_runs')
    d,i=t.cells(6.5,12); kn=(i>.70)*ss(.13,.09,d+(t.noise(60,3,13)-.5)*.03)*w; t.lay(kn*.9,(.045,.024,.013),.6,name='knots'); t.H+=kn*2e-3*np.cos(d*160)
    # woodpecker holes, old spike holes, staples and nails with rust halos
    rg=np.random.default_rng(7)
    for az,z,r in((-20,6.05,.020),(-14,5.93,.015),(12,7.05,.022),(-8,7.12,.014),(-150,3.3,.018)):
        c,nr=on(az,z,0); q=np.linalg.norm((t.P-np.array(c,f32))*np.array((1,1,.75),f32),axis=1)+(t.noise(60,3,14)-.5)*.010; t.lay(w*ss(r*1.9,r*1.2,q)*.8,(.33,.22,.125),.85,add_h=-1.5e-3,name='pecked_wood'); t.lay(w*ss(r*1.05,r*.8,q)*.98,(.010,.008,.006),.95,add_h=-6e-3,name='peck_holes')
    A=[]
    for k in range(170): A.append((rg.uniform(-180,180),rg.uniform(.9,2.3)))
    for az,z in A:
        c,nr=on(az,z,0); q=t.P-np.array(c,f32); e=np.abs(q).max(1)<.04; 
        if not e.any(): continue
        i=np.flatnonzero(e); a_=rg.uniform(0,3.14); tx=np.array((-nr[1],nr[0],0),f32); u=(q[i]@tx)*math.cos(a_)+q[i][:,2]*math.sin(a_); v=-(q[i]@tx)*math.sin(a_)+q[i][:,2]*math.cos(a_); s=(np.abs(u)<.0062)&(np.abs(v)<.0008); o=np.zeros(t.n,f32); o[i[s]]=1; t.lay(o*w,(.42,.40,.37) if rg.random()<.5 else (.16,.07,.03),.4,.7,add_h=9e-4,name='staples'); h=np.zeros(t.n,f32); h[i]=ss(.016,.002,np.hypot(u,v*1.3))*ss(.35,.6,t.noise(60,2,15)[i]); t.lay(h*w*.35,(.10,.040,.015),.8,name='staple_rust')
    # layers of posters
    def po(im,az,z,wd,**k): r=float(R_(z)); t.cyl(im,az,z,r,wd,c=(float(BX(z)),float(BY(z))),m=f(w),**{**dict(rough=.86,height=2.2e-4,wear=.22,depth=.06),**k})
    a=Art(140,190,9,'#efeadb'); a.rect(4,4,132,182,None,'#222',1.4); a.text(70,24,'LOST CAT',30,'#b3271e'); a.rect(24,44,92,72,'#c9c2ae'); a.poly([(48,112),(44,78),(50,60),(60,70),(80,70),(90,60),(96,78),(92,112)],'#2a2622'); a.circ(60,84,4.5,'#e4c94a'); a.circ(80,84,4.5,'#e4c94a'); a.poly([(67,92),(73,92),(70,96)],'#c98a86'); a.text(70,132,'BISCUIT',24,K); a.text(70,152,'Black, one white paw. Very loud.',8.4,K,MED); a.text(70,171,'555-0177',20,'#1c3f8a',MARK)
    b=Art(150,210,8,'#3aa79a'); b.text(75,34,'YARD',50,'#17181a',F2('Bungee')); b.text(75,82,'SALE',50,'#17181a',F2('Bungee')); b.poly([(20,120),(104,120),(104,106),(134,134),(104,162),(104,148),(20,148)],'#f4ead0'); b.text(75,184,'SUN 8 AM  MILL LANE',14,'#17181a')
    e=Art(150,200,8,'#e2562f'); e.text(75,36,'STATIC',44,'#17181a',F2('Bungee')); e.text(75,78,'BLOOM',44,'#17181a',F2('Bungee')); e.circ(75,122,30,'#17181a'); e.circ(75,122,20,'#f4ead0'); e.circ(75,122,7,'#17181a'); e.text(75,172,'FRI 12 / PIER 9',16,'#f4ead0')
    for az,z,sd,cl in((-60,1.35,4,'#d6d2c4'),(-95,1.72,5,'#c9b98a'),(20,1.28,6,'#cfd6d2'),(-130,1.42,7,'#d6d2c4'),(150,1.6,8,'#e0c9a0'),(-40,2.0,9,'#cfcbbd'),(8,1.62,10,'#d6d2c4'),(170,1.25,11,'#c9d0d6'),(-160,1.85,12,'#d6d2c4')): po(torn(Art(90,70,7,cl).im,sd,.22),az,z,.155,wear=0,rough=.9)
    po(torn(e.im,9,.06),-78,1.50,.200); po(torn(a.im,5,.03),12,1.40,.190); po(torn(b.im,3,.04),-150,1.55,.215)
    v=Art(200,70,8); v.text(100,35,'ORKA',52,'#dcdfe2',MARK); po(v.im.transpose(Image.ROTATE_90),-48,.95,.10,rough=.4,height=0,wear=.12); v=Art(150,60,8); v.text(75,30,'K + S',40,'#b8262a',MARK); po(v.im,-20,1.02,.16,rough=.4,height=0,wear=.15)
    # reflective band and inspection paint ring
    bd=w*(np.abs(Z-1.98+0)<0); rb=w*((np.abs(Z-.62-.004*np.sin(np.radians(TH)))<.050)|(np.abs(Z-.80-.004*np.sin(np.radians(TH)+1))<.050)); st=(((Z*7+TH/60)%1)<.5); t.lay(rb*ss(.62,.58,t.noise(14,4,16))*.95,np.where(st[:,None],hexc('#d9a514'),np.array((.02,.02,.02),f32)),.42,0,add_h=2.5e-4,name='hazard_band'); t.lay(w*(np.abs(Z-2.42-.01*(t.noise(6,3,17)-.5))<.012)*ss(.6,.5,t.noise(26,4,18))*.9,hexc('#d2472b'),.6,name='inspection_ring')
    # moulding, metal, plates
    mw=M('mould_wood'); grain(mw,2,(.09,.055,.03),(.30,.21,.13),(.27,.255,.23),.5,1.4); galv(t,M('galv'),old=.6); zinc_wear(t)
    for tn_,im,k in(('tag_num',(lambda a:([a.text(42.5,42+i*48,c_,54,K) for i,c_ in enumerate('0426')],a.rect(3,3,79,224,None,K,2,r=5),a.im)[-1])(Art(85,230,7,'#e3b41c')),.085),('tag_disc',(lambda a:(a.circ(35,35,33,'#d8d9d6',K,1.4),a.text(35,20,'INSP',13,K),a.text(35,40,'2024',20,'#1b7a46'),a.text(35,57,'OK',10,K),a.im)[-1])(Art(70,70,12,'#a9aaa6')),.070)):
        m=M(tn_); t.base(m,(.55,.55,.54),.4,.9,var=.08); c,nr=on(*((0,1.98) if tn_=='tag_num' else (2,2.30)),.0035); t.decal(im,c,nr,UP,k,m=f(m),depth=.03,rough=.42,metal=0,height=8e-5,wear=.2)
    m=M('tag_warn'); t.base(m,(.55,.55,.54),.4,.9,var=.08); a=Art(150,210,8,'#ece9df'); a.rect(4,4,142,202,None,K,1.6,r=6); a.rect(4,4,142,44,'#b3261c',r=6); a.text(75,27,'DANGER',38,'#fff'); a.warn(75,96,42,'#f2b705',K,'bolt'); a.text(75,146,'HIGH VOLTAGE',24,K); a.text(75,168,'KEEP OFF THE POLE',15,K,MED); a.text(75,190,'MERIDIAN ELECTRIC 555-0100',11,K,MED); c,nr=on(-24,1.64,.0035); t.decal(a.im,c,nr,UP,.150,m=f(m),depth=.03,rough=.38,metal=0,height=8e-5,wear=.18); tg=pt('tag_[0-9]'); t.rust(tg*ss(.60,.72,t.noise(30,5,19)+.3*t.edge)*.9,.07)
    t.lap('art'); B=f(w|mw|tg); L=[]
    for az,z in [((128 if k%2 else -128),2.60+.42*k) for k in range(12)]: L.append(on(az,z-.01,.002)[0])
    for az,z in((0,7.64),(180,7.64),(90,7.25),(90,7.85),(90,4.70),(8,5.25),(8,5.45),(0,1.88),(0,2.08),(-24,1.55),(-24,1.73),(-62,6.2),(-62,6.8)): L+=[on(az+d,z,.002)[0] for d in(-4,5)]
    for z in(.45,.95,1.95,2.55,3.15,3.75,4.20): L+=[on(62+d,z,.002)[0] for d in(-14,14)]
    t.bleed(L,.012,.42,.85,color=(.15,.055,.018),seed=1,m=B,blob=.020); cp=np.exp(-((((TH-205+180)%360)-180)/7.)**2)*w*(Z<7.2); t.lay(cp*ss(.42,.62,t.noise(40,3,20,sq=(1,1,.06)))*.55,(.10,.24,.17),.85,name='copper_stain')
    t.streaks(B,(.030,.026,.021),.45,80,.018,.52,.72); t.streaks(f(w),(.40,.39,.36),.20,100,.02,.58,.78,.9,seed=8,name='pale_streaks'); north=np.clip(np.cos(np.radians(TH-165)),0,1)
    moss(t,w*np.clip(ss(.60,.74,t.noise(9,5,21)+.24*north*ss(4,.3,Z)+low*.10+.2*t.crev),0,1),.85); lichen(t,w*(.3+.7*north)*ss(.4,1.2,Z),.6,0,.60); t.lay(w*(1-ss(G0,.42,Z+(n-.5)*.3))*ss(.38,.62,.55*t.noise(90,3,22)+.45*n)*.65,(.13,.095,.06),.93,name='splash_dirt'); droppings(t,[(.10,-.02,.030,301)],f(w)); finish(t,out,NM,scr=0,grime=.7,dust=.2)
elif setn=='ground':
    metals(t); soil(t,M('soil'),scale=1.1); grass(t,.12,.24); leaves(t); stones(t,'stone'); zinc_wear(t); finish(t,out,NM,m=1-.5*f(M('grass')),scr=0,smud=.08,grime=.7,dust=.22)
elif setn=='equipment':
    metals(t); tp=M('tx_paint'); galv(t,M('galv'),old=.55); galv(t,M('conduit'),(.45,.46,.465),old=.7); galv(t,M('head_alu'),(.5,.5,.5),old=.5); plastics(t,(('poly_black','#17181a',.52),('cable_black','#161718',.6),('splice_poly','#24272a',.55),('seal','#c2261c',.4),('polymer','#6d7478',.55))); TX=(np.median(X[pt('tx_can')]),np.median(Y[pt('tx_can')])) if pt('tx_can').any() else (0,0)
    ta=-62; bp=(.030*math.sin(6.55*.55)+(.1650-.0560*(6.55-G0)/(TOP-G0))*math.sin(math.radians(ta)),.018*math.sin(6.55*.42+1)-.012-(.1650-.0560*(6.55-G0)/(TOP-G0))*math.cos(math.radians(ta))); tx=bp[0]+math.sin(math.radians(ta))*.34; ty=bp[1]-math.cos(math.radians(ta))*.34; zt=6.15
    t.paint(f(tp),hexc('#8d989a'),.38,var=.08); t.H+=tp*(t.noise(260,2,8)-.5)*4e-5; t.lay(tp*ss(.38,.72,t.noise(4,4,9)+.2*t.up)*.55,hexc('#bcc3c2'),.6,name='chalk_fade'); can=f(pt('tx_can'))
    for az,q,z,w_,cl in((-30,'50',.45,.13,'#1a1c1f'),(-108,'50',.45,.13,'#1a1c1f')): a=Art(100,70,7); a.text(50,35,q,72,cl); t.cyl(a.im,az,zt+z,.225,w_,c=(tx,ty),m=can,rough=.4,wear=.16,height=5e-5)
    a=badge(150,110,8,'#f1c216',[(80,'HIGH VOLTAGE',19,K),(98,'KEEP AWAY',13,K,MED)],r=4,edge=K); q=Art(150,110,8); q.im=a; q.d=ImageDraw.Draw(a); q.warn(75,40,30,'#f1c216',K,'bolt'); t.cyl(a,-68,zt+.655,.225,.13,c=(tx,ty),m=can,rough=.36,wear=.2,height=1.4e-4); a=Art(180,36,8); a.text(90,18,'TX 0426-B',30,'#1a1c1f',STEN); t.cyl(a.im,-10,zt+.655,.225,.17,c=(tx,ty),m=can,rough=.45,wear=.24)
    m=M('txplate'); t.base(m,(.55,.55,.53),.35,1); a=Art(110,80,14,'#c9c8c2'); a.rect(2,2,106,76,None,'#33383c',1); a.text(55,11,'HALVORN TRANSFORMER',8,'#22272b'); [a.text(6,23+i*9.6,s,5.6,'#22272b',MONO,'lm') for i,s in enumerate(('50 KVA  1 PH  60 HZ','HV 7200  LV 240/120','IMP 2.1 %   OIL 58 L','SERIAL  H 88-20426','WT 412 KG   1988'))]; q=np.radians(ta+52); nr=(math.sin(q),-math.cos(q),0); t.decal(a.im,(tx+nr[0]*.2285,ty+nr[1]*.2285,zt+.35),nr,UP,.110,m=f(m),depth=.01,rough=.4,wear=.1)
    pp=M('porc_grey','porc'); t.base(M('porc_grey'),hexc('#8a9298'),.14,0,var=.06); t.base(M('porc'),hexc('#4a2113'),.13,0,var=.12); t.lay(pp*ss(.42,.66,t.noise(16,4,10)+.35*t.crev+.1*t.up)*.55,(.13,.11,.085),.7,name='porcelain_soot'); t.lay(pp*(t.edge>.4)*ss(.66,.70,t.noise(24,3,11))*.9,(.66,.64,.58),.8,add_h=-9e-4,name='glaze_chips')
    # meter: dial face behind glass, seal, stickers on the box
    m=M('meter_face'); ra=math.radians(62); nr=(math.sin(ra),-math.cos(ra),0); mr=(.1650-.0560*(1.43-G0)/(TOP-G0))+.075; 
    # same wobbling radius as gen.py is not needed: centre is measured from the mesh
    c0=t.P[m].mean(0) if m.any() else np.zeros(3); t.base(m,(.045,.05,.055),.08,0,var=.05,grain=0); a=Art(140,140,12); a.circ(70,70,60,'#e9e6da'); a.circ(70,70,60,None,'#222',1.2); [ (a.circ(30+20*i,52,8.5,None,K,.6),[a.line([(30+20*i+8.5*math.sin(j*.628),52-8.5*math.cos(j*.628)),(30+20*i+6.6*math.sin(j*.628),52-6.6*math.cos(j*.628))],K,.5) for j in range(10)],a.line([(30+20*i,52),(30+20*i+7*math.sin(i*2.1),52-7*math.cos(i*2.1))],K,1.1)) for i in range(5)]; a.text(70,28,'KILOWATT HOURS',7,K); a.rect(24,72,92,7,'#b9b7ae',K,.5); a.text(70,92,'HALVORN  TYPE M4',7.6,K); a.text(70,103,'NO 0426 118  240 V',6.4,K,MONO); barcode(a,46,110,48,8,2)
    t.decal(a.im,c0,nr,UP,.136,m=f(m),depth=.10,cosmin=.6,rough=.08); t.lay(m*ss(.42,.70,t.noise(16,4,12)+.25*t.crev)*.40,(.30,.27,.21),.5,name='glass_dirt'); mb=f(pt('meter_(box|door)'))
    b0=t.P[pt('meter_door')].mean(0) if pt('meter_door').any() else c0; a=badge(120,60,9,'#ece9df',[(16,'METER 0426',17,K),(36,'READ MONTHLY',13,'#1b5fa8'),(50,'MERIDIAN ELECTRIC',9,K,MED)],r=3,edge='#1b5fa8'); t.decal(a,b0,nr,UP,.13,m=mb,depth=.02,rough=.38,height=1.4e-4,wear=.22); a=Art(120,60,8); a.text(60,30,'zebo',44,'#17181c',MARK); sd=(math.cos(ra),math.sin(ra),0); t.decal(a.im,(c0[0]+sd[0]*.115-nr[0]*.08,c0[1]+sd[1]*.115-nr[1]*.08,1.45),sd,UP,.10,m=mb,depth=.04,rough=.3,opacity=.9)
    # splice case marks
    sp=M('splice_poly'); c1=t.P[sp].mean(0) if sp.any() else c0; a=badge(160,40,8,'#e9782a',[(20,'FIBRE  HARBOUR TEL  C-118',15,K)],r=2); t.decal(a,(c1[0]+.066,c1[1],c1[2]),RT,UP,.20,m=f(sp),depth=.03,rough=.4,wear=.2)
    gy=M('guard_yellow'); t.base(gy,hexc('#e0b416'),.42,0,var=.06); t.lay(gy*ss(.36,.7,t.noise(4,4,13))*.5,hexc('#e6d69a'),.6,name='uv_chalk'); t.lay(gy*ss(.62,.68,t.noise(26,4,14)+.2*t.edge)*.8,(.33,.27,.10),.8,add_h=-2e-4,name='guard_scuffs')
    t.lap('art'); low=1-ss(6.15,6.4,Z); t.enamel(f(tp),(hexc('#4f585c'),hexc('#7b2f1c')),.55,bias=low*.05*can,flat=.38,thick=1.6e-4,rust=.9,seed=0); t.rust(tp*ss(.58,.72,t.noise(13,5,17)+t.crev*.22+low*.12*can)*.92,.12,h=2e-4); zinc_wear(t)
    # oil seeping from bushings and the drain valve down the can
    t.oilfilm(can*ss(.60,.68,t.warp(8,.02,2,18).noise(40,3,19,sq=(1,1,.03))+.05)*ss(zt+.05,zt+.70,Z)*.9,.75); t.oilfilm(f(pt('tx_lid'))*ss(.13,.05,np.hypot(X-tx+.05,Y-ty+.06)+(t.noise(20,4,20)-.5)*.05),.8)
    rg=np.random.default_rng(4); L=[(tx+.232*math.sin(a),ty-.232*math.cos(a),zt+z) for z in(.745,.57,.17) for a in rg.uniform(0,6.28,16)]; t.bleed(L,.010,.22,.85,seed=1,m=f(tp),blob=.016); q=t.mat('conduit','splice_poly','polymer'); t.streaks(f(tp|q|pp),(.038,.035,.029),.55,85,.022,.50,.70); droppings(t,[(tx+.09,ty+.08,.026,301),(tx-.12,ty+.02,.020,302),(c1[0]+.01,c1[1]-.08,.018,303)],f(tp|sp)); lichen(t,(tp|sp)*(t.up>.3),.7); t.lay(sp*ss(.35,.7,t.noise(5,4,21)+.2*t.up)*.5,hexc('#7a7f82'),.7,name='uv_chalk')
    finish(t,out,NM,m=1-.5*m,scr=.35,grime=.85,dust=.34)
else:
    metals(t); galv(t,M('galv'),old=.6); plastics(t,(('cable_black','#161718',.6),('lead','#23262a',.55),('polymer','#6d7478',.55),('fuse_tube','#b98d4c',.5),('poly_black','#17181a',.5))); aw=M('arm_wood'); grain(aw,0,(.070,.044,.026),(.250,.180,.115),(.285,.270,.240),.75,1.3)
    end=aw*(np.abs(t.N[:,0])>.7); q=np.hypot(Y%.0001,0); rr=np.hypot(Y-np.where(Y<0,-.17,.17),(Z-8.30)*1.3+.05); t.lay(end*.85,(.16,.105,.062),.9); t.H+=end*np.sin(rr*1400)*7e-4; t.lay(end*(1-ss(.1,.6,np.abs(np.sin(rr*700))))*.5,(.07,.042,.024),.9,name='end_grain')
    a=Art(400,80,5); a.text(200,40,'HALVORN 90x115  05',44,'#1a130c',STEN); yA=float(Y[aw].min()) if aw.any() else 0; t.decal(a.im,(.10+BX(8.3)*1.,yA,8.300),F,UP,.34,m=f(aw),depth=.012,rough=.85,wear=.28,opacity=.85)
    pp=M('porc','porc_grey'); t.base(M('porc_grey'),hexc('#8a9298'),.14,0,var=.06); t.base(M('porc'),hexc('#4a2113'),.13,0,var=.12); t.lay(M('porc')*ss(.45,.7,t.noise(30,4,9)+.2*t.edge)*.45,hexc('#7a3c1f'),.14,name='glaze_thin'); t.lay(pp*ss(.42,.66,t.noise(16,4,10)+.35*t.crev+.12*t.up)*.55,(.13,.11,.085),.7,name='porcelain_soot'); t.lay(pp*(t.edge>.35)*ss(.66,.70,t.noise(24,3,11))*.9,(.66,.64,.58),.8,add_h=-9e-4,name='glaze_chips')
    c=M('conductor'); tw=np.sin((Y*2600+np.arctan2(Z-np.round(Z,2),X)*2)); t.H+=c*np.sin(Y*2*np.pi/.016+np.arctan2(t.N[:,2],t.N[:,0])*7)*7e-4; t.lay(c*ss(.4,.7,t.noise(20,4,12))*.6,(.26,.26,.25),.65,.6,name='conductor_oxide'); ft=M('fuse_tube'); t.lay(ft*ss(.4,.7,t.noise(20,4,13,sq=(1,1,.3)))*.5,(.20,.12,.06),.6,name='arc_burn')
    t.lap('art'); zinc_wear(t); tr=M('tiewire'); t.lay(tr*ss(.4,.65,t.noise(26,4,14))*.6,(.25,.25,.24),.7,.5); rg=np.random.default_rng(4); L=[(x+BX(8.3),s*(abs(yA)+.0),8.29) for x in(-1.02,-.52,0,.52,1.02) for s in(-1,)]+[(x+BX(8.3),s*abs(yA),8.355) for x in(-1.12,-.42,.76) for s in(-1,1)]
    t.bleed(L,.012,.10,.85,seed=1,m=f(aw),blob=.022); t.streaks(f(aw|pp),(.032,.028,.022),.45,90,.03,.52,.72); moss(t,aw*(t.up>.4)*ss(.56,.70,t.noise(11,5,15)+.2*t.crev),.8); lichen(t,aw*(t.up>-.2),.7,0,.60); droppings(t,[(-.75,yA+.03,.030,301),(-.20,yA+.05,.024,302),(.55,yA+.04,.032,303),(.95,abs(yA)-.04,.026,304),(-1.1,abs(yA)-.05,.022,305)],f(aw)); finish(t,out,NM,scr=.2,grime=.8,dust=.3)
