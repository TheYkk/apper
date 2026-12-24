"""vlib: texture helpers for the second vehicle set, on top of vehlib (first set), texkit and propkit"""
import sys,os; sys.path[:0]=[os.path.expanduser('~/kit'),os.path.dirname(os.path.abspath(__file__))]
from vehlib import *
from propkit import save_opacity,prep as _pp,dec,texels,fingerprints,screws
from genlib import pdist
UP=(0,0,1); MED='BarlowCondensed-Medium'; MONO='ShareTechMono'; STEN='SairaStencilOne'; F2=lambda n:'../fonts2/'+n
def load(pre,seed,sc={},default=.6):
    bk,out,s=sys.argv[1:4]; t=Tex(bk,s,seed=seed); t.rescale(sc.get(s,default)); _pp(t); t.pre=pre; t.out=out; t.setn=s; t.t0=time.time(); return t
def done(t,al=None):
    n=f'{t.pre}_{t.setn.capitalize()}'; t.save(t.out,n,masks='--masks' in sys.argv)
    if al is not None: save_opacity(t,t.out,n,np.clip(al,0,1))
    print(t.setn,'%.1f s'%(time.time()-t.t0),flush=True)
def carpaint(t,m,c,rough=.20,flake=.10,metal=.0):
    t.paint(m,c,rough,var=.035,peel=1.6e-5); n=t.noise(2600,1,401); t.C*=(1+np.asarray(m,f32)*(n-.5)*flake*2)[:,None]; t.M+=np.asarray(m,f32)*metal
def planar(t):
    """2D coordinates in the plane that each texel faces most"""
    a=np.abs(t.N); k=a.argmax(1); X,Y,Z=t.P.T; return np.where(k==0,Y,X),np.where(k==2,Y,Z)
def carbon(t,m,p=.0065,rough=.16):
    m=np.asarray(m,f32)
    if not m.any(): return
    u,v=planar(t); a=(u+v)/p*.7071; b=(u-v)/p*.7071; i=np.floor(a); j=np.floor(b); w=((i+j)%4<2); f=np.where(w,np.abs(a-i-.5),np.abs(b-j-.5)); g=np.where(w,np.sin(b*22),np.sin(a*22)); br=np.where(w,.046,.016)*(1-.45*(f*2)**3)*(1+.10*g)
    t.base(m,(.02,.02,.021),rough,var=.03); t.C+=(np.stack([br,br,br*1.04],1)-t.C)*m[:,None]; t.R+=m*np.where(w,.03,-.02); t.H+=m*(.5-f)*1.5e-5
def mesh(t,m,p=.012,open_=.36,c=(.030,.030,.031),h=1.4e-3):
    """hexagon grille mesh: black holes with raised wire"""
    m=np.asarray(m,f32)
    if not m.any(): return
    u,v=planar(t); x=u/p; y=v/p/1.1547*1.1547; r=np.array([1,1.7320508]); 
    ax=np.mod(x,1)-.5; ay=np.mod(y,1.7320508)-.8660254; bx=np.mod(x-.5,1)-.5; by=np.mod(y-.8660254,1.7320508)-.8660254; q=(ax*ax+ay*ay)<(bx*bx+by*by); gx=np.where(q,ax,bx); gy=np.where(q,ay,by)
    d=np.maximum(np.abs(gx),np.abs(gx)*.5+np.abs(gy)*.8660254); w=ss(open_-.03,open_+.03,d); t.base(m,c,.5,0,var=.1); t.lay(m*(1-w),(.0025,.0025,.0025),.95); t.H+=m*w*h
def cloth(t,m,c,p=.0011,h=1.0e-4,rough=.9,var=.10):
    m=np.asarray(m,f32)
    if not m.any(): return
    t.base(m,c,rough,var=var); u,v=planar(t); t.H+=m*np.sin(u/p*6.283)*np.sin(v/p*6.283)*h; t.C*=(1+m*(t.noise(900,2,402)-.5)*.5)[:,None]
def suede(t,m,c):
    m=np.asarray(m,f32); t.base(m,c,.92,var=.12,grain=6e-5,grain_f=1500); t.lay(m*ss(.45,.7,t.warp(14,.05,2,403).noise(20,4,404))*.35,np.asarray(c,f32)*1.8+.01,.95,name='nap')
def stitch(t,d,m,w=.0011,p=.0065,c=(.8,.2,.03),s=None):
    """stitched seam along the zero line of d; s = coordinate along the seam"""
    m=np.asarray(m,f32); g=1-ss(.0,.003,np.abs(d)); t.H-=m*g*6e-4; k=(1-ss(w*.7,w*1.2,np.abs(np.abs(d)-.0045)))*(np.mod(s/p,1)<.68); t.lay(m*k,c,.7,add_h=3e-4,name='stitching')
def seam(t,d,m,w=.0012,h=8e-4,dark=.7):
    """engraved panel line at d=0"""
    k=(1-ss(w*.5,w*1.3,np.abs(d)))*np.asarray(m,f32); t.H-=k*h; t.lay(k*dark,(.012,.011,.010),.8,name='panel_lines')
def rivets(t,pts,n,m,r=.004,h=9e-4,c=None):
    """painted round rivet heads on a plane: pts = 3D centres"""
    n=np.asarray(n,f32); idx=np.flatnonzero(np.asarray(m)&(t.N@n>.5)); 
    if not len(idx): return
    from scipy.spatial import cKDTree
    d,_=cKDTree(np.asarray(pts,f32)).query(t.P[idx],distance_upper_bound=r*2.2); d=np.minimum(d,r*2.2); k=np.sqrt(np.clip(1-(d/r)**2,0,1)); H=np.zeros(t.n,f32); H[idx]=k*h; t.H+=H; g=np.zeros(t.n,f32); g[idx]=ss(r*2,r*1.05,d)*ss(r*.75,r*1.05,d); t.lay(g*.6,(.02,.018,.015),.8,name='rivet_grime')
    return H/h
def rim_wear(t,m,hub,ri=.24):
    """brake dust, scuffs on the lip"""
    r=np.hypot(t.P[:,1]-hub[1],t.P[:,2]-hub[2]); n=t.noise(30,4,410); t.lay(m*np.clip(ss(.25,.85,t.crev*.7+.7*n)*(1.0-.55*ss(ri*.7,ri,r)),0,1)*.62,(.045,.030,.020),.72,name='brake_dust'); a=t.noise(9,3,411); t.lay(m*ss(ri*1.0,ri*1.03,r)*ss(.52,.60,a+.2*t.edge)*t.scratches(500,411,3,.62)*1.,(.62,.62,.60),.35,1,add_h=-1.2e-4,name='kerb_rash')
def disc_face(t,m,hub,r0=.115,r1=.196):
    r=np.hypot(t.P[:,1]-hub[1],t.P[:,2]-hub[2]); a=np.arctan2(t.P[:,2]-hub[2],t.P[:,1]-hub[1]); fc=(np.abs(t.N[:,0])>.8)*m; t.H+=fc*np.sin(r*5200)*1e-5; t.lay(fc*ss(.3,.7,_ring(r,900))*.35,(.55,.55,.56),.25,1)
    for k in range(4): 
        rr=r0+.016+(r1-r0-.03)*k/3; n=18; b=np.mod(a+k*.09+.0,2*math.pi/n)-math.pi/n; d=np.hypot(r-rr,b*rr); t.lay(fc*(1-ss(.0030,.0036,d)),(.004,.004,.004),.9,.0,add_h=-1.5e-3)
    hot=ss(r0,r1,r)*ss(.4,.7,t.noise(12,3,412)); t.lay(fc*hot*.35*(r<r1),(.20,.17,.26),.3,1,name='heat_tint'); t.rust(m*(1-fc)*ss(.35,.6,t.noise(40,4,413))*.8,.08)
def _ring(r,f): return .5+.5*np.sin(r*f+3*np.sin(r*f*.37))
def tyre_tex(t,m,hub,R,ri,side,brand,size_,w=.255,sipes=72,road=True,hs=.018):
    """sidewall lettering, rings and tread sipes. side = +1 outboard at +X. hub = wheel centre"""
    m=np.asarray(m,bool); rel=t.P-np.asarray(hub,f32); r=np.hypot(rel[:,1],rel[:,2]); a=np.arctan2(rel[:,2],rel[:,1]); x=rel[:,0]*side; fc=np.abs(t.N[:,0])>.6; f=m.astype(f32)
    rm=(R+ri)/2+.004
    for s_,q in((1,1),(-1,-1)): tyre_text(t,m&(rel[:,0]*s_>0),(hub[0]+s_*w/2,hub[1],hub[2]),rm,[(brand,90),(size_,270)],s_,hs,h=1.5e-3)
    for q in(ri+.016,rm-hs*.85,rm+hs*.85,R-.030): t.H+=f*fc*(1-ss(0,.0011,np.abs(r-q)))*7e-4
    t.H+=f*fc*(r>R-.028)*(np.mod(a/(2*math.pi)*180,1)<.5)*6e-4; t.H+=f*fc*(np.abs(r-(ri+.028))<.006)*np.sin(a*260)*2e-4
    tr=f*(np.abs(t.N[:,0])<.75)*(r>R-.016); u=np.mod(a/(2*math.pi)*sipes+np.abs(x)/w*1.9+(x>0)*.5,1); s=(1-ss(.045,.075,np.minimum(u,1-u)))*(np.abs(x)>w*.05); t.H-=tr*s*3.5e-3; t.lay(tr*s*.85,(.006,.006,.006),.95,name='tread_sipes')
    u2=np.mod(a/(2*math.pi)*sipes*2.,1); s2=(1-ss(.03,.05,np.minimum(u2,1-u2)))*(np.abs(x)>w*.30); t.H-=tr*s2*2e-3; return tr,r,x,a
def chips_front(t,m,ydir=-1,amount=.5,y0=-9,c=(.16,.10,.07),f=120,seed=0):
    """stone chips on faces that look forward"""
    fr=np.clip(t.N[:,1]*ydir,0,1)**.6*ss(y0+.9,y0,t.P[:,1]*-ydir) if y0>-9 else np.clip(t.N[:,1]*ydir,0,1)**.6
    d,i=t.cells(f,420+seed); d2,i2=t.cells(f*2.1,421+seed); k=np.maximum((1-ss(.10,.17,d))*(i<amount*fr*1.1),(1-ss(.10,.18,d2))*(i2<amount*fr)); t.lay(m*k,c,.6,0,add_h=-1.1e-4,name='stone_chips'); t.lay(m*k*(i>.5*amount)*(d<.09),(.5,.5,.5),.4,1)
def film(t,m,low,hi,c=(.24,.20,.155),amt=.6,arch=(),rough=.75,seed=0):
    """road film: solid near the sill, sprayed behind the wheels, wiped higher up. arch=[(y,z,r)]"""
    Z=t.P[:,2]; n=t.noise(7,5,430+seed); n2=t.noise(60,4,431+seed); a=ss(hi,low,Z+(n-.5)*(hi-low)*.9)*.9
    for y,z,r in arch: dy=t.P[:,1]-y; q=np.hypot(dy,Z-z); a=np.maximum(a,(1-ss(r,r*(1.9+.7*(dy>0)),q+(n-.5)*.12))*ss(z*1.9,z*.4,Z+(n-.5)*.1)*1.1)
    k=np.clip(a*(.45+.9*n2)+t.crev*.25*(a>.05),0,1)*amt*np.asarray(m,f32); t.lay(k,c,rough,name='road_film'); d,i=t.cells(95,432+seed); s=(1-ss(.10,.22,d))*(i<ss(.0,.8,a+.10))*np.asarray(m,f32)*amt; t.lay(s*.9,np.asarray(c,f32)*.8,.85,add_h=8e-5,name='splatter'); t.M*=1-.8*np.clip(k+s,0,1); return k
def glass_base(t,m,tint=(.012,.018,.020),al=.10):
    t.base(m,tint,.03,0,var=.01,rvar=.005); return np.full(t.n,al,f32)
def frit(t,al,d,m,w=.022,dots=True):
    """black printed border with fading dots; d = distance inside the pane outline (positive inside)"""
    m=np.asarray(m,bool); k=(1-ss(w-.0008,w+.0008,d)); 
    if dots:
        u,v=planar(t); p=.007
        for j in range(4): dd=np.hypot(np.mod(u/p+.5*(j%2),1)-.5,np.mod(v/p,1)-.5); band=(d>w+j*p*.9)&(d<w+(j+1)*p*.9); k=np.maximum(k,band*(1-ss(.36-.07*j,.40-.07*j,dd)))
    k=k*m; t.lay(k,(.004,.004,.004),.12,name='frit'); return np.maximum(al,k*.985)
def glass_dirt(t,al,m,c=(.40,.34,.25),amt=1.,wipe=None,seed=0):
    n=t.noise(4,5,440+seed); n2=t.noise(70,3,441+seed); f=(.03+.15*ss(.45,.8,n)+.07*(n2-.5))*amt; 
    if wipe is not None: f=f*(1-.8*wipe)+.10*amt*(1-wipe)*ss(.3,.7,n)
    f=np.clip(f,0,.7)*m; t.lay(f,c,.55,name='dust_film'); al=np.maximum(al,al+(1-al)*f*.75); s=(1-ss(.10,.22,t.cells(85,442+seed)[0]))*ss(.55,.75,t.noise(8,3,443+seed))*m*amt; t.lay(s*.8,np.asarray(c,f32)*.6,.8,name='flecks'); return np.maximum(al,s*.7)
def screen(t,m,art,c,n,up,w,emis=.9,rx=None):
    t.lay(np.asarray(m,f32),(.004,.004,.006),.10); t.decal(art.im,c,n,up,w,m=m,depth=.02,rough=.10); t.Em[m]=t.C[m]*emis
def led(t,m,c,e=1.,p=None):
    m=np.asarray(m,f32); 
    if not m.any(): return
    t.lay(m,c,.12,0); i=m>0; t.Em[i]=np.asarray(c,f32)*e
def center(t,rx,cond=None):
    m=t.part(rx); m=m if cond is None else m&cond; q=t.P[m]; return m,(q.min(0)+q.max(0))/2 if len(q) else np.zeros(3)
_at=Art.text
def _fit(s,x,y,t,size,fill='#fff',f='BarlowCondensed-Bold',anchor='mm'):
    """shrinks a line that would run off its canvas"""
    from texkit import font
    if anchor=='mm':
        w=font(f,int(size*s.k*1.35)).getlength(t)/s.k; r=2*min(x,s.im.width/s.k-x)*.97
        if w>r>0: size=size*r/w
    _at(s,x,y,t,size,fill,f,anchor)
Art.text=_fit
