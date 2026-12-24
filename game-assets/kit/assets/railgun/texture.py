import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *; from texkit import _fbm
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=73); t.rescale(1.7); M=t.mat; Pt=t.part; X,Y,Z=t.P.T*1000        # millimetres here
bases(t,dict(paint_main=('#39495a',.44),paint_dark=('#1f2428',.50),accent=('#cf4d0c',.40),cap_blue=('#1d56a8',.34)))
t.base(M('polymer'),hexc('#222528'),.62,0,var=.08,grain=1e-4,grain_f=750); t.base(M('ceramic'),hexc('#d9d3c2'),.38,0,var=.08,grain=3e-5); t.base(M('tungsten'),(.34,.34,.36),.24,1,var=.06,hue=(.26,.25,.27)); t.base(M('rail'),(.50,.50,.52),.22,1,var=.10,hue=(.36,.34,.36),grain=2e-5)
pm=lambda x,y,z:(x/1000,y/1000,z/1000); HOT=hexc('#4a8dff'); VIO=hexc('#8a5cff'); W='#dfe3e2'; INK='#15181b'; S=lambda s:(0,s,0); fxy=lambda s,x,x0,w:(w/2+(x-x0) if s<0 else w/2-(x-x0))
def dec(im,x,z,s,y,w,m,**k): t.decal(im,pm(x,s*y,z),S(s),UP,w/1000,m=m,depth=k.pop('depth',.003),**k)
def brush(m,axis=0,amt=.10):      # machined grain running along one axis
    sq=[1,1,1]; sq[axis]=.02; v=t.noise(420,2,91,sq=tuple(sq)); t.C*=(1+(v-.5)*2*amt*m)[:,None]; t.R+=(v-.5)*.22*m
lit=M('arc','arc_soft','led_strip','screen','lens_.*')
if setn=='barrel':
    # electric arc between the rails: branching filaments in a violet haze
    ar=Pt('rail_arc'); w=t.warp(26,.03,3,4); z_=(Z-300)/8.5; v=np.zeros(t.n,f32)
    for i,(f,a_) in enumerate(((9,.75),(16,.6),(30,.45))):
        c=(_fbm(np.stack([X/1000*1.7,X*0,X*0],1).astype(f32),f,1,1,4,11+i,.6)-.5)*3.4*a_; v=np.maximum(v,np.exp(-np.abs(z_-c)/(.075+.05*i))*(1-.22*i))
    n=w.noise(40,4,5); t.lay(ar,HOT*.4,.15); t.Em+=ar[:,None]*(VIO*.10+HOT*(.05+.20*n)[:,None]+np.array([.75,.88,1.],f32)*v[:,None]); 
    brush(Pt('rail_(top|bot)')*1.,0,.16); brush(Pt('coils')*1.,2,.08)
    # erosion: scorched, pitted lips where the slug passes, stronger near the muzzle
    face=Pt('rail_(top|bot|lin)')*(1-ss(6,16,np.abs(Z-300)-9)); er=ss(.42,.70,t.noise(40,5,12,sq=(.3,1,1))+.25*ss(400,1000,X)); t.lay(face*er*.7,(.05,.045,.05),.55,name='rail_erosion'); t.H-=face*ss(.6,.72,t.noise(160,3,13))*1.6e-4
    rl=Pt('rail_(top|bot)|muz_block|muz_fins'); d=(X-820)/200+(t.noise(12,3,6)-.5)*.7
    for a_,b_,c in((-.1,.3,(.40,.27,.13)),(.2,.55,(.28,.14,.24)),(.45,.85,(.11,.16,.40)),(.8,1.3,(.22,.22,.24))): t.lay(ss(a_-.15,a_,d)*(1-ss(b_-.1,b_+.1,d))*rl*.42,c,.30,name='heat_tint')
    t.lay(Pt('muz_(block|fins)|rail_(top|bot)')*ss(955,1006,X)*(.35+.65*t.noise(40,3,27))*.85,(.012,.011,.012),.92,0,name='soot')
    # copper windings: enamel in dark red-brown with bare worn edges
    co=Pt('coils'); t.lay(co*ss(.35,.55,t.noise(22,3,14)+.12)*(1-t.edge)*.55,(.30,.085,.035),.30,.35)
    for s in(-1,1):
        st=Pt('strips')*(t.N[:,1]*s>.6); up=Z>300; a=Art(820,8,16); q=lambda x:fxy(s,x,525,820)
        for i in range(9): a.text(q(170+i*92),4,f'S{i+1}',4.6,W); 
        for i in range(41): a.line([(q(125+i*20),0),(q(125+i*20),1.4 if i%5 else 2.8)],W,.4)
        dec(a.im,525,263,s,41.2,820,st&~up,rough=.5,wear=.2,cosmin=.6)
        for i in range(5):
            f=Pt('frames_a')*(t.N[:,1]*s>.6); x=170+i*184; a=Art(22,24,40); a.text(11,6,'ABCDE'[i],10,W,STEN); a.rect(3,13,16,1.2,'#ff7a28'); a.text(11,18.5,f'{(i+1)*8} kA',5,W,MED); dec(a.im,x,300+24.5 if 0 else 281.5,s,36,18,f,rough=.5,wear=.2)
        for i in range(4):
            f=Pt('frames_b')*(t.N[:,1]*s>.6); a=Art(22,24,40); a.warn(11,12,9.5,kind='bolt'); dec(a.im,262+i*184,282.0,s,36,17,f,rough=.45,wear=.2)
        a=Art(40,16,40); a.text(20,5,'HRG-12',8,W,STEN); a.text(20,12,'KEEP CLEAR',4.6,'#ff7a28'); dec(a.im,949,336,s,40,0 or 34,Pt('muz_block'),rough=.5,wear=.15) if 0 else None
    sp=Pt('spine')*(t.N[:,2]>.6); a=Art(24,840,14); 
    for i in range(7): a.im.alpha_composite(Image.new('RGBA',(1,1)),(0,0))
    a=Art(840,24,16); [a.text(24+92*i+23+0,12,s,8.5,W,STEN) for i,s in enumerate(('HRG-12','HV','NO STEP','168','NO STEP','HV','DANGER','40 kA'))]; t.decal(a.im,pm(480+0,0,362),TOP,(0,1,0),.840,m=sp,rough=.5,wear=.22,depth=.004,cosmin=.6)
    mk=Pt('muz_accent'); t.lay(mk*((((Y+Z)/11)%2)<1),(.012,.013,.014),.5,name='decals')
    glow(t,M('led_strip'),np.array([.45,.70,1.],f32),.95,.2)
    ho=Pt('hose_c'); t.lay(ho*(((X+Z*.4)%46)<6),(.02,.02,.02),.5)
    # blue spill inside the frames
    dd=np.hypot(Y,Z-300); inn=(t.N[:,1]*Y+t.N[:,2]*(Z-300))<0; t.Em+=(np.array([.22,.42,1.],f32)*(Pt('rail_(top|bot|lin.*|insul)|frames|coil_cores|coils|muz_block')*np.exp(-np.maximum(dd-9,0)/13)*np.where(inn,.55,.05)*(X>60)*(X<985))[:,None])*(t.C*.7+.25)
    t.H+=Pt('foregrip$')*(1-ss(.1,.5,t.cells(420,6)[0]))*2.4e-4
else:
    brush(Pt('rec_core|stock_tubes|butt_plate|mag_well')*1.,0,.10)
    for s in(-1,1):
        r=Pt('rec_[lr]')*(t.N[:,1]*s>.6); a=Art(380,150,18); q=lambda x,z:(fxy(s,x,-70,380),376-z); L=lambda p,lw=.9:a.line([q(*v) for v in p],'#fff',lw)
        L([(-250,340),(-216,340),(-200,352),(-150,352),(-138,340),(-138,372)]); L([(-138,254),(-138,232)]); L([(-138,254),(64,254),(72,262),(72,330),(64,340),(-138,340)]); L([(72,300),(110,300)]); L([(20,340),(28,348),(100,348)]); L([(72,262),(86,250),(86,232)])
        if s>0: L([(-250,254),(-138,254)]); [a.circ(*q(x,z),1.5,'#fff') for x,z in((-238,262),(-150,330),(92,310),(92,290))]
        [a.rect(q(92,276)[0]-6,q(92,276)[1]+i*5,12,2.2,'#fff',r=1) for i in range(4)]
        engrave(t,a.im,pm(-70,s*52,301),S(s),UP,.380,.150,m=r,cut=5.5e-4,depth=.004)
        a=Art(170,16,40); a.text(2,8,'HRG-12',15,W,STEN,'lm'); a.rect(78,2,1.6,12,'#ff7a28'); a.text(84,5,BRAND+' ARMS',6,W,BOLD,'lm'); a.text(84,11.8,'ELECTROMAGNETIC RIFLE',4.6,W,MED,'lm'); a.im.alpha_composite(Image.new('RGBA',(1,1)),(0,0)); dec(a.im,-20 if s<0 else -36,355.5,s,52,150,r,rough=.55,wear=.24)
        pl=Pt('plate_[lr]')*(t.N[:,1]*s>.6); a=Art(146,14,40); a.text(4,7,'CAPACITOR BANK  6 x 4.2 kJ',7,W,BOLD,'lm') if s<0 else a.text(6,7,'SN 168-00931',7,W,MONO,'lm'); a.warn(136,7.4,6.4,kind='bolt') if s<0 else barcode(a,62,2,42,10,8,W); dec(a.im,-40,247,s,54,146,pl,rough=.5,wear=.15)
        if s>0: dec(warnlabel(60,26,'HIGH VOLTAGE',['12 kV after shutdown','Discharge before','opening this bay'],bar='#d9b01a',ppm=40),24,240.4,s,52,24,r,rough=.34,height=6e-5,wear=.2) if 0 else dec(warnlabel(60,26,'HIGH VOLTAGE',['12 kV after shutdown','Discharge before','opening this bay'],bar='#d9b01a',ppm=40),-180,343,s,52,42,r,rough=.34,height=6e-5,wear=.2)
        # stock: unit stripes and number
        st=Pt('stock_top')*(t.N[:,1]*s>.6); a=Art(230,50,24); q=lambda x,z:(fxy(s,x,-363,230),342-z); a.text(*q(-330,317),'12',30,W,STEN); a.text(*q(-392,322),'LONGBOW',12,W); a.text(*q(-392,310),'2ND BREACH CO.',6.6,W,MED); [a.poly([(q(-440 if s>0 else -446,0)[0]+i*7,34),(q(-440 if s>0 else -446,0)[0]+i*7+4,34),(q(-440 if s>0 else -446,0)[0]+i*7+10,14),(q(-440 if s>0 else -446,0)[0]+i*7+6,14)],'#ff7a28') for i in range(3)]; dec(a.im,-363,317,s,22,230,st,rough=.55,wear=.28)
        a=Art(230,50,16); q2=q; a.line([q(-248,304),q(-284,304),q(-292,312),q(-292,342)],'#fff',.9); a.line([q(-430,342),q(-430,300)],'#fff',.9); engrave(t,a.im,pm(-363,s*22,317),S(s),UP,.230,.050,m=st,cut=5e-4,depth=.003)
        a=Art(140,8,30); a.text(70,4,'TUNGSTEN  12 x 45  -  6 ROUNDS',5.4,W); dec(a.im,2,389.6,s,21,96,Pt('mag_body'),rough=.5,wear=.15); a=Art(140,10,30); a.text(70,4,'LIFT TO EJECT',5,W,MED); dec(a.im,3,434.8,s,23,130,Pt('mag_lid'),rough=.5,wear=.15)
        # capacitor sleeves
        cn=Pt('cap_cans')*(t.N[:,1]*s>.35)
        for i in range(6): a=Art(20,44,40); a.rect(0,3,20,1,W); a.text(10,13,'4.2',7,W); a.text(10,20,'kJ',5,W,MED); a.text(10,30,f'C{i+1}',8,'#9fd0ff',MONO); a.rect(0,36,20,1,W); t.decal(a.im,pm(-116+i*28.6,s*42,294),S(s),UP,.0200,m=cn,rough=.4,depth=.012,cosmin=.3)
        a=Art(70,20,30); a.text(35,10,'S M 6  /  8x56',7,W); dec(a.im,-122,422 if s>0 else 422,s,30 if s>0 else 54,56,Pt('sc_range') if s<0 else Pt('sc_none|sc_range'),rough=.45) if s<0 else None
        g=Pt('grip_panels')*(t.N[:,1]*s>.6); u=(X+168)-(Z-150)*.27; in_=ss(15,13.6,np.abs(u))*ss(110,112.5,Z)*ss(192,189.5,Z); A_,B_=(u*.8+Z*.6)/3.4,(-u*.8+Z*.6)/3.4; dia=np.minimum(np.abs(A_%1-.5),np.abs(B_%1-.5)); t.H-=g*in_*(1-ss(0,.24,dia))*7e-4; t.lay(g*in_*ss(.25,.42,dia)*.5,(.035,.036,.036),.55)
    # screen: charge curve, rail temperature, target range
    C_='#7fb6ff'; a=scr(74,46,50,'#02050c'); a.rect(0,0,74,5.4,'#0b1d3a'); a.text(2,2.8,'HRG-12  FIRE CONTROL',3,C_,BOLD,'lm'); a.text(72,2.8,'ARMED',3.2,'#ff6a4a',BOLD,'rm'); a.text(2,13.6,'94',12,'#eaf3ff',MONO,'lm'); a.text(17.5,16.4,'%',4.6,C_,MONO,'lm'); a.text(2,21.6,'BANK CHARGE',2.6,'#7f9cc0',MED,'lm'); [a.rect(2+i*3.4,24.4,2.6,3.6,C_ if i<6 else '#12233c') for i in range(7)]
    box(a,28,7.5,44,20.5,'',C_); u=np.linspace(0,1,60); a.poly([(29,27)]+[(29+42*q_,27-17*(1-math.exp(-q_*3.6))) for q_ in u]+[(71,27)],'#0c2550'); a.line([(29+42*q_,27-17*(1-math.exp(-q_*3.6))) for q_ in u],'#eaf3ff',.5); a.line([(29,11),(71,11)],'#ff8a3a',.3); a.text(70,24.6,'12.4 kV',3.2,'#eaf3ff',MONO,'rm')
    table(a,2,32.4,33,[('RAIL','418 K','#ff9a4a'),('VEL','2.9 km/s',C_),('SLUG','6 / 6',GR)],3,C_,1.5); table(a,39,32.4,33,[('RNG','1 184 m',C_),('WIND','3.2 L',C_),('COIL','8 / 8',GR)],3,C_,1.5); t.decal(a.im,pm(-190,-63,306),S(-1),UP,.0745,.0465,m=Pt('scr_face'),depth=.004)
    a=Art(74,5,40); a.text(37,2.5,BRAND+'  FC-12',3.2,W); dec(a.im,-190,279.6,-1,66,70,Pt('scr_box'),rough=.45,cosmin=.6)
    a=Art(100,8,40); [a.text(10+i*16,4,q_,3.6,W) for i,q_ in enumerate(('RNG','TMP','LOG','ZERO','SET'))]; dec(a.im,-180,260.6,-1,52,100,Pt('rec_l'),rough=.5)
    a=Art(90,8,40); a.text(9,4,'BANK',4.4,W); a.text(35,4,'COIL',4.4,W); a.text(61,4,'FIRE',4.4,'#ff6a4a'); dec(a.im,-180,238.4,-1,52,90,Pt('rec_l'),rough=.5)
    glow(t,M('arc_soft'),np.array([.35,.62,1.],f32),.95,.2); sp=np.exp(-np.abs(Z-313)/9); t.Em+=np.array([.25,.5,1.],f32)*(Pt('cap_(cans|tops|bars|nuts)|bay_frame|rec_core')*sp*.13)[:,None]
    lg=M('lens_glass'); t.lay(lg,(.02,.015,.07),.04); t.lay(lg*ss(.4,.7,t.noise(8,3,6)),(.05,.04,.17),.05); glow(t,M('lens_red'),hexc('#ff2418'),.7,.1)
    a=Art(360,14,6); [a.line([(i*6,0),(i*6,8 if i%5 else 13)],'#fff',1.1) for i in range(60)]; an=np.degrees(np.arctan2(Y,X+168)); tur=Pt('sc_turret$'); t.lay(tur*(Z<440)*((an%12)<2.2)*(np.abs(t.N[:,2])<.5),hexc(W),.5); t.H-=tur*(Z>442)*(np.abs(t.N[:,2])<.5)*((an%9)<3.5)*5e-4
    t.H+=Pt('cheek')*(1-ss(.1,.5,t.cells(380,6)[0]))*2.6e-4; k=M('key'); t.lay(k*(Z>0)*(np.abs(Z-268)<.8)*(t.N[:,1]<-.6),hexc(W),.5)
print('base+decals %.1f'%(time.time()-t0),flush=True)
bias=Pt('grip|foregrip|arm_|mag_handle|mag_lid|cheek|bipod_collar')*.05+(ss(900,1000,X)*.08 if setn=='barrel' else 0)
wear(t,.60,rust=.14,primer=(.33,.32,.30),bias=bias,sc=.42,flat=.05,streak=.06)
po=M('polymer'); t.lay(po*t.edge*(.15+.5*t.noise(60,4,20)),(.11,.115,.12),.42,name='edge_polish'); t.lay(po*t.scratches(380,4,5,.81)*.5,(.13,.135,.14),.6,add_h=-1.6e-5,name='scratches')
gm=M('gunmetal','steel_dark'); t.lay(gm*ss(.50,.85,t.edge*(.5+.8*t.noise(38,4,65)))*.85,(.46,.45,.44),.27,1,name='edge_polish')
handgrease(t,[(pm(-168,0,150),.07),(pm(-190,-55,262),.05),(pm(2,0,440),.06),(pm(-370,0,350),.06),(pm(222,0,170),.06)],1-lit,.42)
if setn=='barrel': t.oil([((.672,s*.030,.205),.02,.03) for s in(-1,1)],1,.5)
dirt(t,lit*.95,.85,.34,dcol=(.36,.33,.28),sm=.09); low=1-ss(5,60,Z+(t.noise(40,4,83)-.5)*50); t.lay(low*(1-lit)*.55*ss(.3,.6,t.noise(70,4,84)),(.30,.25,.18),.93,name='mud')
screen(t,M('screen'),.12)
finish(t,out,'Railgun_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
