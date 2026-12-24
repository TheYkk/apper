"""extra texturing layers on top of texkit: wrapped decals, many-coat enamel, rust bleeds, warning art"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
from texkit import _fbm
MED='BarlowCondensed-Medium'; MONO='ShareTechMono'; STEN='SairaStencilOne'; MARK='PermanentMarker'; BOLD='BarlowCondensed-Bold'
f=lambda m:np.asarray(m,f32)
class STex(Tex):
    def __init__(s,bk,setn,seed=0,size=.7):
        super().__init__(bk,setn,seed); s.rescale(.7/size); s.sz=size/.7; s.side=np.sqrt(np.clip(1-s.N[:,2]**2,0,1)); s.t0=time.time()
        cnt=np.maximum(np.bincount(s.pid,minlength=len(s.parts)+1),1); s.ctr=np.stack([np.bincount(s.pid,s.P[:,i],minlength=len(s.parts)+1)/cnt for i in range(3)],1)[s.pid].astype(f32)
    def lap(s,n): print(s.k,n,'%.1f'%(time.time()-s.t0),flush=True)
    def cyl(s,im,az,z,R,w,h=None,c=(0,0),**k):
        "decal wrapped on a vertical cylinder with axis c; az in degrees from front (-Y) toward +X"
        P,N=s.P,s.N; x=P[:,0]-c[0]; y=P[:,1]-c[1]; th=np.arctan2(x,-y); a=th-math.radians(az); a=(a+np.pi)%(2*np.pi)-np.pi; sn,cs=np.sin(th),np.cos(th)
        s.P=np.stack([a*R,R-np.hypot(x,y),P[:,2]],1).astype(f32); s.N=np.stack([N[:,0]*cs+N[:,1]*sn,-(N[:,0]*sn-N[:,1]*cs),N[:,2]],1).astype(f32)
        k.setdefault('depth',.03); s.decal(im,(0,0,z),(0,-1,0),(0,0,1),w,h,**k); s.P,s.N=P,N
    def bleed(s,pts,width,length,amt=.8,color=(.235,.075,.018),seed=0,m=1.,blob=.014,name='rust_bleed',rough=.72):
        "stains that start at a point, pool and run down in threads"
        k_=1/s.sz; X,Y,Z=s.P.T; thr=s.noise(210,2,300+seed,sq=(1,1,.05)); wob=s.noise(30,3,310+seed); rng=np.random.default_rng(seed); tot=np.zeros(s.n,f32)
        for p in pts:
            L=length*rng.uniform(.45,1.25); i=np.flatnonzero((np.abs(X-p[0])<width*2.5+blob)&(np.abs(Y-p[1])<width*2.5+blob+.02)&(Z<p[2]+blob)&(Z>p[2]-L*1.3))
            if not len(i): continue
            dz=p[2]-Z[i]; h=np.hypot(X[i]-p[0],(Y[i]-p[1])*.8)+(wob[i]-.5)*width*.8; k=np.clip(dz/L,0,1.3)
            q=(1-ss(width*(.45+.25*k),width*(.95+.5*k),h))*(1-ss(.35,1.10,k+(thr[i]-.5)*1.1))*(dz>-.002)*(.30+.95*ss(.40,.58,thr[i]))
            b=1-ss(.3,1,np.sqrt(h**2+dz**2)/blob*(.7+.6*wob[i])); tot[i]=np.maximum(tot[i],np.maximum(q,b*.9)*rng.uniform(.75,1.))
        v=(.75+.5*s.noise(150,3,320+seed))[:,None]; q=np.clip(tot*amt*m,0,.95); s.lay(q,np.asarray(color,f32)*v,rough,0,add_h=1.5e-5,name=name); return q
    def enamel(s,m,olds,amount,bias=0.,flat=.30,thick=2.3e-4,rust=.8,seed=0,iron=(.20,.185,.175)):
        "several repaints: nested chips step down through older coats, then iron and rust"
        w=s.warp(70,.007,2,40+seed); n1=w.noise(34,4,41+seed); n2=w.noise(170,3,42+seed); big=s.noise(6,3,43+seed); n3=w.noise(62,3,47+seed)
        e=s.edge*(.42+.70*n1)+(n2-.5)*.34+(big-.5)*.75+bias; fl=(n3-.5)*1.15+(w.noise(23,3,44+seed)-.5)*.75+(n2-.5)*.24+(big-.5)*.75+bias*.8
        T=1.02-amount*.72; fr=np.maximum(e,fl+.5*flat)-T; ox=s.noise(48,3,48+seed); k=len(olds)
        lip=ss(-.030,-.004,fr)*(1-ss(-.002,.010,fr))*m; s.H+=lip*3.5e-5; s.lay(lip*.35,s.C*1.35+.03,.5)
        for i,c in enumerate(olds):
            a=ss(0,.016,fr-i*(.020+.050*ss(.35,.65,ox if i%2 else 1-ox)))*m; s.lay(a,np.asarray(c,f32)*(.80+.40*s.noise(70,3,50+i+seed))[:,None],.60,0,add_h=-thick,name='coat_%d'%(i+1))
        b=ss(0,.018,fr-.034-.034*(k-1))*m; s.lay(b,np.array(iron,f32)*(.7+.6*n2)[:,None],.42,.9,add_h=-thick*.6,name='bare_metal')
        r=ss(.0,.09,fr-.036-.034*(k-1)+(s.noise(90,3,55+seed)-.5)*.14)*m*rust; s.rust(r,.10,'chip_rust',h=1.3e-4)
        halo=ss(-.13,-.004,fr)*(1-ss(0,.02,fr))*m*ss(.40,.70,s.noise(26,3,56+seed))*min(1,rust*1.2); s.lay(halo*.42,(.17,.055,.016),.62,name='rust_halo'); return b
    def streaks(s,m,color,amt=.5,width=90,length=.04,lo=.55,hi=.72,rough=.6,seed=0,name='water_streaks'):
        w=s.warp(12,.01,2,60+seed); v=w.noise(width,3,61+seed,sq=(1,1,length)); g=s.noise(7,3,62+seed); s.lay(ss(lo,hi,v+(g-.5)*.35)*s.side*m*amt,color,rough,name=name)
    def rubs(s,m,color,amt=.5,z0=None,seed=0,f_=55,name='scuffs',rough=.6):
        "long horizontal rub marks from handling"
        w=s.warp(8,.02,2,400+seed); v=w.noise(f_*4,2,401+seed,sq=(.05,.05,1)); g=s.noise(9,3,402+seed); s.lay(ss(.58,.75,v+(g-.5)*.5)*m*amt,color,rough,name=name)
    def oilfilm(s,m,amt=1.,tint=(.020,.012,.006),name='oil'):
        "wet oil: darkens what is under it, smooths and fills relief, grit sticks in it"
        m=np.clip(m,0,1)*amt; g=s.noise(420,2,501); s.lay(m*.95,np.asarray(tint,f32)*.8+s.C*.05,.07+.08*g,0,name=name); s.H*=1-.75*m; gr=ss(.66,.74,g)*m; s.lay(gr*.25,(.10,.075,.045),.6,add_h=4e-5)
    def edgewear(s,m,color=(.62,.61,.58),amt=.8,rough=.25,name='edge_polish'): s.lay(np.clip(s.edge*(.3+.95*s.noise(55,3,520))*amt,0,1)*m,color,rough,1,name=name)
_Art=Art
class Art(_Art):
    "text shrinks to stay inside the artwork"
    def text(s,x,y,t,size,fill='#fff',f=BOLD,anchor='mm'):
        W=s.im.width/s.k; w=font(f,max(4,int(size*s.k*1.35))).getlength(t)/s.k; av={'m':2*min(x,W-x),'l':W-x,'r':x}[anchor[0]]-.02*W; super().text(x,y,t,size*min(1,max(av,1)/max(w,.01)),fill,f,anchor)
def arctext(a,cx,cy,r,txt,size,a0=0,fill='#fff',f_=BOLD,flip=False,track=1.12):
    ft=font(f_,int(size*a.k*1.35)); ws=[ft.getlength(c)/a.k*track for c in txt]; x=-sum(ws)/2
    for c,w in zip(txt,ws):
        an=(x+w/2)/r*(-1 if flip else 1)+math.radians(a0); x+=w; S=int(size*a.k*2.4); g=Image.new('RGBA',(S,S)); ImageDraw.Draw(g).text((S/2,S/2),c,fill=fill,font=ft,anchor='mm')
        g=g.rotate(-math.degrees(an)+(180 if flip else 0),resample=Image.BICUBIC); a.im.alpha_composite(g,(int((cx+r*math.sin(an))*a.k-S/2),int((cy-r*math.cos(an))*a.k-S/2)))
def fit(a,x,y,q,size,fill,f_,w,anchor='lm'):
    W=font(f_,int(size*a.k*1.35)).getlength(q)/a.k; a.text(x,y,q,size*min(1,w/max(W,.1)),fill,f_,anchor)
def barcode(a,x,y,w,h,seed=1,fg='#111'):
    r=np.random.default_rng(seed); p=x
    while p<x+w: b=r.choice([.35,.35,.7,1.05]); a.rect(p,y,min(b,x+w-p),h,fg); p+=b+r.choice([.35,.7,.7])
def ghs(a,x,y,r,kind):
    "red diamond pictogram"
    D=lambda q:[(x,y-q),(x+q,y),(x,y+q),(x-q,y)]; a.poly(D(r),'#c8171c'); a.poly(D(r*.84),'#f4f3ee'); K='#111'
    if kind=='!': a.poly([(x-.09*r,y-.48*r),(x+.09*r,y-.48*r),(x+.05*r,y+.12*r),(x-.05*r,y+.12*r)],K); a.circ(x,y+.30*r,.09*r,K)
    elif kind=='flame': a.poly([(x+u*r,y+v*r) for u,v in((-.02,-.55),(.16,-.28),(.13,-.08),(.24,-.20),(.30,.05),(.22,.28),(.08,.36),(-.10,.36),(-.25,.24),(-.29,.02),(-.18,-.18),(-.13,-.02),(-.06,-.28))],K); a.poly([(x+u*r,y+v*r) for u,v in((0,.02),(.10,.18),(.06,.30),(-.06,.30),(-.11,.18))],'#f4f3ee'); a.rect(x-.30*r,y+.42*r,.60*r,.05*r,K)
    elif kind=='env':
        a.line([(x-.05*r,y+.25*r),(x-.02*r,y-.38*r)],K,.07*r); a.line([(x-.03*r,y-.12*r),(x-.22*r,y-.30*r)],K,.05*r); a.line([(x-.03*r,y-.05*r),(x+.14*r,y-.25*r)],K,.05*r); a.line([(x-.5*r,y+.27*r),(x+.5*r,y+.27*r)],K,.05*r); a.poly([(x+.08*r,y+.12*r),(x+.30*r,y+.02*r),(x+.42*r,y+.12*r),(x+.30*r,y+.22*r)],K); a.poly([(x+.40*r,y+.12*r),(x+.50*r,y+.04*r),(x+.50*r,y+.20*r)],K)
    elif kind=='gas':
        R=lambda u,v:(x+(u*.819-v*-.574)*r,y+(u*-.574+v*.819)*r); a.poly([R(-.44,-.14),R(.22,-.14),R(.33,-.07),R(.44,-.05),R(.44,.05),R(.33,.07),R(.22,.14),R(-.44,.14)],K); a.line([R(.47,-.09),R(.47,.09)],K,.05*r)
def torn(im,seed=0,amt=.03):
    "ragged paper edge"
    a=np.asarray(im.convert('RGBA')).copy(); H,W=a.shape[:2]; y,x=np.mgrid[0:H,0:W].astype(f32); P=np.stack([x.ravel()/W,y.ravel()/W,np.zeros(H*W,f32)],1).astype(f32); n=_fbm(P,14.,14.,1.,4,seed+3,.6).reshape(H,W); d=np.minimum(np.minimum(x,W-1-x),np.minimum(y,H-1-y))/W; a[...,3]=np.where(d<np.clip((n-.55)*amt*9,0,1),0,a[...,3]); return Image.fromarray(a)
