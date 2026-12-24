"""Procedural architecture kit. Z up, metres, model front faces -Y (glTF +Z)."""
import numpy as np, math, json, struct, os
from contextlib import contextmanager
import mapbox_earcut as earcut
from materials import MATS
pi=math.pi; tau=2*pi
def rot(a):
    c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def T(x=0,y=0,z=0,rz=0,s=1,rx=0,ry=0):
    m=np.eye(4); R=rot(rz)
    if rx: c,q=math.cos(rx),math.sin(rx); R=R@np.array([[1,0,0],[0,c,-q],[0,q,c]])
    if ry: c,q=math.cos(ry),math.sin(ry); R=R@np.array([[c,0,q],[0,1,0],[-q,0,c]])
    sc=np.array(s if hasattr(s,'__len__') else [s]*3,float)
    m[:3,:3]=R*sc; m[:3,3]=[x,y,z]; return m
def edge(p,q,z=0):
    """frame with local x along p->q, local -y outward for CCW footprints"""
    return T(p[0],p[1],z,math.atan2(q[1]-p[1],q[0]-p[0])), math.hypot(q[0]-p[0],q[1]-p[1])
def rect(cx,cy,sx,sy): return [(cx-sx/2,cy-sy/2),(cx+sx/2,cy-sy/2),(cx+sx/2,cy+sy/2),(cx-sx/2,cy+sy/2)]
def ngon(n,r,a0=0,cx=0,cy=0,sy=1): return [(cx+r*math.cos(a0+tau*i/n),cy+sy*r*math.sin(a0+tau*i/n)) for i in range(n)]
def area(p):
    p=np.asarray(p,float); x,y=p[:,0],p[:,1]; return .5*np.sum(x*np.roll(y,-1)-y*np.roll(x,-1))
def ccw(p): return list(p) if area(p)>0 else list(p)[::-1]
def offset(poly,d,closed=True):
    """mitred offset, + = outward for CCW"""
    p=np.asarray(poly,float); n=len(p); out=[]
    for i in range(n):
        a=p[i]-p[i-1] if (closed or i>0) else p[1]-p[0]
        b=p[(i+1)%n]-p[i] if (closed or i<n-1) else p[-1]-p[-2]
        na=np.array([a[1],-a[0]])/(np.hypot(*a)+1e-12); nb=np.array([b[1],-b[0]])/(np.hypot(*b)+1e-12)
        m=na+nb; k=1/max(.25,(1+na@nb)); out.append(p[i]+m*k*d)
    return [tuple(q) for q in out]
def arch(w,h,kind='round',n=12):
    """CCW outline, bottom centre at 0,0"""
    r=w/2
    if kind=='rect': return [(-r,0),(r,0),(r,h),(-r,h)]
    if kind=='circle': return [(r*math.cos(tau*i/(2*n)),r+r*math.sin(tau*i/(2*n))) for i in range(2*n)]
    if kind=='round': c=[(r*math.cos(pi*i/n),h-r+r*math.sin(pi*i/n)) for i in range(n+1)]
    elif kind=='seg':
        s=w*.18; R=(r*r+s*s)/(2*s); a=math.asin(min(1,r/R)); c=[(R*math.sin(a-2*a*i/n),h-R+R*math.cos(a-2*a*i/n)) for i in range(n+1)]
    elif kind in('pointed','lancet','horseshoe'):
        k=1.25 if kind=='pointed' else 2.0
        R=k*r; cx=r-R; H=math.sqrt(R*R-cx*cx); m=max(2,n//2); am=math.acos(-cx/R)
        c=[(cx+R*math.cos(am*i/m),h-H+R*math.sin(am*i/m)) for i in range(m+1)]
        c+=[(-x,z) for x,z in c[:-1][::-1]]
    elif kind=='ogee':
        m=max(4,n//2); H=w*.62; c=[]
        for i in range(m+1):
            t=i/m; x=r*(1-t); z=H*(math.sin(min(t*1.35,1)*pi/2)*.82+.18*t**4); c.append((x,h-H+z))
        c+=[(-x,z) for x,z in c[:-1][::-1]]
    return [(-r,0),(r,0)]+[q for q in c if q[1]>1e-6]
def tri2d(poly,holes=()):
    rings=[np.asarray(ccw(poly),float)]+[np.asarray(ccw(h),float)[::-1] for h in holes]
    v=np.vstack(rings); e=np.cumsum([len(r) for r in rings]).astype(np.uint32)
    t=earcut.triangulate_float64(v,e).reshape(-1,3).astype(int)
    a=v[t]; s=(a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,2,0]-a[:,0,0])*(a[:,1,1]-a[:,0,1])
    t[s<0]=t[s<0][:,::-1]; return v,t,rings
def boxuv(P):
    n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
    up=np.abs(n[:,2])>.75
    t=np.stack([-n[:,1],n[:,0],0*n[:,0]],1); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9
    t[up]=[1,0,0]; b=np.cross(n,t); b[up]=[0,1,0]
    return np.stack([np.einsum('mij,mj->mi',P,t),np.einsum('mij,mj->mi',P,b)],2)
def corner_normals(V,F,deg):
    P=V[F]; fn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); ar=np.linalg.norm(fn,axis=1); u=fn/(ar[:,None]+1e-15)
    if deg<=0: return np.repeat(u[:,None],3,1)
    _,inv=np.unique(np.round(V,4),axis=0,return_inverse=True); inv=inv.ravel()
    cv=inv[F].ravel(); cf=np.repeat(np.arange(len(F)),3); o=np.argsort(cv,kind='stable'); sv=cv[o]; sf=cf[o]
    st=np.r_[0,np.flatnonzero(np.diff(sv))+1]; cnt=np.diff(np.r_[st,len(sv)]); s_of=np.repeat(st,cnt); c_of=np.repeat(cnt,cnt)
    A=np.repeat(np.arange(len(sv)),c_of); off=np.arange(len(A))-np.repeat(np.cumsum(c_of)-c_of,c_of); Bi=s_of[A]+off
    fa,fb=sf[A],sf[Bi]; ok=np.einsum('ij,ij->i',u[fa],u[fb])>math.cos(math.radians(deg))
    N=np.zeros((len(sv),3)); w=u[fb]*ar[fb][:,None]*ok[:,None]
    for k in range(3): N[:,k]=np.bincount(A,w[:,k],len(sv))
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-15; R=np.empty_like(N); R[o]=N; return R.reshape(-1,3,3)
class B:
    def __init__(s,lod=0,minsize=None):
        s.lod=lod; s.q=[1,.55,.3][lod]; s.parts=[]; s.M=np.eye(4); s.min=[0,1.2,5][lod] if minsize is None else minsize[lod]
    def seg(s,n,lo=6): return max(lo,int(round(n*s.q/2))*2) if s.lod else int(n)
    @contextmanager
    def at(s,*a,m=None,**k):
        o=s.M; s.M=o@(m if m is not None else T(*a,**k))
        try: yield s
        finally: s.M=o
    def _put(s,P,N,UV,mat):
        A=s.M[:3,:3]; P=P@A.T+s.M[:3,3]
        d=P.reshape(-1,3); 
        if len(d)==0 or np.linalg.norm(d.max(0)-d.min(0))<s.min: return
        N=N@np.linalg.inv(A); N=N/(np.linalg.norm(N,axis=2,keepdims=True)+1e-15)
        if np.linalg.det(A)<0: P,N,UV=P[:,::-1],N[:,::-1],UV[:,::-1]
        s.parts.append((P,N,UV,mat))
    def mesh(s,V,F,mat,uv=None,smooth=0):
        V=np.asarray(V,float); F=np.asarray(F,int)
        if len(F)==0: return
        P=V[F]; ar=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1); k=ar>1e-9
        F=F[k]; P=P[k]
        if len(F)==0: return
        UV=boxuv(P) if uv is None else np.asarray(uv,float)[k]
        s._put(P,corner_normals(V,F,smooth),UV,mat)
    def sub(s,fn):
        """capture geometry built by fn in local space"""
        o,om=s.parts,s.M; s.parts=[]; s.M=np.eye(4); mn=s.min; s.min=mn
        fn(); r,s.parts,s.M=s.parts,o,om; return r
    def put(s,parts,ms):
        for m in ms:
            with s.at(m=m):
                for p in parts: s._put(*p)
    def inst(s,fn,ms): s.put(s.sub(fn),ms)
    # ---- primitives
    def box(s,x0,y0,z0,x1,y1,z1,mat,bottom=False):
        V=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
        Q=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]+([(3,2,1,0)] if bottom else [])
        s.mesh(V,[t for a,b,c,d in Q for t in((a,b,c),(a,c,d))],mat)
    def cbox(s,cx,cy,z,sx,sy,h,mat,bottom=False): s.box(cx-sx/2,cy-sy/2,z,cx+sx/2,cy+sy/2,z+h,mat,bottom)
    def prism(s,poly,z0,z1,mat,holes=(),top=True,bottom=False,topmat=None,smooth=0,sides=True):
        v,t,rings=tri2d(poly,holes)
        if top: s.mesh(np.c_[v,np.full(len(v),z1)],t,topmat or mat)
        if bottom: s.mesh(np.c_[v,np.full(len(v),z0)],t[:,::-1],mat)
        if sides:
            for r in rings: s.strip([np.c_[r,np.full(len(r),z)] for z in(z0,z1)],mat,smooth=smooth)
    def strip(s,rings,mat,closed=True,smooth=35,cap0=False,cap1=False,uvs=1,flat_uv=False):
        """loft through equal-length rings (CCW from above, going up)"""
        R=np.asarray(rings,float); k,n=R.shape[:2]; m=n if closed else n-1
        i,j=np.meshgrid(np.arange(k-1),np.arange(m),indexing='ij'); i=i.ravel();j=j.ravel(); jn=(j+1)%n
        a,b,c,d=i*n+j,i*n+jn,(i+1)*n+jn,(i+1)*n+j
        F=np.stack([np.stack([a,b,c],1),np.stack([a,c,d],1)],1).reshape(-1,3)
        RR=np.concatenate([R,R[:,:1]],1) if closed else R
        du=np.linalg.norm(np.diff(RR,axis=1),axis=2); w=np.argmax(du.sum(1)); U=np.r_[0,np.cumsum(du[w])]
        dv=np.linalg.norm(np.diff(R,axis=0),axis=2).max(1); W=np.r_[0,np.cumsum(dv)]
        if not flat_uv: W=W+R[0,0,2]
        ua=np.stack([U[j],W[i]],1);ub=np.stack([U[j+1],W[i]],1);uc=np.stack([U[j+1],W[i+1]],1);ud=np.stack([U[j],W[i+1]],1)
        uv=np.stack([np.stack([ua,ub,uc],1),np.stack([ua,uc,ud],1)],1).reshape(-1,3,2)
        s.mesh(R.reshape(-1,3),F,mat,uv,smooth)
        for f,r,fl in((cap0,R[0],1),(cap1,R[-1],0)):
            if f:
                c=r.mean(0); V=np.vstack([r,c]); q=np.arange(n); G=np.stack([q,(q+1)%n,np.full(n,n)],1)
                s.mesh(V,G[:,::-1] if fl else G,mat)
    def lathe(s,prof,mat,seg=32,a0=0,a1=tau,smooth=40,lobe=None,sy=1,cx=0,cy=0,z=0):
        """prof: [(r,z)] bottom to top; lobe(theta,t)->radius factor"""
        full=abs(a1-a0-tau)<1e-6; n=s.seg(seg); th=np.linspace(a0,a1,n+1)[:n if full else n+1]
        pr=np.asarray(prof,float); 
        if s.lod==2 and len(pr)>9: 
            ix=np.unique(np.linspace(0,len(pr)-1,9).astype(int)); pr=pr[ix]
        R=[]
        for i,(r,h) in enumerate(pr):
            f=lobe(th,i/(max(1,len(pr)-1))) if lobe else 1
            R.append(np.stack([cx+r*f*np.cos(th),cy+sy*r*f*np.sin(th),np.full(len(th),z+h)],1))
        s.strip(R,mat,full,smooth)
    def cyl(s,cx,cy,z0,z1,r,mat,seg=24,r1=None,cap=True,smooth=40):
        r1=r if r1 is None else r1; s.lathe([(r,z0),(r1,z1)]+([(0,z1)] if cap else []),mat,seg,cx=cx,cy=cy,smooth=smooth)
    def beam(s,p,q,w,h,mat,up=(0,0,1)):
        p,q=np.asarray(p,float),np.asarray(q,float); d=q-p; L=np.linalg.norm(d)
        if L<1e-6: return
        d/=L; u=np.asarray(up,float)
        if abs(d@u)>.98: u=np.array([0,1.,0]) if abs(d[1])<.9 else np.array([1.,0,0])
        x=np.cross(d,u); x/=np.linalg.norm(x); y=np.cross(x,d)
        ring=[-x*w/2-y*h/2,x*w/2-y*h/2,x*w/2+y*h/2,-x*w/2+y*h/2]
        V=[p+r for r in ring]+[q+r for r in ring]
        Q=[(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0),(4,7,6,5),(0,1,2,3)]
        F=[t for a,b,c,e in Q for t in((a,b,c),(a,c,e))]
        P=np.array(V); c=P.mean(0); a=P[list(F[0])]
        if np.cross(a[1]-a[0],a[2]-a[0])@(a.mean(0)-c)<0: F=[f[::-1] for f in F]
        s.mesh(V,F,mat)
    def tube(s,path,r,mat,seg=8,closed=False,smooth=60,caps=True,rs=None):
        P=np.asarray(path,float); n=len(P); k=s.seg(seg,3) if s.lod else seg; R=[]; u=None
        for i in range(n):
            a=P[i-1] if (i>0 or closed) else P[i]; b=P[(i+1)%n] if (i<n-1 or closed) else P[i]
            t=b-a; t/=np.linalg.norm(t)+1e-12
            if u is None: u=np.cross(t,[0,0,1.] if abs(t[2])<.95 else [1.,0,0])
            u=u-t*(u@t); u/=np.linalg.norm(u); v=np.cross(t,u); th=np.arange(k)/k*tau; rr=rs[i] if rs is not None else r
            R.append(P[i]+rr*(np.cos(th)[:,None]*u+np.sin(th)[:,None]*v))
        if closed: R.append(R[0])
        s.strip(R,mat,True,smooth,caps and not closed,caps and not closed,flat_uv=True)
    def mould(s,poly,z,prof,mat,closed=True,smooth=0):
        """sweep profile [(out,up)] (bottom to top) round a CCW footprint"""
        if s.lod==2 and len(prof)>4: prof=[prof[0],max(prof),prof[-1]]
        R=[[(x,y,z+u) for x,y in offset(poly,o,closed)] for o,u in prof]; s.strip(R,mat,closed,smooth)
    def slab(s,poly,z,t,out,mat,topmat=None):
        p=offset(poly,out); s.prism(p,z,z+t,mat,bottom=True,topmat=topmat)
    def wall(s,L,H,th,ops,mat,glass='glass',back=False,frame=None,mull=(2,3),reveal=None,jamb=None,sill=True,arc=12):
        """flat wall in local xz, outer face y=0. ops: (xc,z0,w,h,kind[,glassmat|None])"""
        if s.lod==2: mull=None
        rd=reveal or min(th,.5); hs=[]
        for o in ops:
            x,z,w,h,k=o[:5]; z=max(z,.01); g=o[5] if len(o)>5 else glass
            a=[(x+u,z+v) for u,v in arch(w,h,k,s.seg(arc,4))]; hs.append(a)
            pts=np.array(a); s.strip([np.c_[pts[:,0],np.full(len(a),y),pts[:,1]] for y in(0,rd)],jamb or mat,smooth=40,flat_uv=True)
            if g:
                v,t,_=tri2d(a); s.mesh(np.c_[v[:,0],np.full(len(v),rd*.8),v[:,1]],t,g)
                if frame and mull:
                    fw=min(.12,w*.07); y=rd*.8-.04
                    for i in range(1,mull[0]): X=x-w/2+w*i/mull[0]; zz=max(q[1] for q in a) - (0 if k=='rect' else abs(X-x)*.6); s.box(X-fw/2,y,z,X+fw/2,y+.05,zz-.02,frame)
                    for i in range(1,mull[1]): Z=z+h*i/mull[1]; dx=w/2*(1 if k=='rect' or i/mull[1]*h<h-w/2 else .7); s.box(x-dx,y,Z-fw/2,x+dx,y+.05,Z+fw/2,frame)
            if frame and s.lod<2 and k!='circle':
                e=arch(w+2*min(.3,w*.14),h+min(.3,w*.14),k,s.seg(arc,4)); i=arch(w,h,k,s.seg(arc,4))
                if len(e)==len(i):
                    E=np.array(e[1:]+e[:1])+[x,z]; I=np.array(i[1:]+i[:1])+[x,z]; f=.1
                    s.strip([np.c_[r[:,0],np.full(len(r),y),r[:,1]] for r,y in((E,0),(E,-f),(I,-f),(I,0.02))],frame,False,30,flat_uv=True)
        v,t,_=tri2d([(0,0),(L,0),(L,H),(0,H)],hs)
        s.mesh(np.c_[v[:,0],np.zeros(len(v)),v[:,1]],t,mat)
        if back: s.mesh(np.c_[v[:,0],np.full(len(v),th),v[:,1]],t[:,::-1],mat); s.mesh([(0,0,H),(L,0,H),(L,th,H),(0,th,H)],[(0,1,2),(0,2,3)],mat)
        if back:
            for X,fl in((0,1),(L,0)):
                f=[(0,1,2),(0,2,3)]; V=[(X,0,0),(X,th,0),(X,th,H),(X,0,H)]; s.mesh(V,[q[::-1] for q in f] if fl else f,mat)
    def bays(s,p,q,z,H,n,ops,mat,**k):
        """repeat one wall bay n times along edge p->q. ops use xc relative to bay centre"""
        m,L=edge(p,q,z); w=L/n; oo=[(o[0]+w/2,)+tuple(o[1:]) for o in ops]
        with s.at(m=m): s.inst(lambda:s.wall(w,H,k.pop('th',.6),oo,mat,**k),[T(i*w) for i in range(n)])
    def bayring(s,poly,z,H,pitch,ops,mat,**k):
        for i in range(len(poly)):
            p,q=poly[i],poly[(i+1)%len(poly)]; L=math.dist(p,q); s.bays(p,q,z,H,max(1,round(L/pitch)),ops,mat,**dict(k))
    # ---- architecture
    def stairs(s,x,y,z,w,n,rise,run,mat,rz=0,solid=True):
        """climbs toward local +y from y=0, z going up"""
        if s.lod: k=[1,3,6][s.lod]; n2=max(2,n//k); rise,run,n=rise*n/n2,run*n/n2,n2
        with s.at(x,y,z,rz):
            V=[];F=[]
            for i in range(n):
                b=len(V); V+=[(-w/2,i*run,i*rise),(w/2,i*run,i*rise),(w/2,i*run,(i+1)*rise),(-w/2,i*run,(i+1)*rise),(w/2,(i+1)*run,(i+1)*rise),(-w/2,(i+1)*run,(i+1)*rise)]
                F+=[(b,b+1,b+2),(b,b+2,b+3),(b+3,b+2,b+4),(b+3,b+4,b+5)]
            s.mesh(V,F,mat)
            pr=[(0,0)]+[c for i in range(n) for c in((i*run,(i+1)*rise),((i+1)*run,(i+1)*rise))]+[(n*run,0)]
            v,t,_=tri2d(pr)
            for X in(-w/2,w/2):
                a=np.c_[np.full(len(v),X),v]; s.mesh(a,t if X>0 else t[:,::-1],mat)
    def steps(s,poly,z,n,rise,run,mat,down=3):
        """stepped crepidoma growing outward from poly at top z"""
        if s.lod: n2=max(1,n//(s.lod*2)); rise,run,n=rise*n/n2,run*n/n2,n2
        for i in range(n):
            p=offset(poly,run*i+.03); s.prism(p,z-(i+1)*rise-(down if i==n-1 else 0),z-i*rise,mat)
    def hip(s,poly,z,h,mat,out=.4,inset=None,t=.15,eave=None):
        """hip / pyramid roof over 4-gon CCW"""
        p=offset(poly,out); a=np.array(p); 
        s.mould(poly,z-t,[(0,0),(out,0),(out,t)],eave or mat)
        L1=np.linalg.norm(a[1]-a[0]);L2=np.linalg.norm(a[2]-a[1]); c=a.mean(0)
        if len(p)!=4 or abs(L1-L2)<.05: V=[(x,y,z) for x,y in p]+[(c[0],c[1],z+h)]; n=len(p); s.mesh(V,[(i,(i+1)%n,n) for i in range(n)],mat); return
        if L1<L2: a=np.roll(a,-1,0); L1,L2=L2,L1
        d=(a[1]-a[0])/L1; k=(L1-L2)/2; e,f=c-d*k,c+d*k
        V=[(x,y,z) for x,y in a]+[(*e,z+h),(*f,z+h)]
        s.mesh(V,[(0,1,5),(0,5,4),(1,2,5),(2,3,4),(2,4,5),(3,0,4)],mat)
    def gable(s,x0,y0,x1,y1,z,h,mat,wallmat,out=.5,t=.25):
        """ridge along y; pediment faces -y"""
        c=(x0+x1)/2; pr=[(x0-out,0),(c,h),(x1+out,0),(x1+out,t),(c,h+t),(x0-out,t)]
        v,tt,_=tri2d(pr)
        for Y,f in((y0-out,0),(y1+out,1)): s.mesh(np.c_[v[:,0],np.full(len(v),Y),v[:,1]+z],tt[:,::-1] if f else tt,wallmat)
        s.mesh([(x0-out,y0-out,z+t),(c,y0-out,z+h+t),(c,y1+out,z+h+t),(x0-out,y1+out,z+t),(x1+out,y0-out,z+t),(x1+out,y1+out,z+t)],[(0,1,2),(0,2,3),(4,5,2),(4,2,1)],mat)
        s.mesh([(x0-out,y0-out,z),(x0-out,y1+out,z),(x0-out,y1+out,z+t),(x0-out,y0-out,z+t),(x1+out,y0-out,z),(x1+out,y1+out,z),(x1+out,y1+out,z+t),(x1+out,y0-out,z+t)],[(0,2,1),(0,3,2),(4,5,6),(4,6,7)],wallmat)
        for Y,f in((y0+.02,0),(y1-.02,1)): s.mesh([(x0-out,Y,z),(x1+out,Y,z),(c,Y,z+h)],[(0,2,1)] if f else [(0,1,2)],wallmat)
    def cornice(s,poly,z,o,h,mat,dent=0,closed=True):
        """classical cornice of projection o, height h, optional dentils of pitch dent"""
        s.mould(poly,z,[(0,0),(o*.15,0),(o*.15,h*.2),(o*.3,h*.3),(o*.3,h*.45),(o*.85,h*.5),(o*.85,h*.75),(o,h*.95),(o,h),(0,h*1.02)],mat,closed)
        if dent and s.lod==0:
            n=len(poly)
            for i in range(n if closed else n-1):
                m,L=edge(poly[i],poly[(i+1)%n],z+h*.3); k=int(L/dent)
                if k<1: continue
                with s.at(m=m): s.inst(lambda:s.box(-dent*.28,-o*.55,0,dent*.28,-o*.25,h*.18,mat,True),[T((j+.5)*L/k) for j in range(k)])
    def column(s,h,d,order='doric',mat='limestone',flutes=0,seg=20):
        r=d/2; sg=s.seg(seg); fl=None
        cap={'doric':.5,'tuscan':.5,'ionic':.55,'corinthian':1.15,'composite':1.15,'turkish':1.0}[order]*d
        base=0 if order=='doric' else .5*d
        if base:
            s.cbox(0,0,0,d*1.4,d*1.4,base*.35,mat); s.lathe([(r*1.38,base*.35),(r*1.42,base*.5),(r*1.36,base*.62),(r*1.15,base*.7),(r*1.22,base*.85),(r*1.05,base)],mat,sg)
        pr=[(r*(1-.15*(t**1.6)),base+(h-cap-base)*t) for t in np.linspace(0,1,5)]
        if flutes and s.lod==0:
            n=flutes*4; s.lathe(pr,mat,n,lobe=lambda th,t:1-.055*np.abs(np.sin(th*flutes/2))**.6,smooth=50)
        else: s.lathe(pr,mat,sg)
        z=h-cap; rt=r*.85
        if order in('doric','tuscan'):
            s.lathe([(rt,z),(rt*1.06,z+cap*.12),(rt,z+cap*.2),(rt*1.05,z+cap*.35),(r*1.25,z+cap*.6),(r*1.28,z+cap*.68)],mat,sg); s.cbox(0,0,z+cap*.65,d*1.32,d*1.32,cap*.35,mat,True)
        elif order=='ionic':
            s.lathe([(rt,z),(rt*1.2,z+cap*.55)],mat,sg); s.cbox(0,0,z+cap*.78,d*1.25,d*1.25,cap*.22,mat,True)
            for X in(-1,1):
                with s.at(X*r*1.05,0,z+cap*.45,rx=pi/2): s.lathe([(0,-r),(cap*.42,-r),(cap*.3,0),(cap*.42,r),(0,r)],mat,14)
        elif order=='turkish':
            s.lathe([(rt,z),(rt*1.1,z+cap*.1)],mat,sg); s.lathe([(rt*1.02,z+cap*.1),(rt*1.15,z+cap*.35),(r*1.45,z+cap*.8)],mat,16,lobe=lambda th,t:1+.06*np.cos(8*th)*(1-t)+t*.12*np.abs(np.sin(2*th)),smooth=20); s.cbox(0,0,z+cap*.78,d*1.4,d*1.4,cap*.22,mat,True)
        else:
            s.lathe([(rt,z),(rt*1.12,z+cap*.04),(rt,z+cap*.08),(rt*1.03,z+cap*.5),(r*1.25,z+cap*.88)],mat,sg)
            for tier,(zb,hh,out,k) in enumerate(((.08,.36,.30,8),(.3,.4,.38,8))):
                def leaf():
                    c=[(0,0),(.05,.4),(.12,.75),(.9,1),(1,.88)]; w=rt*.75*np.array([.8,1,.85,.55,.2]); 
                    s.strip([[(rt+.01+x*out*r,-w[i]/2,z+cap*(zb+hh*y)),(rt+.05*d+x*out*r,0,z+cap*(zb+hh*y)),(rt+.01+x*out*r,w[i]/2,z+cap*(zb+hh*y))] for i,(x,y) in enumerate(c)],mat,False,60,flat_uv=True)
                if s.lod==0: s.inst(leaf,[T(rz=tau*(i+.5*tier)/k) for i in range(k)])
            if s.lod==0:
                for a in range(4):
                    with s.at(rz=pi/4+a*pi/2): 
                        with s.at(r*1.45,0,z+cap*.78,rx=pi/2): s.lathe([(0,-d*.06),(cap*.12,-d*.06),(cap*.12,d*.06),(0,d*.06)],mat,10)
            ab=[]; R=d*.98
            for a in range(4):
                t=pi/4+a*pi/2; ab+=[(R*math.cos(t-.09),R*math.sin(t-.09)),(R*math.cos(t+.09),R*math.sin(t+.09)),(R*.62*math.cos(t+pi/4),R*.62*math.sin(t+pi/4))]
            s.prism(ab,z+cap*.88,h,mat,bottom=True)
    def pediment(s,x0,x1,y0,y1,z,h,mat,roof,out=.8,t=.5): s.gable(x0,y0,x1,y1,z,h,roof,mat,out,t)
    def balus(s,path,z,h,mat,closed=False,pitch=.45,post=4):
        pts=list(path)+([path[0]] if closed else [])
        for p,q in zip(pts[:-1],pts[1:]):
            m,L=edge(p,q,z)
            if L<.3: continue
            with s.at(m=m):
                s.box(0,-.15,0,L,.15,h*.15,mat); s.box(0,-.17,h*.86,L,.17,h,mat,True)
                k=max(1,round(L/post)); s.inst(lambda:s.cbox(0,0,0,.4,.4,h*1.08,mat),[T(i*L/k) for i in range(k+1)])
                if s.lod==0:
                    n=max(1,int(L/pitch)); s.inst(lambda:s.lathe([(.06,h*.15),(.11,h*.35),(.05,h*.6),(.08,h*.86)],mat,6),[T((i+.5)*L/n) for i in range(n)])
                else: s.box(0,-.05,h*.15,L,.05,h*.86,mat)
    def merlons(s,poly,z,w,h,t,mat,gap=None,closed=True,pointed=False):
        gap=gap or w*.8; n=len(poly)
        for i in range(n if closed else n-1):
            m,L=edge(poly[i],poly[(i+1)%n],z); k=max(1,int(L/(w+gap)))
            def f():
                s.box(-w/2,0,0,w/2,t,h,mat)
                if pointed: s.mesh([(-w/2,0,h),(w/2,0,h),(w/2,t,h),(-w/2,t,h),(0,t/2,h*1.5)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mat)
            if s.lod<2:
                with s.at(m=m): s.inst(f,[T((j+.5)*L/k) for j in range(k)])
    def crescent(s,x,y,z,h,mat='gold',r=None):
        """alem: stacked bulbs with crescent"""
        k=h; s.lathe([(.07*k,0),(.03*k,.06*k),(.11*k,.18*k),(.02*k,.3*k),(.07*k,.4*k),(.015*k,.5*k),(.04*k,.56*k),(.012*k,.62*k),(.012*k,.68*k)],mat,12,cx=x,cy=y,z=z)
        if s.lod==0:
            a=np.linspace(-pi*.5+.55,pi*1.5-.55,17)-pi; R=.15*k
            a=np.linspace(pi/2+.45,pi/2+tau-.45,17); s.tube([(x+R*math.cos(t),y,z+.82*k+R*math.sin(t)) for t in a],.03*k,mat,6,rs=[.004*k+.03*k*math.sin(pi*i/16) for i in range(17)])
    def dome(s,x,y,z,r,h=None,mat='lead',seg=48,ribs=0,fin=0,a0=0,a1=tau,skirt=.03,point=0):
        h=h or r; n=12
        pr=[(r*(1+skirt),0),(r*(1+skirt),r*.02)]+[(r*math.cos(t)*(1-point*math.sin(t)*.12),r*.02+h*math.sin(t)) for t in np.linspace(0,pi/2,n+1)]
        pr[-1]=(0.001,pr[-1][1]); s.lathe(pr,mat,seg,a0,a1,cx=x,cy=y,z=z)
        if ribs and s.lod==0:
            k=max(2,int(ribs*(a1-a0)/tau))
            def f():
                p=[(r*math.cos(t)*(1-point*math.sin(t)*.12)+.0,0,r*.02+h*math.sin(t)) for t in np.linspace(0,pi/2*.96,n)]
                s.tube(p,max(.05,r*.008),mat,4,caps=False)
            s.inst(f,[T(x,y,z,a0+(a1-a0)*i/(k if abs(a1-a0-tau)<1e-6 else k)) for i in range(k+(0 if abs(a1-a0-tau)<1e-6 else 1))])
        if fin: s.crescent(x,y,z+h+r*.02,fin)
    def drum(s,x,y,z,r,h,n,ow,oh,mat,kind='round',a0=0,a1=tau,butt=0,glass='glass',corn=.4,buttmat=None,oz=None):
        """polygonal drum with n arched windows"""
        P=[(x+r*math.cos(a0+(a1-a0)*i/n),y+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
        w=math.dist(P[0],P[1]); ops=[(w/2,(h-oh)*.45 if oz is None else oz,min(ow,w*.8),oh,kind)]
        g=s.sub(lambda:s.wall(w,h,.6,ops,mat,glass=glass,arc=8,reveal=min(.5,r*.06)))
        s.put(g,[edge(P[i],P[i+1],z)[0] for i in range(n)])
        full=abs(a1-a0-tau)<1e-6; Q=P[:-1] if full else P
        s.cornice(Q,z+h-corn,corn,corn,mat,closed=full)
        if full: s.prism(Q,z,z+h,mat,sides=False)
        if butt:
            s.inst(lambda:(s.box(r-.1,-w*.12,0,r+butt,w*.12,h*.75,buttmat or mat),s.mesh([(r-.1,-w*.12,h),(r+butt,-w*.12,h*.75),(r+butt,w*.12,h*.75),(r-.1,w*.12,h)],[(0,1,2),(0,2,3)],'lead'),s.mesh([(r-.1,-w*.12,h*.75),(r+butt,-w*.12,h*.75),(r-.1,-w*.12,h),(r-.1,w*.12,h*.75),(r+butt,w*.12,h*.75),(r-.1,w*.12,h)],[(0,1,2),(3,5,4)],buttmat or mat)),[T(x,y,z,a0+(a1-a0)*i/n) for i in range(n+(0 if full else 1))])
    def muq(s,x,y,z,r0,r1,h,mat,n=16,tiers=4):
        """stalactite corbel ring"""
        for i in range(tiers if s.lod<2 else 1):
            t=1 if s.lod<2 else tiers; a=r0+(r1-r0)*i/tiers; b=r0+(r1-r0)*(i+t)/tiers; zz=z+h*i/tiers; hh=h*t/tiers
            ph=(i%2)*pi/n
            s.lathe([(a,0),(a+(b-a)*.35,hh*.55),(b,hh*.85),(b,hh)],mat,n*2 if s.lod<2 else 16,lobe=(lambda th,q:1+.035*np.sign(np.cos(n*th+ph*n))*(1-q*.6)) if s.lod==0 else None,cx=x,cy=y,z=zz,smooth=25)
    def minaret(s,x,y,z,H,r,bal,mat='limestone',flutes=16,base=None,cone='lead',conef=.17,al=2.6,sq=None):
        """Ottoman pencil minaret. H = total height without finial, bal = balcony heights (fraction)"""
        b=base or H*.16; w=(sq or r*2.9); 
        with s.at(x,y,z):
            s.cbox(0,0,-2,w,w,b*.7+2,mat); s.mould(rect(0,0,w,w),b*.7-.4,[(0,0),(.25,.1),(.25,.4),(0,.45)],mat)
            q=[(w/2*sx,w/2*sy,b*.7) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; n=16; sq_=[]
            for i in range(n):
                t=tau*i/n; c,ss=math.cos(t),math.sin(t); k=w/2/max(abs(c),abs(ss)); sq_.append((c*k,ss*k,b*.7))
            s.strip([sq_,[(r*1.12*math.cos(tau*i/n),r*1.12*math.sin(tau*i/n),b) for i in range(n)]],mat,smooth=20)
            top=H*(1-conef); lv=[b]+[f*H for f in bal]+[top]; rr=r
            fl=(lambda th,t:1-.05*np.abs(np.sin(th*flutes/2))) if flutes and s.lod==0 else None; sg=flutes*4 if fl else 16
            for i in range(len(lv)-1):
                z0,z1=lv[i],lv[i+1]; r1=rr*.97; last=i==len(lv)-2; ch=0 if last else r*1.5
                s.lathe([(rr*1.08,z0),(rr*1.08,z0+.5),(rr,z0+.8),(r1,z1-ch-.3),(r1*1.05,z1-ch)],mat,sg,lobe=fl,smooth=50)
                if not last:
                    s.muq(0,0,z1-ch,r1*1.02,r*1.75,ch,mat,12,4); s.cyl(0,0,z1,z1+.2,r*1.85,mat,24)
                    if s.lod<2: s.lathe([(r*1.8,z1+.2),(r*1.8,z1+1.15),(r*1.86,z1+1.2),(r*1.86,z1+1.3),(r*1.68,z1+1.3),(r*1.68,z1+.2)],mat,24,smooth=20)
                    a=pi/2; s.box(-.35,-rr*1.02,z1+.2,.35,0,z1+2.1,'dark')
                rr=r1*.94
            s.lathe([(rr,top),(rr*1.2,top+.3),(rr*1.25,top+.7)],mat,24); s.lathe([(rr*1.32,top+.6),(rr*1.3,top+.8),(rr*.62,top+(H-top)*.55),(.06,H)],cone,24,smooth=30)
            s.crescent(0,0,H-.1,al)
    # ---- output
    def stats(s):
        P=np.concatenate([p[0].reshape(-1,3) for p in s.parts]); return sum(len(p[0]) for p in s.parts),P.min(0),P.max(0)
    def save(s,path,name,texrel='../textures',extras=None):
        g={'asset':{'version':'2.0','generator':'landmark-kit'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':name,**({'extras':extras} if extras else {})}],'meshes':[{'name':name,'primitives':[]}],'materials':[],'accessors':[],'bufferViews':[],'buffers':[],'textures':[],'images':[],'samplers':[{'magFilter':9729,'minFilter':9987,'wrapS':10497,'wrapT':10497}]}
        buf=bytearray(); tex={}
        def view(a,tgt,typ,ct,mm=False):
            while len(buf)%4: buf.append(0)
            g['bufferViews'].append({'buffer':0,'byteOffset':len(buf),'byteLength':a.nbytes,'target':tgt}); buf.extend(a.tobytes())
            acc={'bufferView':len(g['bufferViews'])-1,'componentType':ct,'count':len(a) ,'type':typ}
            if mm: acc['min']=a.min(0).tolist(); acc['max']=a.max(0).tolist()
            g['accessors'].append(acc); return len(g['accessors'])-1
        def tx(f):
            if f not in tex: g['images'].append({'uri':f'{texrel}/{f}'}); g['textures'].append({'sampler':0,'source':len(g['images'])-1}); tex[f]=len(g['textures'])-1
            return {'index':tex[f]}
        by={}
        for p in s.parts: by.setdefault(p[3],[]).append(p)
        for mat in sorted(by):
            ps=by[mat]; md=MATS[mat]; sc=md.get('scale',2)
            P=np.concatenate([p[0] for p in ps]).reshape(-1,3); N=np.concatenate([p[1] for p in ps]).reshape(-1,3); U=np.concatenate([p[2] for p in ps]).reshape(-1,2)/sc
            P=np.stack([P[:,0],P[:,2],-P[:,1]],1); N=np.stack([N[:,0],N[:,2],-N[:,1]],1); U=np.stack([U[:,0],-U[:,1]],1)
            K=np.round(np.c_[P*1000,N*200,U*2000]).astype(np.int64)+0
            h=(K.astype(np.uint64)*np.array([0x9E3779B97F4A7C15,0xC2B2AE3D27D4EB4F,0x165667B19E3779F9,0x27D4EB2F165667C5,0x85EBCA77C2B2AE63,0xFF51AFD7ED558CCD,0xC4CEB9FE1A85EC53,0x94D049BB133111EB],np.uint64)).sum(1,dtype=np.uint64)
            _,ix,inv=np.unique(h,return_index=True,return_inverse=True)
            F=inv.reshape(-1,3); F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
            pr={'attributes':{'POSITION':view(P[ix].astype('<f4'),34962,'VEC3',5126,True),'NORMAL':view(N[ix].astype('<f4'),34962,'VEC3',5126),'TEXCOORD_0':view(U[ix].astype('<f4'),34962,'VEC2',5126)},'indices':view(F.reshape(-1).astype('<u4'),34963,'SCALAR',5125),'material':len(g['materials'])}
            m={'name':mat,'pbrMetallicRoughness':{'baseColorFactor':[*md['color'],1],'metallicFactor':md.get('metal',0),'roughnessFactor':md.get('rough',.8)}}
            t=md.get('tex')
            if t:
                m['pbrMetallicRoughness'].update(baseColorTexture=tx(t+'_diff.jpg'),metallicRoughnessTexture=tx(t+'_arm.jpg'),baseColorFactor=[*md.get('tint',(1,1,1)),1],roughnessFactor=md.get('rf',1),metallicFactor=md.get('metal',0)); m['normalTexture']={**tx(t+'_nor.jpg'),'scale':md.get('nscale',1)}; m['occlusionTexture']=tx(t+'_arm.jpg')
            if md.get('emit'): m['emissiveFactor']=md['emit']
            if md.get('double'): m['doubleSided']=True
            g['materials'].append(m); g['meshes'][0]['primitives'].append(pr)
        g['buffers']=[{'byteLength':len(buf)}]
        for k in('textures','images'): 
            if not g[k]: del g[k]
        if 'textures' not in g: del g['samplers']
        while len(buf)%4: buf.append(0)
        j=json.dumps(g,separators=(',',':')).encode(); j+=b' '*(-len(j)%4)
        os.makedirs(os.path.dirname(path),exist_ok=True)
        with open(path,'wb') as f: f.write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(buf))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(buf),b'BIN\0')+buf)
        return os.path.getsize(path)
def _unfight(s,off=.03):
    """lift coplanar overlapping faces apart so they cannot z-fight"""
    from shapely import STRtree,polygons
    import shapely
    if not s.parts: return 0
    cnt=[len(p[0]) for p in s.parts]; P=np.concatenate([p[0] for p in s.parts]); Pid=np.repeat(np.arange(len(cnt)),cnt); mats=[p[3] for p in s.parts]
    n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); a=np.linalg.norm(n,axis=1)/2; big=np.flatnonzero(a>.1); n=n/(2*a[:,None]+1e-12); d=np.einsum('ij,ij->i',n,P[:,0])
    tot={}
    for p,A in zip(mats,np.add.reduceat(a,np.r_[0,np.cumsum(cnt)[:-1]])): tot[p]=tot.get(p,0)+A
    key=np.c_[np.round(n[big]*200),np.round(d[big]*150)].astype(np.int64); _,inv,c=np.unique(key,axis=0,return_inverse=True,return_counts=True); inv=inv.ravel(); o=np.argsort(inv,kind='stable'); st=np.r_[0,np.cumsum(c)]; mv=np.zeros(len(P)); hits=0
    for g in np.flatnonzero(c>1):
        ix=big[o[st[g]:st[g+1]]]
        if len(set(Pid[ix]))<2: continue
        N=n[ix[0]]; t=np.cross(N,[0,0,1.] if abs(N[2])<.9 else [1.,0,0]); t/=np.linalg.norm(t); u=np.cross(N,t); pg=polygons(np.stack([P[ix]@t,P[ix]@u],2)); A,Bq=STRtree(pg).query(pg,predicate='intersects'); q=(A<Bq)&(Pid[ix][A]!=Pid[ix][Bq]); A,Bq=A[q],Bq[q]
        if not len(A): continue
        ar=shapely.area(shapely.intersection(pg[A],pg[Bq])); lift={}
        for i,j,r in zip(A,Bq,ar):
            if r<.05: continue
            pi_,pj=Pid[ix[i]],Pid[ix[j]]; hits+=1
            if mats[pi_]!=mats[pj]: m=min(mats[pi_],mats[pj],key=lambda k:(tot[k],k)); lift[('m',m)]=off*(1+.4*len({k for k in lift if k!=('m',m)}))
            else: k=pi_ if a[Pid==pi_].sum()<a[Pid==pj].sum() else pj; lift[('p',k)]=off*.5
        for (k,v),h in lift.items(): sel=ix[[mats[p]==v if k=='m' else p==v for p in Pid[ix]]]; mv[sel]=np.maximum(mv[sel],h)
    P=P+(n*mv[:,None])[:,None]; e=np.r_[0,np.cumsum(cnt)]; s.parts=[(P[e[i]:e[i+1]],*p[1:]) for i,p in enumerate(s.parts)]; return hits
B.unfight=_unfight
