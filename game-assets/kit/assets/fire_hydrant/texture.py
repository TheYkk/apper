import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=11); t.rescale(.7/.84); M=t.mat; X,Y,Z=t.P.T; Rxy=np.hypot(X,Y); TH=np.arctan2(X,-Y); f=lambda m:np.asarray(m,f32)
side=np.sqrt(np.clip(1-t.N[:,2]**2,0,1))
RED=hexc('#a51a10'); YEL=hexc('#d79b14'); CREAM=hexc('#cdbd8c'); GREEN=hexc('#1d5a45'); SILVER=hexc('#a9aca6'); LEAD=hexc('#8f3d1c'); OLDRED=hexc('#6e1a14')
body,bon,cap,bolt=(M(k+'_paint') for k in('body','bonnet','cap','bolt')); ybolt=bolt&(Z>.605); red=body|(bolt&~ybolt); yel=bon|cap|ybolt; paint=red|yel
letters=t.part('cast_'); nuts=t.part('nut_'); conc=M('concrete'); mort=M('mortar'); moss=M('moss')
# helpers ---------------------------------------------------------------------
def cyl(im,az,z,R,w,h=None,**k):
    "decal wrapped on a vertical cylinder: swap to unrolled coordinates for the projection"
    P,N=t.P,t.N; a=TH-math.radians(az); a=(a+np.pi)%(2*np.pi)-np.pi; s,c=np.sin(TH),np.cos(TH)
    t.P=np.stack([-a*R,Rxy-R,Z],1).astype(f32); t.N=np.stack([-N[:,0]*c-N[:,1]*s,N[:,0]*s-N[:,1]*c,N[:,2]],1).astype(f32)
    t.decal(im,(0,0,z),(0,1,0),(0,0,1),w,h,**k); t.P,t.N=P,N
def arctext(a,cx,cy,r,txt,size,a0=0,step=None,fill='#fff',f_='BarlowCondensed-Bold',flip=False):
    "text on a circle, a0 = centre angle clockwise from top"
    ft=font(f_,int(size*a.k*1.35)); ws=[ft.getlength(c)/a.k*1.12 for c in txt]; x=-sum(ws)/2
    for c,w in zip(txt,ws):
        an=(x+w/2)/r*(-1 if flip else 1)+math.radians(a0); x+=w; S=int(size*a.k*2.4); g=Image.new('RGBA',(S,S)); ImageDraw.Draw(g).text((S/2,S/2),c,fill=fill,font=ft,anchor='mm')
        g=g.rotate(-math.degrees(an)+(180 if flip else 0),resample=Image.BICUBIC); a.im.alpha_composite(g,(int((cx+r*math.sin(an))*a.k-S/2),int((cy-r*math.cos(an))*a.k-S/2)))
def bleed(pts,width,length,amt=.8,color=(.235,.075,.018),seed=0,m=1.,blob=.014,name='rust_bleed',rough=.72):
    "stains that start at a point, pool around it and run down in separate threads"
    thr=t.noise(210,2,300+seed,sq=(1,1,.05)); wob=t.noise(30,3,310+seed); rng=np.random.default_rng(seed); tot=np.zeros(t.n,f32)
    for p in pts:
        L=length*rng.uniform(.45,1.25); i=np.flatnonzero((np.abs(X-p[0])<width*2.5+blob)&(np.abs(Y-p[1])<width*2.5+blob+.02)&(Z<p[2]+blob)&(Z>p[2]-L*1.3)); 
        if not len(i): continue
        dz=p[2]-Z[i]; h=np.hypot(X[i]-p[0],(Y[i]-p[1])*.6)+(wob[i]-.5)*width*.8; k=np.clip(dz/L,0,1.3)
        s=(1-ss(width*(.45+.25*k),width*(.95+.5*k),h))*(1-ss(.35,1.10,k+(thr[i]-.5)*1.1))*(dz>-.002)*(.30+.95*ss(.40,.58,thr[i]))
        b=1-ss(.3,1,np.sqrt(h**2+dz**2)/blob*(.7+.6*wob[i])); tot[i]=np.maximum(tot[i],np.maximum(s,b*.9)*rng.uniform(.75,1.))
    v=(.75+.5*t.noise(150,3,320+seed))[:,None]; t.lay(np.clip(tot*amt*m,0,.95),np.asarray(color,f32)*v,rough,0,add_h=1.5e-5,name=name); return tot
def lime(pts,width,length,amt,seed,blob):
    k=(.18+.62*ss(.40,.66,t.noise(170,4,330+seed,sq=(1,1,.12))))*(.45+.75*ss(.35,.65,t.noise(420,3,331+seed)))*ss(.30,.55,t.noise(38,3,332+seed)+.08); bleed(pts,width,length,amt,ch,seed,m=P1*k,blob=blob,name='mineral',rough=.9)
def enamel(m,olds,amount,bias=0.,flat=.30,thick=2.3e-4,rust=.8,seed=0):
    "many repaints: nested chips step down through every older coat to red lead, then iron and rust"
    w=t.warp(70,.007,2,40+seed); n1=w.noise(34,4,41+seed); n2=w.noise(170,3,42+seed); big=t.noise(6,3,43+seed); n3=w.noise(62,3,47+seed)
    e=t.edge*(.42+.70*n1)+(n2-.5)*.34+(big-.5)*.75+bias; fl=(n3-.5)*1.15+(w.noise(23,3,44+seed)-.5)*.75+(n2-.5)*.24+(big-.5)*.75+bias*.8
    T=1.02-amount*.72; q=np.maximum(e,fl+.5*flat); fr=(q-T)
    ox=t.noise(48,3,48+seed); k=len(olds)
    # lifted lip: light worn rim just outside the break
    lip=ss(-.030,-.004,fr)*(1-ss(-.002,.010,fr))*m; t.H+=lip*3.5e-5; t.lay(lip*.35,t.C*1.35+.03,.5)
    for i,c in enumerate(olds):
        a=ss(0,.016,fr-i*(.020+.050*ss(.35,.65,ox if i%2 else 1-ox)))*m; t.lay(a,np.asarray(c,f32)*(.80+.40*t.noise(70,3,50+i+seed))[:,None],.60,0,add_h=-thick,name='coat_%d'%(i+1))
    b=ss(0,.018,fr-.034-.034*(k-1))*m; t.lay(b,np.array((.20,.185,.175),f32)*(.7+.6*n2)[:,None],.46,.85,add_h=-thick*.6,name='bare_iron')
    r=ss(.0,.09,fr-.036-.034*(k-1)+(t.noise(90,3,55+seed)-.5)*.14)*m*rust; t.rust(r,.10,'chip_rust',h=1.3e-4)
    halo=ss(-.13,-.004,fr)*(1-ss(0,.02,fr))*m*ss(.40,.70,t.noise(26,3,56+seed)); t.lay(halo*.42,(.17,.055,.016),.62,name='rust_halo'); return b
# 1. base coats ---------------------------------------------------------------
drip=.0040+.021*ss(.50,.74,t.noise(34,3,200,sq=(1,1,0)))                                   # bonnet yellow slopped over the red flange
over=ss(-.0006,.0006,Z-(.5945-drip))*body*(Z<.60)*(Rxy>.125)*(t.noise(9,2,201)>.40); 
t.paint(f(red),RED,.30,var=.10,var_f=5,rvar=.06); t.paint(f(yel),YEL,.31,var=.08,var_f=5,rvar=.06)
t.lay(over,YEL,.31,0,add_h=2.0e-4,name='overpaint')
fade=ss(.25,1,t.up)*ss(.30,.72,t.noise(6,3,5)); t.lay(fade*red*.34,hexc('#bd4a35'),.52); t.lay(fade*yel*.36,hexc('#dfba62'),.54)       # chalking
t.lay(ss(.52,.70,t.noise(13,4,6))*red*.35,hexc('#8a120c'),.34); t.lay(ss(.55,.72,t.noise(11,4,7))*yel*.32,hexc('#b87a0e'),.36)         # patchy repaint tone
iron=(.115,.105,.10)
t.base(M('anchor_steel'),(.20,.18,.165),.55,.9,var=.2,grain=9e-5); t.base(M('chain_steel'),(.36,.35,.33),.42,1,var=.15,part_var=.25,grain=5e-5); t.base(M('wire'),(.42,.40,.37),.40,1)
t.base(M('op_nut'),(.23,.215,.20),.42,1,var=.15,grain=1.2e-4,grain_f=600); t.base(M('brass'),(.40,.26,.10),.44,1,var=.2,hue=(.20,.13,.06)); t.base(M('gasket'),(.020,.019,.018),.80,0,var=.2,grain=8e-5); t.base(M('tag_face'),hexc('#e4b81c'),.42,0,var=.04,grain=1e-5)
# concrete, mortar, moss
def mean1(a): return a/a.mean(0,keepdims=True)
cc=t.tri('cracked_concrete_diff',.62,.13); cm=t.tri('concrete_moss_diff',.55,.31); cr=t.tri('cracked_concrete_rough',.62,.13)[:,0]; cd=t.tri('cracked_concrete_disp',.62,.13)[:,0]
g=(.55+.9*t.noise(9,4,210))[:,None]; C=np.array((.235,.225,.205),f32)*(mean1(cc)**1.25)*(.55+.45*g); t.lay(f(conc),C,.80+.12*(cr-.5),0); t.H+=conc*(cd-.5)*1.1e-3
d_,ci=t.cells(150,5); d2,ci2=t.cells(330,6); ag=ss(.42,.30,d_)*(ci>.45); expo=np.clip(ss(.05,.5,1-t.up)+ss(.60,.72,t.noise(14,4,211)),0,1)                 # exposed aggregate on broken sides and scoured top
st=np.stack([.16+.22*ci,.15+.19*ci,.135+.15*ci],1); t.lay(conc*expo*ag*.85,st,.62,add_h=5.5e-4,name='aggregate'); t.lay(conc*expo*ss(.40,.28,d2)*(ci2>.6)*.7,np.stack([.10+.35*ci2,.10+.32*ci2,.09+.27*ci2],1),.7,add_h=2e-4)
t.H-=conc*ss(.71,.80,t.noise(230,2,212))*4e-4; t.lay(conc*ss(.71,.80,t.noise(230,2,212))*.6,(.07,.065,.055),.9)
t.lay(f(mort),np.array((.27,.255,.225),f32)*(.6+.8*t.noise(30,5,213))[:,None],.88,0); t.H+=mort*(t.noise(60,5,214)-.5)*1.3e-3; t.H-=mort*ss(.66,.76,t.noise(170,2,215))*5e-4
# hairline cracks
w=t.warp(16,.05,3,220); cl=np.abs(w.noise(11,3,221)-.5); wd=.0030+.004*t.noise(20,2,222); crack=(1-ss(wd*.45,wd,cl))*(conc|mort)*ss(.40,.52,t.noise(6,2,223)); t.lay(crack*.9,(.030,.026,.020),.95,add_h=-9e-4,name='cracks')
# 2. relief: sand casting under thick, saggy enamel --------------------------------
lump=(t.noise(42,4,230)-.5)*5.5e-4+(t.noise(300,3,231)-.5)*1.7e-4; pit=ss(.70,.82,t.noise(150,2,232))*2.6e-4
t.H+=paint*(lump*(1-.55*letters)-pit); t.H+=paint*(t.noise(330,2,233,sq=(1,1,.05))-.5)*7e-5                                                        # grain, pits, brush marks
sg=t.noise(62,2,234,sq=(1,1,.10)); sag=ss(.56,.72,sg+(t.noise(12,2,235)-.5)*.35)*side*paint; t.H+=sag*3.4e-4; t.lay(sag*.16,t.C*.8,.24,name='paint_sags')
t.H+=(M('op_nut')|M('anchor_steel'))*((t.noise(120,4,236)-.5)*3.5e-4)
def rings(rs): return
nn=(np.array((0,-1,0)),np.array((0,0,1)))
a=Art(130,130,14); arctext(a,65,65,51.8,'HALVORN',13.5,0); arctext(a,65,65,51.8,'4 1/2 NST',13.5,180,flip=True); [a.circ(65+51.8*math.cos(q),65+51.8*math.sin(q),1.8,'#fff') for q in(0,math.pi)]
t.decal(a.im,(0,-.193,.465),(0,-1,0),(0,0,1),.130,emboss=1.3e-3,m=t.part('cap_front'),depth=.006)
a=Art(90,90,16); arctext(a,45,45,35.0,'HALVORN',7.6,0); arctext(a,45,45,35.0,'2 1/2',7.6,180,flip=True)
for s_ in(-1,1): t.decal(a.im,(s_*.180,0,.465),(s_,0,0),(0,0,1),.090,emboss=1.0e-3,m=t.part('cap_(left|right)'),depth=.006)
a=Art(240,240,10)
for q in(0,90,180,270):
    arctext(a,120,120,80,'OPEN',17,q+45,flip=True)
    for e in np.linspace(-15,15,40): a.circ(120+97*math.sin(math.radians(q+45+e)),120-97*math.cos(math.radians(q+45+e)),1.5,'#fff')
    e=math.radians(q+45-15); u=(math.sin(e),-math.cos(e)); v=(-u[1],u[0]); a.poly([(120+97*u[0]-v[0]*7,120+97*u[1]-v[1]*7),(120+103*u[0],120+103*u[1]),(120+91*u[0],120+91*u[1])],'#fff')
t.decal(a.im,(0,0,.70),(0,0,1),(0,1,0),.240,emboss=1.5e-3,m=t.part('bonnet$'),depth=.07,cosmin=.2)
a=Art(100,64,16); a.text(50,11,'MARLOW DISTRICT WATER',7.2); a.line([(8,18.5),(92,18.5)],lw=1); a.text(50,30,'No 147',19); a.line([(8,42),(92,42)],lw=1); a.text(50,52,'MAIN 8 IN  1962',9)
t.decal(a.im,(0,.119,.470),(0,1,0),(0,0,1),.094,emboss=1.4e-3,m=t.part('plate_back'),depth=.006)
print('base+relief %.1f'%(time.time()-t0),flush=True)
# 3. decals, under the wear -----------------------------------------------------
a=Art(80,40); a.text(40,20,'147',36,'#101010','SairaStencilOne'); t.decal(a.im,(0,-.106,.6655),(0,-.96,.28),(0,.28,.96),.062,m=t.part('bonnet$'),rough=.55,height=3e-5,wear=.38,depth=.03)
a=Art(130,26); a.text(65,13,'FLOW 1150',17,'#e9e4d4','SairaStencilOne'); cyl(a.im,180,.5400,.107,.085,m=body&t.part('barrel'),rough=.55,height=3e-5,wear=.37)
a=Art(150,40); a.text(75,12,'TESTED 04-19',14,'#e9e4d4','SairaStencilOne'); a.text(75,29,'ZONE B / 147',13,'#e9e4d4','SairaStencilOne'); cyl(a.im,-50,.5440,.107,.062,m=body&t.part('barrel'),rough=.55,height=3e-5,wear=.36)
# inspection tag, both faces
def rotm(x,y,z):
    x,y,z=map(math.radians,(x,y,z)); cx,sx,cy,sy,cz,sz=math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
RT=rotm(0,4,-16)@rotm(-6,0,0)@rotm(90,0,0); tn,tu=RT[:,2],RT[:,1]; tc=np.array((-.1220,-.0690,.3780)); K='#17150f'
a=Art(46,84,26,'#e4b81c'); a.rect(1.6,1.6,42.8,80.8,outline=K,lw=.5,r=5); a.rect(3,13,40,9,K); a.text(23,17.6,'INSPECTION',5.8,'#e4b81c'); a.text(23,25.6,'MARLOW DISTRICT WATER',2.8,K); a.text(5.5,31.5,'HYDRANT No',3.4,K,'BarlowCondensed-Medium','lm'); a.text(42,31.3,'147',6.5,K,'ShareTechMono','rm'); a.line([(3,35.5),(43,35.5)],K,.3)
for i,c in enumerate('JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()):
    x,y=3+(i%4)*10,37+(i//4)*7; a.rect(x,y,10,7,outline=K,lw=.25); a.text(x+5,y+3.5,c,3.5,K)
a.circ(3+3*10+5.4,37+3.3,2.3,'#4a3d14')
for i,c in enumerate(('19','20','21','22','23')): a.rect(3+i*8,59,8,6,outline=K,lw=.25); a.text(7+i*8,62,c,3.6,K)
a.circ(7.3,62.2,2.1,'#4a3d14'); a.text(4,70,'FLOW',3.2,K,'BarlowCondensed-Medium','lm'); a.text(18,69.6,'1150 gpm',4.0,'#1b2a6b','ShareTechMono','lm'); a.text(4,75.5,'INSP.',3.2,K,'BarlowCondensed-Medium','lm'); a.line([(18+i*.8,75.4+1.6*math.sin(i*1.9)*math.cos(i*.5)) for i in range(26)],'#1b2a6b',.35)
b=Art(46,84,26,'#e4b81c'); b.rect(1.6,1.6,42.8,80.8,outline=K,lw=.5,r=5); b.warn(23,27,11); [b.text(23,45+i*6,s_,4.6 if i else 6.5,K) for i,s_ in enumerate(('DO NOT REMOVE','Open valve fully.','Drain barrel after use.','Report leaks to','DISTRICT WATER'))]
TG=t.part('tag$'); t.decal(a.im,tc,tn,tu,.046,.084,m=TG,rough=.36,depth=.003); t.decal(b.im,tc,-tn,tu,.046,.084,m=TG,rough=.36,depth=.003)
t.lay(TG*ss(.55,.75,t.noise(26,4,240))*.35,hexc('#c9a850'),.6); t.lay(TG*t.scratches(420,31,4,.80)*.6,hexc('#efe0a0'),.6,add_h=-3e-5); t.lay(TG*t.near(tc+tu*.035,.013)*ss(.35,.6,t.noise(120,3,241))*.8,(.17,.06,.02),.7)
# 4. enamel failure --------------------------------------------------------------
hit=ss(.45,.62,t.noise(7,2,250)); low=1-ss(.09,.20,Z)
enamel(f(red)*(1-over),(CREAM,GREEN,LEAD),.60,bias=low*.13+letters*.03+t.part('(base_flange|gussets)')*.05+bolt*.12+hit*.06,flat=.42)
wr=t.near((0,-.215,.465),.040)+t.near((.20,0,.465),.036)+t.near((-.20,0,.465),.036)
enamel(np.clip(yel+over,0,1),(SILVER,OLDRED,LEAD),.60,bias=nuts*.10+t.part('lugs_')*.10+ybolt*.12+t.part('hold|weather')*.07+np.clip(wr,0,1)*.06,flat=.45,seed=60)
cl=np.abs(t.warp(60,.012,2,260).noise(75,2,261)-.5); ck=(1-ss(.006,.016,cl))*ss(.56,.70,t.noise(9,3,262))*paint; t.lay(ck*.55,t.C*.35,.7,add_h=-1.2e-4,name='enamel_cracks')
t.lay(t.scratches(330,1,5,.84)*paint*.45,t.C*1.4+.05,.55,add_h=-3e-5,name='scratches')
# bare metals
r=ss(.44,.64,t.noise(24,5,270)+t.crev*.22+(t.rnd-.5)*.30); t.rust(r*M('chain_steel')*.92,.07); t.rust(ss(.34,.56,t.noise(24,5,271)+t.crev*.2)*M('anchor_steel')*.95,.09,h=1.8e-4)
op=M('op_nut'); t.rust(ss(.40,.60,t.noise(26,5,272)+t.crev*.25-t.edge*.25)*op*.92,.09,h=1.6e-4); t.lay(op*t.edge*(.35+.7*t.noise(50,3,273)),(.42,.40,.37),.26,1,name='wrench_polish')
t.lay(nuts*yel*t.edge*ss(.45,.6,t.noise(40,3,274))*.8,(.34,.32,.30),.30,1,name='wrench_polish')
t.lay(M('anchor_steel')*ss(.60,.68,t.noise(40,3,275))*(t.up>.3)*.9,RED*.8,.45,0,add_h=1.2e-4,name='overspray'); t.lay(M('gasket')*ss(.45,.65,t.noise(30,4,276))*.8,(.15,.055,.02),.85)
t.lay(M('brass')*ss(.42,.66,t.noise(32,4,277)+t.crev*.3)*.75,(.10,.24,.18),.82,.1,add_h=5e-5,name='verdigris'); t.rust(M('wire')*ss(.5,.65,t.noise(60,3,278))*.8,.06)
print('wear %.1f'%(time.time()-t0),flush=True)
# 5. bleeding, mineral, water ------------------------------------------------------
pol=lambda n,r_,z,ph=0:[(r_*math.sin(math.radians(ph+360*i/n)),-r_*math.cos(math.radians(ph+360*i/n)),z) for i in range(n)]
P1=f(paint)
bleed(pol(8,.1390,.6150),.0095,.036,1.,seed=1,m=P1); bleed(pol(8,.1255,.5730),.009,.02,.8,seed=2,m=P1); bleed(pol(8,.1050,.5690),.0095,.115,.88,seed=3,m=P1)
bleed(pol(8,.1460,.2385),.0085,.040,.90,seed=4,m=P1); bleed(pol(8,.0990,.1900),.0085,.085,.80,seed=5,m=P1); bleed(pol(8,.1720,.0960,22.5),.012,.03,.9,seed=6,m=P1,blob=.022)
bleed([(.083*math.cos(q),-.1405,.465+.083*math.sin(q)) for q in np.arange(8)*math.pi/4],.0042,.045,.85,seed=7,m=P1,blob=.009)
bleed([(.069,-.083,.349),(.107,-.004,.361),(-.107,-.004,.361)],.0065,.10,.95,seed=8,m=P1,blob=.014); bleed([(sx*.045,.119,.470+sz*.027) for sx in(-1,1) for sz in(-1,1)],.004,.05,.8,seed=9,m=P1,blob=.008)
bleed([(0,.120,.2960)],.012,.06,.8,seed=10,m=P1); bleed([(-.1000,-.0,.405),(.1,0,.405)],.03,.12,.5,seed=11,m=P1,blob=.01)
bleed(pol(8,.1255,.6165),.015,.01,.9,seed=17,m=P1,blob=.021); bleed(pol(8,.1290,.2405),.015,.01,.95,seed=18,m=P1,blob=.021); bleed([(0,0,.7560)],.045,.05,.6,seed=19,m=P1,blob=.05)
t.lay(ss(.35,.85,t.crev)*yel*ss(.35,.6,t.noise(28,4,282))*.7,(.19,.080,.022),.75,name='rust_bleed'); jt=np.zeros(t.n,f32)
for z0,L in((.5955,.020),(.2175,.026)): d=z0-Z+.003; jt=np.maximum(jt,(d>0)*(1-ss(.0,1,d/L*(.55+1.3*t.noise(80,3,280,sq=(1,1,.05)))))*(Rxy>.125))
t.lay(jt*P1*.95,np.array((.19,.062,.018),f32)*(.7+.6*t.noise(140,3,281))[:,None],.75,0,name='joint_rust')
t.runs(P1*(Z<.60),(.20,.068,.018),.62,95,.045,name='rust_runs'); t.runs(f(yel),(.15,.075,.022),.60,95,.045,seed=5,name='water_runs')
ch=(.56,.53,.44)
lime([(-.02,-.104,.395),(.012,-.104,.392),(.034,-.100,.396)],.013,.17,1.,12,.018); lime([(.103,-.016,.412),(.103,.014,.412),(-.103,-.018,.412),(-.103,.012,.412)],.011,.18,1.,13,.016)
lime([(-.03,-.139,.392),(.02,-.139,.388),(0,-.139,.388)],.010,.03,1.,14,.014); lime([(-.01,-.146,.2385),(.03,-.143,.2385),(.146,0,.2385),(-.146,.004,.2385)],.010,.03,.85,15,.017)
rg=np.zeros(t.n,f32)
for (x,y,z,a_) in((0,-1,0,0),): rg=ss(.45,.62,t.noise(70,4,290)+t.crev*.25)*((np.abs(Y+.148)<.006)&(np.hypot(X,Z-.465)>.060)&(Z<.45)&(Z>.36)); 
sr=((np.abs(np.abs(X)-.141)<.006)&(Z<.455)&(Z>.38))*ss(.45,.62,t.noise(70,4,291)+t.crev*.25); t.lay(np.clip(rg+sr,0,1)*.85,ch,.9,0,add_h=2.2e-4,name='mineral')
# rust and lime on the footing
bleed(pol(8,.178,.0745,22.5),.016,.03,.75,seed=16,m=f(mort|conc),blob=.040); rs=ss(.215,.165,Rxy+(t.noise(18,4,292)-.5)*.09)*t.up*(mort|conc); t.lay(rs*.50,np.array((.17,.075,.03),f32),.86,name='rust_bleed')
# 6. moss, grime, dust ---------------------------------------------------------------
t.smudges(P1,.13); sm=np.zeros(t.n,f32)
for q in(62,-62,55,-55,145,-145): d=(TH-math.radians(q)+np.pi)%(2*np.pi)-np.pi; sm=np.maximum(sm,1-ss(.05,.13,np.abs(d)))
sm=sm*body*(Z>.25)*(Z<.55)*(Rxy<.114); t.grime(1-.8*sm-.75*TG-.5*op-.30*yel,.80,color=(.042,.028,.016))
n=t.noise(20,5,293); nf=t.noise(260,3,294); shade=.5+.5*np.clip((Y*.8-X*.6)/np.maximum(Rxy,.02),-1,1)
gm=ss(.50,.74,n*.75+t.crev*.35+t.occ*.25+shade*.16-ss(.07,.24,Z)*.55)*(Z<.26)*~moss; t.lay(gm*(1-.35*M('anchor_steel'))*.85,np.stack([.040+.045*nf,.055+.075*nf,.014+.012*nf],1),.95,0,add_h=3.5e-4,name='moss'); t.H+=gm*(nf-.5)*6e-4
MP=[(r_*math.sin(math.radians(a)),-r_*math.cos(math.radians(a)),.069,s_) for a,r_,s_ in((-62,.183,1.),(-40,.186,.6),(35,.184,.75),(100,.185,1.1),(150,.187,.7),(-120,.184,.9),(-155,.186,.6),(-20,.176,.5))]
cp=np.zeros(t.n,f32)
for x,y,z,s_ in MP: cp=np.maximum(cp,t.near((x,y,z),.030+.030*s_))
cp=np.maximum(cp,.55*(1-ss(.004,.022,np.abs(Rxy-.176)))*(Z<.09)*ss(.4,.6,t.noise(12,3,301))); cp=ss(.34,.50,cp*.62+(t.noise(75,4,302)-.5)*.75+(nf-.5)*.2)*(conc|mort|(body&(Z<.085)))
t.lay(cp*.95,np.stack([.050+.085*nf,.070+.110*nf,.015+.020*nf],1)*(.6+.8*n)[:,None],.95,0,add_h=6e-4,name='moss'); t.H+=cp*(nf-.5)*1.6e-3
al=ss(.52,.72,t.noise(15,5,295)+shade*.12)*(1-ss(.20,.33,Z))*P1; t.lay(al*.30,(.055,.065,.028),.85,name='algae')
mc=np.stack([.050+.085*nf,.075+.125*nf,.014+.020*nf],1); t.lay(f(moss),mc*(.7+.6*n)[:,None],.96,0); t.lay(moss*ss(.55,.7,t.noise(50,3,296))*.5,(.17,.13,.045),.95); t.H+=moss*((nf-.5)*2.2e-3+(t.noise(520,2,297)-.5)*1.1e-3)
sp=(1-ss(.07,.20,Z+(n-.5)*.10))*ss(.38,.62,.6*t.noise(130,3,298)+.4*n)*P1; t.lay(sp*.60,(.15,.115,.075),.92,name='splash_dirt')
t.dust(1-.5*TG-.6*moss,.55,low=0)
hx=t.occ*(conc|mort); t.lay(hx*.45,(.045,.038,.026),.92,name='grime')
t.save(out,'FireHydrant_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
