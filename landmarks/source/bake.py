"""Per-model texture painting: unique atlas, baked occlusion / edge wear / rain streaks / grime / moss / oxidation
over Poly Haven base materials. Output: albedo, normal, ORM + single-material GLB."""
import numpy as np,math,json,os,sys,time
from numba import njit,prange
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
from kit import *
Image.MAX_IMAGE_PIXELS=None
lin=lambda x:np.where(x>.04045,((x+.055)/1.055)**2.4,x/12.92)
HERE=os.path.dirname(os.path.abspath(__file__))
# kind: 0 stone 1 brick 2 metal roof 3 concrete/plaster 4 painted 5 glass 6 ground 7 slate/tile roof 8 raw metal 9 plain 10 fabric
KIND={}
for k,v in dict(limestone=0,limestone_grey=0,marble=0,marble_grey=0,marble_red=0,travertine=0,travertine_beige=0,sandstone=0,sandstone_red=0,blocks=0,pyramid=0,rubble=0,tuff=0,basalt=0,rock=0,brick=1,brick_red=1,lead=2,copper_green=2,concrete=3,concrete_white=3,plaster_white=3,plaster_pink=3,plaster_yellow=3,plaster_grey=3,paint_red=4,paint_white=4,paint_grey=4,paint_green=4,paint_blue=4,paint_yellow=4,iron_brown=4,sail_tile=4,tile_turq=4,glass=5,glass_blue=5,glass_dark=5,glass_green=5,glass_bronze=5,glass_silver=5,paving=6,paving_grey=6,paving_red=6,asphalt=6,grass=6,rooftile=7,slate=7,steel=8,alu=8,alu_dark=8,gold=8,bronze=8,dark=9,clock=9,wood=3,water=9,fabric_white=10,flag_red=10,white=9).items(): KIND[k]=v
KIND.update(brick_tan=1,stone_gold=0,ashlar_grey=0,marble_warm=0,marble_black=0,marble_rose=0,tile_teal=4,paint_navy=4,travertine_grey=0,glass_teal=5,plaster_salmon=3,stone_cream=0,stone_tan=0,stone_ankara=0,stone_brown=0,stone_honey=0,sandstone_pale=0,stone_grey=0,granite_brown=0,stone_valens=0)
DENS=dict(paving=.4,paving_grey=.4,paving_red=.6,asphalt=.4,grass=.35,pyramid=.8,dark=.35,water=.4,rock=.5,glass_dark=.8)
MARBLE=('marble','marble_grey','limestone','limestone_grey','travertine','travertine_beige')
def dirs(n,rng):
    u=rng.random((n,2)); r=np.sqrt(u[:,0]); p=tau*u[:,1]; return np.stack([r*np.cos(p),r*np.sin(p),np.sqrt(1-u[:,0])],1)
def basis(n):
    a=np.where(np.abs(n[:,2:3])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); t=np.cross(a,n); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-12; return t,np.cross(n,t)
def cast(sc,o,d,q='DISTANCE'):
    r=np.empty(len(o),np.float32); 
    for i in range(0,len(o),1<<21): r[i:i+(1<<21)]=sc.run(o[i:i+(1<<21)].astype('f4'),d[i:i+(1<<21)].astype('f4'),query=q)
    return r
def scene(P): s=rs.EmbreeScene(); TriangleMesh(s,P.astype('f4')); return s
def visible(P,double):
    """drop triangles nobody can see, flip triangles whose only visible side is the back"""
    rng=np.random.default_rng(0); e1,e2=P[:,1]-P[:,0],P[:,2]-P[:,0]; fn=np.cross(e1,e2); ar=np.linalg.norm(fn,axis=1); fn/=ar[:,None]+1e-15; sc=scene(P)
    def expo(ix,sg,rays):
        k=np.repeat(ix,rays); u=rng.random((len(k),2)); f=u.sum(1)>1; u[f]=1-u[f]; o=P[k,0]+e1[k]*u[:,:1]+e2[k]*u[:,1:]; n=fn[k]*sg; t,b=basis(n); d=dirs(len(k),rng); D=t*d[:,:1]+b*d[:,1:2]+n*d[:,2:]; h=cast(sc,o+n*.004,D)>1e6
        return np.bincount(np.searchsorted(ix,k),h,len(ix))/rays
    ix=np.arange(len(P)); F=expo(ix,1,10); q=np.flatnonzero(F<.25); Bk=np.zeros(len(P)); Bk[q]=expo(q,-1,14); F[q]=np.maximum(F[q],expo(q,1,24))
    flip=(Bk>.12)&(Bk>F*4)&~double; z=np.flatnonzero((F==0)&~flip); lim=64
    if len(z): big=np.clip((ar[z]*4).astype(int),1,6); F[z]=expo(z,1,60); z2=z[(F[z]==0)&(big>2)]; F[z2]=expo(z2,1,200) if len(z2) else 0
    keep=(F>0)|flip|double; return keep,flip
def charts(P,U,pid,mats,small=3.0):
    m=len(P); q=np.round(U*500).astype(np.int64); p3=np.round(P*500).astype(np.int64)
    h=lambda a,s:(a.astype(np.uint64)*np.array([0x9E3779B97F4A7C15,0xC2B2AE3D27D4EB4F,0x165667B19E3779F9,0x27D4EB2F165667C5,0x85EBCA77C2B2AE63,0xFF51AFD7ED558CCD][:a.shape[-1]],np.uint64)).sum(-1,dtype=np.uint64)
    c=h(np.concatenate([q,p3,np.broadcast_to(pid[:,None,None],(m,3,1))],2),0)   # corner id
    a=np.concatenate([c,np.roll(c,-1,1)],1).reshape(m,2,3); lo=np.minimum(a[:,0],a[:,1]); hi=np.maximum(a[:,0],a[:,1]); e=(lo*np.uint64(0x9E3779B97F4A7C15)^hi).ravel(); t=np.repeat(np.arange(m),3)
    o=np.argsort(e,kind='stable'); s=np.flatnonzero(e[o][1:]==e[o][:-1]); g=coo_matrix((np.ones(len(s)),(t[o[s]],t[o[s+1]])),(m,m)); n,lab=connected_components(g,False); return n,lab
def ar_uv(c): return np.abs((c[:,1,0]-c[:,0,0])*(c[:,2,1]-c[:,0,1])-(c[:,2,0]-c[:,0,0])*(c[:,1,1]-c[:,0,1]))
@njit(cache=True)
def fill(W,uv,tid,b0,b1,cons):
    m=len(uv)
    for t in range(m):
        x0,y0,x1,y1,x2,y2=uv[t,0,0],uv[t,0,1],uv[t,1,0],uv[t,1,1],uv[t,2,0],uv[t,2,1]
        D=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(D)<1e-12: continue
        l=max(math.hypot(x1-x0,y1-y0),math.hypot(x2-x1,y2-y1),math.hypot(x0-x2,y0-y2)); 
        e0=cons*math.hypot(x2-x1,y2-y1)/abs(D); e1=cons*math.hypot(x0-x2,y0-y2)/abs(D); e2=cons*math.hypot(x1-x0,y1-y0)/abs(D)
        for y in range(max(0,int(min(y0,y1,y2)-cons-.5)),min(W-1,int(max(y0,y1,y2)+cons+.5))+1):
            for x in range(max(0,int(min(x0,x1,x2)-cons-.5)),min(W-1,int(max(x0,x1,x2)+cons+.5))+1):
                if tid[y,x]>=0: continue
                px,py=x+.5,y+.5; w1=((px-x0)*(y2-y0)-(x2-x0)*(py-y0))/D; w2=((x1-x0)*(py-y0)-(px-x0)*(y1-y0))/D; w0=1-w1-w2
                if w0<-e0 or w1<-e1 or w2<-e2: continue
                if cons>0:
                    w0,w1,w2=max(w0,0),max(w1,0),max(w2,0); q=w0+w1+w2; w0/=q; w1/=q; w2/=q
                tid[y,x]=t; b0[y,x]=w0; b1[y,x]=w1
@njit(cache=True)
def _sky(ww,hh,o,W,x,y):
    S=np.zeros(W,np.int32); q=np.zeros(W+1,np.int32)
    for i in o:
        w=ww[i]
        if w>W: return False
        best=1<<30; bx=-1; h=t=0; st=1 if w<W/8 else 1
        for r in range(W):       # sliding window maximum of the skyline
            while t>h and S[q[t-1]]<=S[r]: t-=1
            q[t]=r; t+=1
            if q[h]<=r-w: h+=1
            if r>=w-1 and S[q[h]]<best: best=S[q[h]]; bx=r-w+1
        if best+hh[i]>W: return False
        x[i]=bx; y[i]=best
        for r in range(bx,bx+w): S[r]=best+hh[i]
    return True
def pack(w,h,W,pad=4):
    q=2; ww=np.ceil((w+pad)/q).astype(np.int64); hh=np.ceil((h+pad)/q).astype(np.int64); o=np.lexsort((-ww,-hh)); x=np.zeros(len(w)); y=np.zeros(len(w))
    if (ww*hh).sum()>(W//q)**2 or not _sky(ww,hh,o,W//q,x,y): return None
    return x*q+pad/2,y*q+pad/2
@njit(cache=True)
def hs(x,y,z):
    n=(x*374761393+y*668265263+z*1274126177)&0x7fffffff; n=((n^(n>>13))*1274126177)&0x7fffffff; return ((n^(n>>16))&0xffff)/65535.
@njit(cache=True)
def vn(x,y,z):
    i,j,k=math.floor(x),math.floor(y),math.floor(z); f,g,h=x-i,y-j,z-k; f=f*f*(3-2*f); g=g*g*(3-2*g); h=h*h*(3-2*h); i,j,k=int(i),int(j),int(k); r=0.
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): r+=hs(i+a,j+b,k+c)*(f if a else 1-f)*(g if b else 1-g)*(h if c else 1-h)
    return r
@njit(cache=True)
def fbm(x,y,z,o):
    s=0.;a=.5;t=0.
    for _ in range(o): s+=a*vn(x,y,z); t+=a; x=x*2.03+17.1; y=y*2.03+5.3; z=z*2.03+9.7; a*=.5
    return s/t
@njit(cache=True)
def ss(a,b,x):
    t=min(1.,max(0.,(x-a)/(b-a))); return t*t*(3-2*t)
@njit(cache=True)
def samp(T,off,sz,lv,u,v,ch,out):
    """bilinear from a flattened mip chain"""
    lv=min(max(lv,0),len(off)-1); n=sz[lv]; x=(u%1.)*n-.5; y=(v%1.)*n-.5; i=int(math.floor(x)); j=int(math.floor(y)); f=x-i; g=y-j; o=off[lv]
    for c in range(ch): out[c]=0.
    for a in(0,1):
        for b in(0,1):
            w=(f if a else 1-f)*(g if b else 1-g); q=o+((j+b)%n)*n+((i+a)%n)
            for c in range(ch): out[c]+=T[q,c]*w
@njit(parallel=True,cache=True,fastmath=True)
def shade(W,tid,b0,b1,P,N,U,FN,mat,cid,crot,edge,TX,toff,tsz,mtex,mscale,mtint,mrf,mmet,mns,mkind,mpale,dens,ao,cav,ov,ovd,A,Nm,O,zmax):
    ltpm=np.zeros(1)
    for y in prange(W):
        s=np.zeros(9); s2=np.zeros(9)
        for x in range(W):
            t=tid[y,x]
            if t<0: continue
            a,b=b0[y,x],b1[y,x]; c=1-a-b
            px=P[t,0,0]*a+P[t,1,0]*b+P[t,2,0]*c; py=P[t,0,1]*a+P[t,1,1]*b+P[t,2,1]*c; pz=P[t,0,2]*a+P[t,1,2]*b+P[t,2,2]*c
            nx=N[t,0,0]*a+N[t,1,0]*b+N[t,2,0]*c; ny=N[t,0,1]*a+N[t,1,1]*b+N[t,2,1]*c; nz=N[t,0,2]*a+N[t,1,2]*b+N[t,2,2]*c
            u=U[t,0,0]*a+U[t,1,0]*b+U[t,2,0]*c; v=U[t,0,1]*a+U[t,1,1]*b+U[t,2,1]*c
            m=mat[t]; k=mkind[m]; d=dens[t]; ch=cid[t]; hx,hy=x//2,y//2
            aa=ao[hy,hx]; cv=cav[hy,hx]; oh=ov[hy,hx]; od=ovd[hy,hx]
            r,g,bl=mtint[m,0],mtint[m,1],mtint[m,2]; ro=mrf[m]; me=mmet[m]; tx=ty=0.; tao=1.
            T=mtex[m]
            n1=fbm(px*.09+3,py*.09,pz*.09,3); n2=fbm(px*.55,py*.55+7,pz*.55,4); n3=fbm(px*3.1,py*3.1,pz*3.1+4,3)
            if T>=0:
                tp=1024./(mscale[m]*d); lv=int(round(math.log2(max(tp,1.)) -.35)); samp(TX[T],toff,tsz,lv,u/mscale[m],1-(v/mscale[m])%1.,9,s)
                if k==3 or k==6 or k==2 or k==8 or k==4: # break tiling: second, offset and enlarged sample
                    w=ss(.38,.62,n2); f=mscale[m]*(1.73 if k!=6 else 1.); samp(TX[T],toff,tsz,max(0,lv),(u+(3.7 if k!=6 else 9*mscale[m]))/f+.37*(k!=6),(-(v)/f+.61*(k!=6)),9,s2)
                    for q in range(9): s[q]=s[q]*(1-w)+s2[q]*w
                else: # large scale second read keeps block joints but varies blocks
                    samp(TX[T],toff,tsz,lv+2,u/(mscale[m]*5.3)+.21,-v/(mscale[m]*4.7)+.4,9,s2); q_=.72+.28*(s2[0]+s2[1]+s2[2])/max(.05,(TX[T][-1,0]+TX[T][-1,1]+TX[T][-1,2])); s[0]*=q_; s[1]*=q_; s[2]*=q_
                r*=s[0]; g*=s[1]; bl*=s[2]; tx,ty=(s[3]*2-1)*mns[m]*1.3,(s[4]*2-1)*mns[m]*1.3; tao=s[6]; ro=min(1.,s[7]*mrf[m])
            base=(r+g+bl)/3
            hc=px*FN[t,1]*-1+py*FN[t,0]    # horizontal wall coordinate
            wall=1-ss(.35,.8,abs(nz)); up=ss(.45,.85,nz)
            # edge distance (m) to own flagged convex edges
            ed=9.; ex=ey=0.
            for q in range(3):
                if edge[t,q,0]>0:
                    bc=a if q==0 else (b if q==1 else c); h=bc*edge[t,q,0]
                    if h<ed: ed=h; ex,ey=edge[t,q,1],edge[t,q,2]
            ew=max(.035,1.1/d); wear=max(0.,1-ed/ew) if ed<ew else 0.
            sk=0.
            if oh>0: sk=math.exp(-od/2.6)*wall
            st=fbm(hc*5.5,pz*.22+hc*.3,3.3,3); st2=fbm(hc*1.4+9,pz*.12,8.,2)
            streak=ss(.46,.74,st)*(.35+.65*ss(.35,.65,st2))
            grime=math.exp(-max(0.,pz)/1.3)*ss(.25,.7,n2+.15)*(.4+.6*wall)
            pat=ss(.5,.72,n2*.6+n1*.4)
            if k==0 or k==3 or k==1:
                pal=mpale[m]; mv=.74+.52*n1; mw=.86+.28*n2; r*=mv*mw; g*=mv*mw; bl*=mv*mw
                # warm ochre / cool grey drift
                q=(n1-.5)*.16; r*=1+q; bl*=1-q
                cr=min(1.,(1-cv)*1.15*(.55+.7*n2)+sk*streak*.95*(1. if od>.12 else .4)); cr*=(.62 if k==0 else .5)*(.85 if pal>0 else 1.)
                dr,dg,db=.075,.066,.055
                r=r*(1-cr)+dr*cr; g=g*(1-cr)+dg*cr; bl=bl*(1-cr)+db*cr
                q=grime*.42; r=r*(1-q)+.13*q; g=g*(1-q)+.115*q; bl=bl*(1-q)+.085*q
                q=up*pat*.42*(1 if k!=3 else .7); r=r*(1-q)+.17*q; g=g*(1-q)+.165*q; bl=bl*(1-q)+.13*q   # lichen on ledges
                q=ss(.62,.8,fbm(px*.8+31,py*.8,pz*.35,4))*ss(5.,0.,pz)*(.30+.4*(ny>.3))*(1-aa*.4)*.55; r=r*(1-q)+.075*q; g=g*(1-q)+.095*q; bl=bl*(1-q)+.04*q
                q=wear*(.35+.65*ss(.4,.65,n3))*(.38 if k!=3 else .28); r+=(min(1.,r*1.45+.03)-r)*q; g+=(min(1.,g*1.45+.03)-g)*q; bl+=(min(1.,bl*1.45+.03)-bl)*q
                ro=min(1.,ro+cr*.12-wear*.08)
            elif k==2: # oxidised sheet metal: pale carbonate runs, dark seams
                sl=fbm(u*2.6,v*.18+u*.1,2.,3); q=ss(.45,.75,sl)*.5*(.4+.6*n1); r+=(.50-r)*q; g+=(.53-g)*q; bl+=(.54-bl)*q
                mv=.72+.5*n2*n1*1.6; r*=mv; g*=mv; bl*=mv; q=min(1.,(1-cv)*1.2)*.6; r=r*(1-q)+.05*q; g=g*(1-q)+.052*q; bl=bl*(1-q)+.055*q
                q=pat*.22; r=r*(1-q)+.16*q; g=g*(1-q)+.15*q; bl=bl*(1-q)+.10*q; me*=1-.6*ss(.4,.7,sl); ro=min(1.,ro*(.75+.6*sl)); q=wear*.35; r+=(.6-r)*q; g+=(.63-g)*q; bl+=(.66-bl)*q
            elif k==4: # paint: chips, rust bleeding, sun fade
                q=.10*n1+.05*n2; l=(r+g+bl)/3; r+=(l*1.1-r)*q; g+=(l*1.1-g)*q; bl+=(l*1.1-bl)*q; mv=.88+.2*n2; r*=mv; g*=mv; bl*=mv
                q=min(1.,sk*streak*.5+(1-cv)*.45*(.5+n2*.6))*.6; r=r*(1-q)+.10*q; g=g*(1-q)+.085*q; bl=bl*(1-q)+.065*q
                q=wear*ss(.56,.7,n3)*.55; r=r*(1-q)+.16*q; g=g*(1-q)+.085*q; bl=bl*(1-q)+.045*q; q=grime*.3; r=r*(1-q)+.13*q; g=g*(1-q)+.12*q; bl=bl*(1-q)+.09*q; ro=min(1.,ro*(.8+.5*n2))
            elif k==5: # glazing: per pane tilt / blinds / dust
                cu,cw=int(math.floor(u/1.5)),int(math.floor(v/3.9)); h1=hs(cu,cw,ch%997); h2=hs(ch,3,1); fv=(v/3.9)%1.
                q=.55+.9*h1*(.5+.5*h2); r*=q; g*=q; bl*=q
                if h1>.72 and fv>1-(h1-.70)*2.2: r+=(.26-r)*.4; g+=(.245-g)*.4; bl+=(.21-bl)*.4
                q=(1-cv)*.4+pat*.10+sk*streak*.18; q=min(.6,q); r=r*(1-q)+.12*q; g=g*(1-q)+.115*q; bl=bl*(1-q)+.10*q; ro=min(1.,ro+.10*n2+q*.5); tx=(h1-.5)*.035; ty=(h2-.5)*.03
            elif k==6: # ground: tyre/foot dirt, damp, moss in corners
                mv=.70+.6*n1; mw=.85+.3*n2; r*=mv*mw; g*=mv*mw; bl*=mv*mw; q=min(1.,(1-aa)*.9)*.55+pat*.18; r=r*(1-q)+.07*q; g=g*(1-q)+.068*q; bl=bl*(1-q)+.05*q
            elif k==7:
                mv=.65+.7*n1; mw=.8+.4*n3; r*=mv*mw; g*=mv*mw; bl*=mv*mw; q=pat*.35; r=r*(1-q)+.10*q; g=g*(1-q)+.11*q; bl=bl*(1-q)+.05*q; q=(1-cv)*.5; r*=1-q; g*=1-q; bl*=1-q
            elif k==8:
                mv=.82+.3*n2; r*=mv; g*=mv; bl*=mv; q=min(1.,(1-cv)*.8+sk*streak*.5)*.45; r=r*(1-q)+.09*q; g=g*(1-q)+.08*q; bl=bl*(1-q)+.065*q; me*=1-q; ro=min(1.,ro*(.8+.5*n2)+q*.3)
            elif k==10: mv=.86+.2*n2; r*=mv; g*=mv; bl*=mv; q=sk*streak*.2; r*=1-q; g*=1-q; bl*=1-q
            # soft sky-occlusion painted lightly into colour, full in the AO channel
            q=.62+.38*aa; r*=q; g*=q; bl*=q
            if wear>0 and k!=5: tx+=ex*wear*.55; ty+=ey*wear*.55
            cs,sn=crot[ch,0],crot[ch,1]; qx=tx*cs-ty*sn; qy=tx*sn+ty*cs; l=math.sqrt(qx*qx+qy*qy+1.)
            A[y,x,0]=r; A[y,x,1]=g; A[y,x,2]=bl; Nm[y,x,0]=qx/l; Nm[y,x,1]=qy/l; Nm[y,x,2]=1/l; O[y,x,0]=min(1.,aa*(.6+.4*tao)); O[y,x,1]=max(.04,ro); O[y,x,2]=me
@njit(parallel=True,cache=True)
def smooth(a,tid,FN,cid,rad):
    H,W=a.shape; r=np.zeros_like(a)
    for y in prange(H):
        for x in range(W):
            t=tid[y,x]
            if t<0: continue
            s=0.;w=0.
            for j in range(max(0,y-rad),min(H,y+rad+1)):
                for i in range(max(0,x-rad),min(W,x+rad+1)):
                    q=tid[j,i]
                    if q>=0 and cid[q]==cid[t] and FN[q,0]*FN[t,0]+FN[q,1]*FN[t,1]+FN[q,2]*FN[t,2]>.8: s+=a[j,i]; w+=1
            r[y,x]=s/w
    return r
@njit(parallel=True,cache=True)
def grow(I,mask):
    H,W,C=I.shape; J=I.copy(); M=mask.copy()
    for y in prange(H):
        for x in range(W):
            if mask[y,x]: continue
            n=0
            for j in range(max(0,y-1),min(H,y+2)):
                for i in range(max(0,x-1),min(W,x+2)):
                    if mask[j,i]:
                        n+=1
                        for c in range(C): J[y,x,c]+=I[j,i,c]
            if n: 
                M[y,x]=True
                for c in range(C): J[y,x,c]/=n
    return J,M
def textures(names):
    names=sorted(names) or ['plaster']; out=[]
    for n in names:
        D=lin(np.asarray(Image.open(f'{HERE}/out/textures/{n}_diff.jpg'),np.float32)/255).astype('f4'); Nn=np.asarray(Image.open(f'{HERE}/out/textures/{n}_nor.jpg'),np.float32)/255; R=np.asarray(Image.open(f'{HERE}/out/textures/{n}_arm.jpg').resize((2048,2048)),np.float32)/255
        L=np.concatenate([D,Nn,R],2).astype('f4'); L=(L[::2,::2]+L[1::2,::2]+L[::2,1::2]+L[1::2,1::2])/4; ch=[]
        while True:
            ch.append(L.reshape(-1,9)); 
            if L.shape[0]==1: break
            L=(L[::2,::2]+L[1::2,::2]+L[::2,1::2]+L[1::2,1::2])/4
        out.append(np.concatenate(ch))
    sz=np.array([1024>>i for i in range(11)]); off=np.r_[0,np.cumsum(sz**2)[:-1]]; return names,np.array(out),off,sz
def bake(b,path,name,size=4096,log=False,maxd=90.):
    t0=time.time(); parts=b.parts; cnt=[len(p[0]) for p in parts]; P=np.concatenate([p[0] for p in parts]); N=np.concatenate([p[1] for p in parts]); U=np.concatenate([p[2] for p in parts]); mn=sorted({p[3] for p in parts}); mi={m:i for i,m in enumerate(mn)}
    mat=np.repeat([mi[p[3]] for p in parts],cnt); pid=np.repeat(np.arange(len(parts)),cnt)
    dbl=np.array([bool(MATS[m].get('double')) for m in mn]); keep,flip=visible(P,dbl[mat])
    # canonical small parts: identical local uv block + material
    sig={}; can=np.arange(len(parts)); st=np.r_[0,np.cumsum(cnt)]
    for i,p in enumerate(parts):
        q=P[st[i]:st[i+1]].reshape(-1,3); 
        if np.linalg.norm(q.max(0)-q.min(0))<3.0: can[i]=sig.setdefault((p[3],p[2].astype('f4').round(3).tobytes()),i)
    # a shared part keeps every triangle any instance needs
    loc=np.concatenate([np.arange(c) for c in cnt]); root=can[pid]; gid=st[root]+loc; need=np.zeros(len(P),bool); np.logical_or.at(need,gid,keep); 
    P[flip]=P[flip][:,::-1]; N[flip]=-N[flip][:,::-1]; U=U.copy(); fU=flip
    U[fU]=U[fU][:,::-1]
    iscan=(gid==np.arange(len(P)))&need
    ci=np.flatnonzero(iscan); n,lab=charts(P[ci],U[ci],pid[ci],mat[ci])
    # orient charts by longest edge, build chart-space coords in metres
    cu=U[ci]; E=np.roll(cu,-1,1)-cu; el=np.linalg.norm(E,axis=2); j=el.argmax(1); em=el[np.arange(len(ci)),j]; o=np.lexsort((em,lab)); last=o[np.r_[np.flatnonzero(np.diff(lab[o])),len(o)-1]]; v=E[last,j[last]]; ang=np.zeros(n); ang[lab[last]]=-np.arctan2(v[:,1],v[:,0])
    dq=np.array([DENS.get(mn[k],1.) for k in mat[ci]]); td=min(maxd,math.sqrt(.72*size*size/max(1e-6,(ar_uv(cu)/2*dq*dq).sum()))); Lm=.42*size/td/dq
    for ax in(0,1): # cut very long strips so one cornice cannot dictate the resolution
        c_=cu[...,ax].mean(1); lo_=np.full(n,1e18); hi_=-lo_; np.minimum.at(lo_,lab,cu[...,ax].min(1)); np.maximum.at(hi_,lab,cu[...,ax].max(1)); k_=np.where((hi_-lo_)[lab]>Lm,((c_-lo_[lab])/Lm).astype(np.int64)+1,0); _,lab=np.unique(lab.astype(np.int64)*4096+k_,return_inverse=True); lab=lab.ravel(); n=lab.max()+1
    ang=np.zeros(n); big=ar_uv(cu); o=np.lexsort((big,lab)); last=o[np.r_[np.flatnonzero(np.diff(lab[o])),len(o)-1]]; cand=[np.full(n,q*pi/24) for q in range(12)]+[ang]
    for k in range(3): v=E[last,k]; q=np.zeros(n); q[lab[last]]=-np.arctan2(v[:,1],v[:,0]); cand.append(q)
    def rotb(ang):
        cs,sn=np.cos(ang),np.sin(ang); C=cs[lab][:,None]; S=sn[lab][:,None]; R=np.stack([cu[...,0]*C-cu[...,1]*S,cu[...,0]*S+cu[...,1]*C],2); so=lord; mnv=np.minimum.reduceat(R.min(1)[so],lst); mxv=np.maximum.reduceat(R.max(1)[so],lst); return cs,sn,R,mnv,mxv
    lord=np.argsort(lab,kind='stable'); lst=np.r_[0,np.flatnonzero(np.diff(lab[lord]))+1]; best=np.full(n,1e30)
    for q in cand:
        _,_,_,lo,hi=rotb(q); w_=(hi-lo+.06).prod(1); m_=w_<best*.995; best[m_]=w_[m_]; ang=np.where(m_,q,ang)
    _,_,_,lo,hi=rotb(ang); wh=hi-lo; ang=ang+(wh[:,1]>wh[:,0])*pi/2; cs,sn,R,lo,hi=rotb(ang); wh=hi-lo
    dn=np.ones(n); dn[lab]=[DENS.get(mn[k],1.) for k in mat[ci]]; zt=np.full(n,-1e9); np.maximum.at(zt,lab,P[ci][:,:,2].max(1)); dn=np.where(zt<.02,dn*.15,dn)
    a,c=.5,maxd
    for _ in range(18):
        m_=(a+c)/2; w,h=wh[:,0]*dn*m_,wh[:,1]*dn*m_; ok=pack(np.minimum(w,size-4),h,size); 
        if ok is not None and w.max()<size-3: a=m_
        else: c=m_
    w,h=wh[:,0]*dn*a,wh[:,1]*dn*a; pos=pack(np.minimum(w,size-4),h,size); x,y=pos; sc=dn*a
    AT=(R-lo[lab][:,None])*sc[lab][:,None,None]+np.stack([x,y],1)[lab][:,None]
    tid=np.full((size,size),-1,np.int32); b0=np.zeros((size,size),np.float32); b1=np.zeros_like(b0); fill(size,AT,tid,b0,b1,0.); fill(size,AT,tid,b0,b1,1.0)
    cP,cN=P[ci],N[ci]; FN=np.cross(cP[:,1]-cP[:,0],cP[:,2]-cP[:,0]); ar=np.linalg.norm(FN,axis=1); FN/=ar[:,None]+1e-15
    # convex edge flags (height above edge + direction in tile space)
    allF=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); allF/=np.linalg.norm(allF,axis=1,keepdims=True)+1e-15
    K=np.round(P*200).astype(np.int64); kh=(K.astype(np.uint64)*np.array([0x9E3779B97F4A7C15,0xC2B2AE3D27D4EB4F,0x165667B19E3779F9],np.uint64)).sum(2,dtype=np.uint64); e=np.stack([kh[:,[1,2]],kh[:,[2,0]],kh[:,[0,1]]],1); key=(e.min(2)*np.uint64(0x9E3779B97F4A7C15)^e.max(2)).ravel(); tt=np.repeat(np.arange(len(P)),3); o=np.argsort(key,kind='stable'); s=np.flatnonzero(key[o][1:]==key[o][:-1]); A_,B_=o[s],o[s+1]
    flag=np.zeros(len(key),bool); ta,tb=tt[A_],tt[B_]; dot=np.einsum('ij,ij->i',allF[ta],allF[tb]); cc=P[tb].mean(1)-P[ta].mean(1); conv=(dot<.86)&(np.einsum('ij,ij->i',allF[ta],cc)<0); flag[A_[conv]]=True; flag[B_[conv]]=True; flag=flag.reshape(-1,3)[ci]
    edge=np.zeros((len(ci),3,3),np.float32)
    for k in range(3):
        p1,p2=cP[:,(k+1)%3],cP[:,(k+2)%3]; L=np.linalg.norm(p2-p1,axis=1)+1e-12; edge[:,k,0]=np.where(flag[:,k],ar/L,0); q1,q2,q0=cu[:,(k+1)%3],cu[:,(k+2)%3],cu[:,k]; d_=q2-q1; nrm=np.stack([d_[:,1],-d_[:,0]],1); nrm/=np.linalg.norm(nrm,axis=1,keepdims=True)+1e-12; sg=np.sign(np.einsum('ij,ij->i',nrm,q1-q0)); edge[:,k,1:]=nrm*sg[:,None]
    # ray traced masks at half res
    t1=time.time(); H=size//2; ht=tid.reshape(H,2,H,2).transpose(0,2,1,3).reshape(H,H,4); pick=(ht>=0).argmax(2); hy,hx=np.nonzero(ht.max(2)>=0); pk=pick[hy,hx]; ty,tx=hy*2+pk//2,hx*2+pk%2; T_=tid[ty,tx]; w0,w1=b0[ty,tx],b1[ty,tx]; w2=1-w0-w1; pp=cP[T_,0]*w0[:,None]+cP[T_,1]*w1[:,None]+cP[T_,2]*w2[:,None]; fn=FN[T_]
    kp=keep; G=[[(-4e3,-4e3,0),(4e3,-4e3,0),(4e3,4e3,0)],[(-4e3,-4e3,0),(4e3,4e3,0),(-4e3,4e3,0)]]; scn=scene(np.concatenate([P[kp],np.array(G,float)])); rng=np.random.default_rng(1); O_=pp+fn*np.maximum(.012,.12/a)[None] if np.isscalar(a) else pp; O_[:,2]=np.maximum(O_[:,2],.01)
    nr=9 if len(pp)>1.2e6 else 14; aos=np.zeros(len(pp),'f4'); cvs=np.zeros(len(pp),'f4'); tb_,bt_=basis(fn)
    for _ in range(nr):
        d=dirs(len(pp),rng); D=tb_*d[:,:1]+bt_*d[:,1:2]+fn*d[:,2:]; h_=cast(scn,O_,D); aos+=np.where(h_>1e6,1,np.clip((h_/14),0,1)**.8*.85); cvs+=np.clip(h_/1.1,0,1)
    aos/=nr; cvs/=nr; ovh=np.zeros(len(pp),'f4'); ovd=np.full(len(pp),99,'f4'); wl=np.flatnonzero(np.abs(fn[:,2])<.6)
    if len(wl): q=fn[wl]*[1,1,0]; q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9; h_=cast(scn,pp[wl]+q*.13+[0,0,.02],np.tile([0,0,1.],(len(wl),1))); ok=h_<9; ovh[wl]=ok; ovd[wl]=np.where(ok,h_,99)
    def img(v,f=0): I=np.full((H,H),f,'f4'); I[hy,hx]=v; return I
    htid=np.full((H,H),-1,np.int32); htid[hy,hx]=T_; F32=FN.astype('f4'); lb=lab.astype(np.int64); AO=smooth(img(aos),htid,F32,lb,2); CV=smooth(img(cvs),htid,F32,lb,1); OV=img(ovh); OD=img(ovd,99)
    t2=time.time(); names,TX,off,sz=textures({MATS[m]['tex'] for m in mn if MATS[m].get('tex')}); g=lambda k,df:[MATS[m].get(k,df) for m in mn]
    mtex=np.array([names.index(MATS[m]['tex']) if MATS[m].get('tex') else -1 for m in mn]); tint=np.array([MATS[m]['tint'] if MATS[m].get('tex') else MATS[m]['color'] for m in mn],float); rf=np.array([MATS[m].get('rf',1) if MATS[m].get('tex') else MATS[m]['rough'] for m in mn],float)
    A=np.zeros((size,size,3),'f4'); Nm=np.zeros((size,size,3),'f4'); O=np.zeros((size,size,3),'f4')
    shade(size,tid,b0,b1,cP,cN,cu,FN,mat[ci].astype(np.int64),lb,np.stack([cs,sn],1),edge,TX,off,sz,mtex,np.array(g('scale',2),float),tint,rf,np.array(g('metal',0),float),np.array(g('nscale',1),float),np.array([KIND[m] for m in mn]),np.array([m in MARBLE for m in mn],float),sc[lab],AO,CV,OV,OD,A,Nm,O,float(P[:,:,2].max()))
    I=np.concatenate([A,Nm,O],2); del A,Nm,O; M=tid>=0; cover=M.mean()
    for _ in range(4): I,M=grow(I,M)
    if not M.all(): mu=I[M].mean(0); mu[3:6]=(0,0,1); I[~M]=mu
    d=os.path.dirname(path); os.makedirs(d,exist_ok=True); A=np.clip(I[...,:3],0,1); A=np.where(A>.0031308,1.055*A**(1/2.4)-.055,A*12.92)
    Image.fromarray((A*255+.5).astype(np.uint8)).save(f'{d}/{name}_albedo.jpg',quality=90,subsampling=0); q=I[...,3:6]; q=q/(np.linalg.norm(q,axis=2,keepdims=True)+1e-9); Image.fromarray(((q*.5+.5)*255+.5).astype(np.uint8)).save(f'{d}/{name}_normal.jpg',quality=92,subsampling=0); Image.fromarray((np.clip(I[...,6:],0,1)*255+.5).astype(np.uint8)).save(f'{d}/{name}_orm.jpg',quality=88,subsampling=0)
    # map atlas uvs back to every kept triangle
    inv=np.full(len(P),-1); inv[ci]=np.arange(len(ci)); ki=np.flatnonzero(keep); g_=inv[gid[ki]]; uv=AT[g_]/size
    fl=flip[ki]!=flip[gid[ki]]; uv[fl]=uv[fl][:,::-1]
    write(path,name,P[ki],N[ki],uv,dbl[mat[ki]])
    return dict(tris=int(len(ki)),culled=int(len(P)-len(ki)),flipped=int(flip.sum()),charts=int(n),px_per_m=round(a,1),fill=round(float(cover),2),t=[round(t1-t0,1),round(t2-t1,1),round(time.time()-t2,1)])
def write(path,name,P,N,UV,dbl):
    g={'asset':{'version':'2.0','generator':'landmark-kit'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':name}],'meshes':[{'name':name,'primitives':[]}],'materials':[],'accessors':[],'bufferViews':[],'buffers':[],'samplers':[{'magFilter':9729,'minFilter':9987,'wrapS':33071,'wrapT':33071}],'images':[{'uri':f'{name}_{k}.jpg'} for k in('albedo','normal','orm')],'textures':[{'sampler':0,'source':i} for i in range(3)]}
    buf=bytearray()
    def view(a,tgt,typ,ct,mm=False):
        while len(buf)%4: buf.append(0)
        g['bufferViews'].append({'buffer':0,'byteOffset':len(buf),'byteLength':a.nbytes,'target':tgt}); buf.extend(a.tobytes()); acc={'bufferView':len(g['bufferViews'])-1,'componentType':ct,'count':len(a),'type':typ}
        if mm: acc['min']=a.min(0).tolist(); acc['max']=a.max(0).tolist()
        g['accessors'].append(acc); return len(g['accessors'])-1
    for ds in(False,True):
        s=dbl==ds
        if not s.any(): continue
        p=P[s].reshape(-1,3); n=N[s].reshape(-1,3); u=UV[s].reshape(-1,2); p=np.stack([p[:,0],p[:,2],-p[:,1]],1); n=np.stack([n[:,0],n[:,2],-n[:,1]],1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
        K=np.round(np.c_[p*1000,n*200,u*65536]).astype(np.int64); h=(K.astype(np.uint64)*np.array([0x9E3779B97F4A7C15,0xC2B2AE3D27D4EB4F,0x165667B19E3779F9,0x27D4EB2F165667C5,0x85EBCA77C2B2AE63,0xFF51AFD7ED558CCD,0xC4CEB9FE1A85EC53,0x94D049BB133111EB],np.uint64)).sum(1,dtype=np.uint64); _,ix,inv=np.unique(h,return_index=True,return_inverse=True); F=inv.reshape(-1,3); F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
        g['meshes'][0]['primitives'].append({'attributes':{'POSITION':view(p[ix].astype('<f4'),34962,'VEC3',5126,True),'NORMAL':view(n[ix].astype('<f4'),34962,'VEC3',5126),'TEXCOORD_0':view(u[ix].astype('<f4'),34962,'VEC2',5126)},'indices':view(F.reshape(-1).astype('<u4'),34963,'SCALAR',5125),'material':len(g['materials'])})
        g['materials'].append({'name':name+('_twosided' if ds else ''),'pbrMetallicRoughness':{'baseColorTexture':{'index':0},'metallicRoughnessTexture':{'index':2}},'normalTexture':{'index':1},'occlusionTexture':{'index':2},**({'doubleSided':True} if ds else {})})
    while len(buf)%4: buf.append(0)
    g['buffers']=[{'byteLength':len(buf)}]; j=json.dumps(g,separators=(',',':')).encode(); j+=b' '*(-len(j)%4)
    with open(path,'wb') as f: f.write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(buf))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(buf),b'BIN\0')+buf)
if __name__=='__main__':
    from build import registry
    name=sys.argv[1]; l=int(sys.argv[2]) if len(sys.argv)>2 else 0; out=sys.argv[3] if len(sys.argv)>3 else '/home/user/lm/baked'
    b=B(l); registry()[name][1](b); b.unfight() if l<2 else 0; sf=['','_lod1','_lod2'][l]
    r=bake(b,f'{out}/{name}/{name}{sf}.glb',name+sf,[4096,2048,1024][l]); r['name']=name; r['lod']=l; print(json.dumps(r),flush=True)
