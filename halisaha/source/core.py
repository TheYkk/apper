"""Minimal mesh builder + GLB writer. Z-up while modelling, written Y-up. Metres."""
import numpy as np, math, os, json, struct, io
from PIL import Image
TEX=os.path.expanduser('~/halisaha/tex/')
LOD=0
def seg(n): return max(4 if LOD==2 else 5,{0:n,1:int(n*.5),2:int(n*.3)}[LOD])
def lin(h):
    if isinstance(h,str): h=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    return [c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4 for c in h]
# material: tex, tile(m), colour, rough/metal multipliers, alpha mode, double sided
MATS={}
def mat(name,tex=None,tile=1.,col='#ffffff',rough=None,metal=None,alpha=None,ds=False,emi=None,opacity=1.,cut=.4,n=1.):
    MATS[name]=dict(tex=tex,tile=tile,col=lin(col),rough=rough,metal=metal,alpha=alpha,ds=ds,emi=emi,opacity=opacity,cut=cut,n=n)
for a in [('turf','turf',2,'#ffffff'),('grass','grass',2.5,'#ffffff'),('concrete','concrete',3,'#ffffff'),('concwall','concwall',2.7,'#ffffff'),('asphalt','asphalt',4,'#ffffff'),
  ('paving','paving',2.0,'#ffffff'),('brick','brick',1.0,'#ffffff'),('stone','stone',1.7,'#ffffff'),('wood','wood',2.6,'#ffffff'),('woodgrey','wood',2.6,'#cfc8bd'),('sand','sand',5,'#ffffff'),
  ('galv','galv',1,'#ffffff'),('bark','bark',1,'#ffffff'),('tea','tea',1.2,'#ffffff')]: mat(*a)
mat('rooftile','rooftile',2.5,ds=True); mat('chainlink','chainlink',.5,'#9aa39c',alpha='BLEND',ds=True); mat('chaingreen','chainlink',.5,'#1f6b3a',alpha='BLEND',ds=True); mat('chainblack','chainlink',.5,'#22252a',alpha='BLEND',ds=True); mat('chainwhite','chainlink',.5,'#e8ecee',alpha='BLEND',ds=True)
mat('net','net',1,'#e9ecef',alpha='BLEND',ds=True); mat('netgreen','net',1.2,'#1e5b36',alpha='BLEND',ds=True); mat('netdark','net',1.2,'#30343a',alpha='BLEND',ds=True)
mat('leaf','leaf',1,alpha='MASK',ds=True); mat('spruce','spruce',1,alpha='MASK',ds=True); mat('palm','palm',1,alpha='MASK',ds=True)
mat('glass',None,1,'#1b2a35',rough=.06,metal=.0); mat('glassclear',None,1,'#bcd6de',rough=.05,metal=0,alpha='BLEND',ds=True,opacity=.28)
mat('lamp',None,1,'#ffffff',rough=.3,metal=0,emi=[1.,.96,.88]); mat('signs','signs',1,rough=.45,metal=0); mat('mural','mural',1,rough=.8,metal=0); mat('flag','flag',1,rough=.8,metal=0,ds=True); mat('score','score',1,rough=.4,metal=0,emi='score')
def paint(h): # smooth painted metal / plastic
    k='paint_'+h[1:]; 
    if k not in MATS: mat(k,None,1,h,rough=.55,metal=0)
    return k
def tint(base,h,**kw):
    k=base+'_'+h[1:]
    if k not in MATS: t={'plaster':2,'corrugated':1,'rubber':2,'membrane':3,'concrete':3,'galv':1}[base]; mat(k,base,t,h,**kw)
    return k
class Mesh:
    def __init__(s): s.tops=[]; s.cov=[]; s.oil=[]; s.b={}; s.T=[np.eye(4)]; s.col=[]; s.lights=[]
    def push(s,x=0,y=0,z=0,rz=0,rx=0,ry=0,sc=1):
        def r(a,i,j): m=np.eye(4); c,q=math.cos(a),math.sin(a); m[i,i]=c;m[j,j]=c;m[i,j]=-q;m[j,i]=q; return m
        m=np.eye(4); m[:3,3]=(x,y,z); m=m@r(math.radians(rz),0,1)@r(math.radians(rx),1,2)@r(math.radians(ry),2,0)@np.diag([sc,sc,sc,1]); s.T.append(s.T[-1]@m); return s
    def __enter__(s): return s
    def __exit__(s,*a): s.T.pop()
    def add(s,m,p,n,uv,idx,col=None):
        p=np.asarray(p,float).reshape(-1,3); n=np.asarray(n,float).reshape(-1,3); T=s.T[-1]
        p=p@T[:3,:3].T+T[:3,3]; n=n@T[:3,:3].T; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
        s.b.setdefault(m,[]).append((p,n,np.asarray(uv,float).reshape(-1,2),np.asarray(idx,int).reshape(-1,3),col))
    # ---- primitives
    def box(s,m,c,d,bev=0.,uvo=None,faces='xXyYzZ',swap=False):
        c=np.array(c,float); h=np.abs(np.array(d,float))/2; t=MATS[m]['tile']; o=s.T[-1][:3,3] if uvo is None else uvo
        if LOD>0 or min(h)<bev*1.2: bev=0
        P=[];N=[];U=[];I=[]; vid={}
        for ax in range(3):
            for sg in (-1,1):
                if 'xyz'[ax] not in faces.lower() or ('xyz','XYZ')[sg>0][ax] not in faces: continue
                a,b=[(1,2),(0,2),(0,1)][ax]; k=len(P)
                for j,(u,v) in enumerate([(-1,-1),(1,-1),(1,1),(-1,1)]):
                    q=np.zeros(3); q[ax]=sg*h[ax]; q[a]=u*(h[a]-bev); q[b]=v*(h[b]-bev); P.append(q+c); n=np.zeros(3); n[ax]=sg; N.append(n)
                    w=(q+c); uu,vv=w[a]/t,-w[b]/t; 
                    if ax==0 and sg<0 or ax==1 and sg>0: uu=-uu
                    if swap: uu,vv=vv,uu
                    U.append((uu,vv)); sgn=[0,0,0]; sgn[ax]=sg; sgn[a]=u; sgn[b]=v; vid[(ax,tuple(sgn))]=k+j
                f=(sg>0)^(ax==1); I+=[(k,k+1,k+2),(k,k+2,k+3)] if f else [(k,k+2,k+1),(k,k+3,k+2)]
        if bev and len(vid)==24:
            def dup(i,ax):
                w=P[i]; a,b=[(1,2),(0,2),(0,1)][ax]; sg=N[ref[0]][ax]; uu,vv=w[a]/t,-w[b]/t; uu=-uu if (ax==0 and sg<0 or ax==1 and sg>0) else uu; P.append(P[i]); N.append(N[i]); U.append((vv,uu) if swap else (uu,vv)); return len(P)-1
            ref=[0]
            def tri(*q):
                pa=[P[i] for i in q]; nn=np.cross(pa[1]-pa[0],pa[2]-pa[0]); I.append(q if nn@((pa[0]+pa[1]+pa[2])/3-c)>0 else (q[0],q[2],q[1]))
            for a,b in ((0,1),(0,2),(1,2)):
                o3=3-a-b
                for sa in (-1,1):
                    for sb in (-1,1):
                        g=[0,0,0]; g[a]=sa; g[b]=sb; g1=list(g); g1[o3]=-1; g2=list(g); g2[o3]=1; g1,g2=tuple(g1),tuple(g2)
                        ref[0]=vid[a,g1]; d1,d2=dup(vid[b,g1],a),dup(vid[b,g2],a); tri(vid[a,g1],vid[a,g2],d2); tri(vid[a,g1],d2,d1)
            for sx in (-1,1):
                for sy in (-1,1):
                    
                        for sz in (-1,1): ref[0]=vid[0,(sx,sy,sz)]; tri(ref[0],dup(vid[1,(sx,sy,sz)],0),dup(vid[2,(sx,sy,sz)],0))
        s.add(m,P,N,U,I)
    def bar(s,m,p0,p1,w,h=None,bev=0,up=(0,0,1)):
        """square section bar between two points"""
        p0,p1=np.array(p0,float),np.array(p1,float); L=np.linalg.norm(p1-p0)
        if L<1e-6: return
        x=(p1-p0)/L; up=np.array(up,float)
        if abs(x@up)>.98: up=np.array((0,1.,0))
        y=np.cross(up,x); y/=np.linalg.norm(y); z=np.cross(x,y); M=np.eye(4); M[:3,0]=x;M[:3,1]=y;M[:3,2]=z;M[:3,3]=(p0+p1)/2
        s.T.append(s.T[-1]@M); s.box(m,(0,0,0),(L,w,h or w),bev,uvo=0); s.T.pop()
    def cyl(s,m,p0,p1,r0,r1=None,n=12,caps=True):
        r1=r0 if r1 is None else r1; L=p1[2]-p0[2]
        if LOD==0 and r0>=.03 and L>1.8 and abs(p1[0]-p0[0])+abs(p1[1]-p0[1])<1e-6 and (m=='galv' or m.startswith('paint_')):
            f=[0,.12,.4,1.1]; Z=[p0[2]+k for k in f]+[p1[2]]; R=[r0+(r1-r0)*(z-p0[2])/L for z in Z]; s.tube(m,[(p0[0],p0[1],z) for z in Z],R,n,caps,col=[(.42,.32,.24),(.55,.45,.36),(.82,.77,.70),(1,1,1),(1,1,1)]); return
        s.tube(m,[p0,p1],[r0,r0 if r1 is None else r1],n,caps)
    def tube(s,m,path,r,n=8,caps=False,closed=False,col=None):
        path=np.array(path,float); k=len(path); n=seg(n); r=np.broadcast_to(np.asarray(r,float),(k,)); t=MATS[m]['tile']
        tg=np.gradient(path,axis=0) if k>2 else np.repeat((path[-1]-path[0])[None],k,0)
        if closed: tg=np.roll(path,-1,0)-np.roll(path,1,0)
        tg/=np.linalg.norm(tg,axis=1,keepdims=True)+1e-12
        ref=np.array((0,0,1.)) if abs(tg[0,2])<.9 else np.array((1.,0,0)); P=[];N=[];U=[]; L=0; a=np.linspace(0,2*np.pi,n+1)
        for i in range(k):
            u=np.cross(ref,tg[i]); 
            if np.linalg.norm(u)<1e-3: u=np.cross((1,0,0),tg[i])
            u/=np.linalg.norm(u); v=np.cross(tg[i],u); ref=np.cross(tg[i],u) if k>2 else ref
            if i: L+=np.linalg.norm(path[i]-path[i-1])
            d=np.cos(a)[:,None]*u+np.sin(a)[:,None]*v; P.append(path[i]+d*r[i]); N.append(d); U.append(np.stack([a/(2*np.pi)*max(1,round(2*np.pi*r[i]/t)),np.full(n+1,-L/t)],1))
        P,N,U=map(np.concatenate,(P,N,U)); i,j=np.meshgrid(np.arange(k-1),np.arange(n),indexing='ij'); q=(i*(n+1)+j).ravel(); w=n+1
        s.add(m,P,N,U,np.concatenate([np.stack([q,q+1,q+w+1],1),np.stack([q,q+w+1,q+w],1)]),None if col is None else np.repeat(np.array(col,float),w,0))
        if caps and LOD<2:
            for e,sg in ((0,-1),(k-1,1)):
                if r[e]<.004: continue
                pp=P[e*w:e*w+n]; I=[(0,x,x+1) if sg>0 else (0,x+1,x) for x in range(1,n-1)]; s.add(m,pp,np.repeat((tg[e]*sg)[None],n,0),(pp[:,:2])/t,I)
    def grid(s,m,P,uv=None,flip=False,col=None):
        """P: (a,b,3) smooth surface"""
        P=np.asarray(P,float); a,b=P.shape[:2]; du=np.gradient(P,axis=0); dv=np.gradient(P,axis=1); N=np.cross(du,dv)
        if flip: N=-N
        if uv is None:
            t=MATS[m]['tile']; uu=np.concatenate([np.zeros((1,b)),np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=2),0)])/t; vv=np.concatenate([np.zeros((a,1)),np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=2),1)],1)/t; uv=np.stack([uu,-vv],-1)
        i,j=np.meshgrid(np.arange(a-1),np.arange(b-1),indexing='ij'); q=(i*b+j).ravel(); I=np.concatenate([np.stack([q,q+b,q+b+1],1),np.stack([q,q+b+1,q+1],1)])
        if flip: I=I[:,[0,2,1]]
        s.add(m,P.reshape(-1,3),N.reshape(-1,3),np.asarray(uv).reshape(-1,2),I,col)
    def quad(s,m,a,b,c,d,uv=None):
        """a,b,c,d counter-clockwise seen from the front; a=bottom-left"""
        P=np.array([a,b,c,d],float); n=np.cross(P[1]-P[0],P[3]-P[0]); t=MATS[m]['tile']
        if uv is None: w=np.linalg.norm(P[1]-P[0])/t; h=np.linalg.norm(P[3]-P[0])/t; uv=[(0,0),(w,0),(w,-h),(0,-h)]
        s.add(m,P,np.repeat(n[None],4,0),uv,[(0,1,2),(0,2,3)])
    def poly(s,m,pts,z,up=True):
        """flat polygon (convex or simple) at height z"""
        from mathutils.geometry import tessellate_polygon
        from mathutils import Vector
        P=[(p[0],p[1],z) for p in pts]; I=[]
        for t in tessellate_polygon([[Vector(p) for p in P]]):
            a,b,c=[np.array(P[i]) for i in t]; f=np.cross(b-a,c-a)[2]>0; I.append(t if f==up else (t[0],t[2],t[1]))
        s.add(m,P,[(0,0,1 if up else -1)]*len(P),[(p[0]/MATS[m]['tile'],-p[1]/MATS[m]['tile']) for p in P],I)
    def prism(s,m,pts,z0,z1,top=None,mtop=None):
        """extruded CCW polygon with vertical flat sides"""
        n=len(pts)
        for i in range(n):
            a,b=pts[i],pts[(i+1)%n]; s.quad(m,(*a,z0),(*b,z0),(*b,z1),(*a,z1))
        s.poly(mtop or m,pts,z1)
    def ball(s,m,c,r,n=16,sq=(1,1,1)):
        n=seg(n); a,b=np.meshgrid(np.linspace(0,2*np.pi,n+1),np.linspace(-np.pi/2,np.pi/2,n//2+1),indexing='ij'); d=np.stack([np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)],-1)
        s.grid(m,np.array(c)+d*r*np.array(sq)); 
        p,nn,u,i,cc=s.b[m][-1]; s.b[m][-1]=(p,(d.reshape(-1,3)@s.T[-1][:3,:3].T),u,i,cc)
    def collide(s,c,d,rz=0): s.col.append((s.T[-1].copy(),np.array(c,float),np.array(d,float)))
    def light(s,p,aim): 
        T=s.T[-1]; s.lights.append((T[:3,:3]@np.array(p,float)+T[:3,3],T[:3,:3]@np.array(aim,float)))
    def aabb(s,x0,y0,x1,y1,z):
        p=np.array([(x0,y0,z),(x1,y1,z)],float)@s.T[-1][:3,:3].T+s.T[-1][:3,3]; return [*p[:,:2].min(0),*p[:,:2].max(0),p[0,2]]
    def finalize(s):
        """cut away slab surface that is hidden under pitches, buildings and higher slabs"""
        for m,(x0,y0,x1,y1,z) in s.tops:
            C=[(a+.06,b+.06,c-.06,d-.06) for a,b,c,d,w,k in s.cov if (z+.004<w<z+.6 or (k and z-.05<w<z+.6)) and a<x1 and c>x0 and b<y1 and d>y0]
            xs=sorted({x0,x1,*[v for c in C for v in (c[0],c[2]) if x0<v<x1]}); ys=sorted({y0,y1,*[v for c in C for v in (c[1],c[3]) if y0<v<y1]}); t=MATS[m]['tile']; H=lambda i,j:any(c[0]<(xs[i]+xs[i+1])/2<c[2] and c[1]<(ys[j]+ys[j+1])/2<c[3] for c in C)
            for j in range(len(ys)-1):
                i=0
                while i<len(xs)-1:
                    if H(i,j): i+=1; continue
                    k=i
                    while k<len(xs)-1 and not H(k,j): k+=1
                    a,b,c,d=xs[i],ys[j],xs[k],ys[j+1]; s.quad(m,(a,b,z),(c,b,z),(c,d,z),(a,d,z),[(a/t,-b/t),(c/t,-b/t),(c/t,-d/t),(a/t,-d/t)]); i=k
        s.tops=[]
    def tris(s): return sum(len(x[3]) for v in s.b.values() for x in v)
_cache={}
def img(f,mx,q):
    k=(f,mx,q)
    if k not in _cache:
        im=Image.open(TEX+f); 
        if max(im.size)>mx: im=im.resize([max(4,int(v*mx/max(im.size))) for v in im.size],Image.LANCZOS)
        b=io.BytesIO(); im.save(b,'PNG') if f.endswith('png') else im.convert('RGB').save(b,'JPEG',quality=q,subsampling=0 if '_n' in f else 2); _cache[k]=b.getvalue()
    return _cache[k]
def jb(a,q): b=io.BytesIO(); Image.fromarray(a).save(b,'JPEG',quality=q,subsampling=0 if q>89 else 2); return b.getvalue()
def write(mesh,path,name,lod,atl=None):
    mx={0:2048,1:1024,2:512}[lod]; J=dict(asset=dict(version='2.0',generator='halisaha builder'),scene=0,scenes=[dict(nodes=[0],name=name)],nodes=[],meshes=[],materials=[],textures=[],images=[],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)],accessors=[],bufferViews=[]); B=bytearray(); ext=set()
    def view(b,target=None):
        while len(B)%4: B.append(0)
        v=dict(buffer=0,byteOffset=len(B),byteLength=len(b)); 
        if target: v['target']=target
        B.extend(b); J['bufferViews'].append(v); return len(J['bufferViews'])-1
    def acc(a,typ,ct,target,mm=False):
        d=dict(bufferView=view(a.tobytes(),target),componentType=ct,count=len(a) if typ!='SCALAR' else a.size,type=typ)
        if mm: d['min']=a.min(0).tolist(); d['max']=a.max(0).tolist()
        J['accessors'].append(d); return len(J['accessors'])-1
    texid={}
    def tx(f,q=88):
        if f not in texid:
            J['images'].append(dict(bufferView=view(img(f,mx,q)),mimeType='image/png' if f.endswith('png') else 'image/jpeg',name=f.rsplit('.',1)[0])); J['textures'].append(dict(sampler=0,source=len(J['images'])-1)); texid[f]=len(J['textures'])-1
        return texid[f]
    def txb(k,b):
        if k not in texid: J['images'].append(dict(bufferView=view(b()),mimeType='image/jpeg',name=k)); J['textures'].append(dict(sampler=0,source=len(J['images'])-1)); texid[k]=len(J['textures'])-1
        return texid[k]
    Y=lambda p:np.stack([p[:,0],p[:,2],-p[:,1]],1).astype(np.float32); prims=[]
    for k,a in (atl or {}).items():
        for nm,ds,p,n,uv,I in a['prims']:
            n=np.where(np.linalg.norm(n,axis=1,keepdims=True)<.5,np.array([[0,0,1.]]),n)
            at=dict(POSITION=acc(Y(p),'VEC3',5126,34962,True),NORMAL=acc(Y(n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)),'VEC3',5126,34962),TEXCOORD_0=acc(uv.astype(np.float32),'VEC2',5126,34962)); c,nn,o=a['maps']
            M=dict(name=nm,pbrMetallicRoughness=dict(baseColorTexture=dict(index=txb(f'{name}_{k}_albedo',lambda:jb(c,92)))))
            if lod<2: r=txb(f'{name}_{k}_orm',lambda:jb(o,86)); M['normalTexture']=dict(index=txb(f'{name}_{k}_normal',lambda:jb(nn,91))); M['pbrMetallicRoughness']['metallicRoughnessTexture']=dict(index=r); M['occlusionTexture']=dict(index=r)
            else: M['pbrMetallicRoughness'].update(metallicFactor=0.,roughnessFactor=.85)
            if ds: M['doubleSided']=True
            J['materials'].append(M); prims.append(dict(attributes=at,indices=acc(I.astype(np.uint32).ravel(),'SCALAR',5125,34963),material=len(J['materials'])-1))
    for m,parts in mesh.b.items():
        q=MATS[m]; p=np.concatenate([x[0] for x in parts]); n=np.concatenate([x[1] for x in parts]); uv=np.concatenate([x[2] for x in parts]); o=np.cumsum([0]+[len(x[0]) for x in parts]); I=np.concatenate([x[3]+o[i] for i,x in enumerate(parts)])
        ar=np.linalg.norm(np.cross(p[I[:,1]]-p[I[:,0]],p[I[:,2]]-p[I[:,0]]),axis=1); I=I[ar>1e-10]
        n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); n[np.linalg.norm(n,axis=1)<.5]=(0,0,1)
        at=dict(POSITION=acc(Y(p),'VEC3',5126,34962,True),NORMAL=acc(Y(n),'VEC3',5126,34962),TEXCOORD_0=acc(uv.astype(np.float32),'VEC2',5126,34962))
        if any(x[4] is not None for x in parts):
            c=np.concatenate([x[4] if x[4] is not None else np.ones((len(x[0]),3)) for x in parts]); c=np.column_stack([c,np.ones(len(c))]); at['COLOR_0']=acc((np.clip(c,0,1)*65535).astype(np.uint16),'VEC4',5123,34962)
            J['accessors'][at['COLOR_0']]['normalized']=True
        pbr=dict(baseColorFactor=[*q['col'],q['opacity']]); M=dict(name=m,pbrMetallicRoughness=pbr)
        if q['tex']:
            t=q['tex']; pbr['baseColorTexture']=dict(index=tx(t+('_c.png' if os.path.exists(TEX+t+'_c.png') else '_c.jpg')))
            if os.path.exists(TEX+t+'_n.jpg') and lod<2 and q['alpha']!='MASK':
                M['normalTexture']=dict(index=tx(t+'_n.jpg'),scale=q['n']); r=tx(t+'_r.jpg',82); pbr['metallicRoughnessTexture']=dict(index=r); M['occlusionTexture']=dict(index=r)
            else: pbr['metallicFactor']=1. if t=='galv' else 0.; pbr['roughnessFactor']=.5 if t=='galv' else .85
        if m=='galv' or m.startswith('paint_'):
            import paint; h='galv' if m=='galv' else m[6:]; w=paint.wornpaint(h,0); M['pbrMetallicRoughness']=pbr=dict(baseColorTexture=dict(index=txb('worn_'+h+'_albedo',lambda:jb(w[0],90)))); M.pop('normalTexture',None); M.pop('occlusionTexture',None)
            if lod<2: pbr['metallicRoughnessTexture']=dict(index=txb('worn_'+h+'_orm',lambda:jb(w[2],85))); M['normalTexture']=dict(index=txb('worn_'+h+'_normal',lambda:jb(w[1],88)))
            else: pbr['metallicFactor']=1. if h=='galv' else 0.; pbr['roughnessFactor']=.5
        elif q['rough'] is not None: pbr['roughnessFactor']=q['rough']
        if q['metal'] is not None and not m.startswith('paint_'): pbr['metallicFactor']=q['metal']
        if q['alpha']: M['alphaMode']=q['alpha']
        if q['alpha']=='MASK': M['alphaCutoff']=q['cut']
        if q['ds']: M['doubleSided']=True
        if q['emi']=='score': M['emissiveTexture']=dict(index=tx('score_c.jpg')); M['emissiveFactor']=[1,1,1]
        elif q['emi']: M['emissiveFactor']=q['emi']; M['extensions']=dict(KHR_materials_emissive_strength=dict(emissiveStrength=4.)); ext.add('KHR_materials_emissive_strength')
        J['materials'].append(M); prims.append(dict(attributes=at,indices=acc(I.astype(np.uint32).ravel(),'SCALAR',5125,34963),material=len(J['materials'])-1))
    root=dict(name=name,children=[1]); J['nodes']+=[root,dict(name=f'{name}_LOD{lod}',mesh=0)]; J['meshes'].append(dict(name=f'{name}_LOD{lod}',primitives=prims))
    if lod==0 and mesh.col:   # Godot import hint: "-convcolonly" becomes a StaticBody with a convex shape, no visible mesh
        J['materials'].append(dict(name='collision',pbrMetallicRoughness=dict(baseColorFactor=[1,0,1,1])))
        for i,(T,c,d) in enumerate(mesh.col):
            v=np.array([(x,y,z) for x in (-.5,.5) for y in (-.5,.5) for z in (-.5,.5)])*d+c; v=v@T[:3,:3].T+T[:3,3]
            I=np.array([0,1,3,0,3,2,4,6,7,4,7,5,0,4,5,0,5,1,2,3,7,2,7,6,0,2,6,0,6,4,1,5,7,1,7,3],np.uint32)
            J['meshes'].append(dict(name=f'col{i}',primitives=[dict(attributes=dict(POSITION=acc(Y(v),'VEC3',5126,34962,True)),indices=acc(I,'SCALAR',5125,34963),material=len(J['materials'])-1)])); J['nodes'].append(dict(name=f'{name}_col{i}-convcolonly',mesh=len(J['meshes'])-1)); root['children'].append(len(J['nodes'])-1)
    if lod==0:
        for i,(p,a) in enumerate(mesh.lights):
            a=a/np.linalg.norm(a); f=np.array([a[0],a[2],-a[1]]); d=np.array([0,0,-1.]); v=np.cross(d,f); w=1+d@f; qn=np.array([*v,w]) if w>1e-6 else np.array([1.,0,0,0]); qn/=np.linalg.norm(qn)
            J['nodes'].append(dict(name=f'light_{i:02d}',translation=[float(p[0]),float(p[2]),float(-p[1])],rotation=qn.tolist())); root['children'].append(len(J['nodes'])-1)
    if ext: J['extensionsUsed']=sorted(ext)
    while len(B)%4: B.append(0)
    J['buffers']=[dict(byteLength=len(B))]; js=json.dumps(J,separators=(',',':'),ensure_ascii=False).encode(); js+=b' '*(-len(js)%4)
    with open(path,'wb') as f: f.write(struct.pack('<III',0x46546C67,2,28+len(js)+len(B))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(B),0x004E4942)+B)
    return mesh.tris(),os.path.getsize(path)
