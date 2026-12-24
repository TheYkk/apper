"""genlib: writes Sculta source plus smooth OBJ surfaces for vehicles. Metres, Z up, front = -Y, right side of the picture = +X.
G('sports_car') collects parts; G.mesh() stores a numpy mesh as OBJ which Sculta loads, so it can be cut, intersected and joined like any other solid."""
import os,math,numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.spatial import Delaunay
HERE=os.path.dirname(os.path.abspath(__file__))
f=lambda v:('%.4f'%v)
P2=lambda l:'['+','.join('('+','.join(f(c) for c in p)+')' for p in l)+']'
def sp(*kv): a=np.array(kv,float); return PchipInterpolator(a[:,0],a[:,1],extrapolate=False) if len(a)>2 else (lambda x:np.interp(x,a[:,0],a[:,1]))
def tab(*kv):
    a=np.array(kv,float); p=PchipInterpolator(a[:,0],a[:,1]); return lambda x:p(np.clip(x,a[0,0],a[-1,0]))
ga=lambda x,c,w:np.exp(-((x-c)/w)**2)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def rnd(p,r=.03,k=4):
    """round the corners of a 2D outline; r number or list per corner"""
    q=[];n=len(p)
    for i in range(n):
        a,b,c=p[i-1],p[i],p[(i+1)%n]; R=r[i] if isinstance(r,(list,tuple)) else r
        if R<=0: q.append(tuple(b)); continue
        la=math.dist(a,b); lc=math.dist(c,b); ra=min(R/la,.49); rc=min(R/lc,.49); s=(b[0]+(a[0]-b[0])*ra,b[1]+(a[1]-b[1])*ra); e=(b[0]+(c[0]-b[0])*rc,b[1]+(c[1]-b[1])*rc)
        for j in range(k+1): t=j/k; q.append(tuple((1-t)**2*s[m]+2*t*(1-t)*b[m]+t*t*e[m] for m in(0,1)))
    return q
def ccw(p):
    a=sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p))); return list(p) if a>0 else list(p)[::-1]
def arc(cx,cy,r,a0,a1,n=16): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def catm(p,k=6,closed=False):
    """smooth 3D (or 2D) path through points"""
    p=np.array(p,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**.5)]
    if closed: p=np.vstack([p,p[:1]]); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**.5)]
    c=CubicSpline(t,p,bc_type='periodic' if closed else 'natural'); q=np.concatenate([np.linspace(a,b,k,endpoint=False) for a,b in zip(t,t[1:])]+[[] if closed else [t[-1]]]); return [tuple(v) for v in c(q)]
def weld(V,F,tol=1e-6):
    V=np.asarray(V,float); k,i,inv=np.unique(np.round(V/tol).astype(np.int64),axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); G=[]
    for q in F:
        r=[int(inv[v]) for v in q]; r=[v for j,v in enumerate(r) if v!=r[j-1]]
        if len(set(r))>=3 and len(set(r))==len(r): G.append(r)
    return V[i],G
def vnorm(V,F):
    N=np.zeros_like(V)
    for q in F:
        p=V[q]; n=np.zeros(3)
        for j in range(1,len(q)-1): n+=np.cross(p[j]-p[0],p[j+1]-p[0])
        N[q]+=n
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
def grid(P,cu=False,cv=False,flip=False):
    """(m,n,3) grid to verts and quads"""
    P=np.asarray(P,float); m,n=P.shape[:2]; F=[]
    for i in range(m if cu else m-1):
        for j in range(n if cv else n-1):
            a,b,c,d=i*n+j,((i+1)%m)*n+j,((i+1)%m)*n+(j+1)%n,i*n+(j+1)%n; F.append([a,d,c,b] if flip else [a,b,c,d])
    return P.reshape(-1,3),F
def thick(V,F,t):
    """open surface -> solid sheet, grown t inwards (against the normals)"""
    V,F=weld(V,F); N=vnorm(V,F); n=len(V); E={}
    for q in F:
        for a,b in zip(q,q[1:]+q[:1]): E[(a,b)]=1
    W=np.vstack([V,V-N*t]); G=[list(q) for q in F]+[[v+n for v in q[::-1]] for q in F]
    for (a,b) in E:
        if (b,a) not in E: G.append([b,a,a+n,b+n])
    return W,G
def tube_loft(secs,cap=True):
    """closed sections (k,3) each -> closed solid, end caps as fans"""
    P=np.array(secs,float); V,F=grid(P,cv=True); m,n=P.shape[:2]; V=list(V)
    if cap:
        for r,s in((0,1),(m-1,-1)):
            c=len(V); V.append(P[r].mean(0)); F+=[([c,r*n+j,r*n+(j+1)%n] if s>0 else [c,r*n+(j+1)%n,r*n+j]) for j in range(n)]
    V=np.array(V); 
    vol=sum(np.dot(V[q[0]],np.cross(V[q[j]],V[q[j+1]])) for q in F for j in range(1,len(q)-1))
    if vol<0: F=[q[::-1] for q in F]
    return V,F
def se(w,h,n=2.6,k=28,cx=0,cz=0,nb=None):
    """superellipse section in 2D"""
    o=[]
    for i in range(k):
        a=2*math.pi*i/k; c,s=math.cos(a),math.sin(a); e=n if s>=0 or nb is None else nb
        o.append((cx+w*math.copysign(abs(c)**(2/e),c),cz+h*math.copysign(abs(s)**(2/e),s)))
    return o
class Shell:
    """smooth car like body: side wall ring from zb to the shoulder, rounded shoulder, analytic top surface.
    W(y,z) half width, F(z,u) front y, B(z,u) rear y (u=|x|/W 0..1), T(x,y) top height, rr(y) shoulder radius, zb(y) lower edge"""
    def __init__(s,W,F,B,T,rr,zb,nf=3.4,nr=4,yc=0.,n=240,rows=26,roll=6,h=.05,pw=1.):
        s.W,s.F,s.B,s.T,s.rr,s.zb,s.yc=W,F,B,T,rr,zb,yc; s.nf,s.nr=nf,nr
        a=np.linspace(-math.pi,math.pi,6000,endpoint=False); e=np.where(np.sin(a)<0,nf,nr); u=np.sign(np.cos(a))*np.abs(np.cos(a))**(2/e); v=np.sign(np.sin(a))*np.abs(np.sin(a))**(2/e)
        z0=np.full(len(a),float(np.mean(zb(np.array([yc])))+.3)); x,y=s.xy(u,v,z0,0*u); d=np.hypot(np.diff(np.r_[x,x[:1]]),np.diff(np.r_[y,y[:1]])); L=np.r_[0,np.cumsum(d)]
        # half symmetric sampling: start at front centre
        q=np.linspace(0,L[-1],n,endpoint=False)+np.interp(-math.pi/2,a,L[:-1]); q%=L[-1]; i=lambda w:np.interp(q,L,np.r_[w,w[:1]]); U,Vv=i(u),i(v); s.U,s.V=U,Vv
        R=[]
        ze=None; y=yc+Vv*2
        for it in range(8): x,y=s.xy(U,Vv,ze if ze is not None else 0*U+.5,0*U); ze=T(x,y)-rr(y)
        for k in range(rows+1):
            t=(k/rows)**pw; z=0*U+.4
            for it in range(6): x,y=s.xy(U,Vv,z,0*U); zz=zb(y); z=zz+(ze-zz)*t
            R.append(np.stack([x,y,z],1))
        r=rr(y)
        for k in range(1,roll+1):
            p=k/roll*math.pi/2; x,y=s.xy(U,Vv,ze,r*(1-math.cos(p))); R.append(np.stack([x,y,T(x,y)-r*(1-math.sin(p))],1))
        P=np.array(R); V0,F0=grid(P,cv=True); m,nn=P.shape[:2]; top=P[-1]; F0=[q[::-1] for q in F0]
        gx=np.arange(0,1.3,h); gx=np.r_[-gx[:0:-1],gx]; gy=np.arange(top[:,1].min(),top[:,1].max(),h); X,Y=[c.ravel() for c in np.meshgrid(gx,gy)]
        A=top[:,:2]; B2=np.roll(A,-1,0); ins=np.zeros(len(X),bool); dmin=np.full(len(X),9.)
        for (ax,ay),(bx,by) in zip(A,B2):
            c=((ay>Y)!=(by>Y))&(X<(bx-ax)*(Y-ay)/(by-ay+1e-12)+ax); ins^=c; l2=(bx-ax)**2+(by-ay)**2+1e-15; tt=np.clip(((X-ax)*(bx-ax)+(Y-ay)*(by-ay))/l2,0,1); dmin=np.minimum(dmin,np.hypot(X-ax-tt*(bx-ax),Y-ay-tt*(by-ay)))
        ok=ins&(dmin>h*.55); pts=np.vstack([A,np.stack([X[ok],Y[ok]],1)]); D=Delaunay(pts); tri=D.simplices; cen=pts[tri].mean(1); ins2=np.zeros(len(cen),bool)
        for (ax,ay),(bx,by) in zip(A,B2): ins2^=((ay>cen[:,1])!=(by>cen[:,1]))&(cen[:,0]<(bx-ax)*(cen[:,1]-ay)/(by-ay+1e-12)+ax)
        tri=tri[ins2]; pp=pts[tri]; e1,e2=pp[:,1]-pp[:,0],pp[:,2]-pp[:,0]; ar=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]; tri=np.where(ar[:,None]>0,tri,tri[:,::-1]); tri=tri[np.abs(ar)>1e-9]
        b=(m-1)*nn; N=len(V0); mp=np.r_[np.arange(nn)+b,np.arange(ok.sum())+N]; V=np.vstack([V0,np.stack([X[ok],Y[ok],T(X[ok],Y[ok])],1)]); s.Vt,s.Ft=V,F0+[[int(mp[v]) for v in t] for t in tri]
        vn=vnorm(V,s.Ft); assert vn[-1][2]>0
        if np.mean([vn[nn*2+j]@np.array([V[nn*2+j][0],0,0]) for j in range(nn)])<0: raise SystemExit('shell normals')
    def xy(s,U,V,z,d):
        au=np.abs(U); yf=s.F(z,au); yb=s.B(z,au); y=np.where(V<0,s.yc+(-V)*(yf+d-s.yc),s.yc+V*(yb-d-s.yc)); return U*(s.W(y,z)-d),y
    def solid(s,t,off=0.):
        """sheet of thickness t; off moves the outer face inwards first"""
        V=s.Vt; 
        if off: V=V-vnorm(V,s.Ft)*off
        return thick(V,s.Ft,t)
    def _ring(s,z,front):
        a=np.linspace(0,math.pi/2,700); e=s.nf if front else s.nr; u=np.sin(a)**(2/e); v=np.cos(a)**(2/e)*(-1 if front else 1); return s.xy(u,v,0*u+z,0*u)
    def yf(s,x,z,off=0.): X,Y=s._ring(z,True); return float(np.interp(abs(x),X,Y))-off
    def yb(s,x,z,off=0.): X,Y=s._ring(z,False); return float(np.interp(abs(x),X,Y))+off
    def xf(s,y,z): X,Y=s._ring(z,y<s.yc); o=np.argsort(Y); return float(np.interp(y,Y[o],X[o]))
    def side(s,y,z,off=0.):
        """x of the side wall at (y,z)"""
        return float(s.W(np.array(y,float),np.array(z,float)))-off
class G:
    def __init__(s,name,common=True):
        s.name=name; s.dir=os.path.expanduser(f'~/kit/assets/{name}'); s.obj=os.path.expanduser(f'~/out/{name}/obj'); os.makedirs(s.obj,exist_ok=True); s.L=[]
        if common: s.L.append(open(os.path.expanduser('~/veh/common.part')).read()); s.L.append(open(HERE+'/macros.part').read())
    def __call__(s,t): s.L.append(t.strip('\n'))
    def m(s,name,expr,mat): s.L.append(f'{name} = {expr} | mat("{mat}")')
    def mesh(s,name,VF,mat=None,post=''):
        V,F=weld(*VF); p=f'{s.obj}/{name}.obj'
        with open(p,'w') as h: h.write(''.join('v %.6f %.6f %.6f\n'%tuple(v) for v in V)+''.join('f '+' '.join(str(i+1) for i in q)+'\n' for q in F))
        s.L.append(f'{name} = load("{p}"){post}'+(f' | mat("{mat}")' if mat else ''))
    def lr(s,name,expr,mat):
        """right part plus mirrored left part as two objects"""
        s.L.append(f'{name}_r = {expr} | mat("{mat}")'); s.L.append(f'{name}_l = {name}_r | scale(-1,1,1) | mat("{mat}")')
    def both(s,name,expr,mat): s.L.append(f'_{name}h = {expr}\n{name} = union([_{name}h, _{name}h | scale(-1,1,1)]) | mat("{mat}")')
    def save(s): open(f'{s.dir}/{s.name}.sculta','w').write('\n'.join(s.L)+'\n')
# prisms for cutting panels out of a shell; g = gap to pull the outline in
def side(p,x0=.0,x1=2.,g=0): return f"eyz({P2(ccw(p))}{f' | offset2d({f(-g)})' if g else ''},{f(x0)},{f(x1)})"
def front(p,y0,y1,g=0): return f"exz({P2(ccw(p))}{f' | offset2d({f(-g)})' if g else ''},{f(y0)},{f(y1)})"
def top(p,z0,z1,g=0): return f"extrude2d({P2(ccw(p))}{f' | offset2d({f(-g)})' if g else ''},{f(z0)},{f(z1)})"
def rodp(p,r,s=8,closed=False): return f"rod({P2(p)},{f(r)},{s})" if not closed else f"sweep(circle2d({f(r)},segs={s}),{P2(p)},closed=true)"
def barp(p,w,h,r=.003,s=1): return f"bar({P2(p)},{f(w)},{f(h)},{f(r)},{s})"
def bucket(w=.26,recl=16,back_h=.62,depth=.50,bol=.055,wing=.10):
    """sports seat as two padded lofts in local coordinates: hip point at the origin, facing -Y. Returns cushion, backrest, headrest grids"""
    out=[]
    def pad(path,hw,bolst,t,k=15):
        """path=[(y,z,ny,nz,width,bolster)]"""
        g=[];b=[]
        for y,z,ny,nz,wd,bo,am in path:
            r=[];q=[]
            for i in range(k):
                u=-1+2*i/(k-1); a=abs(u); d=bo*sst(.62,.93,a)-bo*.55*sst(.93,1.,a)-.0045*am*(1-sst(0,.055,abs(a-.60))) - .012*(1-a**2)*0
                r.append((u*wd,y+ny*d,z+nz*d)); q.append((u*wd*.97,y-ny*t,z-nz*t))
            g.append(r); b.append(q)
        A=np.array(g);B=np.array(b); m,n=A.shape[:2]; secs=[np.vstack([A[i],B[i][::-1]]) for i in range(m)]; return tube_loft(secs)
    c=math.radians(recl); n=9; cu=[]
    for i in range(n):
        t=i/(n-1); y=-depth+depth*t; z=.055*(1-t)**1.5+(-.05*sst(.88,1,1-t)); cu.append((y,z-.02*sst(.9,1,t),0,1,w*(1-.10*(1-t)**3),bol*(.45+.55*t),1))
    out.append(pad(cu,w,bol,.085))
    ba=[]
    for i in range(12):
        t=i/11; h=back_h*t; lum=-.022*ga(t,.28,.2); y=h*math.sin(c)+lum+.02; z=.03+h*math.cos(c); wd=w*(1-.26*sst(.70,1,t)+.03*ga(t,.55,.25)); ba.append((y+.03*sst(.93,1,t),z,-math.cos(c),math.sin(c),wd,(bol+wing*.35*ga(t,.55,.3))*(1-.7*sst(.75,1,t)),1))
    out.append(pad(ba,w,bol,.07)); return out
# ---------------------------------------------------------------- wheels (axis X, outboard +X, origin at the hub centre)
def tyre_mesh(R,w,ri,grooves=(-.62,-.21,.21,.62),gd=.007,gw=.010,n=96,bulge=.012):
    p=[(ri-.002,-.40),(ri+.004,-.455),(ri+.014,-.475),(ri+.022,-.462),((R+ri)/2,-.5-bulge/w),(R-.030,-.492),(R-.012,-.462),(R-.004,-.41)]
    h=[(r,x*w) for r,x in p]
    for g in grooves: x=g*w*.41/.62*.62; h+=[(R-.0005*abs(g),x-gw/2),(R-gd,x-gw/2+.0015),(R-gd,x+gw/2-.0015),(R-.0005*abs(g),x+gw/2)]
    h+=[(r,-x*w) for r,x in p[::-1]]; S=[]
    for i in range(n): a=2*math.pi*i/n; S.append([(x,r*math.cos(a),r*math.sin(a)) for r,x in h])
    V,F=grid(S,cu=True,cv=True); c=V[F[0]].mean(0)
    return _out(V,F)
def _out(V,F):
    vol=sum(np.dot(V[q[0]],np.cross(V[q[j]],V[q[j+1]])) for q in F for j in range(1,len(q)-1)); return (V,F if vol>0 else [q[::-1] for q in F])
def lathe_x(p,n=64):
    """closed profile [(r,x)] around X"""
    S=[[(x,r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for r,x in p] for i in range(n)]; return _out(*grid(S,cu=True,cv=True))
def join(*l):
    V=[];F=[];n=0
    for v,f_ in l: V.append(np.asarray(v)); F+=[[i+n for i in q] for q in f_]; n+=len(v)
    return np.vstack(V),F
def rotx(VF,a): V,F=VF; c,s=math.cos(a),math.sin(a); return np.asarray(V)@np.array([[1,0,0],[0,c,s],[0,-s,c]]),F
def move(VF,x=0,y=0,z=0): return np.asarray(VF[0])+(x,y,z),VF[1]
def mirx(VF): return np.asarray(VF[0])*(-1,1,1),[q[::-1] for q in VF[1]]
def spoke(r0,r1,xf,a0,a1,wd,dp,n=8,k=10,sq=4.):
    """one wheel spoke from radius r0 to r1; xf(r) face position, a0..a1 angle, wd(t) width, dp(t) depth"""
    S=[]
    for i in range(n+1):
        t=i/n; r=r0+(r1-r0)*t; a=a0+(a1-a0)*t; x=xf(r)-dp(t)/2; o=[]
        for X,Y in se(dp(t)/2,wd(t)/2,sq,k): o.append((x+X,r*math.cos(a)-Y*math.sin(a),r*math.sin(a)+Y*math.cos(a)))
        S.append(o)
    return tube_loft(S)
def coil(r,wr,h,turns,n=14,k=6):
    m=int(turns*n); P=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),h*i/m) for i in range(m+1)]; S=[]
    for i,(x,y,z) in enumerate(P): a=2*math.pi*i/n; S.append([((r+wr*math.cos(b))*math.cos(a),(r+wr*math.cos(b))*math.sin(a),z+wr*math.sin(b)) for b in [2*math.pi*j/k for j in range(k)]])
    return tube_loft(S)
def orient(VF,p,q):
    """moves a mesh built along +Z from the origin so that it runs from p towards q"""
    d=np.subtract(q,p); d=d/np.linalg.norm(d); u=np.cross((0,1,0) if abs(d[1])<.9 else (1,0,0),d); u/=np.linalg.norm(u); v=np.cross(d,u); return np.asarray(VF[0])@np.stack([u,v,d])+p,VF[1]
def inst(g,name,proto,at,rot=None,scale=None): g(f"{name} = inst({proto}, at={P2(at)}, rot={P2(rot) if rot else P2([(0,0,0)]*len(at))}{', scale='+P2(scale) if scale else ''}, name=\"{name}\")")
def wheels4(g,parts,X,FY,RY,Z,XR=None,sr=1.):
    """parts={name:(proto,mat)}: four copies each as w_<name>_0..3 = FR FL RR RL"""
    XR=XR or X
    for n in parts: inst(g,'w_'+n,parts[n],[(X,FY,Z),(-X,FY,Z),(XR,RY,Z),(-XR,RY,Z)],[(0,0,0),(0,0,180)]*2,[(1,1,1),(1,1,1),(sr,1,1),(sr,1,1)])
def wheel_groups(X,FY,RY,Z,XR=None):
    XR=XR or X; return {k:{"rx":f"^w_.*_{i}$","pivot":[x,y,Z]} for i,(k,x,y) in enumerate((('WheelFR',X,FY),('WheelFL',-X,FY),('WheelRR',XR,RY),('WheelRL',-XR,RY)))}
def steering_wheel(R=.18,r=.0145,flat=.0,n=48):
    """rim in the XY plane, face +Z"""
    P=[]
    for i in range(n): a=2*math.pi*i/n; x,y=R*math.cos(a),R*math.sin(a); y=max(y,-R*(1-flat)); P.append((x,y,0))
    S=[]
    for i,p in enumerate(P):
        t=np.subtract(P[(i+1)%n],P[i-1]); t/=np.linalg.norm(t); q=np.array([t[1],-t[0],0]); k=1+.12*ga(abs(math.degrees(math.atan2(p[1],abs(p[0])))-20),0,14); S.append([np.array(p)+q*r*k*math.cos(b)+np.array([0,0,1])*r*k*1.12*math.sin(b) for b in [2*math.pi*j/10 for j in range(10)]])
    return _out(*grid(S,cu=True,cv=True))
def pdist(p,x,y):
    """signed distance of points to a polygon outline (negative inside), for textures"""
    p=np.asarray(p,float); d=np.full(len(x),9.); ins=np.zeros(len(x),bool)
    for (ax,ay),(bx,by) in zip(p,np.roll(p,-1,0)):
        ins^=((ay>y)!=(by>y))&(x<(bx-ax)*(y-ay)/(by-ay+1e-12)+ax); t=np.clip(((x-ax)*(bx-ax)+(y-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2+1e-15),0,1); d=np.minimum(d,np.hypot(x-ax-t*(bx-ax),y-ay-t*(by-ay)))
    return np.where(ins,-d,d)
# ---------------------------------------------------------------- car building blocks
off=lambda p,r:f"{P2(ccw(p))} | offset2d({f(r)})"
def disc_mesh(r0=.115,r1=.196,ribs=24):
    rib=(np.array([(x,(r0+r1)/2-.028+.055*j,q) for x in(-.034,-.026) for j in(0,1) for q in(-.003,.003)]),[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]])
    return join(lathe_x([(r0,-.045),(r1,-.045),(r1,-.032),(r0,-.032)],56),lathe_x([(r0,-.028),(r1,-.028),(r1,-.015),(r0,-.015)],56),lathe_x([(.050,-.022),(r0+.003,-.040),(r0+.003,-.020),(.082,.000),(.050,.000)],36),*[rotx(rib,2*math.pi*k/ribs) for k in range(ribs)])
def corner(g,n,cy,sg,WX,Z,XI=.42,r1=.196,cal='red_paint',ra=.392,liner=True,zt=.62,lx=(.52,.925)):
    """caliper, upright, links, coil over damper and arch liner for one axle, both sides"""
    c=ccw(arc(0,0,r1+.016,58,122,8)+arc(0,0,r1-.068,122,58,8))
    g.both(f'caliper_{n}',f"exyb({P2(c)},-0.036,0.036,0.006,1) | cut(extrude2d({P2(ccw(arc(0,0,r1+.004,50,130,8)+arc(0,0,.05,130,50,4)))},-0.018,0.018)) | rot(0,90,0) | rot({0 if sg>0 else 180},0,0) | move({f(WX-.030)},{f(cy)},{f(Z)})",cal)
    g.both(f'upright_{n}',f"union([cyx(0.055,{f(WX-.17)},{f(WX-.045)},{f(cy)},{f(Z)},20),rbox(0.05,0.07,0.26,0.012,{f(WX-.13)},{f(cy)},{f(Z)},1),{rodp([(XI,cy-.17,Z-.11),(WX-.12,cy,Z-.12),(XI,cy+.17,Z-.11)],.013)},{rodp([(XI,cy-.13,Z+.095),(WX-.13,cy,Z+.11),(XI,cy+.13,Z+.095)],.011)},{rodp([(XI-.04,cy+.09*sg,Z-.015),(WX-.13,cy+.07*sg,Z-.015)],.010)}])",'cast_alu')
    a=(WX-.19,cy-.05*sg,Z-.045); b=(XI+.08,cy-.05*sg,zt); g.mesh(f'_sp{n}',orient(coil(.040,.006,math.dist(a,b)*.72,7,12,5),a,b)); g.both(f'coil_{n}',f"_sp{n}",'spring_yellow'); g.both(f'damper_{n}',f"union([{rodp([a,tuple(np.add(a,np.subtract(b,a)*.62))],.022,12)},{rodp([tuple(np.add(a,np.subtract(b,a)*.5)),b],.012,10)}])",'zinc')
    if liner:
        lin=[[(x,cy+r*math.cos(math.radians(q)),Z+r*math.sin(math.radians(q))) for x,r in((lx[0],ra),((lx[0]+lx[1])/2,ra+.006),(lx[1],ra+.006))] for q in np.linspace(-28,208,22)]; g.mesh(f'_ln{n}',thick(*grid(lin,flip=True),.004)); g.both(f'liner_{n}',f"_ln{n}",'liner')
def door(g,n,outl,win=None,frame=None,mat='body_paint',card='door_vinyl',xmin=.02):
    """outer skin, folded edge, inner card, jamb and seal from the shells _sh _st _sc _sj, cabin opening _cab and arches _arch"""
    d=P2(ccw(outl)); P=lambda o:f"eyz({o},{f(xmin)},1.4)"
    g.lr(f'door_skin{n}',f"_sh | intersect({P(d+' | offset2d(-0.0025)')}) | cut(_cab)",mat)
    g.lr(f'door_edge{n}',f"_st | intersect({P(d+' | offset2d(-0.0030) | cut2d('+d+' | offset2d(-0.0130))')}) | cut(_cab)",mat)
    g.lr(f'door_card{n}',f"_sc | intersect({P(d+' | offset2d(-0.0040)')}) | cut(_cab)",card)
    g.lr(f'jamb{n}',f"_sj | intersect({P(d+' | offset2d(0.0220) | cut2d('+d+' | offset2d(0.0030))')}) | cut(_cab) | cut(_arch)",mat)
    if frame: g.lr(f'door_frame{n}',f"_hs | intersect(eyz({off(frame,-.002)},0.2,1.3)) | cut(eyz({P2(ccw(win))},0.2,1.3))",mat); g.lr(f'door_trim{n}',f"_hi | intersect(eyz({off(frame,-.004)},0.2,1.3)) | cut(eyz({off(win,-.004)},0.2,1.3))",card)
    if win: g.lr(f'glass_door{n}',f"_hg | intersect(eyz({off(win,.011)},0.2,1.3))",'glass'); g.lr(f'door_wseal{n}',f"_hs | intersect(eyz({off(win,.004)} | cut2d({off(win,-.009)}),0.2,1.3)) | move(0.0022,0,0)",'rubber')
def cab_hole(h,T,k=2):
    z=T(h.U*0,h.V*2)
    for i in range(6): x,y=h.xy(h.U,h.V,z,0*h.U); z=T(x,y)
    return [(float(a),float(c)) for a,c in zip(x,y)][::k]
