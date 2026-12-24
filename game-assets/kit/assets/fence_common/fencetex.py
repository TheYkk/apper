"""texture layers for the fence set, on top of road_common/roadtex.py: solid wood with real board space, gilding, wrought iron"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from roadtex import *
from texkit import _fbm
def fbmc(B,fq,o=3,seed=0,gain=.55): return _fbm(np.ascontiguousarray(B.astype(f32)),float(fq[0]),float(fq[1]),float(fq[2]),o,seed,gain)
def board_space(t,m):
    "per part coordinates: along the board, across, through the thickness (metres), from the main axes of each part"
    B=np.zeros((t.n,3),f32); E=np.zeros(t.n,f32); I=np.flatnonzero(m); o=I[np.argsort(t.pid[I],kind='stable')]; pp=t.pid[o]; cut=np.flatnonzero(np.diff(pp))+1
    for ii in np.split(o,cut):
        if len(ii)<20: continue
        P=t.P[ii].astype(np.float64); s=P[::max(1,len(P)//6000)]; q=s-s.mean(0); _,v=np.linalg.eigh(q.T@q); v=v[:,::-1]; v[:,2]=np.cross(v[:,0],v[:,1]); b=(P-s.mean(0))@v; k=int(t.pid[ii[0]]); B[ii]=b; E[ii]=np.minimum(b[:,0]-b[:,0].min(),b[:,0].max()-b[:,0])
        t._ax=getattr(t,'_ax',{}); t._ax[k]=v
    return B,E
def wood(t,m,light=(.42,.27,.14),dark=(.20,.105,.045),grey=.5,ring=.0052,saw=1.,seed=0,knots=2.2,weather=None):
    "solid sawn softwood: growth rings with end grain, knots, fibres, checks, saw marks, silver-grey weathering"
    if not m.any(): return None
    B,E=board_space(t,m); q,v,w=B.T; pid=t.pid; n_=int(pid.max())+1; rg=np.random.default_rng(seed+9); of=rg.uniform(-1,1,(n_,4)).astype(f32); o=of[pid]; S=B+o[:,:3]*np.array((40,3,3),f32); mm=f(m)
    warp=(fbmc(S,(1.6,9,9),3,seed+1)-.5)*.030+(fbmc(S,(7,30,30),2,seed+2)-.5)*.006; kn=np.zeros(t.n,f32); kr=np.zeros(t.n,f32); lift=np.zeros(t.n,f32)
    for p in np.unique(pid[m]):
        ii=np.flatnonzero((pid==p)&m); L=np.ptp(q[ii]); Wd=np.ptp(v[ii])
        for _ in range(rg.poisson(knots*L)):
            qk,vk,rk=rg.uniform(q[ii].min(),q[ii].max()),rg.uniform(-.42,.42)*Wd,rg.uniform(.005,.013); d=np.hypot((q[ii]-qk)/1.35,v[ii]-vk); lift[ii]+=.018*np.sign(v[ii]-vk+1e-6)*np.exp(-(np.hypot((q[ii]-qk)/3.2,v[ii]-vk)/(rk*2.6))**2); kn[ii]=np.maximum(kn[ii],1-ss(.82,1.05,d/rk)); kr[ii]=np.where(d<rk*1.1,d,kr[ii])
    r=np.hypot(v+o[:,1]*.09+warp+lift*.4,w+.045+o[:,2]*.03+warp*.6); ph=(r/ring*(1+.25*o[:,3]))%1; late=ss(.30,.88,ph)*(1-ss(.93,1.,ph)); fib=fbmc(S,(9,620,620),3,seed+3); fi2=fbmc(S,(2.2,150,150),3,seed+4)
    tone=(1+.30*o[:,3])*(.80+.40*fi2)*(.86+.28*fib); C=(np.asarray(light,f32)*(1-.0*late)[:,None]*(1-late[:,None])+np.asarray(dark,f32)*late[:,None])*tone[:,None]; C=C*(1+.10*o[:,:1]*np.array((1,.2,-.6),f32)); t.lay(mm,C,.70,0); t.R+=mm*(fib-.5)*.18
    t.H+=mm*(late*1.1e-4+(fib-.5)*2.6e-4+(fi2-.5)*2.0e-4)
    if saw: sm=ss(.45,.65,fbmc(S,(3,12,12),2,seed+5)); t.H+=mm*sm*saw*7e-5*np.sin(2*np.pi*(q*330+v*22+2*fi2)); t.lay(mm*sm*.10*(np.sin(2*np.pi*(q*330+v*22+2*fi2))>.4),(.12,.07,.035),.8)
    t.lay(kn*mm*.92,np.array((.115,.048,.016),f32)*(.65+.7*(((kr/.0016)%1)>.5))[:,None],.48,name='knots'); t.lay(mm*ss(.0,.5,kn)*(1-kn)*2.2,(.055,.022,.008),.6,name='knot_ring'); t.H+=kn*2.2e-4
    ck=np.abs(fbmc(S,(1.5,46,46),2,seed+6)-.5); endk=np.exp(-E/.07); c=(1-ss(.003,.013+.014*endk,ck))*ss(.50,.60,fbmc(S,(1.1,7,7),2,seed+7)+.32*endk)*mm; t.lay(c*.92,(.028,.017,.010),.9,add_h=-1.1e-3,name='checks')
    eg=mm*ss(.55,.8,np.abs(_along(t,m)))      # end grain drinks water: darker, coarser
    t.lay(eg*.45,(.13,.075,.035),.85,name='end_grain'); t.H+=eg*(fbmc(S,(500,500,500),2,seed+8)-.5)*4e-4
    if grey:
        g=mm*np.clip(grey*(.45+1.1*ss(.30,.70,fbmc(S,(2.5,16,16),4,seed+10)))*(weather if weather is not None else 1),0,.93); t.lay(g,np.array((.265,.25,.225),f32)*(.55+.55*fib+.35*(1-late))[:,None],.86,name='silver_grey')
        t.lay(mm*ss(.60,.74,fbmc(S,(9,60,60),4,seed+11))*.45*(weather if weather is not None else 1),(.05,.047,.042),.9,name='black_mould')
    t.B,t.E=B,E; return late
def _along(t,m):
    a=np.zeros(t.n,f32); I=np.flatnonzero(m); ax=np.zeros((int(t.pid.max())+1,3),f32)
    for k,v in t._ax.items(): ax[k]=v[:,0]
    a[I]=(t.N[I]*ax[t.pid[I]]).sum(1); return a
def nail_stains(t,pts,m,r=.011,run=.05,amt=.75,seed=0):
    "blue-black iron stain in the wood round each nail, drawn out along the grain and down"
    from scipy.spatial import cKDTree
    I=np.flatnonzero(m); 
    if not len(I) or not len(pts): return
    tr=cKDTree(np.asarray(pts)); d,j=tr.query(t.P[I],distance_upper_bound=run*1.6); ok=np.isfinite(d); I,d,j=I[ok],d[ok],j[ok]; pts=np.asarray(pts,f32); D=t.P[I]-pts[j]; ax=np.zeros((int(t.pid.max())+1,3),f32)
    for k,v in t._ax.items(): ax[k]=v[:,0]
    al=np.abs((D*ax[t.pid[I]]).sum(1)); pe=np.sqrt(np.maximum((D**2).sum(1)-al**2,0)); n=t.noise(60,4,700+seed)[I]; e=np.hypot(al/3.2,pe)/r+(n-.5)*1.5; dn=(D[:,2]<0)*np.hypot(D[:,0],D[:,1])/(r*.55)+np.where(D[:,2]<0,-D[:,2]/run,9)+(n-.5)*.9
    a=np.zeros(t.n,f32); a[I]=np.maximum(1-ss(.35,1.,e),.75*(1-ss(.4,1.1,dn))); t.lay(a*amt,(.034,.030,.030),.8,name='nail_stain'); b=np.zeros(t.n,f32); b[I]=1-ss(.2,.55,e); t.lay(b*.6,(.17,.06,.02),.8,name='nail_rust')
def gild(t,m,amt=.45,base=(.60,.36,.10)):
    "old gold paint over red primer"
    t.paint(f(m),base,.30,var=.12); t.M+=(.85-t.M)*f(m); t.H+=m*(t.noise(200,3,740)-.5)*1.2e-4; t.lay(f(m)*ss(.35,.72,t.noise(14,4,741)+.35*t.crev)*.75,(.14,.075,.025),.55,.35,name='gold_tarnish'); t.enamel(f(m),(hexc('#6e2415'),hexc('#2b2d2c')),amt,bias=0,flat=.36,thick=1.2e-4,rust=.9,seed=20)
