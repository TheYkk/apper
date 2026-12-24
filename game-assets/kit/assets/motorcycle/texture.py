import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vehlib import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=23); t.rescale(.85); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
BR='WYVEREN'; GREEN=hexc('#16332a'); CREAM=(.66,.58,.42)
bases(t)
bp=M('body_paint'); t.paint(bp,GREEN,.20,var=.06,peel=1.2e-5); fade=ss(.3,1,t.up)*ss(.35,.7,t.noise(4,3,5)); t.lay(bp*fade*.25,(.030,.070,.052),.38,name='sun_fade')
t.paint(M('frame_paint'),(.016,.016,.017),.28,peel=3e-5); t.paint(M('spring_paint'),(.018,.018,.018),.30)
t.base(M('mesh_dark'),(.10,.10,.10),.5,.9); t.base(M('plate_white'),(.62,.61,.56),.35)
vinyl(t,M('leather_dark'),(.030,.013,.008))
cv=M('canvas','canvas_dark'); t.base(cv,(.105,.098,.058),.93,0,var=.22,hue=(.14,.12,.075)); a_=t.P; t.H+=cv*(np.sin(a_[:,0]*3600)*np.sin(np.arctan2(a_[:,2]-np.where(Y>0,.978,.758),a_[:,1]-np.where(Y>0,.630,-.640))*np.where(Y>0,260,160)))*1.2e-4; t.H+=cv*(t.noise(26,4,6,sq=(.5,1,1))-.5)*3e-3
low=1-ss(.04,.45,Z)
def disc_grain(m,c): r=np.hypot(Y-c[0],Z-c[1]); n=_f(r); t.lay(m*n*.7,(.42,.42,.43),.22,1); return r
def _f(r): return np.interp(r*2600,np.arange(2000),np.random.default_rng(4).random(2000)).astype(f32)
if setn=='body':
    tk=Pt('tank$')
    # cream flank panel with gold pin line, traditional tank scheme
    lo=np.abs(X)>.02; yy=(Y+.13)/.235; zc=.868+.030*np.clip(-(Y+.05)/.3,-.4,1.2); hh=.052*np.sqrt(np.clip(1-np.clip(yy,-1,1)**2,0,1))**.7*(1-.25*np.clip(yy,0,1)); d=(np.abs(Z-zc)-hh); d=np.where(np.abs(yy)>1,.02,d); f=tk&(np.abs(t.N[:,0])>.18)
    ed=.0011; t.lay(f*(1-ss(-ed,ed,d)),CREAM,.20,name='two_tone'); g=(1-ss(.0012,.0022,np.abs(d-.0042)))*f; t.lay(g,(.62,.40,.12),.25,.35,name='pinstripe')
    for s in(-1,1):
        a=Art(200,46); a.text(101,24,BR,40,'#7a1410'); a.text(100,23,BR,40,'#a81c14'); a.line([(14,43),(186,43)],'#a81c14',1.4); t.decal(a.im,(s*.14,-.238,.902),(s,0,0),(0,0,1),.128,m=f,depth=.06,rough=.22,height=8e-5,wear=.28)
        a=Art(80,60); a.text(40,22,'650',34,'#d8c9a0'); a.text(40,46,'TWIN',16,'#d8c9a0'); a.rect(6,53,68,1.6,'#d8c9a0'); t.decal(a.im,(s*.118,.305,.632),(s,0,0),(0,0,1),.082,m=Pt('side_cover'),rough=.25,height=6e-5,wear=.33)
    a=Art(60,40,bg='#f0ede2'); a.rect(0,0,60,40,outline='#111',lw=.6); a.text(30,7,'TYRE PRESSURE COLD',5,'#111'); [a.text(30,15+i*7,s_,4.6,'#111','BarlowCondensed-Medium') for i,s_ in enumerate(('Front 1.9 bar   Rear 2.1 bar','Unleaded 95 RON min','Oil SAE 20W-50  2.8 L'))]; t.decal(a.im,(-.118,.305,.582),(-1,0,0),(0,0,1),.040,m=Pt('side_cover_l'),rough=.3,height=8e-5,wear=.25)
    # number plate
    a=Art(200,130,10); a.rect(3,3,194,124,outline='#111',lw=2,r=6); a.text(100,42,'WV 65',52,'#151515'); a.text(100,96,'0418',52,'#151515'); n=np.array([0,math.cos(math.radians(14)),math.sin(math.radians(14))*1.]); 
    t.decal(a.im,(0,.988,.640),(0,1,0),(0,0,1),.198,m=Pt('plate$'),depth=.04,rough=.35,height=6e-4,wear=.24)
    # gauges, faces tilted 38 deg toward the rider
    for nm,A,x in(('gauge_face_l',dial(180,20,'km/h',160,bg='#111213',fg='#e9e6da'),-.05),('gauge_face_r',dial(9,1,'rpm x1000',7,bg='#111213',fg='#e9e6da'),.05)):
        m=Pt(nm); nn=t.N[m]; nn=nn[np.argmax(nn[:,2])]; c=np.median(t.P[m&(t.N@nn>.95)],0); c[0]=x; t.lay(m,(.008,.008,.009),.12); t.decal(A.im,tuple(c),tuple(nn),(0,-1,.0),.074,m=m,rough=.10,depth=.01)
    # seat: channels + double stitch
    v=Pt('seat$'); st=np.zeros(t.n,f32)
    for y0 in np.arange(.17,.60,.048): st=np.maximum(st,1-ss(0,.0032,np.abs(Y-y0+.10*X**2/.02*.1)))
    st*=v*ss(.80,.95,t.N[:,2]); t.H-=st*2.4e-3; t.lay(st*.6,(.020,.009,.005),.7,name='seat_seams')
    th=(np.sin(X*1100)>.05); sm=np.zeros(t.n,f32)
    for y0 in np.arange(.17,.60,.048): sm=np.maximum(sm,1-ss(.0008,.0017,np.abs(np.abs(Y-y0+.10*X**2/.02*.1)-.006)))
    t.lay(sm*th*v*ss(.80,.95,t.N[:,2]),(.45,.33,.17),.75,add_h=4e-4,name='stitching')
    # bag stitching along the flap edge
    b=Pt('bag_flap|bag$'); u=Y-.560; w=np.minimum.reduce([np.abs(np.abs(u)-.142),np.abs(Z-.586)]); q=(1-ss(.0008,.0017,w))*(np.sin((Y+Z)*1100)>0)*Pt('bag_flap')*(-t.N[:,0]>.7); t.lay(q,(.45,.33,.17),.75,add_h=4e-4,name='stitching')
    a=Art(70,40); a.text(35,14,BR,18); a.text(35,31,'MOTOR WORKS',8.5); t.decal(a.im,(-.279,.56,.655),(-1,0,0),(0,0,1),.085,m=Pt('bag_flap'),emboss=-8e-4,color=False,depth=.03); 
    lt=M('leather_brown','leather_dark'); t.lay(lt*ss(.45,.75,t.noise(7,5,50))*.5,(.045,.017,.008),.42,name='leather_patina'); t.lay(lt*t.edge*(.3+.7*t.noise(40,4,51))*.8,(.24,.125,.062),.62,name='leather_edge'); sc=t.scratches(200,52,5,.80); t.lay(sc*lt*.5,(.21,.11,.055),.7,add_h=-6e-5,name='scratches')
    cr=t.warp(60,.01,2,53); k=(1-ss(0,.09,np.abs(cr.noise(60,3,54)-.5)))*ss(.48,.62,t.noise(9,3,55))*lt; t.H-=k*3e-4; t.lay(k*.6,(.016,.007,.004),.8,name='leather_cracks')
elif setn=='engine':
    for s in(1,-1):
        a=Art(90,40); a.text(45,20,BR,24); ang=math.radians(25)*s; c=(0,-.01+s*.329*math.sin(math.radians(25)),.385+.329*math.cos(ang)); t.decal(a.im,c,(0,s*math.sin(math.radians(25)),math.cos(ang)),(0,s*math.cos(ang),-math.sin(math.radians(25))) if s<0 else (0,-math.cos(ang),math.sin(math.radians(25))),.052,m=Pt('rocker_[fr]'),emboss=-7e-4,color=False,depth=.015)
    a=Art(200,70); a.text(100,35,BR,46); t.decal(a.im,(-.1405,.073,.385),(-1,0,0),(0,0,1),.084,m=Pt('primary$'),emboss=1.1e-3,color=False,depth=.02)
    a=Art(84,84); a.circ(42,42,40,outline='#d8c9a0',lw=1.6); a.text(42,30,BR,15,'#d8c9a0'); a.text(42,48,'650',22,'#d8c9a0'); a.text(42,64,'SINCE 1951',7,'#d8c9a0'); t.decal(a.im,(.158,-.01,.590),(1,0,0),(0,0,1),.082,m=Pt('air_insert'),depth=.02,rough=.25,height=1e-4,wear=.30)
    a=Art(60,14); a.text(30,7,'W65 E 020418',9); t.decal(a.im,(-.080,.03,.482),(-1,0,0),(0,0,1),.060,m=Pt('crankcase'),emboss=-4e-4,color=False,depth=.02)
    a=Art(60,60,bg='#e9e6da'); a.rect(0,0,60,16,'#a81c14'); a.text(30,8,'OIL FILTER',10,'#fff'); [a.text(30,25+i*9,s_,6.4,'#111','BarlowCondensed-Medium') for i,s_ in enumerate(('WF-65','Hand tight + 3/4','Every 5000 km'))]; t.decal(a.im,(.036,-.150,.350),(1,0,0),(0,0,1),.034,m=Pt('oil_filter'),rough=.35,depth=.02,wear=.25)
    d=np.minimum(np.linalg.norm(t.P-np.array([.035,-.18,.61],f32),axis=1),np.linalg.norm(t.P-np.array([.06,.175,.61],f32),axis=1))/1.3+(t.noise(18,3,6)-.5)*.05; ex=Pt('header|exh_flange'); t.base(ex,(.58,.56,.54),.20,1,var=.08)
    for a_,b_,c in((.0,.07,(.30,.27,.26)),(.05,.11,(.13,.18,.40)),(.09,.15,(.33,.16,.36)),(.13,.26,(.60,.38,.13))): t.lay(ss(a_-.02,a_+.01,d)*(1-ss(b_-.02,b_+.03,d))*ex*.75,c,.20,name='heat_tint')
    t.lay(M('cast_alu')*Pt('cyl_fins|head')*ss(.35,.75,t.noise(14,4,8)+t.crev*.2)*.45,(.20,.17,.14),.65,name='fin_stain')
else:
    ds=Pt('disc_[flr]'); y0=np.where(Y<0,-.75,.72); z0=np.where(Y<0,.325,.32); r=np.hypot(Y-y0,Z-z0); g=_f(r); t.lay(ds*(.4+.6*g)*.8,(.50,.50,.51),.20+.15*g,1,add_h=-3e-5,name='disc_swept'); t.rust(ds*(1-ss(.104,.108,np.where(Y<0,r,r*1.25)))*.6,.08)
    for s in(-1,1):
        w=.052; tyre_text(t,Pt('tyre_f'),(s*.05,-.75,.325),.262,[('GRIPLOCK TRAIL',90),('100/90-19 57H TT',270)],s,.016,h=8e-4); tyre_text(t,Pt('tyre_r'),(s*.07,.72,.320),.252,[('GRIPLOCK TRAIL',90),('140/80-17 69H TT',270)],s,.019,h=8e-4)
    a=Art(80,24); a.text(40,12,'2 PISTON',15,'#c9c6bc'); [t.decal(a.im,(s*.089,-.75+.110*.891+.085*.454,.325+.085*.891-.110*.454),(s,0,0),(0,.454,.891) ,.050,m=Pt('caliper_[lr]'),rough=.4,depth=.03,wear=.3) for s in(-1,1)]
    a=Art(60,34,20); a=dataplate(BR,(('FRAME','WV65-0418-77'),('MASS','212 / 395 kg'),('YEAR','1978'))); t.decal(a.im,(.03,-.45,.90),(1,0,0),(0,-.45,.89),.034,m=Pt('head_tube'),rough=.45,metal=.6,depth=.04)
    welds(t,Pt('frame_welds'),900,2e-4)
print('base+decals %.1f'%(time.time()-t0),flush=True)
# wear
kn=np.clip(t.near((.12,0,.86),.08)+t.near((-.12,0,.86),.08)+t.near((0,-.23,.96),.07),0,1)
t.chips(bp,.40,primer=(.30,.17,.11),rust=.5,flat=.05,bias=kn*.05+low*.04); t.chips(M('frame_paint','spring_paint'),.42,primer=(.12,.06,.035),rust=.7,flat=.08,bias=low*.10); t.chips(M('black_paint'),.40,primer=(.20,.19,.18),rust=.5,flat=.05)
sw=t.scratches(520,1,7,.80); t.lay(sw*bp*.35,t.C*1.5+.03,.40,add_h=-1.2e-5,name='scratches'); t.lay(t.scratches(380,2,4,.83)*M('frame_paint')*.5,(.11,.11,.11),.45,add_h=-2e-5,name='scratches')
t.chips(M('plate_white'),.40,primer=(.35,.35,.34),rust=.4,flat=.0)
metal_wear(t,.15,low); rubber_wear(t,Pt('knobs|tyre')*ss(.2,.8,1-np.abs(t.N[:,0])),low)
t.smudges(1,.08); t.grime(1-.7*M('gauge_face','mirror','lens_clear'),.75)
print('wear %.1f'%(time.time()-t0),flush=True)
if setn=='engine':
    t.oil([((.09,.02,.288),.03,.05),((0,-.12,.35),.05,.08),((-.08,.04,.32),.05,.07),((.08,.05,.47),.035,.07),((.07,-.01,.55),.03,.09)],1,.7); ch=M('chain')|Pt('sprocket_r'); t.lay(ch*ss(.38,.66,t.noise(60,3,70)+t.crev*.2)*.7,(.016,.012,.008),.34,name='chain_grease')
if setn=='chassis': t.oil([((s*.098,-.60,.62),.03,.06) for s in(-1,1)]+[((-.112,.60,.34),.06,.05)],1,.6)
sp=low*ss(.42,.62,.6*t.noise(110,3,71)+.4*t.noise(14,4,72)+low*.10); t.lay(sp*.55*(1-.5*M('chrome')),(.125,.102,.070),.92,add_h=6e-5,name='splash')
uf=Pt('fender')*ss(.0,.5,t.dn); t.lay(uf*ss(.35,.6,t.noise(30,4,73))*.8,(.10,.078,.05),.95,add_h=3e-4,name='mud')
t.dust(1-.8*M('gauge_face','mirror','lens_clear','lens_amber','lens_red'),.40,low=.30)
finish(t,out,'Motorcycle_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
