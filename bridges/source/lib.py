import bpy
import numpy as np, json, struct, os, math
from mathutils.geometry import tessellate_polygon
from mathutils import Vector
TEX='/home/user/br/tex/'
A=lambda x:np.asarray(x,float)
def srgb(h): 
    c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)]); return tuple(np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4))
class B:
    """Z-up builder: x along bridge, y across (+y = left when looking to +x), z up. Metres."""
    def __init__(s,name,lod=0):
        s.name=name; s.lod=lod; s.d={}; s.node='structure'; s.mat='steel'; s.mats={}; s.pivot={}; s.map=None; s.grime=True; s.tide=None; s.sub=2.; s.reach=9.; s.edge0=(True,True)
    def material(s,name,tex=None,tile=6.,color='ffffff',emit=None,metal=None,rough=None): s.mats[name]=dict(tex=tex,tile=tile,color=srgb(color),emit=emit,metal=metal,rough=rough)
    def at(s,node=None,mat=None):
        if node: s.node=node
        if mat: s.mat=mat
        return s
    @property
    def tile(s): return s.mats[s.mat]['tile']
    def add(s,v,f,uv,n,tone=1.,e=None):
        l=s.d.setdefault((s.node,s.mat),[[],[],[],[],[],0,[]]); k=len(v); l[6].append(np.tile([500.,1000.,500.,1000.],(k,1)) if e is None else e)
        l[0].append(v); l[1].append(n); l[2].append(uv); l[3].append(np.broadcast_to(np.asarray(tone,float),(k,)) ); l[4].append(f+l[5]); l[5]+=k
    def quads(s,P,uv=None,tone=1.,raw=False,edges=(True,True)):
        """P (K,4,3) CCW from outside; uv in metres (K,4,2)"""
        P=A(P).reshape(-1,4,3)
        n=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]); L=np.linalg.norm(n,axis=1); ok=L>1e-9; 
        if uv is None:
            nn=n/np.maximum(L,1e-9)[:,None]; uv=np.empty((len(P),4,2)); az=np.abs(nn[:,2])>.75; ax=(~az)&(np.abs(nn[:,0])>=np.abs(nn[:,1])); ay=~(az|ax)
            uv[az]=P[az][:,:,[0,1]]; uv[ax]=P[ax][:,:,[1,2]]; uv[ay]=P[ay][:,:,[0,2]]
        uv=A(uv).reshape(-1,4,2); tone=np.broadcast_to(np.asarray(tone,float),(len(P),))
        P,n,L,uv,tone=P[ok],n[ok],L[ok],uv[ok],tone[ok]; K=len(P)
        if not K: return
        n=n/L[:,None]; lu=(np.linalg.norm(P[:,1]-P[:,0],axis=1)+np.linalg.norm(P[:,2]-P[:,3],axis=1))/2; lv=(np.linalg.norm(P[:,3]-P[:,0],axis=1)+np.linalg.norm(P[:,2]-P[:,1],axis=1))/2
        z=0*lu; E=np.empty((K,4,4)); far=np.stack([z+500]*4,1)
        E[...,0]=np.stack([z,lu,lu,z],1) if edges[0] else far; E[...,1]=lu[:,None] if edges[0] else 1000; E[...,2]=np.stack([z,z,lv,lv],1) if edges[1] else far; E[...,3]=lv[:,None] if edges[1] else 1000
        if s.lod==0 and not raw:   # tessellate so the baked wear masks have something to live on; thin members only get cut lengthwise
            thin=np.minimum(lu,lv)<.9; q=np.where(thin,s.sub*2.6,s.sub); nu=np.clip(np.ceil(lu/q-.2),1,80).astype(int); nv=np.clip(np.ceil(lv/q-.2),1,80).astype(int)
            nu[thin&(lu<lv)]=1; nv[thin&(lv<=lu)]=1; tiny=np.maximum(lu,lv)<s.sub*1.5; nu[tiny]=1; nv[tiny]=1
        else: nu=nv=np.ones(K,int)
        for key in np.unique(nu*1000+nv):
            m=(nu*1000+nv)==key; a,b=divmod(int(key),1000); U,V=np.linspace(0,1,a+1),np.linspace(0,1,b+1)
            if a*b==1: p,t,e=P[m],uv[m],E[m]; nn,tt=n[m],tone[m]
            else:
                g=lambda X:(lambda G:np.stack([G[:,:-1,:-1],G[:,1:,:-1],G[:,1:,1:],G[:,:-1,1:]],3).reshape(-1,4,X.shape[2]) if 0 else np.stack([G[:,:-1,:-1],G[:,1:,:-1],G[:,1:,1:],G[:,:-1,1:]],3).reshape(-1,4,X.shape[2]))(sum(w[None,:,:,None]*X[:,c][:,None,None] for c,w in enumerate((np.outer(1-U,1-V),np.outer(U,1-V),np.outer(U,V),np.outer(1-U,V)))))
                p,t,e=g(P[m]),g(uv[m]),g(E[m]); nn,tt=np.repeat(n[m],a*b,0),np.repeat(tone[m],a*b)
            k=len(p); i=np.arange(k)[:,None]*4; s.add(p.reshape(-1,3),np.concatenate([i+[0,1,2],i+[0,2,3]]),t.reshape(-1,2)/(1 if raw else s.tile),np.repeat(nn,4,0),np.repeat(tt,4),e.reshape(-1,4))
    def poly(s,pts,n_hint,tone=1.,uv=None):
        """planar polygon, any shape"""
        p=A(pts); t=np.array(tessellate_polygon([[Vector(q) for q in p]])); 
        if not len(t): return
        a=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]); h=A(n_hint); h=h/np.linalg.norm(h); t=np.where((a@h>0)[:,None],t,t[:,::-1])
        if uv is None: uv=p[:,[0,1]] if abs(h[2])>.75 else (p[:,[1,2]] if abs(h[0])>abs(h[1]) else p[:,[0,2]])
        s.add(p,t,A(uv)/s.tile,np.broadcast_to(h,p.shape).copy(),tone)
    def beams(s,p0,p1,w,h,up=(0,0,1),caps=False,tone=1.):
        p0=np.atleast_2d(A(p0)); p1=np.atleast_2d(A(p1)); p0,p1=np.broadcast_arrays(p0,p1); K=len(p0); 
        if not K: return
        t=p1-p0; L=np.linalg.norm(t,axis=1,keepdims=True); t=t/np.maximum(L,1e-9); up=np.broadcast_to(A(up),(K,3)).copy()
        bad=np.abs((t*up).sum(1))>.98; up[bad]=[1,0,0]; sd=np.cross(t,up); sd/=np.linalg.norm(sd,axis=1,keepdims=True); u=np.cross(sd,t)
        w=np.broadcast_to(np.asarray(w,float),(K,))[:,None]/2; h=np.broadcast_to(np.asarray(h,float),(K,))[:,None]/2
        c=[sd*w*a+u*h*b for a,b in((1,-1),(1,1),(-1,1),(-1,-1))]; off=(p0.sum(1)*.37%1)[:,None]*s.tile; Q=[];U=[]
        for i in range(4):
            a,b=c[i],c[(i+1)%4]; Q.append(np.stack([p0+a,p1+a,p1+b,p0+b],1)); e=np.linalg.norm(a-b,axis=1)[:,None]
            U.append(np.stack([np.hstack([off*0,off]),np.hstack([off*0,off+L]),np.hstack([e,off+L]),np.hstack([e,off])],1))
        if caps:
            Q+= [np.stack([p1+c[k] for k in (0,3,2,1)],1),np.stack([p0+c[k] for k in (0,1,2,3)],1)]
            e=np.stack([np.hstack([w*0,w*0]),np.hstack([2*w,w*0]),np.hstack([2*w,2*h]),np.hstack([w*0,2*h])],1); U+=[e,e]
        # orientation check on first
        q=Q[0]; n=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]); flip=((n*((q.mean(1))-(p0+p1)/2)).sum(1)<0)
        if flip.any(): Q=[q_[:,::-1] for q_ in Q[:4]]+Q[4:]; U=[u_[:,::-1] for u_ in U[:4]]+U[4:]
        if caps:
            for j,sg in ((4,1),(5,-1)):
                q=Q[j]; n=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]); 
                if ((n*t).sum(1)*sg<0).any(): Q[j]=q[:,::-1]
        s.quads(np.concatenate(Q),np.concatenate(U),np.tile(np.broadcast_to(np.asarray(tone,float),(K,)),len(Q)))
    def box(s,c,sz,caps=True,tone=1.): 
        c=np.atleast_2d(A(c)); sz=np.broadcast_to(A(sz),c.shape); d=np.zeros_like(c); d[:,2]=sz[:,2]/2
        x,y,z=[sz[:,i:i+1]/2*np.eye(3)[i] for i in range(3)]; Q=[]
        for a,b,e in ((x,y,z),(y,z,x),(z,x,y)):
            Q+= [np.stack([c+e-a-b,c+e+a-b,c+e+a+b,c+e-a+b],1),np.stack([c-e-a-b,c-e-a+b,c-e+a+b,c-e+a-b],1)]
        s.quads(np.concatenate(Q),tone=np.tile(np.broadcast_to(np.asarray(tone,float),(len(c),)),6))
    def laced(s,p0,p1,w,h,up=(0,0,1),leg=.16,bay=None):
        """Latticed member: four corner angles, X lacing on the two sides seen from outside, plates elsewhere (LOD0); plain beam otherwise."""
        p0=np.atleast_2d(A(p0)); p1=np.atleast_2d(A(p1))
        if s.lod>0: return s.beams(p0,p1,w,h,up)
        for a,b in zip(p0,p1):
            t=b-a; L=np.linalg.norm(t); t/=L; u=A(up); 
            if abs(t@u)>.98: u=A([1,0,0])
            sd=np.cross(t,u); sd/=np.linalg.norm(sd); u=np.cross(sd,t); g=leg
            cs=[a+sd*(w/2-g/2)*i+u*(h/2-g/2)*j for i,j in((1,1),(1,-1),(-1,1),(-1,-1))]; s.beams(cs,[c+t*L for c in cs],g,g,u)
            n=max(2,int(round(L/(bay or max(w,h)*1.0)))); k=np.linspace(0,L,n+1)[:,None]
            for sg in(1,-1):
                f=a+sd*(w/2-.03)*sg; z=np.where(np.arange(n+1)%2==0,1,-1)[:,None]*(h/2-g/2)
                P=f+t*k+u*z; Q=f+t*k-u*z; s.beams(P[:-1],P[1:],g*.35,g*.8,sd); s.beams(Q[:-1],Q[1:],g*.35,g*.8,sd)
                f=a+u*(h/2-.03)*sg; z=np.where(np.arange(n+1)%2==0,1,-1)[:,None]*(w/2-g/2); P=f+t*k+sd*z; s.beams(P[:-1],P[1:],g*.8,g*.35,u)
    def loft(s,R,smooth=False,cap0=False,cap1=False,closed=True,tone=1.,uvs=None):
        """R (rings,N,3)."""
        R=A(R); M,N,_=R.shape; C=np.concatenate([R,R[:,:1]],1) if closed else R; seg=np.linalg.norm(np.diff(C,axis=1),axis=2).mean(0); U=np.concatenate([[0],np.cumsum(seg)])
        cen=C.mean(1); V=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(cen,axis=0),axis=1))]); V=V+cen[0,2] 
        if closed: k=max(1,round(U[-1]/s.tile)); U=U*(k*s.tile/U[-1]) if smooth else U
        a,b,c,d=C[:-1,:-1],C[:-1,1:],C[1:,1:],C[1:,:-1]; Q=np.stack([a,b,c,d],2).reshape(-1,4,3)
        n=np.cross(Q[:,2]-Q[:,0],Q[:,3]-Q[:,1]); flip=closed and ((n*(Q.mean(1)-np.repeat((cen[:-1]+cen[1:])/2,C.shape[1]-1,0))).sum()<0)
        uu=np.broadcast_to(U,(M,len(U))); vv=np.broadcast_to(V[:,None],(M,len(U))); UV=np.dstack([uu,vv])
        if smooth:
            tu=np.roll(R,-1,1)-np.roll(R,1,1) if closed else np.gradient(R,axis=1); tv=np.gradient(R,axis=0) if M>1 else R; nn=np.cross(tu,tv); nn/=np.maximum(np.linalg.norm(nn,axis=2,keepdims=True),1e-9)
            if flip: nn=-nn
            if closed: nn=np.concatenate([nn,nn[:,:1]],1)
            idx=np.arange(M*C.shape[1]).reshape(M,-1); f=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],2).reshape(-1,4)
            if flip: f=f[:,::-1]
            s.add(C.reshape(-1,3),np.concatenate([f[:,:3],f[:,[0,2,3]]]),UV.reshape(-1,2)/s.tile,nn.reshape(-1,3),tone)
        else:
            q=np.stack([UV[:-1,:-1],UV[:-1,1:],UV[1:,1:],UV[1:,:-1]],2).reshape(-1,4,2)
            if flip: Q=Q[:,::-1]; q=q[:,::-1]
            s.quads(Q,q,tone,edges=(True,False))
        for on,i,sg in((cap0,0,-1),(cap1,-1,1)):
            if on:
                o=0 if i==0 else -2; h=(cen[o+1]-cen[o])*sg; s.poly(R[i],h if np.linalg.norm(h)>0 else (0,0,sg),tone)
    def tube(s,path,r,seg=12):
        p=A(path); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); up=A([0,0,1]) if np.abs(t[:,2]).max()<.95 else A([0,1,0]) if np.abs(t[:,1]).max()<.95 else A([1,0,0])
        sd=np.cross(t,up); sd/=np.linalg.norm(sd,axis=1,keepdims=True); u=np.cross(sd,t); a=np.arange(seg)*2*np.pi/seg; r=np.broadcast_to(np.asarray(r,float),(len(p),))[:,None,None]
        s.loft(p[:,None]+r*(np.cos(a)[None,:,None]*sd[:,None]+np.sin(a)[None,:,None]*u[:,None]),smooth=True)
    def cyls(s,p0,p1,r,seg=6,r1=None,v0=0.):
        p0=np.atleast_2d(A(p0)); p1=np.atleast_2d(A(p1)); K=len(p0); LL=np.linalg.norm(p1-p0,axis=1)
        if s.lod==0 and np.max(r)>.35 and LL.max()>s.sub*4:
            ra=np.broadcast_to(np.asarray(r,float),(K,)); rz=ra if r1 is None else np.broadcast_to(np.asarray(r1,float),(K,)); M=int(np.ceil(LL.max()/(s.sub*2)))
            for i in range(M): a,b=i/M,(i+1)/M; s._cyl(p0+(p1-p0)*a,p0+(p1-p0)*b,ra+(rz-ra)*a,seg,ra+(rz-ra)*b,LL*a)
        else: s._cyl(p0,p1,r,seg,r1,v0)
    def _cyl(s,p0,p1,r,seg,r1,v0):
        K=len(p0); t=p1-p0; L=np.linalg.norm(t,axis=1); t/=L[:,None]; up=np.where(np.abs(t[:,2:])>.9,[[1.,0,0]],[[0,0,1.]])
        sd=np.cross(t,up); sd/=np.linalg.norm(sd,axis=1,keepdims=True); u=np.cross(sd,t); a=np.linspace(0,2*np.pi,seg+1); rr=np.broadcast_to(np.asarray(r,float),(K,)); rb=rr if r1 is None else np.broadcast_to(np.asarray(r1,float),(K,))
        n=np.cos(a)[None,:,None]*sd[:,None]+np.sin(a)[None,:,None]*u[:,None]; P=np.stack([p0[:,None]+n*rr[:,None,None],p1[:,None]+n*rb[:,None,None]],1).reshape(-1,3); nn=np.stack([n,n],1).reshape(-1,3)
        uv=np.zeros((K,2,seg+1,2)); uv[...,0]=a/(2*np.pi)*np.maximum(1,np.round(2*np.pi*rr/s.tile))[:,None,None]*s.tile; uv[:,0,:,1]=(np.zeros(K)+v0)[:,None]; uv[:,1,:,1]=(L+v0)[:,None]
        i=np.arange(seg)+(np.arange(K)*2*(seg+1))[:,None]; m=seg+1; f=np.stack([i,i+1,i+1+m,i+m],2).reshape(-1,4); q=P[f[0]]; 
        if np.cross(q[1]-q[0],q[2]-q[0])@nn[f[0,0]]<0: f=f[:,::-1]
        s.add(P,np.concatenate([f[:,:3],f[:,[0,2,3]]]),uv.reshape(-1,2)/s.tile,nn,1.)
    def sweep(s,prof,xs,zf,yf=0.,caps=True,closed=True,tone=1.):
        """profile (N,2) (y,z) swept along x with vertical offset zf(x)"""
        xs=A(xs); pr=A(prof); z=np.broadcast_to(A(zf(xs)),xs.shape); R=np.empty((len(xs),len(pr),3)); R[...,0]=xs[:,None]; R[...,1]=pr[None,:,0]+yf; R[...,2]=pr[None,:,1]+z[:,None]; s.loft(R,cap0=caps and closed,cap1=caps and closed,closed=closed,tone=tone)
    def road(s,y0,y1,xs,zf,L=48.):
        xs=A(xs); z=np.broadcast_to(A(zf(xs)),xs.shape); a=np.stack([xs,0*xs+y0,z],1); b=np.stack([xs,0*xs+y1,z],1)
        v=xs/L; Z=0*v; o=0*v+1; P=np.stack([a[:-1],a[1:],b[1:],b[:-1]],1); uv=np.stack([np.stack([Z[:-1],v[:-1]],1),np.stack([Z[1:],v[1:]],1),np.stack([o[1:],v[1:]],1),np.stack([o[:-1],v[:-1]],1)],1); 
        if y1<y0: P=P[:,::-1]; uv=uv[:,::-1]
        s.quads(P,uv,raw=True)
    def extrude(s,pts,vec,tone=1.):
        """planar polygon pts extruded by vec, capped"""
        p=A(pts); v=A(vec); s.loft(np.stack([p,p+v]),cap0=True,cap1=True,tone=tone)
    def rail(s,y,xs,zf,h=1.1,step=2.5,bars=3):
        """parapet railing"""
        xs=A(xs)
        if s.lod==2: return
        z=np.broadcast_to(A(zf(xs)),xs.shape); p=np.stack([xs,0*xs+y,z],1)
        if s.lod==1: q=p+[0,0,h*.55]; s.beams(q[:-1],q[1:],.08,h*.5); return
        for i in range(bars): q=p+[0,0,h*(i+1)/bars]; s.beams(q[:-1],q[1:],.07,.07 if i<bars-1 else .10)
        X=np.arange(xs[0],xs[-1]+.01,step); q=np.stack([X,0*X+y,np.interp(X,xs,z)],1); s.beams(q,q+[0,0,h],.09,.09)
    def lamps(s,xs,y,zf,arm,h=10.):
        """lamp posts with emissive heads; arm = signed reach across"""
        if s.lod==2: return
        o=s.mat; xs=A(xs); z=np.broadcast_to(A(zf(xs)),xs.shape); p=np.stack([xs,0*xs+y,z],1); top=p+[0,0,h]; e=top+[0,arm,.5]
        s.at(mat='galv'); s.cyls(p,top,.11,6 if s.lod==0 else 3,r1=.07); s.beams(top,e,.09,.09); s.box(e+[0,np.sign(arm)*.35,.0],(.32,.9,.14)); s.at(mat='lamp'); s.box(e+[0,np.sign(arm)*.35,-.085],(.24,.7,.05)); s.at(mat=o)
    def beacon(s,pts,r=.6):
        o=s.mat; s.at(mat='beacon'); s.box(pts,(r,r,r*1.3)); s.at(mat=o)
    # ---------- output
    def finalize(s):
        """merge parts, bake occlusion + rain-leak masks by ray casting against the bridge itself"""
        if hasattr(s,'_fin'): return s._fin
        W=(2*np.pi/np.array([17,29,45,70,110,180]))[:,None]; r=np.random.default_rng(1); w=r.normal(size=(6,3)); W=w/np.linalg.norm(w,axis=1,keepdims=True)*W; ph=r.uniform(0,6.28,6); parts=[]; TV=[];TF=[];k=0
        for (nd,mt),l in s.d.items():
            v,n,uv,t,f,e=[np.concatenate(l[i]) for i in(0,1,2,3,4,6)]; parts.append([nd,mt,v,n,uv,t.copy(),f,e]); TV.append(v); TF.append(f+k); k+=len(v)
        ao,lk=bake(np.concatenate(TV),np.concatenate([p[3] for p in parts]),np.concatenate(TF),s.reach)
        if s.lod: ao=.80+.20*ao if s.lod==1 else 0*ao+.92; lk=lk*(.5 if s.lod==1 else 0)   # too few vertices to interpolate corner shading
        i=0; out={}
        for nd,mt,v,n,uv,t,f,e in parts:
            a,L=ao[i:i+len(v)],lk[i:i+len(v)]; i+=len(v)
            if not s.mats[mt]['emit']: t*=(1+.02*np.sin(v@W.T+ph).sum(1)/1.6)*(.72+.28*a)
            if s.map: v,n=s.map(v,n)
            out.setdefault(nd,[]).append((mt,v-A(s.pivot.get(nd,(0,0,0))),n,uv,np.clip(t,0,1),f,np.stack([a,L],1),e))
        s._fin=out; return out
    def tris(s): return sum(sum(len(q) for q in l[4]) for l in s.d.values())
def bake(V,Nn,F,reach):
    from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
    sc=rs.EmbreeScene(); TriangleMesh(sc,V[F].astype(np.float32)); Nn=Nn/np.maximum(np.linalg.norm(Nn,axis=1,keepdims=True),1e-9)
    key=np.concatenate([np.round(V*50),np.round(Nn*8)],1).astype(np.int32); _,ix,inv=np.unique(np.ascontiguousarray(key).view(np.dtype((np.void,24))).ravel(),return_index=True,return_inverse=True); v,n=V[ix],Nn[ix]; m=len(v)
    up=np.where(abs(n[:,2:])>.9,[[1.,0,0]],[[0,0,1.]]); t=np.cross(up,n); t/=np.linalg.norm(t,axis=1,keepdims=True); b=np.cross(n,t); o=(v+n*.07).astype(np.float32); ao=np.zeros(m); R=18
    for i in range(R):
        u=(i+.5)/R; ph=i*2.39996; q=np.sqrt(u); d=(t*q*np.cos(ph)+b*q*np.sin(ph)+n*np.sqrt(1-u)).astype(np.float32); h=sc.run(o,d,query='DISTANCE'); ao+=np.where(h<reach,np.sqrt(np.clip(h/reach,0,1)),1.)
    wall=abs(n[:,2])<.6; lk=np.zeros(m); hz=n*[1,1,0]; hz/=np.maximum(np.linalg.norm(hz,axis=1,keepdims=True),1e-6)
    h=sc.run((v+hz*.16+[0,0,-.02]).astype(np.float32),np.tile(np.float32([0,0,1]),(m,1)),query='DISTANCE'); lk=np.where(wall&(h<30),np.exp(-h/6.),0); 
    h2=sc.run((v-hz*.10+[0,0,.02]).astype(np.float32),np.tile(np.float32([0,0,1]),(m,1)),query='DISTANCE'); lk=np.where(wall,np.maximum(lk,.0),0)
    return np.clip(ao/R,0,1)[inv].astype(np.float32),lk[inv].astype(np.float32)
def tex_bytes(name,res,_c={}):
    from PIL import Image; import io
    if (name,res) not in _c:
        if res==2048: _c[name,res]=open(TEX+name+'.jpg','rb').read()
        else: b=io.BytesIO(); Image.open(TEX+name+'.jpg').resize((res,res),Image.LANCZOS).save(b,'JPEG',quality=88); _c[name,res]=b.getvalue()
    return _c[name,res]
def write_glb(b,path,res=2048,collision=False):
    data=bytearray(); views=[];acc=[];meshes=[];nodes=[];mats=[];imgs=[];texs=[];mi={};ti={}
    def view(by,target=None):
        while len(data)%4: data.append(0)
        views.append(dict(buffer=0,byteOffset=len(data),byteLength=len(by),**({'target':target} if target else {}))); data.extend(by); return len(views)-1
    def accessor(a,ct,ty,target,mm=False,norm=False):
        d=dict(bufferView=view(a.tobytes(),target),componentType=ct,count=len(a) if ty!='SCALAR' else a.size,type=ty)
        if mm: d['min']=a.min(0).tolist(); d['max']=a.max(0).tolist()
        if norm: d['normalized']=True
        acc.append(d); return len(acc)-1
    def tex(n):
        if n not in ti: imgs.append(dict(uri='../textures/'+n+'.jpg',name=n)); texs.append(dict(source=len(imgs)-1,sampler=0)); ti[n]=len(texs)-1
        return ti[n]
    def mat(n):
        if n not in mi:
            m=b.mats[n]; p=dict(baseColorFactor=[*map(float,m['color']),1.],metallicFactor=float(m['metal'] if m['metal'] is not None else (1 if m['tex'] else 0)),roughnessFactor=float(m['rough'] if m['rough'] is not None else (1 if m['tex'] else .5))); d=dict(name=n,pbrMetallicRoughness=p)
            if m['tex']:
                p['baseColorTexture']=dict(index=tex(m['tex']+'_alb')); p['metallicRoughnessTexture']=dict(index=tex(m['tex']+'_orm')); d['occlusionTexture']=dict(index=tex(m['tex']+'_orm')); d['normalTexture']=dict(index=tex(m['tex']+'_nrm'))
            if m['emit']: d['emissiveFactor']=list(map(float,m['emit'][0])); d['extensions']={'KHR_materials_emissive_strength':{'emissiveStrength':m['emit'][1]}}
            mats.append(d); mi[n]=len(mats)-1
        return mi[n]
    Z=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1).astype(np.float32)
    F=b.finalize()
    if collision: 
        allv=[];allf=[];k=0
        for nd,ps in F.items():
            for mt,v,n,uv,t,f,_,_ in ps: allv.append(v+A(b.pivot.get(nd,(0,0,0)))); allf.append(f+k); k+=len(v)
        F={b.name+'-colonly':[(None,np.concatenate(allv),None,None,None,np.concatenate(allf),None,None)]}
    for nd,ps in F.items():
        pr=[]
        for mt,v,n,uv,t,f,mk,e in ps:
            a=dict(POSITION=accessor(Z(v),5126,'VEC3',34962,True)); d=dict(attributes=a,indices=accessor(f.astype(np.uint32).ravel(),5125,'SCALAR',34963))
            if mt:
                n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); a['NORMAL']=accessor(Z(n),5126,'VEC3',34962); uv=uv.copy(); uv[:,1]=1-uv[:,1]; a['TEXCOORD_0']=accessor(uv.astype(np.float32),5126,'VEC2',34962)
                if not b.mats[mt]['emit']: a['TEXCOORD_1']=accessor((mk*65535).round().astype(np.uint16),5123,'VEC2',34962,norm=True); a['TEXCOORD_2']=accessor(e[:,:2].astype(np.float32),5126,'VEC2',34962); a['TEXCOORD_3']=accessor(e[:,2:].astype(np.float32),5126,'VEC2',34962)
                if not b.mats[mt]['emit']: a['COLOR_0']=accessor((np.stack([t,t,t,np.ones_like(t)],1)*255).round().astype(np.uint8),5121,'VEC4',34962,norm=True)
                d['material']=mat(mt)
            pr.append(d)
        meshes.append(dict(name=nd,primitives=pr)); o=dict(name=nd,mesh=len(meshes)-1); pv=b.pivot.get(nd)
        if pv and not collision: o['translation']=[pv[0],pv[2],-pv[1]]
        nodes.append(o)
    nodes.append(dict(name=b.name,children=list(range(len(nodes)))))
    while len(data)%4: data.append(0)
    j=dict(asset=dict(version='2.0',generator='bridge builder'),scene=0,scenes=[dict(nodes=[len(nodes)-1])],nodes=nodes,meshes=meshes,accessors=acc,bufferViews=views,buffers=[dict(byteLength=len(data))])
    if mats: j.update(materials=mats,extensionsUsed=['KHR_materials_emissive_strength'])
    if imgs: j.update(images=imgs,textures=texs,samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)])
    js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
    with open(path,'wb') as f: f.write(struct.pack('<III',0x46546C67,2,28+len(js)+len(data))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(data),0x004E4942)+bytes(data))
# ---- shapes
def rect(cx,cy,lx,ly,z,ch=0.):
    x,y=lx/2,ly/2
    if ch<=0: p=[(-x,-y),(x,-y),(x,y),(-x,y)]
    else: p=[(-x+ch,-y),(x-ch,-y),(x,-y+ch),(x,y-ch),(x-ch,y),(-x+ch,y),(-x,y-ch),(-x,-y+ch)]
    return A([(cx+a,cy+b,z) for a,b in p])
def notched(cx,cy,lx,ly,z,a,c):
    """rectangle with stepped (art-deco) corners"""
    x,y=lx/2,ly/2; q=[(x,y-2*c),(x-a,y-2*c),(x-a,y-c),(x-2*a,y-c),(x-2*a,y)]; p=q+[(-u,v) for u,v in q[::-1]]+[(-u,-v) for u,v in q]+[(u,-v) for u,v in q[::-1]]
    return A([(cx+u,cy+v,z) for u,v in p])
def circ(cx,cy,r,z,n,ry=None): a=np.arange(n)*2*np.pi/n+np.pi/n; return np.stack([cx+r*np.cos(a),cy+(ry or r)*np.sin(a),0*a+z],1)
def stadium(cx,cy,lx,ly,z,n=16):
    """rounded ends along y"""
    r=lx/2; a=np.linspace(0,np.pi,n//2+1); t=np.stack([r*np.cos(a),r*np.sin(a)+ly/2-r],1); p=np.concatenate([t,-t]); return np.column_stack([cx+p[:,0],cy+p[:,1],np.full(len(p),z)])
def steps(a,b,d): n=max(1,int(math.ceil((b-a)/d-1e-6))); return np.linspace(a,b,n+1)
def common(b):
    b.material('galv','paint',3.,'9aa0a4'); b.material('lamp',color='fff1d0',emit=((1,.82,.5),4.)); b.material('beacon',color='ff2010',emit=((1,.05,.02),12.)); b.material('glass',color='101820',rough=.08,metal=.0)
def cable_z(L,ztop,zmid):
    return lambda x:zmid+(ztop-zmid)*(x/(L/2))**2
def suspension(b,L,ztop,zmid,sides,ys,r,hang,zdeck,hr=.06,pairs=0.,clamp=True):
    """main cables + hangers. sides: [(x_anchor,z_anchor,sag,hangers list or None)] ; hang: xs in main span"""
    zc=cable_z(L,ztop,zmid); lod=b.lod; seg=(16,6,4)[lod]; n=(20.,60.,120.)[lod]; b.at('cables','cable')
    def hangers(xs,z):
        if lod==2 or xs is None or not len(xs): return
        xs=A(xs); o=(-pairs/2,pairs/2) if pairs and lod==0 else (0,)
        for y in ys:
            for d in o:
                t=np.stack([xs+d,0*xs+y,z(xs)],1); u=np.stack([xs+d,0*xs+y,zdeck(xs)],1); k=t[:,2]-u[:,2]>.8; b.cyls(u[k],t[k],hr*(1 if lod==0 else 1.8),5 if lod==0 else 3)
            if lod==0 and clamp:
                t=np.stack([xs,0*xs+y,z(xs)],1); g=np.stack([0*xs+1,0*xs,np.gradient(z(xs),xs)],1); g/=np.linalg.norm(g,axis=1,keepdims=True); b.cyls(t-g*.7,t+g*.7,r*1.25,10)
    X=steps(-L/2,L/2,n)
    for y in ys: b.tube(np.stack([X,0*X+y,zc(X)],1),r*(1,1.1,1.5)[lod],seg)
    hangers(hang,zc)
    for xa,za,sag,hx in sides:
        x0=np.sign(xa)*L/2; f=lambda x,x0=x0,xa=xa,za=za,sag=sag:(lambda t:ztop+(za-ztop)*t-4*sag*t*(1-t))((x-x0)/(xa-x0)); X=np.linspace(x0,xa,max(3,int(abs(xa-x0)/n)))
        for y in ys: b.tube(np.stack([X,0*X+y,f(X)],1),r*(1,1.1,1.5)[lod],seg)
        hangers(hx,f)
    return zc
