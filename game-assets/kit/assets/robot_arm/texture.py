import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=83); t.rescale(1.15); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
W='#e9e6da'; INK='#191b1d'; OG='#d2540c'; YE='#e0a80c'
bases(t,dict(paint_main=(OG,.42),paint_dark=('#2b3034',.48),accent2=('#c8c7be',.42),panel_dark=('#1c1f22',.5)))
t.base(M('scale_white'),hexc('#d8d6cb'),.45); t.base(M('btn_grey'),hexc('#8a9092'),.5)
m=M('paint_main'); t.lay(m*ss(.42,.75,t.noise(2.4,3,5))*.30,hexc(OG)*np.array([1.1,1.35,1.8],f32),.54,name='sun_fade')
R=lambda a:(math.cos(math.radians(a)),math.sin(math.radians(a)))
def fr(a,o): 
    c,s=R(a); return (lambda x,y,z:(x*c+z*s+o[0],y+o[1],-x*s+z*c+o[2])),(s,0,c),(c,0,-s)      # point, up (local z), forward (local x)
A2,U2,F2=fr(-12,(.16,0,.62)); A3,U3,F3=fr(8,(.010,0,1.324)); A5,U5,F5=fr(70,(.830,0,1.411)); S=lambda s:(0,s,0)
lit=M('screen','lamp.*','lens_.*')
if setn=='base':
    # hazard frame painted round the floor plate
    pl=Pt('b_plate$'); e=np.maximum(np.abs(X),np.abs(Y)); ring=pl*(e>.300)*(Z>.02); keep=ring*(e<.352); t.lay(keep,hexc(YE),.46,name='decals'); t.lay(keep*(((X+Y)/.052)%2<1),(.013,.014,.014),.5,name='decals')
    n_=(0,-1,0); 
    a=Art(560,560,6); a.text(280,500+18,'458  /  ROBOT CELL 3',20,W); a.text(280,36,'STAY OUTSIDE THE MARKED LINE',15,W,MED); t.decal(a.im,(0,0,.056),TOP,(0,1,0),.56,m=Pt('b_plate2'),rough=.5,wear=.30,depth=.01,cosmin=.6)
    for th,tx in((90,'HRA-6'),(0,'458-A'),(42,'LIFT 1.2 t'),(-55,'EARTH')):
        c,s=R(th); a=Art(180,60,8); a.text(90,30,tx,34 if len(tx)<6 else 20,W,STEN if len(tx)<6 else BOLD); t.decal(a.im,(.195*c,.195*s,.215),(c,s,0),UP,.18,m=Pt('b_column'),rough=.5,wear=.32,depth=.05)
    an=np.degrees(np.arctan2(Y,X)); r=np.hypot(X,Y); sc=Pt('b_scale'); side=np.abs(t.N[:,2])<.5; t.lay(sc*side*(((an%5)<.45)|(((an%15)<.9)&(Z>.307))),(.02,.02,.02),.5)
    for d in range(-150,181,30): c,s=R(d); a=Art(24,9,30); a.text(12,4.4,str(d),7.4,INK,BOLD); t.decal(a.im,(.2335*c,.2335*s,.3085),(c,s,0),UP,.024,m=sc,rough=.5,depth=.004)
    a=Art(226,146,14); [a.text(113+y_,64+0,s,9,W) for y_,s in((-66,'MOTOR'),(0,'POWER'),(66,'DATA'))]; [a.text(113+y_,16,s,7,W,MED) for y_,s in((-80,'AIR'),(-45,'X4'),(45,'X2'),(80,'X1'))]; a.text(113,6+128,'DISCONNECT BEFORE OPENING',8,'#ff9a3a'); a.rect(6,6,214,134,None,'#8b9296',.6,4); t.decal(a.im,(-.3075,0,.150),(-1,0,0),UP,.226,m=Pt('b_box_face'),rough=.45,depth=.006,wear=.15)
    t.decal(warnlabel(96,46,'DANGER',['400 V inside','Wait 5 minutes','after power off'],bar='#d9a014'),(-.235,-.125,.165),FRONT,UP,.10,m=Pt('b_box$'),rough=.35,height=1e-4,wear=.24)
    t.decal(plate(120,60,BRAND+' ROBOTICS',[('MODEL','HRA-6 / 458'),('PAYLOAD','60 kg'),('REACH','1 420 mm'),('MASS','512 kg')]),(-.235,.125,.155),BACK,UP,.110,m=Pt('b_box$'),rough=.42,metal=.5,height=1e-4)
    # operator screen
    c,s=R(-14); T=lambda x,y,z:(x,y*c-z*s-.288,y*s+z*c+.232); Tn=(0,-c,-s); Tu=(0,-s,c)
    a=scr(176,124,16); a.rect(0,0,176,12,'#0a2a31'); a.text(4,6.2,BRAND+' MOTION 4.2',6,CY,BOLD,'lm'); a.text(172,6.2,'AUTO',6.4,GR,BOLD,'rm'); a.text(112,6.2,'CELL 3',5.4,'#7fb6bd',MED)
    box(a,3,15,84,70,'POSE',s=4.6); P=[(24,78),(24,58),(18,36),(24,30),(56,33),(60,50)]; a.line([(8,78),(82,78)],DIM,.6); a.rect(16,74,16,4,'#0d4650',CY,.5); a.line(P,OR,2.4); [a.circ(*p,2.4,'#04161b',CY,.8) for p in P[1:5]]; a.line([(57,50),(55,57)],CY,1); a.line([(63,50),(65,57)],CY,1); a.d.arc([(24-44)*16,(58-44)*16,(24+44)*16,(58+44)*16],-80,-5,fill='#1b5560',width=6); a.line([(60,57),(60,78)],DIM,.3); a.text(74,70,'Z 1.16',4.2,CY,MONO)
    box(a,90,15,83,70,'JOINTS',s=4.6)
    for i,(v,f) in enumerate(((0.0,.5),(-12.0,.40),(20.0,.62),(0.0,.5),(62.0,.80),(0.0,.5))): y=28+i*9.4; a.text(93,y,f'J{i+1}',5,'#7fb6bd',BOLD,'lm'); a.rect(103,y-1.4,40,2.8,'#0a2026'); a.rect(103+40*min(f,.5),y-1.4,max(40*abs(f-.5),.8),2.8,CY if abs(f-.5)<.25 else OR); a.text(171,y,f'{v:+.1f}',5,CY if abs(f-.5)<.25 else OR,MONO,'rm')
    box(a,3,88,84,33,'LOAD',s=4.4); wave(a,6,97,78,21,12,GR,.6,(1,4,9),True); box(a,90,88,83,33,'PROGRAM',s=4.4); log(a,93,100,[('041  PICK   crate',CY),('042  MOVEJ  p12',GR),('043  PLACE  belt',CY)],4.8,1.5); t.decal(a.im,T(-.044,-.0292,.010),Tn,Tu,.177,.125,m=Pt('b_scr_face'),depth=.006)
    a=Art(300,190,12); a.text(106,18,BRAND+'  RC-6',8,W); [a.text(32+i*29.6,159,q,5.6,W) for i,q in enumerate(('F1','F2','JOG -','JOG +','HOLD','RUN'))]; a.text(249,82,'0   I',7,W); a.text(249,128,'STATUS',5.4,W,MED); a.text(249,164,'PWR  RDY  ERR  NET',4.4,W,MED); t.decal(a.im,T(0,-.034,0),Tn,Tu,.300,m=Pt('b_scr_box'),rough=.45,depth=.006,wear=.1)
    a=Art(60,60,16,YE)
    for i in range(12):
        ch='EMERGENCY  STOP '[i:i+1] if 0 else ''
    a.d.arc([4*16,4*16,56*16,56*16],0,360,fill=INK,width=20); a.text(30,6.6,'STOP',6,INK); a.text(30,53.4,'STOP',6,INK); t.decal(a.im,T(.099,-.041,.046),Tn,Tu,.060,m=Pt('b_estop_base'),rough=.42,depth=.006)
    for i,cc in enumerate((GR,GR,'#5a1410',CY)): glow(t,M('lamp')&(np.abs(X-(.074+i*.0165))<.008),hexc(cc),.95 if i!=2 else .15,.2)
    t.lay(Pt('b_scr_btns')&(X>.02),hexc('#2f9a52'),.45); t.lay(Pt('b_scr_btns')&(np.abs(X-.0004)<.013),hexc('#c98a12'),.45)
    q=Pt('b_cable_b'); t.lay(q*(((X*1.+Y*.6)/.07)%1<.12),(.02,.02,.02),.5)
elif setn=='lower':
    for s in(-1,1):
        pl=Pt('j1_plates')*(t.N[:,1]*s>.6); a=Art(270,100,10); fx=lambda x:(135+(x+.040)*1000*(1 if s<0 else -1)); a.text(fx(-.045),50+14,'J1  +/- 185',17,W); a.text(fx(-.045),50+32-2,'KEEP HANDS CLEAR',10,W,MED); a.warn(fx(-.10) if 1 else 0,31,13); a.text(fx(.02),32,'PINCH',12,'#ff9a3a'); t.decal(a.im,(-.040,s*.174,.5125),S(s),UP,.27,.10,m=pl,rough=.5,wear=.24,depth=.006)
        ck=Pt('j1_cheek_[fb]')*(t.N[:,1]*s>.6); a=Art(560,340,6); q=lambda x,z:(280+(x-.03)*1000*(1 if s<0 else -1),170-(z-.60)*1000); L=lambda p:a.line([q(*v) for v in p],'#fff',2); L([(-.190,.575),(-.030,.578),(.03,.640)]); L([(.105,.45),(.075,.56),(.05,.60)]); a.circ(*q(.16,.62),121,None,'#fff',2); L([(.27,.52),(.245,.55)]); engrave(t,a.im,(.03,s*.168,.60),S(s),UP,.56,.34,m=ck,cut=6e-4,depth=.01)
        a=Art(90,34,14); a.text(45,17,'J2',22,W,STEN); t.decal(a.im,(.215,s*.168,.475),S(s),UP,.09,m=ck,rough=.5,wear=.25,depth=.01)
        ar=Pt('j2_arm')*(t.N[:,1]*s>.6); a=Art(260,760,5); q=lambda x,z:(130+x*1000*(1 if s<0 else -1),380-(z-.36)*1000); P_=[(-.082,.158),(.074,.158),(.066,.330),(.068,.480),(.078,.592),(-.080,.592),(-.078,.480),(-.082,.330),(-.082,.158)]; a.line([q(*v) for v in P_],'#fff',1.6); engrave(t,a.im,A2(0,s*.078,.36),S(s),U2,.26,.76,m=ar&(np.abs(Y)>.072),cut=6e-4,depth=.008)
        a=Art(60,20,16); a.text(30,10,'0',14,INK) 
        an=np.degrees(np.arctan2(Z-.62,X-.16)); rr=np.hypot(X-.16,Z-.62)
    hb=Pt('j1_j2_hub')*(t.N[:,1]<-.6); t.lay(hb*(rr>.099)*((an%10)<1.0),hexc(W),.45,name='decals'); cp=Pt('j1_j2_cap'); a=Art(140,140,10); a.text(70,56,'J2',38,INK,STEN); a.text(70,92,'-110 / +85',14,INK); a.circ(70,70,60,None,OG,2); a.poly([(70,6),(64,16),(76,16)],INK); t.decal(a.im,(.16,-.196,.62),FRONT,UP,.14,m=cp,rough=.45,wear=.24,depth=.006)
    e_=Pt('j2_edge$'); a=Art(56,320,12); g=Image.new('RGBA',(320*12,56*12),(0,0,0,0)); G=ImageDraw.Draw(g); G.text((160*12,28*12),'HRA-6  458',fill=W,font=font(STEN,int(40*12*1.0)),anchor='mm'); a.im.alpha_composite(g.rotate(90,expand=True)); t.decal(a.im,A2(.086,0,.37),F2,U2,.056,.320,m=e_,rough=.5,wear=.25,depth=.008)
    b=Pt('j1_balance$'); 
    for d,tx in((-90,'SPRING LOADED'),(90,'SPRING LOADED'),(180,'DO NOT OPEN')):
        c,s=R(d); ca,sa=R(19.1); nn=np.array([c*ca,s,-c*sa]); ax_=np.array([sa,0,ca]); g=Image.new('RGBA',(200*12,40*12),(0,0,0,0)); G=ImageDraw.Draw(g); G.text((100*12,20*12),tx,fill='#b3170f',font=font(BOLD,int(22*12*1.2)),anchor='mm'); t.decal(g.rotate(90,expand=True),np.array([-.2,0,.5])+ax_*.155+nn*.040,nn,ax_,.040,.200,m=b,rough=.45,wear=.28,depth=.012)
    dk=Pt('j1_deck$')*(t.N[:,2]>.6); a=Art(520,440,5); a.line([(20,60),(500,60)],'#fff',2); a.line([(20,380),(500,380)],'#fff',2); engrave(t,a.im,(0,0,.446),TOP,(0,1,0),.52,.44,m=dk,cut=6e-4,depth=.01)
    side=Pt('j1_deck$')*(np.abs(t.N[:,2])<.4); 
    for th,tx in((-90,'KEEP CLEAR  -  ROTATES WITHOUT WARNING'),(90,'KEEP CLEAR  -  ROTATES WITHOUT WARNING'),(0,'HALVORN')): c,s=R(th); a=Art(300,26,12); a.text(150,13,tx,13 if th else 20,W); t.decal(a.im,((.24 if th==0 else 0)*1.,s*.215,.422),(c,s,0),UP,.30,m=side,rough=.5,wear=.3,depth=.008)
    wv=Pt('j1_web'); t.decal(warnlabel(110,56,'WARNING',['Crush hazard','Lock J2 before','working here'],bar='#d9a014'),(.245,0,.492),RIGHT,UP,.12,m=wv,rough=.35,height=1e-4,wear=.22,depth=.008)
else:
    for s in(-1,1):
        ck=Pt('j3_cheek_[fb]')*(t.N[:,1]*s>.6); f=(1 if s<0 else -1); a=Art(460,430,6); q=lambda x,z:(230+f*x*1000,215-(z-.110)*1000); L=lambda p:a.line([q(*v) for v in p],'#fff',2); L([(-.20,.140),(-.12,.140),(-.075,.095)]); L([(.20,.140),(.12,.140),(.075,.095)]); L([(-.215,.225),(-.17,.225),(-.155,.24),(-.155,.315)]); [a.rect(q(.165,.17)[0]-14,q(.165,.17)[1]-i*8,28,3.6,'#fff',r=1.6) for i in range(5)]; engrave(t,a.im,A3(0,s*.142,.110),S(s),U3,.46,.43,m=ck,cut=6e-4,depth=.01)
        a=Art(460,430,8); a.text(*q(.018,.240),'HRA-6',74,W,STEN); a.text(*q(.018,.178),BRAND+' ROBOTICS',24,W); a.rect(q(.018,.150)[0]-105,q(.018,.150)[1],210,5,W); t.decal(a.im,A3(0,s*.142,.110),S(s),U3,.46,.43,m=ck,rough=.5,wear=.32,depth=.01)
        cv=Pt('j4_covers')*(t.N[:,1]*s>.5); a=Art(206,48,12); a.text(103,17,'60 kg',19,W); a.text(103,36,'MAX LOAD AT FLANGE',9,W,MED); t.decal(a.im,A3(.445,s*.073,.200),S(s),U3,.206,.048,m=cv,rough=.5,wear=.10,depth=.008)
        fk=Pt('j4_fork')*(t.N[:,1]*s>.6); a=Art(230,120,10); q=lambda x,z:(115+f*(x-.745)*1000,60-(z-.2)*1000); a.circ(*q(.8,.2),50,None,'#fff',1.4); a.line([q(.690,.262),q(.690,.225),q(.705,.21),q(.75,.21)],'#fff',1.4); engrave(t,a.im,A3(.745,s*.084,.2),S(s),U3,.23,.12,m=fk,cut=5e-4,depth=.008)
        a=Art(230,120,10); a.text(*q(.672,.2),'J5',22,W,STEN); t.decal(a.im,A3(.745,s*.084,.2),S(s),U3,.23,.12,m=fk,rough=.5,wear=.25,depth=.008)
        a=Art(60,60,14); a.text(30,30,'J5',20,INK,STEN); t.decal(a.im,A3(.8,s*.1,.2),S(s),U3,.052,m=Pt('j4_wrist_acc'),rough=.45,wear=.2,depth=.006)
        bd=Pt('j6_body$')*(t.N[:,1]*s>.6); a=Art(100,80,12); a.text(50,40,'G-60',16,W,STEN); t.decal(a.im,A5(.17,s*.092,.028),S(s),(-F5[0],0,-F5[2]),.05,m=bd,rough=.5,wear=.2,depth=.006)
    a=Art(100,100,12); a.text(50,42,'J3',32,INK,STEN); a.text(50,70,'+/- 150',11,INK); a.circ(50,50,44,None,OG,2); t.decal(a.im,A3(0,-.167,0),FRONT,U3,.10,m=Pt('j3_cap_f'),rough=.45,wear=.24,depth=.006)
    a=Art(150,90,14); a.text(75,22,BRAND+' GRIPPER',12,INK); a.text(75,42,'G-60  STROKE 80',9,INK,MED); a.rect(20,54,110,1,INK); a.text(75,68,'458-G-0077',9,INK,MONO); t.decal(a.im,A5(.205,0,.048),U5,(-F5[0],0,-F5[2]),.110,m=Pt('j6_body_plates'),rough=.4,wear=.2,depth=.004,cosmin=.6)
    tp=Pt('j3_top')*(t.N[:,2]>.6); a=Art(220,130,8); a.text(105,44,'NO STEP',30,W,STEN); a.rect(30,72,150,5,YE); t.decal(a.im,A3(0,-.02,.334),U3,(0,1,0),.21,m=tp,rough=.5,wear=.32,depth=.008,cosmin=.6)
    r_=Pt('j3_rear$'); a=Art(236,150,8); [a.text(118+y_,z_,s_,11,W) for y_,z_,s_ in((-100,30,'J4'),(100,30,'J6'),(0,140,'J5   HOT SURFACE'))]; t.decal(a.im,A3(-.232,0,.208),(-F3[0],0,-F3[2]),U3,.236,m=r_,rough=.5,wear=.2,depth=.008)
    d=np.linalg.norm(t.P-np.array(A3(.050,.035,.37),f32),axis=1); glow(t,M('lamp_amber'),hexc('#ff9a1a'),.85,.15,ss(-.5,.5,np.sin(((t.P-np.array(A3(0,0,0),f32))@np.array(U3,f32))*900))); glow(t,M('lamp_white'),(.95,.97,1.),.9,.15); t.lay(M('lens_glass'),(.012,.01,.05),.04)
    q=Pt('j5_cable$'); t.lay(q*((Z/.04)%1<.15),(.02,.02,.02),.5)
    # fingers: bright work edges
    t.lay(Pt('g[12]_finger')*ss(.045,.0,np.abs(Z-1.05))*ss(.4,.65,t.noise(40,3,8))*.7,(.52,.51,.50),.28,1)
print('base+decals %.1f'%(time.time()-t0),flush=True)
bias=(1-ss(.02,.22,Z))*.08 if setn=='base' else (Pt('g[12]_|j6_')*.05 if setn=='upper' else 0)
wear(t,.56,rust=.42,primer=(.42,.40,.36),bias=bias,streak=.36,flat=.12); a2=M('accent2'); t.chips(a2,.42,primer=(.2,.19,.18),metal_c=(.5,.5,.5),rust=.3,flat=.1)
hf=M('cable_black'); t.lay(hf*ss(.3,.7,t.noise(9,3,17))*.35,(.07,.068,.064),.72)
oil=dict(base=[((.20*math.cos(q),.20*math.sin(q),.335),.03,.14) for q in(.6,-.9,2.4,-2.2)],lower=[((.16+.05,-.19,.545),.035,.12),((.16,.20,.53),.04,.10),((-.031,0,.97),.03,.12),((-.12,0,.45),.06,.02)],upper=[(A3(.03,-.15,-.06),.03,.10),(A3(.235,0,.10),.05,.05),(A3(.80,.09,.165),.02,.04),(A3(.8,-.09,.165),.02,.04)])[setn]
t.oil(oil,1-lit*1.,.75)
handgrease(t,[((.10,-.33,.25),.07),((-.10,-.31,.16),.07),((-.3,0,.15),.12)] if setn=='base' else [((.0,-.17,.5),.12)] if setn=='lower' else [(A5(.2,0,0),.14)],1-lit,.4)
dirt(t,lit*.93,.82,.55,low=.20 if setn=='base' else 0,dcol=(.33,.30,.26))
screen(t,M('screen'),.12)
finish(t,out,'RobotArm_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
