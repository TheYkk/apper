"""texkit: layered PBR texturing (Painter-style stack) evaluated per texel in object space, so no seams.
Works on the valid texels only. Colours are linear. Height is metres."""
import numpy as np, json, os, re, math, time
from numba import njit, prange
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS=None
LIB=os.path.expanduser('~/lib'); f32=np.float32
def srgb2lin(c): c=np.asarray(c,f32); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype(f32)
def lin2srgb(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*np.power(c,1/2.4)-.055).astype(f32)
def hexc(h): h=h.lstrip('#'); return srgb2lin([int(h[i:i+2],16)/255 for i in(0,2,4)])
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return (t*t*(3-2*t)).astype(f32)
@njit(fastmath=True,inline='always')
def _h(x,y,z,s):
    h=(x*374761393+y*668265263+z*2147483647+s*1274126177)&0xffffffff
    h=((h^(h>>13))*1274126177)&0xffffffff; h=((h^(h>>16))*2246822519)&0xffffffff
    return ((h^(h>>15))&0xffffff)/16777215.0
@njit(fastmath=True,inline='always')
def _vn(x,y,z,s):
    fx=math.floor(x);fy=math.floor(y);fz=math.floor(z); i=int(fx);j=int(fy);k=int(fz); x-=fx;y-=fy;z-=fz
    u=x*x*x*(x*(x*6-15)+10);v=y*y*y*(y*(y*6-15)+10);w=z*z*z*(z*(z*6-15)+10)
    a=_h(i,j,k,s)*(1-u)+_h(i+1,j,k,s)*u; b=_h(i,j+1,k,s)*(1-u)+_h(i+1,j+1,k,s)*u
    c=_h(i,j,k+1,s)*(1-u)+_h(i+1,j,k+1,s)*u; d=_h(i,j+1,k+1,s)*(1-u)+_h(i+1,j+1,k+1,s)*u
    return (a*(1-v)+b*v)*(1-w)+(c*(1-v)+d*v)*w
@njit(parallel=True,fastmath=True)
def _fbm(P,fx,fy,fz,o,s,gain):
    n=P.shape[0]; r=np.empty(n,np.float32)
    for q in prange(n):
        x=P[q,0]*fx+31.7;y=P[q,1]*fy+17.3;z=P[q,2]*fz+53.1; a=1.0;t=0.0;m=0.0
        for k in range(o):
            t+=a*_vn(x,y,z,s+k); m+=a; a*=gain; X=x*1.7+y*1.05+3.1; y=y*1.7-x*1.05+7.7; x=X; z=z*2.0+1.3
        r[q]=t/m
    return r
@njit(parallel=True,fastmath=True)
def _cells(P,f,s):
    n=P.shape[0]; r=np.empty(n,np.float32); idr=np.empty(n,np.float32)
    for q in prange(n):
        x=P[q,0]*f;y=P[q,1]*f;z=P[q,2]*f; i=int(math.floor(x));j=int(math.floor(y));k=int(math.floor(z)); b=9.0;bi=0.0
        for a in range(-1,2):
            for c in range(-1,2):
                for d in range(-1,2):
                    X=i+a;Y=j+c;Z=k+d
                    e=(X+_h(X,Y,Z,s)-x)**2+(Y+_h(X,Y,Z,s+1)-y)**2+(Z+_h(X,Y,Z,s+2)-z)**2
                    if e<b: b=e;bi=_h(X,Y,Z,s+3)
        r[q]=math.sqrt(b); idr[q]=bi
    return r,idr
@njit(parallel=True,fastmath=True)
def _tri(P,N,T,sc,off):
    n=P.shape[0];H,W,C=T.shape; r=np.zeros((n,C),np.float32)
    for q in prange(n):
        ax=abs(N[q,0])**4;ay=abs(N[q,1])**4;az=abs(N[q,2])**4; m=ax+ay+az+1e-9
        for t in range(3):
            if t==0: w=ax/m;u=P[q,1];v=P[q,2]
            elif t==1: w=ay/m;u=P[q,0];v=P[q,2]
            else: w=az/m;u=P[q,0];v=P[q,1]
            if w<0.02: continue
            u=(u/sc+off+t*.37)*W;v=(-v/sc+off*1.7)*H; fu=math.floor(u);fv=math.floor(v);a=u-fu;b=v-fv
            i=int(fu)%W;j=int(fv)%H;i2=(i+1)%W;j2=(j+1)%H
            for c in range(C):
                r[q,c]+=w*((T[j,i,c]*(1-a)+T[j,i2,c]*a)*(1-b)+(T[j2,i,c]*(1-a)+T[j2,i2,c]*a)*b)
    return r
_tc={}
def loadtex(name,lin=False):
    if name not in _tc:
        a=np.asarray(Image.open(f'{LIB}/tex/{name}.jpg')); a=a[...,None] if a.ndim==2 else a[...,:3]
        a=a.astype(f32)/(65535 if a.dtype==np.uint16 else 255); _tc[name]=srgb2lin(a) if name.endswith('diff') else a[...,:1]
    return _tc[name]
class Tex:
    def __init__(s,bk,setn,seed=0):
        s.info=json.load(open(f'{bk}/info.json')); s.k=setn; s.S=s.info['size']; L=lambda n:np.load(f'{bk}/{setn}_{n}.npy',mmap_mode='r')
        ids=L('ids'); s.mask=ids[...,1]>.5; m=s.mask; s.idx=np.flatnonzero(m); g=lambda n:np.asarray(L(n)[m],f32)
        i=g('ids'); s.mid=np.rint(i[:,0]).astype(np.int16); s.pid=np.rint(i[:,1]).astype(np.int32); s.tx=i[:,2]/1000
        s.P=g('pos')-10; s.N=g('nrm')-2; s.N/=np.linalg.norm(s.N,axis=1)[:,None]+1e-9
        e=g('edge')-2; e/=np.linalg.norm(e,axis=1)[:,None]+1e-9; a=g('ao'); s.ao,s.cav,s.sky=a[:,0],a[:,1],a[:,2]
        d=np.sqrt(((e-s.N)**2).sum(1)); s.edge=np.clip(d/.55,0,1)*ss(.45,.85,s.cav)      # convex edges
        s.crev=1-ss(.35,.95,s.cav); s.occ=1-s.ao; s.up=np.clip(s.N[:,2],0,1); s.dn=np.clip(-s.N[:,2],0,1)
        s.mats=s.info['mats'];s.parts=s.info['parts'];n=len(s.idx); s.n=n; s.seed=seed; s._t=np.asarray(L('tnrm'))
        rng=np.random.default_rng(seed+5); s.rnd=rng.random(len(s.parts)+2).astype(f32)[s.pid]    # per-part random
        s.C=np.zeros((n,3),f32)+.5; s.R=np.zeros(n,f32)+.5; s.M=np.zeros(n,f32); s.H=np.zeros(n,f32); s.Em=np.zeros((n,3),f32); s.layers={}
    def rescale(s,k):
        "noise space scale for small or large objects; decals keep real metres"
        s.Q=s.P*f32(k); s.kz=k
    def noise(s,f,o=4,seed=0,gain=.55,sq=(1,1,1)): return _fbm(getattr(s,'Q',s.P),f*sq[0],f*sq[1],f*sq[2],o,seed+s.seed*101,gain)
    def warp(s,f,amt,o=2,seed=0):
        t=Tex.__new__(Tex); t.P=getattr(s,'Q',s.P)+np.stack([s.noise(f,o,seed+i*9)-.5 for i in range(3)],1)*amt; t.N=s.N; t.seed=s.seed; return t
    def cells(s,f,seed=0): return _cells(getattr(s,'Q',s.P),f,seed+s.seed*101)
    def tri(s,name,scale,off=0.): return _tri(getattr(s,'Q',s.P),s.N,loadtex(name),scale,off)
    def mat(s,*names): return np.isin(s.mid,[i+1 for i,m in enumerate(s.mats) if any(re.fullmatch(x,m) for x in names)])
    def part(s,rx): return np.isin(s.pid,[i+1 for i,p in enumerate(s.parts) if re.match(rx,p)])
    def near(s,pt,r): return 1-ss(0,1,np.linalg.norm(s.P-np.asarray(pt,f32),axis=1)/r)
    def lay(s,m,color=None,rough=None,metal=None,height=None,name=None,add_h=None):
        """blend one layer by mask m (0..1)"""
        m=np.asarray(m,f32)
        if color is not None: c=np.asarray(color,f32); s.C+=(c-s.C)*m[:,None]
        if rough is not None: s.R+=(rough-s.R)*m
        if metal is not None: s.M+=(metal-s.M)*m
        if height is not None: s.H+=(height-s.H)*m
        if add_h is not None: s.H+=add_h*m
        if name: s.layers[name]=np.maximum(s.layers.get(name,0),m)
    def scratches(s,f=260,seed=0,dirs=5,thr=.80,aniso=.035,mask_f=9):
        rng=np.random.default_rng(seed+77); r=np.zeros(s.n,f32)
        for k in range(dirs):
            Q,_=np.linalg.qr(rng.normal(size=(3,3))); p=(getattr(s,'Q',s.P)@Q.astype(f32)); p=p+(s.noise(6,1,seed+k)-.5)[:,None]*.004
            v=_fbm(np.ascontiguousarray(p.astype(f32)),f,f*aniso,f*aniso,1,seed+k*7,.5); r=np.maximum(r,ss(thr,thr+.09,v)*ss(.52,.66,s.noise(mask_f,2,seed+k*13+3)))
        return r
    # ---- base materials -------------------------------------------------
    def base(s,m,color,rough=.5,metal=0.,var=.06,var_f=6,rvar=.08,grain=0.,grain_f=900,part_var=.0,hue=None):
        c=np.asarray(color,f32); v=1+(s.noise(var_f,4,11)-.5)*2*var+(s.rnd-.5)*2*part_var; col=c*v[:,None]
        if hue is not None: col=col+(np.asarray(hue,f32)-col)*(ss(.45,.75,s.noise(var_f*.7,3,12))*.5)[:,None]
        h=(s.noise(grain_f,2,13)-.5)*grain
        s.lay(m,col,rough+(s.noise(18,4,14)-.5)*2*rvar,metal,h)
    def paint(s,m,color,rough=.38,**k): s.base(m,color,rough,0,grain=k.pop('peel',2.5e-5),grain_f=420,**k)
    def cast(s,m,color=(.47,.47,.46),rough=.52,grain=1.6e-4):
        s.base(m,color,rough,1,var=.13,grain=grain,grain_f=620,hue=(.36,.35,.33)); p=ss(.70,.80,s.noise(300,2,31)); s.lay(p*m*.7,color=(.2,.2,.2),add_h=-1.2e-4)
    # ---- wear -----------------------------------------------------------
    def chips(s,m,amount=.5,primer=(.23,.22,.21),metal_c=(.50,.49,.47),rust=.5,flat=.35,thick=1.4e-4,bias=0.):
        """paint chips: exposed primer ring, bare metal, rust core, stain halo and runs"""
        w=s.warp(60,.006,2,40); n1=w.noise(38,4,41); n2=w.noise(150,3,42); big=s.noise(5,3,43)
        e=s.edge*(.50+.75*n1)+ (n2-.5)*.38+(big-.5)*.55+bias
        fl=(w.noise(26,4,44)-.5)*1.35+(n2-.5)*.32+(big-.5)*.55+bias*.6
        t=1.02-amount*.72; f=np.maximum(e,fl+.50*flat+.02)
        a=ss(t-.045,t-.025,f)*m; b=ss(t+.005,t+.028,f)*m; c=ss(t+.06,t+.20,f+(s.noise(90,3,45)-.5)*.3)*m*rust
        s.lay(a,primer,.62,0,add_h=-thick*.55,name='chip_primer'); s.lay(b,np.asarray(metal_c,f32)*(.82+.36*n2)[:,None],.34+.25*n1,1,add_h=-thick*.45,name='chip_metal')
        s.rust(c,.10,'chip_rust')
        halo=ss(t-.20,t-.02,f)*(1-a)*m*rust; s.lay(halo*.38*ss(.4,.7,s.noise(30,3,46)),(.16,.062,.022),.6,name='rust_stain')
        return b
    def rust(s,m,scale=.12,name='rust',tex=('rust_coarse_01','rusty_metal_04'),h=9e-5):
        A=s.tri(tex[0]+'_diff',scale*2.2,.1); B=s.tri(tex[1]+'_diff',scale*3,.4); t=ss(.38,.62,s.noise(40,3,51))[:,None]
        col=(A*(1-t)+B*t)*np.array([1.0,.86,.72],f32); d=s.tri(tex[0]+'_disp',scale*2.2,.1)[:,0]
        s.lay(m,col,.80+.15*(d-.5),0.05,name=name); s.H+=m*(d-.35)*h*2
    def runs(s,m,color,amount=.5,width=70,length=.05,rough=.6,name='runs',seed=0):
        """vertical streaks down side faces"""
        side=np.sqrt(np.clip(1-s.N[:,2]**2,0,1)); w=s.warp(12,.01,2,60+seed)
        v=w.noise(width,3,61+seed,sq=(1,1,length)); g=s.noise(7,3,62+seed)
        s.lay(ss(.60-.12*amount,.80-.12*amount,v+(g-.5)*.35)*side*m*amount,color,rough,name=name)
    # ---- dirt -----------------------------------------------------------
    def grime(s,m=1.,amount=.6,color=(.030,.024,.017),rough=.78):
        n=s.noise(24,5,71); g=np.clip(s.crev*1.15+s.occ*.55-.18,0,1); g=ss(.12,.80,g*(.55+.95*n))*amount*m
        s.lay(g,color,rough,name='grime'); s.M*=1-.75*g; s.H+=g*2.5e-5
    def dust(s,m=1.,amount=.5,color=(.36,.30,.22),low=0.,rough=.92):
        """settled dust on top faces and in corners, plus splash zone near the ground"""
        n=s.noise(16,5,81); n2=s.noise(120,3,82); z=s.P[:,2]
        top=s.up**2*ss(.05,.5,s.sky+.15)*(.35+.65*s.crev)*(.35+1.1*n); cor=s.crev*.45*n
        sp=(1-ss(0,max(low,1e-4),z+(n-.5)*low*1.6))*ss(.36,.66,.55*n2+.55*n)*(.55+.45*s.crev+.25*s.up) if low else 0
        d=np.clip((top+cor+sp)*(.75+.5*n2),0,1)*amount*m*(1-.6*s.edge)
        s.lay(np.clip(d,0,.92),color,rough,name='dust'); s.M*=1-.8*np.clip(d,0,1)
    def smudges(s,m=1.,amt=.10):
        w=s.warp(9,.05,3,90); a=w.noise(20,4,91); b=w.noise(75,3,92,sq=(1,1,.35)); s.R+=((a-.5)*1.3+(b-.5)*.8)*amt*m
    def oil(s,pts,m=1.,amount=.9):
        """(point,radius,run) leaks: wet dark film with drips below each source"""
        for i,(p,r,run) in enumerate(pts):
            p=np.asarray(p,f32); d=s.P-p; hd=np.hypot(d[:,0],d[:,1]); n=s.noise(45,4,95+i); col=s.noise(95,2,96+i,sq=(1,1,.06))
            blob=1-ss(.35,1,np.sqrt(hd**2+d[:,2]**2)/r*(.6+.9*n)); fall=(d[:,2]<0)*(1-ss(.5,1,-d[:,2]/max(run,1e-4)*(.5+col)))*(1-ss(.5,1.,hd/(r*1.1)))*ss(.42,.60,col)
            s.lay(np.clip(np.maximum(blob,fall),0,1)*amount*m,(.012,.0085,.0055),.20,name='oil')
    # ---- decals ---------------------------------------------------------
    def decal(s,img,center,normal,up,w,h=None,depth=.012,m=1.,rough=None,metal=None,height=0.,wear=.0,opacity=1.,emboss=None,cosmin=.35,color=True,lin=False):
        """project PIL RGBA image. emboss=height(m) pushes alpha as relief."""
        nrm=np.asarray(normal,f32);nrm=nrm/np.linalg.norm(nrm); u=np.asarray(up,f32); u=u-nrm*(u@nrm); u/=np.linalg.norm(u); r=np.cross(u,nrm); h=h or w*img.height/img.width
        d=s.P-np.asarray(center,f32); x=d@r/w+.5; y=.5-d@u/h; z=np.abs(d@nrm); ok=(x>0)&(x<1)&(y>0)&(y<1)&(z<depth)&(s.N@nrm>cosmin); 
        if isinstance(m,np.ndarray): ok&=m>0
        i=np.flatnonzero(ok)
        if not len(i): print('decal hit nothing',center); return
        # filter the art to the texel size it lands on
        t=float(np.median(s.tx[i])); pw=max(int(round(w/t*1.5)),4); 
        if pw<img.width:
            a=np.asarray(img.convert('RGBA')).astype(f32); a[...,:3]*=a[...,3:]/255; q=[Image.fromarray(a[...,c]).resize((pw,max(int(pw*img.height/img.width),4)),Image.LANCZOS) for c in range(4)]; a=np.stack([np.asarray(v) for v in q],-1); al=np.clip(a[...,3:],1e-3,255); a[...,:3]=a[...,:3]/al*255; a=np.clip(a,0,255)/255
        else: a=np.asarray(img.convert('RGBA')).astype(f32)/255
        co=[y[i]*a.shape[0]-.5,x[i]*a.shape[1]-.5]; sm=lambda c:ndi.map_coordinates(a[...,c],co,order=1,mode='nearest'); al=np.clip(sm(3),0,1)*opacity
        if wear: 
            Z=getattr(s,'Q',s.P)[i]; n=_fbm(Z,55,55,55,4,33+s.seed,.55)+(_fbm(Z,240,240,240,2,34,.5)-.5)*.35-s.edge[i]*.35; al*=ss(wear*.62,wear*.62+.05,n)
        M=np.zeros(s.n,f32); M[i]=al
        if emboss: s.H+=M*emboss; return
        c=np.zeros((s.n,3),f32); c[i]=srgb2lin(np.stack([sm(0),sm(1),sm(2)],1)); s.lay(M,c if color else None,rough,metal,name='decals'); s.H+=M*height
    # ---- output ---------------------------------------------------------
    def save(s,out,name,nstr=1.,masks=False):
        os.makedirs(out,exist_ok=True); S=s.S; m=s.mask; ij=ndi.distance_transform_edt(~m[::1],return_distances=False,return_indices=True).astype(np.int32); fi=(ij[0]*S+ij[1]).ravel(); del ij
        lut=np.zeros(S*S,np.int32); lut[s.idx]=np.arange(s.n,dtype=np.int32); g=lut[fi]; del lut,fi
        H=(s.H/getattr(s,'kz',1)**.5)[g].reshape(S,S); T=s.tx[g].reshape(S,S)
        gx=np.empty_like(H); gy=np.empty_like(H); gx[:,1:-1]=(H[:,2:]-H[:,:-2])/2; gx[:,0]=gx[:,-1]=0; gy[1:-1]=(H[2:]-H[:-2])/2; gy[0]=gy[-1]=0
        sx=np.clip(gx/T*nstr,-1.2,1.2); sy=np.clip(-gy/T*nstr,-1.2,1.2)       # row down = -V
        tn=s._t.reshape(-1,3)[s.idx][g].reshape(S,S,3)*2-1; z=np.maximum(tn[...,2],.12); nx=tn[...,0]/z-sx; ny=tn[...,1]/z-sy
        l=1/np.sqrt(nx*nx+ny*ny+1); N=np.stack([nx*l,ny*l,l],-1); im=lambda a:Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
        im(N*.5+.5).save(f'{out}/T_{name}_Normal.png',compress_level=3); del N,nx,ny,tn
        im(lin2srgb(s.C)[g].reshape(S,S,3)).save(f'{out}/T_{name}_BaseColor.png',compress_level=3)
        orm=np.stack([.25+.75*np.clip(s.ao*(.6+.4*s.cav),0,1),np.clip(s.R,.06,1),np.clip(s.M,0,1)],1); im(orm[g].reshape(S,S,3)).save(f'{out}/T_{name}_ORM.png',compress_level=3)
        if s.Em.max()>0: im(lin2srgb(s.Em)[g].reshape(S,S,3)).save(f'{out}/T_{name}_Emissive.png',compress_level=3)
        lo,hi=np.percentile(H,[.1,99.9]); Image.fromarray((np.clip((H-lo)/(hi-lo+1e-12),0,1)*65535).astype(np.uint16)).save(f'{out}/T_{name}_Height.png',compress_level=3)
        if masks:
            os.makedirs(f'{out}/masks',exist_ok=True)
            for k,v in s.layers.items(): im(v[g].reshape(S,S)).save(f'{out}/masks/{name}_{k}.png',compress_level=3)
def font(n,s): return ImageFont.truetype(f'{LIB}/fonts/{n}.ttf',s)
class Art:
    """small helper for drawing decals in millimetres"""
    def __init__(s,w,h,ppm=12,bg=(0,0,0,0)): s.k=ppm; s.im=Image.new('RGBA',(int(w*ppm),int(h*ppm)),bg); s.d=ImageDraw.Draw(s.im)
    def text(s,x,y,t,size,fill='#fff',f='BarlowCondensed-Bold',anchor='mm'): s.d.text((x*s.k,y*s.k),t,fill=fill,font=font(f,int(size*s.k*1.35)),anchor=anchor)
    def rect(s,x,y,w,h,fill=None,outline=None,lw=.4,r=0): s.d.rounded_rectangle([x*s.k,y*s.k,(x+w)*s.k,(y+h)*s.k],r*s.k,fill=fill,outline=outline,width=max(1,int(lw*s.k)))
    def line(s,p,fill='#fff',lw=.4): s.d.line([(a*s.k,b*s.k) for a,b in p],fill=fill,width=max(1,int(lw*s.k)),joint='curve')
    def circ(s,x,y,r,fill=None,outline=None,lw=.4): s.d.ellipse([(x-r)*s.k,(y-r)*s.k,(x+r)*s.k,(y+r)*s.k],fill=fill,outline=outline,width=max(1,int(lw*s.k)))
    def poly(s,p,fill): s.d.polygon([(a*s.k,b*s.k) for a,b in p],fill=fill)
    def warn(s,x,y,r,bg='#f2b705',fg='#111',kind='!'):
        P=lambda q:[(x+q*math.cos(a),y+q*math.sin(a)) for a in(-math.pi/2,math.pi/6,5*math.pi/6)]
        s.poly(P(r),fg); s.poly(P(r*.78),bg)
        if kind=='bolt': s.poly([(x+.08*r,y-.42*r),(x-.2*r,y+.10*r),(x-.02*r,y+.08*r),(x-.1*r,y+.42*r),(x+.2*r,y-.06*r),(x+.02*r,y-.04*r)],fg)
        elif kind=='hot':
            for i in(-1,0,1): s.line([(x+i*.18*r+.05*r*math.sin(t*1.6),y+.28*r-t*.09*r) for t in range(7)],fg,.07*r)
            s.line([(x-.34*r,y+.36*r),(x+.34*r,y+.36*r)],fg,.07*r)
        else: s.text(x,y+.02*r,'!',r*.62,fg)
