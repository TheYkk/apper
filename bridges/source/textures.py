"""Tileable PBR sets (albedo, normal GL, ORM). Procedural; photo sets dropped in tex_src/ override (see photo.py)."""
import numpy as np, sys, os
from PIL import Image
from scipy import ndimage as nd
O='/home/user/br/tex/'
N=2048
def noise(n,lo,hi,seed,p=1.0,ax=1.0,ay=1.0):
    r=np.random.default_rng(seed); f=np.fft.rfft2(r.standard_normal((n,n)).astype(np.float32))
    ky=np.fft.fftfreq(n)[:,None]*n*ay; kx=np.fft.rfftfreq(n)[None]*n*ax
    k=np.hypot(kx,ky); k[0,0]=1
    f*=np.where((k>=lo)&(k<=hi),k**-p,0); a=np.fft.irfft2(f,(n,n)); return (a/a.std()).astype(np.float32)
def normal(h,strength):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*strength; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*strength
    n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return n
def save(name,rgb,h,s,rough,metal=0,ao=None):
    Image.fromarray((np.clip(rgb,0,1)*255).astype(np.uint8)).save(O+name+'_alb.jpg',quality=90,subsampling=0)
    Image.fromarray(((normal(h,s)*.5+.5)*255).astype(np.uint8)).save(O+name+'_nrm.jpg',quality=92,subsampling=0)
    if ao is None: ao=np.clip(1+1.2*(h-nd.gaussian_filter(h,12,mode='wrap')),.35,1)
    z=np.ones_like(h)
    Image.fromarray((np.dstack([np.clip(ao,0,1),np.clip(rough,.05,1),np.clip(z*metal,0,1)])*255).astype(np.uint8)).save(O+name+'_orm.jpg',quality=88)
    print(name,flush=True)
g=lambda v,c:v[...,None]*np.array(c,np.float32)
yy,xx=np.mgrid[0:N,0:N].astype(np.float32)/N

def paint(name,rivet):
    st=noise(N,2,260,1,.8,ax=.12,ay=1.6) if False else noise(N,2,300,1,.9,ax=.08,ay=1.)   # vertical run-off streaks
    mac=noise(N,1,10,2,1.); fine=noise(N,150,900,3,.3)
    h=.5+.012*fine+.02*noise(N,4,40,4,1.)
    v=.90+.022*mac+.022*st+.006*fine
    wear=noise(N,6,400,5,1.1)+.5*st
    rust=np.clip((wear-2.7)*1.2,0,1)
    if rivet: # plate seams every 1/4 tile, rivet rows either side
        seam=np.zeros((N,N),np.float32); riv=np.zeros((N,N),np.float32)
        P=N//4; R=9; S=32
        ky,kx=np.mgrid[-R:R+1,-R:R+1]; dome=np.sqrt(np.clip(1-(kx**2+ky**2)/R**2,0,1)).astype(np.float32)
        def put(cy,cx): 
            ys=(np.arange(cy-R,cy+R+1))%N; xs=(np.arange(cx-R,cx+R+1))%N; riv[np.ix_(ys,xs)]=np.maximum(riv[np.ix_(ys,xs)],dome)
        for i in range(2):
            c=i*N//2; seam[:, (np.arange(c-2,c+2))%N]=1; seam[(np.arange(c-2,c+2))%N,:]=1
            h[:, (np.arange(c-70,c))%N]+=.05; h[(np.arange(c-70,c))%N,:]+=.05
            for t in range(0,N,S*2):
                for d in (-50,-20,26): put(t+S//2,c+d); put(c+d,t+S//2)
        h=h+.28*riv-.10*seam; v=v-.20*seam+.03*riv
        rust=np.clip(rust+.55*seam*np.clip(noise(N,3,60,8,.8)-.3,0,1),0,1)
        halo=nd.gaussian_filter(riv,7,mode='wrap'); v-=.10*np.clip(halo-riv,0,1)
    else:
        for i in range(1):
            for ax in (0,1):
                idx=np.arange(-3,3)%N
                if ax: h[:,idx]+=.05; v[:,idx]-=.05
                else: h[idx,:]+=.05; v[idx,:]-=.05
    rgb=g(v,(1,.995,.985)); rc=np.array([.42,.24,.14]); rgb=rgb*(1-.75*rust[...,None])+rc*.75*rust[...,None]
    save(name,rgb,h,9 if rivet else 5,.46+.05*mac+.06*st*.5+.35*rust,0)

def concrete():
    f=noise(N,60,1000,11,.55); m=noise(N,1,14,12,1.1); st=noise(N,2,260,13,.9,.06,1)
    pores=np.clip(noise(N,120,420,14,.0)-2.9,0,1)
    h=.5+.03*f+.03*noise(N,8,70,15,1); v=.76+.016*f+.018*m+.022*st
    for i in range(4):                                   # formwork lifts (tile/4) + panel joints (tile/2) + tie holes
        r=(np.arange(-3,3)+i*N//4)%N; h[r,:]-=.12; v[r,:]-=.07
        v[i*N//4:(i+1)*N//4]+= [.012,-.014,.02,-.012][i]
    for i in range(2):
        c=(np.arange(-3,3)+i*N//2)%N; h[:,c]-=.10; v[:,c]-=.05
    rr=9
    for a in range(4):
        for bb in range(4):
            cy=a*N//4+N//8; cx=bb*N//4+N//8; d=np.hypot(yy[cy-20:cy+20,cx-20:cx+20]*N-cy,xx[cy-20:cy+20,cx-20:cx+20]*N-cx)
            k=np.clip((rr-d)/3,0,1); h[cy-20:cy+20,cx-20:cx+20]-=.35*k; v[cy-20:cy+20,cx-20:cx+20]-=.25*k
    h-=.4*pores; v-=.18*pores
    save('concrete',g(v,(1,.975,.93)),h,7,.84+.03*f,0)

def ashlar(name,courses,wmin,wmax,cols,rough_h,seed,joint=3,jcol=.55,bev=9,var=.07):
    r=np.random.default_rng(seed); h=np.zeros((N,N),np.float32); tone=np.zeros((N,N,3),np.float32); jm=np.zeros((N,N),np.float32)
    e=np.cumsum(r.uniform(*courses,60)); k=max(2,int(round(N/np.mean(courses)))); e=np.concatenate([[0],np.cumsum(r.uniform(*courses,k))]); e=(e/e[-1]*N).round().astype(int)
    for a,b in zip(e[:-1],e[1:]):
        n=int(round(N/((wmin+wmax)/2))); w=np.concatenate([[0],np.cumsum(r.uniform(wmin,wmax,n))]); w=(w/w[-1]*N).round().astype(int); off=r.integers(0,N)
        ys=np.arange(a,b); 
        for c,d in zip(w[:-1],w[1:]):
            xs=np.arange(c,d); H,W=b-a,d-c
            dd=np.minimum(np.minimum(np.arange(H),np.arange(H)[::-1])[:,None],np.minimum(np.arange(W),np.arange(W)[::-1])[None]).astype(np.float32)
            p=np.clip((dd-joint)/bev,0,1); p=p*(2-p); ix=np.ix_(ys,(xs+off)%N)
            tl=r.normal(0,.05,2); h[ix]=p*(.8+r.uniform(-.12,.12))+p*(tl[0]*np.linspace(-1,1,H)[:,None]+tl[1]*np.linspace(-1,1,W)[None])
            base=np.array(cols[r.integers(len(cols))])*(1+r.normal(0,var)); tone[ix]=base; jm[ix]=dd<joint
    f=noise(N,40,900,seed+1,.6); m=noise(N,6,60,seed+2,1.); mac=noise(N,1,8,seed+3,1); st=noise(N,2,200,seed+4,.9,.08,1)
    h=h+(rough_h*f+rough_h*1.3*m)*(1-jm)+.02*f*jm
    v=(1+.05*f+.04*m+.035*mac+.03*st)[...,None]; j=nd.gaussian_filter(jm,1.2,mode='wrap')[...,None]
    rgb=tone*v; rgb=rgb*(1-j)+np.array([.50,.48,.44])*jcol/.55*(1+.06*f[...,None])*j
    save(name,rgb,h,6,.85+.04*f,0)

def slate():
    ashlar('slate',(85,86),120,140,[(.27,.29,.32),(.31,.33,.36),(.24,.26,.30),(.33,.33,.37)],.03,41,2,.12,4,.08)
def asphalt():
    f=noise(N,250,1000,21,.0); m=noise(N,2,20,22,1); 
    h=.5+.07*f; v=.235+.030*f+.012*m
    cr=np.abs(noise(N,3,40,24,1.2)); crack=np.clip(1-cr/.012,0,1)*(noise(N,1,5,25,1)>.9); v-=.07*crack; h-=.2*crack
    save('asphalt',g(v,(1,1,1.01)),h,5,.88+.03*f,0)
def ballast():
    r=np.random.default_rng(5); n=9000; pts=r.uniform(0,N,(n,2)); from scipy.spatial import cKDTree
    t=cKDTree(pts,boxsize=N); q=np.stack([yy.ravel()*N,xx.ravel()*N],1); d,i=t.query(q,k=2,workers=4)
    e=(d[:,1]-d[:,0]).reshape(N,N).astype(np.float32); c=r.normal(1,.16,n)[i[:,0]].reshape(N,N)
    h=np.clip(e/9,0,1); v=(.40*c*(.35+.65*h)+.015*noise(N,80,900,6,.3)).astype(np.float32); save('ballast',g(v,(1,.96,.90)),h,4,.9*np.ones_like(h),0)
JOBS={'paint':lambda:paint('paint',0),'rivet':lambda:paint('rivet',1),'concrete':concrete,
 'granite':lambda:ashlar('granite',(200,212),380,440,[(.60,.585,.56),(.55,.54,.52),(.64,.62,.585),(.58,.55,.51)],.035,31),
 'limestone':lambda:ashlar('limestone',(110,165),170,330,[(.64,.57,.45),(.61,.53,.41),(.67,.60,.48),(.58,.51,.41),(.63,.57,.47)],.06,32,4,.5,14,.055),
 'greystone':lambda:ashlar('greystone',(130,170),210,380,[(.57,.53,.46),(.53,.50,.44),(.61,.57,.49),(.55,.50,.42)],.09,33,4,.45,16,.055),
 'slate':slate,'asphalt':asphalt,'ballast':ballast}
def road(name,width,length,lines,src='asphalt',tile=6.):
    """lines: (y_m from left edge, width_m, dash_on or 0, dash_period, colour)"""
    a=np.asarray(Image.open(O+src+'_alb.jpg')).astype(np.float32)/255; n=np.asarray(Image.open(O+src+'_nrm.jpg')); o=np.asarray(Image.open(O+src+'_orm.jpg'))
    ix=((np.arange(N)/N*width/tile*N).astype(int))%N; reps=round(length/tile); iy=((np.arange(N)/N*reps*N).astype(int))%N; g_=np.ix_(iy,ix)
    al=a[g_].copy(); nn=n[g_]; oo=o[g_].copy(); X=(np.arange(N)+.5)/N*width; Y=(np.arange(N)+.5)/N*length
    al*=(1+.035*noise(N,1,30,77,1.,.05,1))[...,None]
    wearn=noise(N,20,500,78,.5)
    for y,w,on,per,col in lines:
        mx=np.clip((w/2-np.abs(X-y))/(width/N)+.5,0,1)[None]; my=np.ones(N) if not on else ((Y%per)<on).astype(float)
        k=(mx*my[:,None]*np.clip(.92-.25*np.clip(wearn-.8,0,1),0,1))[...,None]; al=al*(1-k)+np.array(col)*k; oo[...,1]=(oo[...,1]*(1-k[...,0])+165*k[...,0]).astype(np.uint8)
    Image.fromarray((np.clip(al,0,1)*255).astype(np.uint8)).save(O+name+'_alb.jpg',quality=90,subsampling=0); Image.fromarray(nn).save(O+name+'_nrm.jpg',quality=90); Image.fromarray(oo).save(O+name+'_orm.jpg',quality=88); print(name,flush=True)
W=(.86,.86,.84); Y_=(.85,.62,.12)
def lanes(total,edges,dashes,solid=(),extra=()): return [(e,.2,0,1,W) for e in edges]+[(d,.15,4,12,W) for d in dashes]+list(extra)
ROADS={
 'road_canakkale':(15.0,24,lanes(15,[.6,14.4-2.6],[.6+3.75,.6+7.5])),
 'road_15july':(28.0,24,lanes(28,[.5,13.7,14.3,27.5],[.5+3.3,.5+6.6,.5+9.9,14.3+3.3,14.3+6.6,14.3+9.9])),
 'road_yss':(17.0,24,lanes(17,[.8,15.8],[.8+3.75,.8+7.5,.8+11.25])),
 'road_goldengate':(18.9,24,lanes(18.9,[],[3.15,6.3,12.6,15.75],extra=[(9.3,.12,0,1,Y_),(9.6,.12,0,1,Y_)])),
 'road_sydney':(24.0,24,lanes(24,[.4,23.6],[3.3,6.25,9.2,12.1,15.,17.9,20.8])),
 'road_tower':(9.8,24,lanes(9.8,[.3,9.5],[],extra=[(4.9,.12,4,6,W)])),
 'road_millau':(12.0,24,lanes(12,[1.,8.4],[4.7]))}
if __name__=='__main__':
    for k in sys.argv[1:]:
        if k in JOBS: JOBS[k]()
        elif k=='roads':
            for n,(w,l,li) in ROADS.items(): road(n,w,l,li)
