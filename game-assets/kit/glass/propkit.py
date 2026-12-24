"""propkit.py: extras on top of texkit for shop/appliance props (does not change texkit).
fast decals limited to parts, cylinder wraps, drips, screw recesses, one-call material palettes, wear and dirt passes, glass opacity."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
from texkit import _fbm
F2=os.path.expanduser('~/lib/fonts2')
def f2(n): return f'../fonts2/{n}'
MED='BarlowCondensed-Medium'; BOLD='BarlowCondensed-Bold'; MONO='ShareTechMono'; HAND=f2('Caveat'); PEN=f2('ReenieBeanie')
FR=(0,-1,0); UP=(0,0,1)
def prep(t):
    t.order=np.argsort(t.pid,kind='stable'); t.starts=np.searchsorted(t.pid[t.order],np.arange(len(t.parts)+3))
    c=np.maximum(np.bincount(t.pid,minlength=len(t.parts)+2),1); t.cnt=c
    t.pc=np.stack([np.bincount(t.pid,t.P[:,i],minlength=len(t.parts)+2)/c for i in range(3)],1).astype(f32)
    t.pn=np.stack([np.bincount(t.pid,t.N[:,i],minlength=len(t.parts)+2)/c for i in range(3)],1).astype(f32)
def pids(t,rx): return [i+1 for i,p in enumerate(t.parts) if re.match(rx,p)]
def texels(t,rx):
    l=[t.order[t.starts[i]:t.starts[i+1]] for i in pids(t,rx)]; return np.concatenate(l) if l else np.zeros(0,int)
def _filt(img,pw):
    pw=max(int(pw),4); a=np.asarray(img.convert('RGBA')).astype(f32)
    if pw<img.width:
        a[...,:3]*=a[...,3:]/255; h=max(int(pw*img.height/img.width),4); q=[np.asarray(Image.fromarray(a[...,c]).resize((pw,h),Image.LANCZOS)) for c in range(4)]
        a=np.stack(q,-1); al=np.clip(a[...,3:],1e-3,255); a[...,:3]=a[...,:3]/al*255
    return np.clip(a,0,255)/255
def _apply(t,i,x,y,a,rough,metal,height,wear,opacity,emboss,emis,name,color=True):
    co=[y*a.shape[0]-.5,x*a.shape[1]-.5]; sm=lambda c:ndi.map_coordinates(a[...,c],co,order=1,mode='nearest'); al=np.clip(sm(3),0,1)*opacity
    if wear:
        Z=getattr(t,'Q',t.P)[i]; n=_fbm(Z,55,55,55,4,33+t.seed,.55)+(_fbm(Z,240,240,240,2,34,.5)-.5)*.35-t.edge[i]*.35; al=al*ss(wear*.62,wear*.62+.05,n)
    if emboss is not None:
        t.H[i]+=al*emboss
        if not color: return
    c=srgb2lin(np.stack([sm(0),sm(1),sm(2)],1)); A=al[:,None]
    t.C[i]+=(c-t.C[i])*A
    if rough is not None: t.R[i]+=(rough-t.R[i])*al
    if metal is not None: t.M[i]+=(metal-t.M[i])*al
    t.H[i]+=al*height
    if emis: t.Em[i]+=(c*emis-t.Em[i])*A
    if name:
        L=t.layers.setdefault(name,np.zeros(t.n,f32)); L[i]=np.maximum(L[i],al)
def dec(t,rx,img,center,normal,up,w,h=None,depth=.012,cosmin=.35,rough=None,metal=None,height=0.,wear=0.,opacity=1.,emboss=None,emis=0,name='decals',color=True,rot=0):
    """planar decal onto the parts matching rx"""
    s=texels(t,rx)
    if not len(s): print('dec: no part',rx); return
    if rot: 
        img=img.rotate(rot,expand=True,resample=Image.BICUBIC) if rot%90 else img.rotate(rot,expand=True)
    n=np.asarray(normal,f32); n=n/np.linalg.norm(n); u=np.asarray(up,f32); u=u-n*(u@n); u/=np.linalg.norm(u); r=np.cross(u,n); h=h or w*img.height/img.width
    d=t.P[s]-np.asarray(center,f32); x=d@r/w+.5; y=.5-d@u/h; ok=(x>0)&(x<1)&(y>0)&(y<1)&(np.abs(d@n)<depth)&(t.N[s]@n>cosmin); i=s[ok]
    if not len(i): print('dec: hit nothing',rx,center); return
    a=_filt(img,w/float(np.median(t.tx[i]))*1.5); _apply(t,i,x[ok],y[ok],a,rough,metal,height,wear,opacity,emboss,emis,name,color)
def wrap(t,rx,img,z0,z1,rot=0.,axis=2,nmax=.75,rep=1,**k):
    """wrap art around every matching part (own centre), rot in turns per part index; img spans one turn / rep"""
    kw=dict(rough=None,metal=None,height=0.,wear=0.,opacity=1.,emboss=None,emis=0,name='decals',color=True); kw.update(k); cache={}
    for j,p in enumerate(pids(t,rx)):
        s=t.order[t.starts[p]:t.starts[p+1]]
        if not len(s): continue
        c=t.pc[p]; q=t.P[s]; a,b=[i for i in range(3) if i!=axis]; 
        ro=rot(j) if callable(rot) else rot; x=(np.arctan2(q[:,a]-c[a],-(q[:,b]-c[b]))/(2*math.pi)+.5+ro)*rep%1
        zz0=z0(j) if callable(z0) else z0; zz1=z1(j) if callable(z1) else z1
        y=1-(q[:,axis]-zz0)/(zz1-zz0); ok=(y>0)&(y<1)&(np.abs(t.N[s][:,axis])<nmax); i=s[ok]
        if not len(i): continue
        im=img[j%len(img)] if isinstance(img,list) else img; hh=abs(zz1-zz0); pw=int(hh/float(np.median(t.tx[i]))*1.5*im.width/im.height); K=(id(im),pw//8)
        if K not in cache: cache[K]=_filt(im,pw)
        _apply(t,i,x[ok],y[ok],cache[K],**kw)
def ndi_noise(U,seed): return _fbm(np.ascontiguousarray(np.stack([U*95+seed*9.1,np.full(len(U),seed*1.7),np.zeros(len(U))],1).astype(f32)),1.,1.,1.,2,seed+300,.5)
def drip(t,rx,axis,u0,hw,z0,ln,col,amt=.7,seed=0,f=230,rough=.6,name='streaks',nrm=None,free=0.):
    """vertical drip streaks below height z0; axis 0 = spread along x, 1 = along y"""
    s=texels(t,rx); 
    if not len(s): print('drip: no part',rx); return
    P=t.P[s]; ok=(P[:,2]<z0)&(P[:,2]>z0-ln*1.4)&(np.abs(P[:,axis]-u0)<hw*1.05)
    if nrm is not None: ok&=(t.N[s]@np.asarray(nrm,f32))>.6
    s=s[ok]; 
    if not len(s): return
    U=t.P[s,axis]; Z=t.P[s,2]; Q=np.stack([U*f+seed*17.3,np.full(len(s),seed*3.1),Z*7],1).astype(f32)
    v=_fbm(np.ascontiguousarray(Q),1.,1.,1.,3,seed+200,.6); L=ln*(.25+1.1*v); zt=z0-free*ln*ndi_noise(U,seed); d=(zt-Z)/L; k=ss(.38,.62,v)*(1-ss(.15,1,d))*(ss(0,.22,d) if free else (d>=0))*(1-ss(hw*.80,hw*1.05,np.abs(U-u0)))*amt
    m=np.zeros(t.n,f32); m[s]=np.clip(k,0,1); t.lay(m,col,rough,name=name)
def screws(t,rx,L,W=None,kind='cross',depth=4e-4,col=(.03,.028,.025)):
    """recess in the head of each matching fastener part, along its own mean outward normal"""
    W=W or L*.18
    for p in pids(t,rx):
        s=t.order[t.starts[p]:t.starts[p+1]]
        if not len(s): continue
        n=t.pn[p]; n=n/(np.linalg.norm(n)+1e-9); a=np.array([0,0,1.],f32) if abs(n[2])<.8 else np.array([1.,0,0],f32); u=np.cross(a,n); u/=np.linalg.norm(u); v=np.cross(n,u)
        d=t.P[s]-t.pc[p]; an=(p*2.399)%3.1416; x=d@u; y=d@v; X=x*math.cos(an)+y*math.sin(an); Y=-x*math.sin(an)+y*math.cos(an); f=t.N[s]@n>.55
        k=kind if kind!='mix' else('cross' if p%3 else 'slot')
        if k=='cross': m=((np.abs(X)<W)&(np.abs(Y)<L))|((np.abs(Y)<W)&(np.abs(X)<L))
        elif k=='slot': m=np.abs(Y)<W
        elif k=='hex': m=np.maximum(np.abs(X),np.maximum(np.abs(X*.5+Y*.866),np.abs(X*.5-Y*.866)))<L
        else: 
            r=np.hypot(X,Y); m=r<L*(.78+.22*np.cos(6*np.arctan2(Y,X)))
        i=s[m&f]; t.C[i]=np.asarray(col,f32); t.R[i]=.7; t.M[i]=.3; t.H[i]-=depth
def rnd_part(t,k): return ((np.arange(len(t.parts)+2)*.61803*(k+1)+k*.37)%1).astype(f32)[t.pid]
# ---------------------------------------------------------------- palettes
METALS=dict(steel=((.56,.56,.55),.32,.07,None),brushed=((.60,.60,.59),.30,.05,None),chrome=((.78,.78,.78),.09,.03,None),zinc=((.62,.60,.54),.34,.12,(.64,.55,.38)),steel_dark=((.23,.23,.24),.42,.16,(.20,.15,.11)),
    alu=((.66,.66,.66),.36,.05,None),brass=((.68,.47,.19),.28,.12,(.40,.25,.09)),copper=((.80,.38,.22),.28,.12,(.45,.19,.10)),screw=((.56,.55,.52),.32,.10,None),nickel=((.70,.66,.58),.20,.08,(.55,.48,.36)),gold=((.85,.60,.25),.24,.10,None),iron=((.12,.12,.125),.55,.2,None))
def metals(t,**over):
    for n,(c,r,v,h) in {**METALS,**over}.items():
        m=t.mat(n)
        if m.any(): t.base(m,c,r,1,var=v,hue=h,part_var=.06,grain=2e-5)
def plastics(t,d):
    for n,q in d.items():
        h,r=q[:2]; g=q[2] if len(q)>2 else 3e-5; m=t.mat(n)
        if m.any(): t.base(m,hexc(h) if isinstance(h,str) else h,r,0,var=.05,grain=g,grain_f=700,part_var=.04)
def brush(t,m,axis=0,amt=1.,f=900):
    """directional brushed grain: long along axis"""
    sq=[1,1,1]; sq[axis]=.012; n=t.noise(f,2,301+axis,sq=tuple(sq)); m=np.asarray(m,f32); t.R+=m*(n-.5)*.22*amt; t.C*=(1+m*(n-.5)*.16*amt)[:,None]; t.H+=m*(n-.5)*1.1e-5*amt
def fingerprints(t,pts,rx,seed=0,amt=.30,size=.011):
    """greasy oval prints with ridges: list of (point, normal)"""
    s=texels(t,rx); 
    if not len(s): return
    rng=np.random.default_rng(seed)
    for q,n in pts:
        n=np.asarray(n,f32); u=np.cross((0,0,1.) if abs(n[2])<.8 else (1.,0,0),n); u/=np.linalg.norm(u); v=np.cross(n,u); d=t.P[s]-np.asarray(q,f32); an=rng.uniform(-.7,.7); x=d@u; y=d@v; X=x*math.cos(an)+y*math.sin(an); Y=-x*math.sin(an)+y*math.cos(an)
        r=np.hypot(X/(size*.72),Y/size); rid=.5+.5*np.sin(np.hypot(X,Y*.8+size*.3)*2*np.pi/.0009); k=(1-ss(.6,1,r))*(np.abs(d@n)<.01)*(t.N[s]@n>.5)*(.45+.55*rid)*amt; t.R[s]+=k*(.55-t.R[s])
def wear_plastic(t,m,e=.5,sc=.45,thr=.82):
    m=np.asarray(m,f32); t.lay(m*t.edge*(.15+e*t.noise(60,4,20)),t.C*1.4+.04,.36,name='edge_polish'); t.lay(m*t.scratches(360,4,5,thr)*sc,t.C*1.3+.035,.6,add_h=-1.6e-5,name='scratches')
def wear_metal(t,m,e=.6,sc=.5,thr=.80):
    m=np.asarray(m,f32); t.lay(m*t.edge*(.25+e*t.noise(50,3,21)),t.C*1.3+.05,.24,1,name='edge_polish'); t.lay(m*t.scratches(340,5,5,thr)*sc,t.C*1.15+.03,.42,add_h=-1.6e-5,name='scratches')
def stickers_shadow(t): pass
def save_opacity(t,out,name,al,masks=False):
    S=t.S; m=t.mask; ij=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True); a=np.zeros((S,S),f32); a.reshape(-1)[t.idx]=al; Image.fromarray((np.clip(a[ij[0],ij[1]],0,1)*255+.5).astype(np.uint8)).save(f'{out}/T_{name}_Opacity.png',compress_level=3)
def img(w,h,bg=(0,0,0,0),ppm=12): return Art(w,h,ppm,bg)
def fit(a,x,y,q,size,fill,f=BOLD,w=99,anchor='lm'):
    W=font(f,int(size*a.k*1.35)).getlength(q)/a.k; a.text(x,y,q,size*min(1,w/max(W,.1)),fill,f,anchor)
def outline(a,x,y,t_,size,fill,f,ol,lw,anchor='mm',shadow=None,sh=(1,1)):
    fo=font(f,int(size*a.k*1.35)); 
    if shadow: a.d.text(((x+sh[0])*a.k,(y+sh[1])*a.k),t_,fill=shadow,font=fo,anchor=anchor,stroke_width=int(lw*a.k),stroke_fill=shadow)
    a.d.text((x*a.k,y*a.k),t_,fill=fill,font=fo,anchor=anchor,stroke_width=int(lw*a.k),stroke_fill=ol)
def grad(w,h,stops,ppm=12,horiz=False):
    """vertical gradient art; stops=[(0,'#..'),(1,'#..')]"""
    a=Art(w,h,ppm); n=a.im.width if horiz else a.im.height; p=np.linspace(0,1,n); c=np.stack([np.interp(p,[s[0] for s in stops],[int(s[1][i:i+2],16) for s in stops]) for i in(1,3,5)],-1)
    g=np.broadcast_to(c[None] if horiz else c[:,None],(a.im.height,a.im.width,3)).astype(np.uint8); a.im=Image.fromarray(np.ascontiguousarray(g)).convert('RGBA'); a.d=ImageDraw.Draw(a.im); return a
def barcode(a,x,y,w,h,seed=1):
    r=np.random.default_rng(seed); a.rect(x,y,w,h,'#f4f2ea'); q=x+w*.06
    while q<x+w*.92: b=w*.011*r.integers(1,4); a.rect(q,y+h*.08,b,h*.72,'#111'); q+=b+w*.011*r.integers(1,4)
    a.text(x+w/2,y+h*.90,''.join(str(v) for v in r.integers(0,9,11)),h*.13,'#111',MONO)
