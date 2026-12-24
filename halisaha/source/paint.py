"""Texture painter: packs every large surface of a model into unique atlases and paints them texel by texel
from world position, baked AO, edge convexity, drip and splash masks, on top of the scanned base materials."""
import numpy as np, math, os, functools
from PIL import Image
from scipy import ndimage as nd
import core
from core import MATS,TEX
F=np.float32
ATL=('concrete','concwall','asphalt','paving','brick','stone','wood','woodgrey','rooftile','sand','signs','mural')
def cls(m):
    b=m.split('_')[0]; return b if b in ATL or b in('plaster','corrugated','rubber','membrane') else None
@functools.lru_cache(None)
def tex(n,mx):
    im=Image.open(TEX+n).convert('RGB'); 
    if im.size[0]>mx: im=im.resize((mx,mx*im.size[1]//im.size[0]),Image.LANCZOS)
    return np.asarray(im)
@functools.lru_cache(None)
def noisemap(k):
    from textures import noise
    return {'macro':noise(1024,2.4,1,seed=1),'mid':noise(1024,1.8,3,seed=2),'fine':noise(1024,1.0,16,seed=3),'grit':noise(1024,.3,60,seed=4),'crack':np.abs(noise(1024,2.2,3,90,seed=5)),'streak':noise(1024,1.2,2,None,ax=1,ay=14,seed=6),'crack2':np.abs(noise(1024,2.4,2,90,seed=8))}[k].astype(F)
def samp(a,u,v):
    """bilinear, wrapped"""
    h,w=a.shape[:2]; x=(u%1)*w-.5; y=(v%1)*h-.5; x0=np.floor(x).astype(np.int32); y0=np.floor(y).astype(np.int32); fx=(x-x0).astype(F); fy=(y-y0).astype(F)
    if a.ndim==3: fx=fx[:,None]; fy=fy[:,None]
    x1=(x0+1)%w; y1=(y0+1)%h; x0%=w; y0%=h
    return (a[y0,x0]*(1-fx)+a[y0,x1]*fx)*(1-fy)+(a[y1,x0]*(1-fx)+a[y1,x1]*fx)*fy
DENS=[100.]
def p2(x,hi): return int(min(hi,max(64,2**math.ceil(math.log2(max(x,1))-.25))))
@functools.lru_cache(None)
def nmip(k,n):
    a=noisemap(k); return a if n>=1024 else np.asarray(Image.fromarray(a).resize((n,n),Image.BOX))
def nz(k,u,v,s): return samp(nmip(k,p2(s*DENS[0],1024)),u/s,v/s)
def sm(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def islands(mesh):
    """-> list of dict(m,P,N,UV,I) in metres-UV, one per UV island, split to max length"""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    out=[]
    for m in [m for m in mesh.b if cls(m)]:
        sc=MATS[m]['tile'] if cls(m) not in('signs','mural') else 1
        parts=mesh.b[m]; o=np.cumsum([0]+[len(x[0]) for x in parts]); P,N,U=[np.concatenate([x[i] for x in parts]) for i in range(3)]; I=np.concatenate([x[3]+o[i] for i,x in enumerate(parts)])
        ar=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1); I=I[ar>1e-8]
        if cls(m) in('signs','mural'):  # restore metric scale: 1 uv unit -> metres, per quad
            pass
        n=len(P); g=coo_matrix((np.ones(len(I)*2),(np.r_[I[:,0],I[:,1]],np.r_[I[:,1],I[:,2]])),(n,n)); _,lab=connected_components(g,False); tl=lab[I[:,0]]; od=np.argsort(tl,kind='stable'); I=I[od]; tl=tl[od]
        for J in np.split(I,np.flatnonzero(np.diff(tl))+1):
            vs,inv=np.unique(J,return_inverse=True); inv=inv.reshape(-1,3); u=U[vs]*sc
            if cls(m) in('signs','mural'):
                e=P[vs]; sx=np.linalg.norm(e.max(0)[:2]-e.min(0)[:2])/max(np.ptp(u[:,0]),1e-6); sy=np.ptp(e[:,2])/max(np.ptp(u[:,1]),1e-6); out.append(dict(m=m,P=e,N=N[vs],T=u.copy(),U=u*np.array((sx,sy)),I=inv,k=1.9 if m=='signs' else 1.5))
            else: out.append(dict(m=m,P=P[vs],N=N[vs],T=U[vs],U=u,I=inv,k=1.))
    for s in out:
        z=s['N'][:,2]
        if z.max()<-.8: s['k']*=.4
        elif np.abs(z).max()<.3 and s['P'][:,2].max()<.09: s['k']*=.4
    return out
def split(I,L):
    res=[]; st=list(I)
    while st:
        s=st.pop(); e=np.ptp(s['U'],0)*s['k']; ax=int(e[1]>e[0])
        if e[ax]<=L: res.append(s); continue
        c=(s['U'][:,ax].min()+s['U'][:,ax].max())/2; A=np.concatenate([s['P'],s['N'],s['T'],s['U']],1)
        for sg in (1,-1):
            V=[];T=[]
            for t in s['I']:
                p=[A[i] for i in t]; d=[(q[8+ax]-c)*sg for q in p]; o=[]
                for i in range(3):
                    a,b=i,(i+1)%3
                    if d[a]>=0: o.append(p[a])
                    if (d[a]>=0)!=(d[b]>=0): f=d[a]/(d[a]-d[b]); o.append(p[a]+(p[b]-p[a])*f)
                for i in range(1,len(o)-1): k=len(V); V+=[o[0],o[i],o[i+1]]; T.append((k,k+1,k+2))
            if T: V=np.array(V); st.append(dict(m=s['m'],P=V[:,:3],N=V[:,3:6],T=V[:,6:8],U=V[:,8:10],I=np.array(T),k=s['k']))
    return res
def pack(I,R,pad):
    """shelf pack, binary search on px/metre"""
    ext=np.array([np.ptp(i['U'],0)*i['k'] for i in I])
    def tryd(d):
        w=np.ceil(np.maximum(ext*d,3)).astype(int)+2*pad+1; pos=np.zeros((len(I),2),int)
        if w.max()>R or w.prod(1).sum()>R*R: return None
        left=list(np.lexsort((-w[:,0],-w[:,1]))); y=0
        while left:            # shelves; inside a shelf, columns of stacked islands
            h=w[left[0],1]; x=0
            if y+h>R: return None
            while True:
                q=next((k for k,i in enumerate(left) if w[i,0]<=R-x),None)
                if q is None or not left: break
                cw=w[left[q],0]; cy=0; keep=[]; miss=0
                for k,i in enumerate(left):
                    if miss<400 and k>=q and w[i,0]<=cw and cy+w[i,1]<=h: pos[i]=(x,y+cy); cy+=w[i,1]
                    else: keep.append(i); miss+=k>=q
                left=keep; x+=cw
                if not left: break
            y+=h
        return pos
    lo,hi=4.,400.
    for _ in range(11):
        m=(lo*hi)**.5
        if tryd(m) is None: hi=m
        else: lo=m
    return tryd(lo),lo
def raster(I,pos,d,R,pad):
    """per texel: position, normal, tile uv, island id"""
    ID=np.full((R,R),-1,np.int32); A=np.zeros((R,R,8),F); core_=np.zeros((R,R),bool)
    for n,s in enumerate(I):
        px=(s['U']-s['U'].min(0))*s['k']*d; px=np.maximum(px,0)+pos[n]+pad+.5; s['px']=px; at=np.concatenate([s['P'],s['N'],s['T']],1)
        for t in s['I']:
            a,b,c=px[t]; det=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
            if abs(det)<1e-3: 
                x,y=int(a[0]),int(a[1])
                if ID[y,x]<0: ID[y,x]=n; A[y,x]=at[t[0]]
                continue
            x0,x1=int(max(min(a[0],b[0],c[0])-pad,0)),int(min(max(a[0],b[0],c[0])+pad+1,R)); y0,y1=int(max(min(a[1],b[1],c[1])-pad,0)),int(min(max(a[1],b[1],c[1])+pad+1,R))
            X=np.arange(x0,x1,dtype=F)+.5; Y=(np.arange(y0,y1,dtype=F)+.5)[:,None]
            w1=((X-a[0])*(c[1]-a[1])-(Y-a[1])*(c[0]-a[0]))/det; w2=((b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0]))/det; w0=1-w1-w2; ad=abs(det)
            dm=np.minimum(np.minimum(w0*ad/math.dist(b,c),w1*ad/math.dist(a,c)),w2*ad/math.dist(a,b)); ins=dm>=-.02; sub=ID[y0:y1,x0:x1]; cs=core_[y0:y1,x0:x1]; M=ins|((dm>-pad)&~cs&((sub<0)|(sub==n)))
            if not M.any(): continue
            v=(w0[M][:,None]*at[t[0]]+w1[M][:,None]*at[t[1]]+w2[M][:,None]*at[t[2]]); A[y0:y1,x0:x1][M]=v; sub[M]=n; cs[ins]=True
    return ID,A
class Rays:
    def __init__(s,mesh):
        from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
        V=[];k=0;s.S=rs.EmbreeScene()
        for m,parts in mesh.b.items():
            if MATS[m]['alpha'] or m in('tea','grass') and 0: continue
            for x in parts: V.append(x[0][x[3]])
        V=np.concatenate(V).astype(F); TriangleMesh(s.S,V)
    def dist(s,o,d,mx): 
        r=np.empty(len(o),F); n=400000
        for i in range(0,len(o),n): r[i:i+n]=np.minimum(s.S.run(o[i:i+n].astype(F),d[i:i+n].astype(F),query='DISTANCE'),mx)
        return r
def masks(ID,A,rays,d,q):
    """AO (coarse, upsampled), convex edges (fine), drip-from-above and height-above-ground"""
    R=ID.shape[0]; st=max(1,round(d*.05)) ; ys=np.arange(0,R,st); sub=ID[::st,::st]; at=A[::st,::st]; M=sub>=0; P=at[M][:,:3]; N=at[M][:,3:6]; N=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9); n=len(P); rg=np.random.default_rng(3)
    h=np.where(np.abs(N[:,2:])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); T1=np.cross(h,N); T1/=np.linalg.norm(T1,axis=1,keepdims=True)+1e-9; T2=np.cross(N,T1); ao=np.zeros(n,F); K=q
    for k in range(K):
        r1=(k+rg.random(n))/K; r2=(k*.618+rg.random(n)*.25)%1*6.2832; s=np.sqrt(r1); D=T1*(s*np.cos(r2))[:,None]+T2*(s*np.sin(r2))[:,None]+N*np.sqrt(1-r1)[:,None]; ao+=np.minimum(rays.dist(P+N*.012,D,1.6)/1.6,1)**.6
    ao/=K; up=rays.dist(P+N*.05+np.array((0,0,.01)),np.tile((0,0,1.),(n,1)),3.); dn=rays.dist(P+N*.06,np.tile((0,0,-1.),(n,1)),3.)
    out=[]
    for v,f in ((ao,1.),(up,3.),(dn,3.)):
        G=np.zeros(sub.shape,F); G[M]=v; W=M.astype(F); g=nd.gaussian_filter(G,.8)/np.maximum(nd.gaussian_filter(W,.8),1e-3); g=np.where(M,g,nd.maximum_filter(G,3)); out.append(np.asarray(Image.fromarray(g).resize((R,R),Image.BILINEAR)) if st>1 else g)
    # convex edge: is there no surface just beside the texel, within r?
    edge=np.zeros((R,R),F); r=.045 
    if d>25:
        e=nd.distance_transform_edt(nd.minimum_filter(ID,3)==nd.maximum_filter(ID,3)); C=(ID>=0)&(e<r*d*1.3+1); y,x=np.nonzero(C); P=A[y,x,:3]; N=A[y,x,3:6]; N=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9); h=np.where(np.abs(N[:,2:])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); T1=np.cross(h,N); T1/=np.linalg.norm(T1,axis=1,keepdims=True)+1e-9; T2=np.cross(N,T1); a=np.zeros(len(P),F)
        for rr in (.4,1.):
            for k in range(6): t=T1*math.cos(k*1.047)+T2*math.sin(k*1.047); a+=(rays.dist(P+N*.02+t*r*rr,-N,1.)>.05)
        edge[y,x]=np.minimum(a/5,1)
    return out[0],out[1],out[2],edge
RGB=lambda *v:np.array(v,F)
def paint(I,ID,A,ms,d,mesh,seed,style):
    R=ID.shape[0]; C=np.zeros((R,R,3),np.uint8); NM=np.zeros((R,R,3),np.uint8); NM[:]=(128,128,255); RO=np.zeros((R,R,3),np.uint8); RO[:]=(255,200,0); H=np.zeros((R,R),F); ao,up,dn,ed=ms
    mats=sorted({s['m'] for s in I}); mid=np.array([mats.index(s['m']) for s in I]); MI=np.where(ID>=0,mid[np.maximum(ID,0)],-1); rs=np.random.default_rng(seed); irnd=rs.random(len(I)).astype(F); so=seed*7.3; DENS[0]=d
    dirt,rustc=RGB(.23,.19,.145),RGB(.40,.19,.09); mossy=style=='moss'; salty=style=='sea'
    for mi,m in enumerate(mats):
        ally,allx=np.nonzero(MI==mi); c0=cls(m); q=MATS[m]; t=q['tex']; res=p2(q['tile']*d,2048); tc=np.array(q['col']); tint=np.where(tc<=.0031308,tc*12.92,1.055*tc**(1/2.4)-.055).astype(F)
        for i0 in range(0,len(ally),1500000):
            y,x=ally[i0:i0+1500000],allx[i0:i0+1500000]; a=A[y,x]; P=a[:,:3]; N=a[:,3:6]; U=a[:,6:8]; upf=N[:,2]>.6; ups=sm(N[:,2],.35,.8); hz=np.where(np.abs(N[:,0])>np.abs(N[:,1]),P[:,1],P[:,0])+so
            u=np.where(upf,P[:,0]+so,hz); v=np.where(upf,P[:,1],P[:,2]+P[:,0]*0+irnd[ID[y,x]]*0); ir=irnd[ID[y,x]]; AO=ao[y,x]; UP=up[y,x]; DN=dn[y,x]; E=ed[y,x]
            im=tex(t+'_c.jpg',res if c0 not in('signs','mural') else 4096 if d>60 else 2048 if d>28 else 1024); c=samp(im,U[:,0],U[:,1]).astype(F)/255*tint; k=np.zeros(len(y),F)
            has=os.path.exists(TEX+t+'_n.jpg'); r=samp(tex(t+'_r.jpg',res),U[:,0],U[:,1])[:,1].astype(F)/255 if has else np.full(len(y),.5,F); n=samp(tex(t+'_n.jpg',res),U[:,0],U[:,1]).astype(F)/127.5-1 if has else None
            mac,midn,fine=nz('macro',u,v,23.),nz('mid',u,v,7.),nz('fine',u,v,2.6); L=lambda col,w:None
            def lay(col,w): nonlocal c; w=np.clip(w,0,1)[:,None]; c=c*(1-w)+col*w
            def mul(w): nonlocal c; c=c*w[:,None]
            occ=np.clip(1-AO,0,1); mul(1+.055*mac+.03*midn)
            stre=nz('streak',u,v,5.); stf=nz('streak',u,v,1.7)
            wall=1-ups; drip=wall*np.where(UP<2.95,np.exp(-UP/1.1)*.9,.0)*sm(stre+.5*stf,-.4,1.3); splash=wall*np.where(DN<2.9,np.exp(-DN/.32),0)*sm(fine*.5+midn*.5,-1.2,1.); gr=sm(occ+.10*fine+.06*midn,.30,.85)
            if c0 in('concrete','concwall','plaster','brick','stone'):
                lay(dirt*(1.3 if c0!='plaster' else 1.5),gr*.55); lay(dirt*1.1,drip*(.5 if c0=='plaster' else .7)); lay(RGB(.33,.27,.20),splash*.6)
                lay(c*.62,wall*sm(stre+.25*stf,.5,2.1)*(.28 if c0=='plaster' else .5)); lay(RGB(.78,.76,.72),(c0=='brick')*wall*sm(midn+.5*fine,1.3,2.4)*.45)
                if c0=='plaster':   # hairline cracks, flaked patches showing cement
                    cr=nz('crack',u,v,6.); w=(1-sm(cr,.006,.022))*sm(midn,.6,1.3); lay(c*.45,w*.7); k-=w*.5
                    fl=sm(fine*.45+midn*.6+E*1.6+splash*1.3,1.8,1.9); rim=sm(fine*.45+midn*.6+E*1.6+splash*1.3,1.68,1.8)-fl; g=samp(tex('concrete_c.jpg',res),U[:,0],U[:,1]).astype(F)/255; lay(g*.92,fl); lay(c*1.2,rim*.5); k-=fl*1.2; r=r*(1-fl)+.95*fl
                else:
                    w=sm(E+.35*fine,.55,1.0); lay(np.minimum(c*1.28+.06,1),w*.6); k-=w*.6
                if c0=='concrete':
                    w=ups*sm(midn+.4*fine,.7,1.9); lay(c*.66,w*.55)    # damp / oil stains
                    j=np.minimum(np.abs((P[:,0]+1.5)%3-1.5),np.abs((P[:,1]+1.5)%3-1.5)); big=ups*(AO>.0); jw=(1-sm(j,.006,.018))*big*(np.abs(U[:,0])>=0); jd=(1-sm(j,.01,.22))*big; lay(c*.6,jd*.35*sm(midn,-1.,1.)); lay(RGB(.12,.11,.10),jw*.8); k-=jw*1.5
                    cr=nz('crack2',u,v,11.); w=ups*(1-sm(cr,.004,.013))*sm(mac+.3*midn,.4,1.1); lay(RGB(.13,.12,.11),w*.85); k-=w*1.
                    ru=ups*sm(nz('grit',u,v,9.),2.6,3.2)*0
                if mossy or c0=='stone': w=sm(occ*1.1+.25*midn+.18*fine+.25*ups,.62,1.0); lay(RGB(.21,.27,.09)*(1+.25*fine[:,None]*.4),w*(.75 if mossy else .4)); r=np.maximum(r,w*.95)
            elif c0 in('asphalt','paving'):
                lay(dirt*(1.35),gr*.6); lay(RGB(.44,.39,.31),sm(midn+.5*fine+occ*2.2,1.5,2.6)*.45)   # drifted dust
                lay(c*.62,sm(mac*.5+midn*.7,.8,1.7)*.45); r-=.12*sm(mac*.5+midn*.7,.8,1.7)
                if c0=='asphalt':
                    cr=nz('crack2',u,v,13.); w=(1-sm(cr,.004,.014))*sm(mac+.4*midn,.0,.9); lay(RGB(.05,.05,.05),w*.95); k-=w*1.6
                    # squared repair patches with sealed joints
                    for j in range(5):
                        rp=np.random.default_rng(seed*31+j); b=np.array([P_ for P_ in (mesh_bb(mesh))]); cx,cy=rp.uniform(b[0],b[2]),rp.uniform(b[1],b[3]); hx,hy=rp.uniform(.7,2.4),rp.uniform(.5,1.3); e=np.maximum(np.abs(P[:,0]-cx)-hx,np.abs(P[:,1]-cy)-hy)+.015*fine; lay(c*.70+.01,(e<0)*.85); lay(RGB(.045,.045,.048),(np.abs(e)<.045)*.9); k-=(np.abs(e)<.03)*.6
                else: # odd replaced pavers, weeds in shaded joints
                    cell=np.floor(U*8).astype(np.int64); hsh=((cell[:,0]*73856093)^(cell[:,1]*19349663))%997/997.; mul(1+.16*(hsh.astype(F)-.5)); lay(RGB(.23,.30,.10),sm(occ+.3*fine+.2*midn,.75,1.1)*(c.mean(1)<.40)*.8)
                for ox,oy,oz,rz in mesh.oil:  # oil drip under the engine and curved tyre marks behind each car
                    ca,sa=math.cos(math.radians(rz)),math.sin(math.radians(rz)); X=(P[:,0]-ox)*ca+(P[:,1]-oy)*sa; Y=-(P[:,0]-ox)*sa+(P[:,1]-oy)*ca; w=np.exp(-(((X-1.2)/.55)**2+(Y/.42)**2))*sm(fine,-1.2,.6); lay(RGB(.04,.038,.035),w*.8); r-=w*.45
                    f=np.where(X<0,(-X)**2*.028,0); 
                    for s in (-1,1): w=(1-sm(np.abs(Y-s*.75-f),.07,.13))*np.exp(-np.maximum(-X-.5,0)/3.2)*(X<2.0)*(X>-9); lay(RGB(.06,.06,.06),w*.5*sm(nz('fine',X*.2,Y*6+so,1.3),-1.2,.8))
            elif c0 in('wood','woodgrey'):
                g=c.mean(1,keepdims=True); f=np.clip((.55 if c0=='woodgrey' else .30)+.18*ups+.12*midn+(.15 if salty else 0),0,.9)[:,None]; c=c*(1-f)+(g*1.12*RGB(1.,.965,.91))*f; lay(dirt,gr*.6); lay(dirt*.8,splash*.5+drip*.45); w=sm(E+.4*fine,.6,1.1); lay(c*1.35+.05,w*.55); lay(c*.75,sm(nz('streak',U[:,1]*3,U[:,0]*3,2.),.8,2.)*.5)
                if salty: lay(RGB(.80,.72,.57),ups*sm(midn+.6*fine,.9,1.9)*.7)
            elif c0=='corrugated':
                rs_=samp(tex('rust_c.jpg',p2(2*d,2048)),u/2.,v/2.).astype(F)/255; ch=E*.75+.34*fine+.30*midn+splash*.55+drip*.2; w=sm(ch,.74,.84); halo=np.clip(sm(ch,.50,.80)-w,0,1)
                g_=c.mean(1,keepdims=True); lay(np.minimum(c*.75+g_*.35+.06,1),sm(mac+.4*midn,-.6,1.6)*(.25+.35*ups)); lay(dirt*1.3,gr*.5+splash*.45); lay(c*.55,drip*.6+wall*sm(stre,.3,1.8)*.45); lay(rustc*1.25,wall*np.where(UP<2.95,np.exp(-UP/.7),.35)*sm(stf*.6+stre*.6,.55,1.6)*.85); lay(c*.6+rustc*.4,halo*.7); lay(rs_*.9,w); r=r*(1-w)+.92*w; k-=w*.8
                j=np.abs(u%2-0) if False else None
            elif c0=='rooftile':
                mul(1+.14*nz('fine',U[:,0]*2,U[:,1]*2,1.)*.6); lay(RGB(.16,.14,.12),sm(stre+.3*midn,.7,2.2)*.5); w=sm(midn+.7*fine,1.35,1.9); lay(RGB(.56,.55,.42),w*.45); w=sm(occ+.25*midn,.5,.9); lay(RGB(.20,.22,.09),w*.45)
            elif c0=='sand':
                mul(1+.07*midn+.03*fine); w=sm(nz('mid',u,v,1.7)+.4*fine,.9,1.9); lay(c*.80,w*.5); k-=w*.5; lay(c*.72,sm(occ,.3,.9)*.5); rad=np.hypot(P[:,0]/39,P[:,1]/29); lay(RGB(.55,.45,.31),sm(rad+.02*midn,.90,1.)*.6)
            elif c0=='rubber':
                lay(np.minimum(c*1.18+.03,1),sm(midn*.6+mac*.5,.4,1.8)*.4); lay(dirt*1.4,gr*.5); lay(c*.72,sm(fine+.6*midn,1.3,2.3)*.45); cr=nz('crack2',u,v,9.); w=(1-sm(cr,.003,.010))*sm(mac,.5,1.3); lay(c*.4,w*.7); k-=w*.7
            elif c0=='membrane':
                lay(RGB(.52,.48,.41)*(.55+.45*tint),sm(gr+.2*stf,.2,1.)*.35+.10*sm(mac,-.5,1.5)); gsl=sm(nz('streak',P[:,0]+so,np.abs(P[:,1])+P[:,2],4.),.5,2.1); lay(RGB(.38,.35,.30)*(.4+.6*tint),gsl*.32); lay(dirt*1.3,splash*.5); j=np.abs((P[:,0]+1.3)%2.6-1.3); w=1-sm(j,.012,.03); lay(c*.80,w*.6); k+=(1-sm(j,.03,.05))*.35
            elif c0 in('signs','mural'):
                g=c.mean(1,keepdims=True); c=c*.86+(g*.6+.32)*.14; lay(c*1.0+.07,sm(mac+midn*.5,.4,1.8)*.5); r=np.full(len(y),.5 if c0=='signs' else .85,F)+.1*fine*.4; lay(dirt*1.4,sm(E*.8+gr*.8+.25*fine,.65,1.15)*.5); lay(dirt*1.2,wall*sm(stre+.5*stf,.6,2.2)*.5+drip*.35); lay(RGB(.35,.30,.23),splash*.55); w=sm(nz('fine',u*.25,v*5,1.1),2.3,2.7); lay(RGB(.80,.80,.78),w*.45)
                if c0=='mural': w=sm(fine*.5+midn*.7,1.65,1.75); lay(samp(tex('concwall_c.jpg',p2(2.7*d,1024)),u/2.7,v/2.7).astype(F)/255,w); k-=w*.8
            mul(.80+.20*sm(AO,.0,.75)); r=r+.10*gr+.03*fine
            C[y,x]=np.clip(c*255+.5,0,255); H[y,x]=k
            if n is not None: NM[y,x]=np.clip(n*127.5+128,0,255)
            RO[y,x,0]=np.clip(AO*1.15,0,1)*255; RO[y,x,1]=np.clip(r,.06,1)*255
    # painted relief (cracks, chips, joints) into the normal map
    gx=(np.roll(H,-1,1)-np.roll(H,1,1))*.22; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*.22; same=(np.roll(ID,1,1)==ID)&(np.roll(ID,-1,1)==ID)&(np.roll(ID,1,0)==ID)&(np.roll(ID,-1,0)==ID)&((np.abs(gx)+np.abs(gy))>.004); y,x=np.nonzero(same)
    n=NM[y,x].astype(F)/127.5-1; n[:,0]-=gx[y,x]; n[:,1]+=gy[y,x]; n/=np.linalg.norm(n,axis=1,keepdims=True); NM[y,x]=n*127.5+128
    idx=nd.distance_transform_edt(ID<0,return_distances=False,return_indices=True) if R<=1024 else None
    if idx is not None: C=C[idx[0],idx[1]]
    else: C[ID<0]=(120,115,108)
    return C,NM,RO
def mesh_bb(mesh):
    p=np.concatenate([x[0] for v in mesh.b.values() for x in v]); return (*p[:,:2].min(0),*p[:,:2].max(0))
def run(mesh,lod,seed,style=''):
    """returns {atlas: dict(prims=[(mat,ds,P,N,UV,I)],maps=(C,N,ORM))}; removes the painted parts from mesh"""
    rays=Rays(mesh); I=islands(mesh); R={0:4096,1:2048,2:1024}[lod]; pad={0:4,1:3,2:2}[lod]; res={}
    gnd=lambda s: s['N'][:,2].min()>.9 and cls(s['m']) in('concrete','asphalt','paving','sand','rubber','wood','woodgrey') and s['P'][:,2].max()<.6 and np.ptp(s['P'][:,:2],0).min()>.5
    A_={'ground':[s for s in I if gnd(s)],'build':[s for s in I if not gnd(s)]}
    todo=list(A_.items())
    while todo:
        k,S=todo.pop(0)
        if not S: continue
        S=split(S,13. if k[:5]=='build' else 18.); pos,d=pack(S,R,pad)
        if lod==0 and k=='build' and d<66:   # spread over two maps to keep walls sharp
            ar=np.array([np.prod(np.ptp(s['U'],0)*s['k']+.08) for s in S]); o=np.argsort([-s['P'][:,2].max()+(100 if s['m'].startswith(('membrane','rooftile','corrugated')) else 0) for s in S],kind='stable'); cut=np.searchsorted(np.cumsum(ar[o]),ar.sum()/2); todo+=[('build_a',[S[i] for i in o[:cut]]),('build_b',[S[i] for i in o[cut:]])]; continue
        ID,A=raster(S,pos,d,R,pad); ms=masks(ID,A,rays,d,{0:24,1:20,2:16}[lod]); maps=paint(S,ID,A,ms,d,mesh,seed,style); pr=[]
        for ds in (False,True):
            T=[s for s in S if MATS[s['m']]['ds']==ds]
            if T: o=np.cumsum([0]+[len(s['P']) for s in T]); pr.append((f'painted_{k}'+('_2s' if ds else ''),ds,*[np.concatenate(z) for z in ([s['P'] for s in T],[s['N'] for s in T],[s['px']/R for s in T],[s['I']+o[i] for i,s in enumerate(T)])]))
        res[k]=dict(prims=pr,maps=maps,d=d,n=len(S))
    for m in [m for m in mesh.b if cls(m)]: del mesh.b[m]
    return res
_pc={}
def wornpaint(hexc,n):
    """tileable worn paint / galvanised set for thin parts: chips, primer halo, rust, grime"""
    key=(hexc,n)
    if key in _pc: return _pc[key]
    u,v=np.meshgrid((np.arange(512)+.5)/512,(np.arange(512)+.5)/512); u,v=u.ravel()*1.,v.ravel()*1.; f=lambda k,s=1.:samp(noisemap(k),u*s,v*s)
    r=samp(tex('rust_c.jpg',1024),u,v).astype(F)/255
    if hexc=='galv': g=samp(tex('galv_c.jpg',1024),u,v).astype(F)/255*.93; ch=f('mid')*.6+f('fine')*.6; ro=np.full(len(u),.45,F)+.05*f('mid'); me=np.ones(len(u),F); c=g*(1+.05*f('mid'))[:,None]; hi=1.6
    else: c=np.tile(np.array([int(hexc[i:i+2],16)/255 for i in (0,2,4)],F),(len(u),1))*(1+.045*f('macro')+.03*f('fine'))[:,None]; ch=f('mid')*.55+f('fine')*.6; ro=.48+.07*f('mid'); me=np.zeros(len(u),F); hi=1.38
    st=sm(f('streak'),.9,2.3)[:,None]*.35; c=c*(1-st)+c*.55*st; w=sm(ch,hi,hi+.10); hal=(sm(ch,hi-.28,hi)-w)*.55; c=c*(1-hal[:,None])+(c*.55+RGB(.40,.19,.09)*.45)*hal[:,None]; c=c*(1-w[:,None])+r*.85*w[:,None]; ro=ro*(1-w)+.93*w; me=me*(1-w)
    h=(-w*1.).reshape(512,512); gx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5; nn=np.dstack([-gx,gy,np.ones_like(gx)]); nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
    t=lambda a,*s:(np.clip(a,0,1)*255).astype(np.uint8).reshape(512,512,3); _pc[key]=(t(c),(nn*127.5+128).astype(np.uint8),t(np.stack([np.ones_like(ro),ro,me],1))); return _pc[key]
