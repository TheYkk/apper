"""shared layers for the road and industrial props, on top of street_common/streettex.py"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common')); sys.path.insert(0,os.path.expanduser('~/kit'))
from streettex import *
K='#141414'; F=(0,-1,0); BK=(0,1,0); UP=(0,0,1); LT=(-1,0,0); RT=(1,0,0); DN=(0,0,-1); F2=lambda n:f'../fonts2/{n}'
mean1=lambda a:a/a.mean(0,keepdims=True)
METALS=dict(zinc=((.55,.53,.49),.34,.14),stainless=((.60,.60,.59),.24,.08),bolt=((.33,.32,.30),.42,.15),brass=((.60,.43,.17),.32,.12),copper=((.66,.30,.16),.32,.12),alu=((.56,.57,.58),.36,.07),stem=((.52,.51,.49),.26,.08),chain=((.42,.41,.39),.36,.12),bar=((.46,.455,.44),.40,.12),conductor=((.44,.44,.43),.42,.08),tiewire=((.40,.40,.39),.45,.1),weld=((.30,.29,.28),.5,.2),pin=((.36,.34,.32),.45,.15))
def metals(t,*skip):
    for n,(c,r,v) in METALS.items():
        m=t.mat(n)
        if m.any() and n not in skip: t.base(m,c,r,1,var=v,part_var=.10,grain=1.5e-5)
def zinc_wear(t,amt=.88,names=('zinc',)):
    z=t.mat(*names); t.lay(z*ss(.45,.7,t.noise(26,4,43))*.5,(.50,.50,.48),.62,.6,name='white_rust'); t.rust(ss(.50,.68,t.noise(30,5,45)+t.crev*.30+(t.rnd-.5)*.16)*z*amt,.07); t.edgewear(z|t.mat('stainless','alu','brass'),amt=.55)
    b=t.mat('bolt','chain','pin','weld'); t.rust(ss(.36,.60,t.noise(28,5,18)+t.crev*.25+(t.rnd-.5)*.12)*b*.92,.08,h=1.5e-4); t.edgewear(b,amt=.6)
    br=t.mat('brass','copper'); t.lay(br*ss(.40,.70,t.noise(24,4,19)+t.crev*.35)*.75,(.16,.095,.045),.6,.6,name='tarnish'); t.lay(br*ss(.58,.72,t.noise(40,4,20)+t.crev*.30)*.7,(.10,.28,.22),.85,0,add_h=4e-5,name='verdigris')
def galv(t,m,tone=(.47,.485,.50),f_=60,old=.5):
    "hot dip zinc: spangle crystals, dull grey weathering, white rust, rust at cut edges"
    if not m.any(): return
    d,i=t.cells(f_,601); d2,i2=t.cells(f_*2.3,602); q=.6*i+.4*i2; m_=f(m); t.lay(m_,np.asarray(tone,f32)*(.74+.52*q)[:,None],.36,1); t.R+=m_*(q-.5)*.22; t.H+=m_*(t.noise(500,2,603)-.5)*2e-5
    t.lay(m_*ss(.35,.70,t.noise(8,5,604))*old,(.33,.335,.33),.62,.7,name='zinc_dull'); t.lay(m_*ss(.56,.70,t.noise(28,5,605)+.25*t.crev)*old,(.60,.60,.57),.85,.1,add_h=5e-5,name='white_rust')
    t.rust(m_*ss(.60,.74,t.noise(24,5,606)+.30*t.edge*t.noise(60,3,607)+.18*t.crev+(old-.5)*.18),.09,h=1.2e-4)
def plastics(t,D):
    for n,c,r in D:
        m=t.mat(n)
        if m.any(): t.base(m,hexc(c),r,0,var=.08,grain=4e-5)
def moss(t,m,amt=.9,name='moss',seed=0):
    nf=t.noise(260,3,24+seed); t.lay(np.clip(m,0,1)*amt,np.stack([.050+.07*nf,.068+.095*nf,.016+.018*nf],1),.95,0,add_h=6e-4,name=name); t.H+=np.clip(m,0,1)*(nf-.5)*6e-4
def lichen(t,m,amt=.8,seed=0,lo=.60):
    d,i=t.cells(30,630+seed); s=(d<.22+.20*i)*(i>.35)*ss(lo-.1,lo+.02,t.noise(8,4,631+seed)); n=t.noise(160,3,632+seed); c=np.where((i>.75)[:,None],np.array((.42,.30,.07),f32),np.array((.40,.42,.33),f32)); t.lay(m*s*ss(.30,.45,n)*amt,c*(.6+.7*n)[:,None],.95,0,add_h=3.5e-4,name='lichen')
def soil(t,m,scan='brown_mud_leaves_01',scale=.8):
    if not m.any(): return
    A=t.tri(scan+'_diff',scale,.1); d=t.tri(scan+'_disp',scale,.1)[:,0]; m_=f(m); t.lay(m_,np.array((.105,.072,.043),f32)*np.clip(.45*mean1(A)+.55*mean1(A).mean(1,keepdims=True),.3,2.2)*(.7+.6*t.noise(9,4,640))[:,None],.93,0); t.H+=m_*((d-.5)*5e-3+(t.noise(120,3,641)-.5)*2.0e-3)
    A=None; s,i=t.cells(46,642); s=s+(t.noise(90,3,646)-.5)*.35; k=ss(.40,.24,s)*(i>.74); t.lay(m_*k*.9,np.stack([.02+.26*(i-.74)*3.8,.018+.23*(i-.74)*3.8,.014+.19*(i-.74)*3.8],1)+.05,.85,add_h=2.4e-3,name='gravel'); side=t.N[:,2]<.35; ro=np.abs(t.warp(20,.05,3,643).noise(30,2,644,sq=(1,1,.5))-.5); t.lay(m_*side*(1-ss(.006,.016,ro))*.8,(.20,.14,.085),.9,add_h=1.2e-3,name='roots')
    moss(t,m_*(t.up>.5)*ss(.52,.66,t.noise(12,5,645))*.8,.85)
def grass(t,z0,h):
    g=t.mat('grass')
    if not g.any(): return
    Z=t.P[:,2]; u=np.clip((Z-z0)/h,0,1); dry=(t.rnd>.66); c=np.where(dry[:,None],np.array((.30,.235,.095),f32),np.array((.060,.135,.026),f32)); t.base(g,(.07,.15,.03),.55,0,var=.15); t.lay(f(g),c*(.55+.9*t.rnd)[:,None],.5); t.lay(g*ss(.55,.95,u+(t.noise(40,3,650)-.5)*.5)*.65,(.33,.26,.11),.6,name='dry_tips'); t.lay(g*(1-ss(.0,.16,u))*.6,(.30,.29,.16),.6); t.H+=g*(t.noise(900,2,651,sq=(1,1,.05))-.5)*1.5e-4; t.lay(g*ss(.62,.70,t.noise(70,3,652))*.6,(.10,.055,.02),.7,name='blight')
def leaves(t):
    lf=t.mat('leaf'); cols=[hexc(c) for c in('#b4651a','#8c3a15','#c08a22','#6d4a22','#a34e16')]
    for p in np.unique(t.pid[lf]):
        ii=np.flatnonzero(t.pid==p); mm=f(t.pid==p); P_=t.P[ii]; q=P_-P_.mean(0); _,v=np.linalg.eigh(q.T@q); u=q@v[:,2]; w=q@v[:,1]; L=np.ptp(u)+1e-9; u=u/L; w=w/L; c=cols[p%5]; t.base(mm>0,c,.55,0,var=.18,grain=2e-5); fl=np.zeros(t.n,f32)
        fl[ii]=np.maximum(1-ss(.006,.014,np.abs(w)),.75*(1-ss(.0,.10,np.abs((((u-np.abs(w)*.9)*9)%1)-.5)))*(np.abs(w)>.01)); t.lay(fl*.65,c*1.7+.03,.5,add_h=1.5e-4,name='leaf_veins'); t.lay(mm*ss(.52,.64,t.noise(60,4,80+p%7))*.7,(.055,.026,.012),.75,name='leaf_spots'); e=np.zeros(t.n,f32); e[ii]=ss(.30,.50,np.abs(u)); t.lay(mm*e*.6,(.09,.045,.018),.7)
def stones(t,*names,c=(.24,.23,.215)):
    m=t.mat(*names)
    if m.any(): t.base(m,c,.85,0,var=.2,part_var=.6,grain=2.0e-4); s,i=t.cells(260,660); t.lay(m*(s<.25)*(i>.6)*.7,np.stack([.10+.35*i]*3,1)*.9,.8); lichen(t,f(m)*(t.up>.3),.6,5)
def droppings(t,L,m):
    X,Y,Z=t.P.T
    for x,y,s_,sd in L:
        nn=t.noise(80,4,sd); d=np.hypot(X-x,Y-y)+(nn-.5)*s_*1.2; t.lay(m*(1-ss(.70,1.,d/s_))*(t.N[:,2]>.2)*.94,np.array((.64,.63,.58),f32)*(.70+.45*nn)[:,None],.75,0,add_h=3.5e-4,name='droppings')
def cracks(t,m,f_=6,w=.004,seed=0,thr=.45,name='cracks',h=-9e-4,col=(.030,.026,.020)):
    c=np.abs(t.warp(16,.05,3,670+seed).noise(f_,3,671+seed)-.5); k=(1-ss(w*.4,w,c))*m*ss(thr,thr+.1,t.noise(3.5,2,672+seed)); t.lay(k*.9,col,.95,add_h=h,name=name); return k
def finish(t,out,name,m=1.,smud=.12,grime=.8,dust=.36,low=0.,scr=.5,dcol=(.36,.30,.22)):
    if scr: t.lay(t.scratches(430,1,6,.83,.02)*m*scr,t.C*1.4+.04,.55,add_h=-3e-5,name='scratches')
    t.smudges(m,smud); t.grime(m,grime,color=(.032,.028,.021)); t.dust(m,dust,low=low,color=dcol); t.lap('done'); t.save(out,name,masks='--masks' in sys.argv)
def badge(w,h,ppm,bg,rows,r=0,edge=None):
    "small sticker: rows of (y, text, size, colour, font)"
    a=Art(w,h,ppm); a.rect(0,0,w,h,bg,r=r); 
    if edge: a.rect(1.2,1.2,w-2.4,h-2.4,None,edge,1.2,r=r)
    for q in rows: a.text(w/2,q[0],q[1],q[2],q[3],q[4] if len(q)>4 else BOLD)
    return a.im
