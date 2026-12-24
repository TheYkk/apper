import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *; from texkit import _fbm
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=93); t.rescale(1.3); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
W='#e4e1d5'; INK='#1b1f22'; CYL=hexc('#39c8ec'); c_,s_=math.cos(math.radians(21.9)),math.sin(math.radians(21.9))
def rz(v,a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return np.array([v[0]*c-v[1]*s,v[0]*s+v[1]*c,v[2]])
Kp=lambda x,y,z,a:rz((x,-.512+y*c_-z*s_,.965+y*s_+z*c_),a); Kn=lambda a:rz((0,-s_,c_),a); Ku=lambda a:rz((0,c_,s_),a)
def globe_lines(q,R):
    "graticule, coast lines and land mask of the projected planet"
    lat=np.degrees(np.arcsin(np.clip(q[:,2]/R,-1,1))); lon=np.degrees(np.arctan2(q[:,1],q[:,0])); sv=getattr(t,'Q',t.P); t.Q=(q/R).astype(f32); h=t.noise(1.9,6,5,.55); d=t.noise(16,3,6); city=t.noise(34,2,7); t.Q=sv
    g=np.maximum(ss(.55,.15,np.abs((lat+7.5)%15-7.5)),ss(.55,.15,np.abs((lon+7.5)%15-7.5)*np.cos(np.radians(lat)))); land=ss(.515,.525,h); coast=np.exp(-((h-.52)/.0045)**2); iso=np.exp(-(((h*28)%1-.5)/.10)**2)*(h>.53); return lat,lon,g,land,coast,iso,ss(.70,.76,city)*(h>.54),d
if setn=='holo':
    t.C[:]=0; a=np.zeros(t.n,f32); O=hexc('#ff8a2b'); 
    def add(m,c,al):
        global a
        m=np.asarray(m,f32); t.C+=(np.asarray(c,f32)-t.C)*np.clip(m,0,1)[:,None]; a=np.maximum(a*(1-np.clip(m,0,1)),np.clip(m,0,1)*al)
    G_=Pt('h1_globe'); lat,lon,g,land,coast,iso,city,d=globe_lines(t.P-np.array([0,0,1.42],f32),.2)
    add(G_,CYL*.20,.08); add(G_*land*(.6+.6*d),CYL*.50,.24); add(G_*g*.8,CYL*.65,.28); add(G_*iso*.7,CYL,.5); add(G_*coast,np.array([.55,.95,1.],f32),.95); add(G_*city,O*1.1,.95)
    p=(t.P-np.array([0,0,1.42],f32))/.2
    for v,r in(((-.52,-.78,.34),.16),((.35,-.86,-.36),.11)):      # target rings on the surface
        v=np.array(v,f32); v/=np.linalg.norm(v); e=np.linalg.norm(p-v,axis=1); add(G_*(ss(.012,.004,np.abs(e-r))+ss(.010,.003,np.abs(e-r*.62))+(e<.018)),O,1.)
    v1=np.array((-.52,-.78,.34),f32); v2=np.array((.35,-.86,-.36),f32); v1/=np.linalg.norm(v1); v2/=np.linalg.norm(v2); nn=np.cross(v1,v2); nn/=np.linalg.norm(nn); arc=ss(.012,.005,np.abs(p@nn))*((p@v1)>(v1@v2))*((p@v2)>(v1@v2))*((lon%3)<2); add(G_*arc,O,1.)
    cr=Pt('h1_core'); q=t.P-np.array([0,0,1.42],f32); add(cr,CYL*.35,.16); add(cr*ss(.0012,.0005,np.abs((q[:,2]+.06)%.010-.005)),np.array([.7,.95,1.],f32)*.8,.5); add(cr*ss(.10,.04,np.abs((np.degrees(np.arctan2(q[:,1],q[:,0]))/20)%1-.5)),CYL*.7,.4)
    for nm,ro,ri,c in(('h2',.300,.276,CYL),('h3',.372,.340,CYL)):
        m=Pt(nm+'_'); q=t.P-np.array([0,0,1.42],f32); r=np.linalg.norm(q,axis=1); u=(r-ri)/(ro-ri); an=np.degrees(np.arctan2(q[:,1],q[:,0]))%360
        add(m,c*.35,.14); add(m*(ss(.10,.04,u)+ss(.90,.96,u)),c,.9); add(m*((an%(2 if nm=='h3' else 3))<.35)*(u>.55),c,.8); add(m*((an%30)<.8)*(u>.2),np.array([.7,1.,1.],f32),1.); add(m*(np.abs(an-(222 if nm=='h3' else 40))<26)*(np.abs(u-.32)<.16),O,.9)
        for k in range(12):
            th=math.radians(k*30+5.5); 
            i=int(np.argmin(np.abs(np.angle(np.exp(1j*(np.radians(an)-th))))+10*(~m)+(t.N[:,2]<.5)*10+np.abs(u-.5)*.01)); cc=t.P[i]; n_=t.N[i]; rad=q[i]/r[i]
            ar=Art(16,8,30); ar.text(8,4,f'{k*30:03d}',6,'#fff',MONO); 
            for sg in(1,): am=amask(t,ar.im,cc-0*rad,n_*sg,rad,.030 if nm=='h3' else .022,m=m,depth=.004,cosmin=.3); add(am,np.array([.75,1.,1.],f32),1.)
    sh=Pt('h4_'); add(sh,CYL*.5,.30); add(sh*np.clip(t.edge*1.6,0,1),np.array([.75,1.,1.],f32),1.); add(sh*(((X-Y)*1000%7)<.9),CYL,.8)
    mo=Pt('h5_'); q=t.P-np.array([.268,-.135,1.56],f32); sv=t.Q; t.Q=q/.03; h=t.noise(2.6,4,4); t.Q=sv; add(mo,CYL*.4,.18); add(mo*(np.exp(-(((h*9)%1-.5)/.12)**2)),CYL,.75); add(mo*(np.abs(q[:,2])<.0012),O,1.)
    b=Pt('h7_'); u=(Z-.99)/.25; an=np.degrees(np.arctan2(Y,X)); ray=.35+.65*ss(.42,.62,_fbm(np.stack([np.cos(np.radians(an))*4,np.sin(np.radians(an))*4,X*0],1).astype(f32),3.,3.,1.,3,9,.6)); add(b,CYL*.80,np.clip(1-u,0,1)**1.3*.36*ray); add(b*(np.abs((u*9)%1-.5)<.02),CYL,np.clip(1-u,0,1)*.42)
    # floating data panels: art with transparent ground, front side only
    def panel(part,c,ang,w,h,draw):
        ar=Art(w*1000,h*1000,9); draw(ar); n_=rz((0,-1,0),ang); m=Pt(part)&((t.N@n_.astype(f32))>.6); H0=t.C.copy(); t.decal(ar.im,c,n_,UP,w,h,m=m,depth=.01); H=t.H; t.H=np.zeros(t.n,f32); t.decal(ar.im,c,n_,UP,w,h,m=m,depth=.01,emboss=1.); al=t.H; t.H=H; global a; a=np.where(m,np.maximum(al,.0),a); ed=Pt(part)&~m; a[ed]=0
    IC='#8fe9ff'; C2='#39c8ec'; TR=(20,90,110,70)
    def pl(ar):
        ar.rect(0,0,200,260,TR); box(ar,2,2,196,256,'KEPLER-9 C   SURVEY',C2,8); table(ar,10,30,180,[('MASS','1.27 E'),('GRAVITY','9.94 m/s2'),('SURFACE','271 K'),('PRESSURE','0.82 bar','#ffb060'),('O2','17.4 %'),('DAY','31.6 h')],10,IC); bars(ar,10,128,180,54,14,5,C2); ar.text(10,194,'SPECTRUM',7,C2,BOLD,'lm'); wave(ar,10,200,180,44,8,IC,1.)
    def pr(ar):
        ar.rect(0,0,200,260,TR); box(ar,2,2,196,256,'LANDING  ZONE  04',C2,8); radar(ar,100,92,66,6,C2); log(ar,10,176,[('SHIP    HLV-07','#8fe9ff'),('ORBIT   418 km','#8fe9ff'),('WINDOW  00:14:27','#ffb060'),('WEATHER clear','#7dffb0'),('BEACON  locked','#7dffb0')],9.5,1.6)
    def ti(ar): ar.rect(0,0,360,56,TR); rim(ar,3,3,354,50,lw=1.2,c=12); ar.text(180,24,'KEPLER-9 C',26,'#c8f6ff',BOLD); ar.text(180,45,'APPROACH PLAN  -  LIVE FEED',9,'#ffb060',BOLD)
    panel('h6_panel_l',(-.4,.06,1.56),-40,.2,.26,pl); panel('h6_panel_r',(.4,.06,1.56),40,.2,.26,pr); panel('h6_title',(0,.02,1.76),0,.36,.056,ti)
    pn=Pt('h6_'); a=np.where(pn,np.clip(a*1.05,0,1),a); sl=.86+.14*(((Z*1000)%3)<1.6); t.Em=np.clip(t.C*1.25,0,1)*sl[:,None]*np.where(Pt('h[45]_')|pn,.9,1.)[:,None]; t.C=t.C*.12; t.R[:]=.85; t.M[:]=0; t.H[:]=0
    a=np.clip(a*sl*(.93+.07*t.noise(30,2,5)),0,1); name='HoloDisplay_Holo'; t.layers['hologram_lines']=a; t.save(out,name,masks='--masks' in sys.argv); save_opacity(t,a,out,name); print('done holo'); sys.exit()
bases(t)
t.base(M('knob'),hexc('#202326'),.42); lit=M('screen.*','strip.*','lens_.*','ball_glow')
if setn in('table','projector'):
    b=M('btn_lit'); cols=[hexc(c) for c in('#e8e4d2','#2fb8c9','#d8761a','#36b45c','#c9291c','#2fb8c9')]
    for a in(330,150):
        q=np.floor((((t.P-Kp(-.080,-.038,0,a).astype(f32))@rz((1,0,0),a).astype(f32))/.0245)+.5)+5*np.floor((((t.P-Kp(-.080,-.038,0,a).astype(f32))@Ku(a).astype(f32))/.0245)+.5); near=np.linalg.norm(t.P-Kp(0,0,0,a),axis=1)<.16; mk=b&near
        for k in range(20): c=cols[(k*7+3)%6]; m=mk&(np.abs(q-k)<.3); on=(k*5)%7>1; t.lay(m,c*.55+.03,.32); t.Em+=c*(m*(.30 if on else .02)*np.clip(t.N@Kn(a),0,1))[:,None]
    pd=M('panel_dark','btn_lit','key','steel_dark','paint_light')
    def leg(a,draw,m=None): ar=Art(226,146,16); draw(ar,lambda x:113+x*1000,lambda y:73-y*1000); t.decal(ar.im,Kp(0,0,.004,a),Kn(a),Ku(a),.226,.146,m=Pt('t_pan$') if m is None else m,rough=.42,depth=.0035,wear=.10)
    def frame(ar,s): ar.rect(5,5,216,136,None,'#59636a',.5,4); ar.text(12,11,s,6,W,BOLD,'lm')
    def d_keys(ar,x,y): frame(ar,'LAYER SELECT'); ar.text(180,45,'MODE',6,W); [ar.text(158,58+i*11,q,6,'#9fb6bd',MED,'lm') for i,q in enumerate(('1-5  ORBIT','6-10 SURFACE','11-15 FLEET','16-20 CREW'))]; ar.rect(152,38,64,64,None,'#59636a',.4,3); ar.poly([(152,120),(216,120),(216,126),(152,126)],'#cf4d0c')
    def d_knob(ar,x,y):
        frame(ar,'BEAM SHAPE')
        for i in range(4):
            X_=x(-.072+i*.048); Y_=y(.030)
            for k in range(11): an=math.radians(-135+k*27); ar.line([(X_+18.5*math.sin(an),Y_-18.5*math.cos(an)),(X_+(21 if k%5 else 22.5)*math.sin(an),Y_-(21 if k%5 else 22.5)*math.cos(an))],W if k<9 else OR,.6)
            ar.text(X_,Y_+25,('FOCUS','SPREAD','HUE','GAIN')[i],5,W)
        for i in range(6): ar.text(x(-.080+i*.032),y(-.052),('G1','G2','G3','G4','SYNC','AUX')[i],5,W); ar.text(x(-.080+i*.032)+9,y(-.034),'I',4.4,W)
        ar.line([(12,84),(214,84)],'#59636a',.4)
    def d_sl(ar,x,y):
        frame(ar,'PROJECTOR LEVELS')
        for i in range(4):
            for k in range(11): ar.line([(x(-.08+i*.03)+6,y(-.042)-k*9.2),(x(-.08+i*.03)+(11 if k%5==0 else 8.5),y(-.042)-k*9.2)],W,.45)
            ar.text(x(-.08+i*.03),y(-.053),('R','G','B','W')[i],6,W)
        ar.text(x(.070),y(-.040),'ROTATE  VIEW',5.4,W); ar.circ(x(.07),y(.004),34,None,'#59636a',.5)
    def d_es(ar,x,y): frame(ar,'POWER'); [ar.text(x(-.080+i*.027),y(-.053),q,5,W) for i,q in enumerate(('MAIN','FAN','LAMP','LINK'))]; ar.text(x(.058),y(-.044),'CUT PROJECTOR',5.4,'#ff6a50')
    for a in(330,150): leg(a,d_keys)
    for a in(30,210): leg(a,d_knob)
    for a in(60,240): leg(a,d_sl)
    for a in(120,300):
        leg(a,d_es); e=Art(68,68,16,'#e0a80c'); e.d.arc([3*16,3*16,65*16,65*16],0,360,fill=INK,width=22); e.text(34,7,'STOP',6.4,INK); e.text(34,61,'STOP',6.4,INK); t.decal(e.im,Kp(.058,.006,.011,a),Kn(a),Ku(a),.068,m=Pt('t_estop_b'),rough=.42,depth=.004)
        e=Art(46,46,18); e.text(23,23,'STOP',12,'#f3efe4'); t.decal(e.im,Kp(.058,.006,.038,a),Kn(a),Ku(a),.046,m=Pt('t_estop$'),rough=.36,depth=.005,wear=.15)
        e=scr(94,40,16); e.text(4,8,'LAMP POWER',6,CY,BOLD,'lm'); e.text(90,9,'2.41 kW',8,'#e8ffff',MONO,'rm'); [e.rect(4+i*4.35,17,3.2,10,(GR if i<13 else OR if i<16 else '#0c2a30')) for i in range(20)]; e.text(4,34,'0',5,CY,MONO,'lm'); e.text(90,34,'4 kW',5,CY,MONO,'rm'); t.decal(e.im,Kp(-.04,.030,.008,a),Kn(a),Ku(a),.094,.040,m=Pt('t_meter_f'),depth=.004)
    # knob pointers are separate raised bars
    t.lay(Pt('t_knobs')*(((t.P*np.array([0,0,1],f32)).sum(1)>0)&(t.pid>0))*0,(1,1,1))
    # four displays
    def head(a,s,r='LIVE'): a.rect(0,0,209,13,'#0a2a31'); a.text(4,6.8,s,7,CY,BOLD,'lm'); a.text(205,6.8,r,6.6,GR,MONO,'rm')
    a=scr(209,129,14); head(a,'ASTROGATION   KEPLER-9 C'); cx,cy=74,72; a.circ(cx,cy,22,'#0d3a55','#3fa9c9',.7)
    for i in range(-2,3): a.d.arc([(cx-22)*14,(cy+i*8-4)*14,(cx+22)*14,(cy+i*8+4)*14],0,180,fill='#2a7f96',width=4) if abs(i)<2 else None
    for i,(rx,ry,ro) in enumerate(((38,14,14),(56,26,-10),(66,40,6))):
        th=np.linspace(0,6.283,160); co,si=math.cos(math.radians(ro)),math.sin(math.radians(ro)); p=[(cx+rx*math.cos(q)*co-ry*math.sin(q)*si,cy+rx*math.cos(q)*si+ry*math.sin(q)*co) for q in th]; a.line(p,OR if i==1 else '#2a8a98',1. if i==1 else .5); k=(47*i+20)%160; a.circ(*p[k],2,GR if i==1 else CY); a.text(p[k][0]+4,p[k][1]-4,('MOON','HLV-07','RELAY')[i],5,GR if i==1 else CY,MONO,'lm')
    box(a,146,17,60,54,'VECTOR',s=4.6); table(a,149,29,54,[('ALT','418 km'),('VEL','7.81 km/s'),('INCL','51.6'),('DV','1204 m/s',OR),('T','00:14:27',OR)],5.4); box(a,146,75,60,50,'SIGNAL',s=4.6); wave(a,149,86,54,16,3,CY,.7,fill=True); wave(a,149,105,54,16,8,OR,.7,fill=True); S0=a
    a=scr(209,129,14); head(a,'FLEET STATUS','6 SHIPS'); ship(a,18,52,110); table(a,140,24,64,[('ARGO','DOCKED',GR),('KESTREL','ORBIT',CY),('LONGBOW','BURN',OR),('ODA','ORBIT',CY),('TERN','FAULT',RE),('WREN','DOCKED',GR)],6.4); box(a,4,92,201,34,'FUEL',s=4.6); bars(a,8,101,193,23,16,4); S1=a
    a=scr(209,129,14); head(a,'PROJECTOR HEALTH','OK'); box(a,4,17,98,108,'EMITTERS',s=4.6)
    for i in range(8): an=i*math.pi/4; c=OR if i==5 else GR; a.circ(53+34*math.cos(an),76+34*math.sin(an),7,'#06222a',c,1.); a.text(53+34*math.cos(an),76+34*math.sin(an),str(i+1),6,c)
    a.circ(53,76,14,'#0d4650',CY,.8); a.text(53,76,'41C',6,'#e8ffff',MONO); box(a,107,17,98,50,'COIL CURRENT',s=4.6); wave(a,110,28,92,36,12,GR,.9,(1,4,9),True); box(a,107,71,98,54,'LOG',s=4.6); log(a,110,84,[('14:27 LINK  up',GR),('14:22 HEAD 6 drift',OR),('14:20 CAL   pass',GR),('14:02 USER  Oda',CY)],5.6,1.55); S2=a
    a=scr(209,129,14); head(a,'SURFACE SCAN','87 %'); r=np.random.default_rng(4); g=ndi.gaussian_filter(r.random((60,96)),4); g=(g-g.min())/(g.max()-g.min())
    for i in range(96):
        for j in range(60): v=int(g[j,i]*6)/6; a.rect(6+i*1.35,20+j*1.72,1.2,1.5,'#%02x%02x%02x'%(int(10+30*v+(180 if v>.82 else 0)),int(40+150*v*(1 if v<=.82 else .6)),int(60+150*v*(1 if v<=.82 else .2))))
    a.line([(70,20),(70,122)],OR,.4); a.line([(6,66),(134,66)],OR,.4); a.circ(70,66,9,None,OR,.8); table(a,142,28,62,[('LAT','-21.4'),('LON','118.0'),('ELEV','2 310 m'),('SLOPE','4.1',GR),('ROCK','LOW',GR),('ICE','12 %',OR)],6.4); a.rect(142,96,62,24,'#0d4650',CY,.6,3); a.text(173,108,'MARK SITE',8,'#e8ffff'); S3=a
    for nm,an,s in(('f',0,S0),('r',90,S1),('b',180,S2),('l',270,S3)): t.decal(s.im,Kp(0,0,.003,an),Kn(an),Ku(an),.209,.129,m=Pt('t_scr_'+nm),depth=.004)
    # rim: panel numbers, side wall texts, thin seams
    rm=Pt('t_rim')
    for i in range(12):
        a_=i*30; n_=rz((0,-1,0),a_); s=Art(280,50,12); s.text(140,26,(BRAND,'BAY 2','HV-HT 473','BAY 4',BRAND,'BAY 6','CREW 2','BAY 8','HV-HT 473','BAY 10',BRAND,'BAY 12')[i],17 if i%4==0 else 12,INK); s.poly([(14,10),(30,10),(24,40),(8,40)],'#cf4d0c'); s.poly([(250,10),(266,10),(272,40),(256,40)],'#cf4d0c'); t.decal(s.im,rz((0,-.601,.911),a_),n_,UP,.26,.046,m=rm,rough=.5,wear=.3,depth=.012,cosmin=.8)
        s=Art(280,190,8); s.line([(16,8),(264,8)],'#fff',1.2); s.line([(16,182),(264,182)],'#fff',1.2); engrave(t,s.im,Kp(0,0,0,a_),Kn(a_),Ku(a_),.28,.19,m=rm,cut=5e-4,depth=.006,cosmin=.9)
    r=np.hypot(X,Y); an=np.degrees(np.arctan2(Y,X)); dk=Pt('t_ring_dark')*(t.N[:,2]>.6); t.lay(dk*(((an%5)<.35)&(r<.352)|((an%15)<.5)&(r<.360)),hexc(W),.45,name='decals')
    for k in range(12): d=k*30; v=rz((0,-.374,1.007),d); s=Art(60,16,18); s.text(30,8,f'{d:03d}',11,W,BOLD); t.decal(s.im,v,TOP,rz((0,1,0),d),.050,m=Pt('t_ring_dark'),rough=.45,depth=.004,cosmin=.6)
    hz=Pt('w_ring_b$')*(np.abs(r-.189)<.004); t.lay(hz,hexc('#e0a80c'),.45,name='decals')
    # main lens: iris rings and prism streaks lit from below
    L=Pt('w_lens$'); u=r/.153; fres=.5+.5*np.sin(u*95); ray=.6+.4*np.sin(np.radians(an)*24); t.lay(L,(.01,.05,.07),.05); t.Em+=L[:,None]*(CYL*((.10+.42*fres*ray*(1-.4*u)))[:,None]+np.array([.7,.95,1.],f32)*(1-ss(.0,.30,u))[:,None]*.8); t.H+=L*fres*3e-4
    glow(t,M('lens_cyan'),np.array([.45,.90,1.],f32),.95,.08); glow(t,M('strip_cyan'),hexc(CY),.85,.3); glow(t,M('strip_white'),(1.,.86,.66),.9,.3); glow(t,M('ball_glow'),hexc('#1f9fb4'),.35,.12,ss(.3,.8,t.noise(60,3,9)))
    spill=np.exp(-np.maximum(r-.15,0)/.10)*(Z<1.0)*(Z>.90); t.Em+=CYL*(Pt('w_(floor|wall|coil|ring|coil_clip)')*spill*.10)[:,None]*(t.C*.7+.3)
    t.lay(Pt('a_head$')*(np.abs(t.N[:,2]+.6)<0),(1,0,0))
    for a_ in(30,150):
        for s in(-1,1): s_a=Art(120,40,14); s_a.text(60,14,'SCAN '+('A' if a_==30 else 'B'),14,INK); s_a.text(60,30,'DO NOT TOUCH LENS',6.4,INK,MED); t.decal(s_a.im,rz((.7285,s*.013,1.33),a_),rz((0,s,0),a_),UP,.036,m=Pt('a_arm'),rough=.5,wear=.15,depth=.006)
else:
    ft=Pt('p_foot$'); ap=np.max([X*math.cos(math.radians(k*30))+Y*math.sin(math.radians(k*30)) for k in range(12)],0); an=np.degrees(np.arctan2(Y,X))
    for i in range(12):
        a_=i*30; tn=TOP; u=rz((0,1,0),a_); s=Art(280,60,8); s.im.alpha_composite(hazard(280,14,14,ppm=8),(0,44*8)); 
        if i%3==0: s.text(140,22,('STAND CLEAR OF THE BEAM','DECK 2 / 473','SERVICE SIDE','DECK 2 / 473')[i//3],17,W)
        t.decal(s.im,rz((0,-.5445,.052),a_),tn,u,.290,.062,m=ft,rough=.5,wear=.38,depth=.006,cosmin=.6)
        n_=rz((0,-1,0),a_)
    for a_ in(0,60,120,180,240,300):
        n_=rz((0,-1,0),a_); s=Art(180,30,10); s.text(90,15,{0:BRAND,180:'POWER 270 V DC'}.get(a_,f'BAY {a_//60+1}'),16 if a_ else 20,INK); t.decal(s.im,rz((0,-.4035,.111),a_),n_,UP,.13,m=Pt('p_step2$'),rough=.5,wear=.25,depth=.01,cosmin=.8)
        s=Art(240,60,8); s.line([(8,8),(232,8)],'#fff',1.4); s.line([(8,52),(232,52)],'#fff',1.4); engrave(t,s.im,rz((0,-.45,.092),a_),TOP,rz((0,1,0),a_),.22,.055,m=Pt('p_step$'),cut=5e-4,cosmin=.6)
        s=Art(130,600,6); s.line([(4,60),(126,60)],'#fff',1.6); s.line([(4,540),(126,540)],'#fff',1.6); engrave(t,s.im,rz((0,-.246,.47),a_),n_,UP,.130,.66,m=Pt('p_core'),cut=6e-4,depth=.01)
    s=Art(200,300,12); s.text(100,28,'HV-HT 473',22,INK,STEN); s.text(100,150,'HOLO',30,INK); s.text(100,180,'TABLE',30,INK); s.rect(30,204,140,4,'#cf4d0c'); s.text(100,222,'PULL TO OPEN',10,INK,MED); t.decal(s.im,(0,-.272,.45),FRONT,UP,.2,.3,m=Pt('p_hatch$'),rough=.5,wear=.30,depth=.004); s=Art(200,300,8); rim(s,8,8,184,284,lw=1.4,c=12); engrave(t,s.im,(0,-.272,.45),FRONT,UP,.2,.3,m=Pt('p_hatch$'),cut=4e-4,depth=.004)
    t.decal(warnlabel(100,48,'CAUTION',['Bright projector','Do not look into','the main lens'],'!',bar='#d9b01a'),(-.030,-.272,.338),FRONT,UP,.105,m=Pt('p_hatch$'),rough=.35,height=1e-4,wear=.22,depth=.004)
    t.decal(plate(120,70,BRAND+' HOLO TABLE',[('MODEL','HV-HT 473'),('SERIAL','473-00206-C'),('SUPPLY','270 VDC 3 kW'),('MASS','184 kg')]),(0,.262,.50),BACK,UP,.150,m=Pt('p_back'),rough=.42,metal=.6,height=1e-4,depth=.004); s=Art(200,120,12); [s.text(100+x_,96,q,10,W) for x_,q in((-56,'NET'),(0,'PWR'),(56,'AUX'))]; s.warn(100,34,20,kind='bolt'); t.decal(s.im,(0,.262,.320),BACK,UP,.2,.12,m=Pt('p_back'),rough=.45,wear=.2,depth=.004)
    for a_ in(60,300): s=Art(200,20,14); s.text(100,10,'AIR INTAKE',12,INK); t.decal(s.im,rz((0,-.258,.592),a_),rz((0,-1,0),a_),UP,.13,m=Pt('p_vent_fr'),rough=.5,wear=.2,depth=.004)
    for a_ in(15,75,135,195,255,315):
        d=rz((1,0,0),a_)
        for s_i in(-1,1): n_=rz((0,s_i,0),a_); s=Art(60,40,16); s.text(30,20,f'R{a_//60+1}',22,INK,STEN); t.decal(s.im,np.array(d)*.42+n_*.022+np.array([0,0,.775]),n_,UP,.050,m=Pt('p_ribs'),rough=.5,wear=.25,depth=.006)
    glow(t,M('strip_cyan'),hexc(CY),.85,.3); q=Pt('p_cab_b'); t.lay(q*(((Y*1.)/.05)%1<.13),(.02,.02,.02),.5)
print('base+decals %.1f'%(time.time()-t0),flush=True)
low=1-ss(.02,.30,Z)
wear(t,.50 if setn!='pedestal' else .54,rust=.26,bias=(low*.09 if setn=='pedestal' else Pt('t_rail')*.08),streak=.30 if setn=='pedestal' else .04,flat=.08)
handgrease(t,[(Kp(0,-.05,0,a),.14) for a in(0,90,180,270,330,30)]+[((-.668*math.sin(q),-.668*math.cos(q),.88),.12) for q in(0,1.2,-1.1,2.6)]+[((0,-.28,.52),.08)],1-lit,.40)
if setn=='pedestal': t.oil([(rz((-.036,-.262,.25),a),.03,.10) for a in(120,240)],1,.6)
dirt(t,lit*.93,.80,.42 if setn!='pedestal' else .55,low=.14 if setn=='pedestal' else 0)
if setn=='table': screen(t,M('screen.*'),.12)
finish(t,out,'HoloDisplay_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
