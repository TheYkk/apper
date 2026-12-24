import bpy, numpy as np, math, random
import core
from core import *
WHITE='#eef0f0'
# ---------------------------------------------------------------- turf
def turfc(h):
    c=np.array(lin(h)); return 1.25*(c*.62+.38*c.mean()*np.array((1.08,1.05,.62)) if c[1]>c[0]*1.3 and c[1]>c[2]*1.3 else c)
def pitch(g,L,W,z=.06,c1='#3f8a3a',c2='#2f7330',line='#f4f6f2',stripes=10,box='rect',margin=.0,sur=None,centre=3.0,seed=0,wear=.5,lw=.09,mx=1.5):
    """One mesh: lines, stripes and wear are vertex colours on a neutral turf texture, so lines never z-fight."""
    from mathutils.geometry import delaunay_2d_cdt
    from mathutils import Vector
    m=1.0 if sur else .6; hl,hw=L/2,W/2; X,Y=hl+mx,hw+m; V=[];E=[]; polys=[]
    def loop(p): k=len(V); V.extend(p); E.extend((k+i,k+(i+1)%len(p)) for i in range(len(p)))
    def rect(x0,y0,x1,y1): loop([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    NC={0:48,1:28,2:14}[core.LOD]; NA={0:20,1:12,2:6}[core.LOD]
    rects=[]; rings=[]
    def ln(x0,y0,x1,y1): rects.append((x0,y0,x1,y1)); rect(x0,y0,x1,y1)
    w=lw; ln(-hl,-hw,hl,-hw+w); ln(-hl,hw-w,hl,hw); ln(-hl,-hw+w,-hl+w,hw-w); ln(hl-w,-hw+w,hl,hw-w); ln(-w/2,-hw+w,w/2,hw-w)
    bw,bd=(min(W*.27,6.6),min(L*.17,7.5))
    def circ(cx,cy,r,n): loop([(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)])
    circ(0,0,centre,NC); circ(0,0,centre-w,NC); rings.append((0,0,centre-w,centre,NC,None)); 
    dots=[(0,0,.16),(-hl+bd*.8,0,.11),(hl-bd*.8,0,.11)]
    for d in dots: circ(*d,8 if core.LOD else 12)
    arcs=[]
    for sx in (-1,1):
        if box=='rect':
            xa=sx*(hl-bd); f=lambda a,b,c,d: ln(min(a,c),b,max(a,c),d)
            f(xa,-bw,xa+sx*w,bw); f(xa+sx*w,-bw,sx*(hl-w),-bw+w); f(xa+sx*w,bw-w,sx*(hl-w),bw)
        else:
            R=min(bd+.5,W*.3); 
            for r in (R,R-w): 
                k=len(V); 
                for i in range(NA+1): a=-math.pi/2+math.pi*i/NA; V.append((sx*(hl-w)-sx*r*math.cos(a),r*math.sin(a)))
                E.extend((k+i,k+i+1) for i in range(NA))
            arcs.append((sx*(hl-w),R-w,R,sx))
    rect(-X,-Y,X,Y); 
    for i in range(1,stripes): x=-hl+L*i/stripes; k=len(V); V.extend([(x,-hw+w),(x,hw-w)]); E.append((k,k+1))
    step={0:1.0,1:2.5,2:99}[core.LOD]; rr=random.Random(seed)
    if step<50:
        for x in np.arange(-X+.5,X,step):
            for y in np.arange(-Y+.5,Y,step): V.append((x+rr.uniform(-.25,.25)*step,y+rr.uniform(-.25,.25)*step))
    ov,oe,of,*_=delaunay_2d_cdt([Vector(v) for v in V],E,[],0,1e-4)
    P=np.array([(v.x,v.y) for v in ov]); F=np.array([f for f in of]); C=P[F].mean(1); x,y=C.T; isl=np.zeros(len(F),bool)
    for a in rects: isl|=(x>a[0])&(x<a[2])&(y>a[1])&(y<a[3])
    def pr(cx,cy,n): dx,dy=x-cx,y-cy; r=np.hypot(dx,dy); st=2*np.pi/n; t=np.arctan2(dy,dx)%st-st/2; return r*np.cos(t)/math.cos(st/2)
    for cx,cy,a,b,n,_ in rings: q=pr(cx,cy,n); isl|=(q>a)&(q<b)
    for cx,cy,r in dots: isl|=pr(cx,cy,8 if core.LOD else 12)<r
    for cx,a,b,sx in arcs:
        dx=(cx-x)*sx; st=math.pi/NA; q=np.hypot(dx,y); t=(np.arctan2(y,dx)+math.pi/2)%st-st/2; q=q*np.cos(t)/math.cos(st/2); isl|=(q>a)&(q<b)&(dx>0)
    ins=(np.abs(x)<hl)&(np.abs(y)<hw); st=np.floor((x+hl)/L*stripes).astype(int)%2; cls=np.where(isl,2,np.where(~ins,3,st))
    cols=np.array([turfc(c1),turfc(c2),lin(line),turfc(sur or c1)]); key=F*4+cls[:,None]; u,inv=np.unique(key,return_inverse=True); inv=inv.reshape(-1,3); vi,k=u//4,u%4; p=P[vi]
    nr=np.random.default_rng(seed); ph=nr.random(8)*6.28; nz=sum(np.sin(p[:,0]*a+p[:,1]*b+q) for a,b,q in zip((.3,.7,-.5,1.1),(.5,-.4,.9,.8),ph))/4
    goalw=np.exp(-(((np.abs(p[:,0])-hl+1.6)/2.6)**2+(p[:,1]/2.4)**2))+.5*np.exp(-((p[:,0]/1.6)**2+(p[:,1]/1.6)**2))+.35*np.exp(-(p[:,1]/ (W*.22))**2)*np.exp(-((np.abs(p[:,0])-hl*.45)/(L*.16))**2)
    c=cols[k]*(1+.07*nz)[:,None]; t=(goalw*wear*(k!=2)*(k!=3))[:,None]; c=c*(1-t*.55)+np.array(lin('#7d8a55'))*t*.55; c=np.clip(c,0,1)
    ed_=np.minimum(X-np.abs(p[:,0]),Y-np.abs(p[:,1])); c=c*(1-.38*np.exp(-ed_/.45)*(k!=2))[:,None]; a=P[F]; e1,e2=a[:,1]-a[:,0],a[:,2]-a[:,0]; fl=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]<0; inv[fl]=inv[fl][:,[0,2,1]]
    g.cov.append((*g.aabb(-X,-Y,X,Y,z),False)); g.add('turf',np.column_stack([p,np.full(len(p),z)]),np.tile((0,0,1.),(len(p),1)),np.column_stack([p[:,0]/2,-p[:,1]/2]),inv,c); return X,Y
def slab(g,m,x0,y0,x1,y1,z=0,t=.5,kerb=False):
    g.box(m,((x0+x1)/2,(y0+y1)/2,z-t/2),(x1-x0,y1-y0,t),faces='xXyY'); r=g.aabb(x0,y0,x1,y1,z); g.tops.append((m,r)); g.cov.append((*r,False))
    if kerb and core.LOD<2:
        for a,b in [((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))]: g.bar('concrete',(*a,z+.03),(*b,z+.03),.16,.22,.02)
def goal(g,x,face,w=5.,h=2.1,d=1.2,z=.06,col='#f5f5f5'):
    """goal line at x, opening towards face (+1/-1) direction"""
    with g.push(x,0,z,rz=0 if face>0 else 180):
        P=paint(col); r=.055; n=14; g.cyl(P,(0,-w/2,0),(0,-w/2,h),r,n=n); g.cyl(P,(0,w/2,0),(0,w/2,h),r,n=n); g.cyl(P,(0,-w/2-r,h),(0,w/2+r,h),r,n=n); t=.35
        for s in (-1,1):
            y=s*w/2; g.tube(P,[(0,y,h),(-t,y,h),(-t-.12,y,h-.06),(-d,y,.12),(-d,y,.03)],.028,8,True); g.cyl(P,(0,y,.03),(-d,y,.03),.028,n=8)
            g.add('net',[(0,y,0),(-d,y,0),(-t,y,h),(0,y,h)],[(0,s,0)]*4,[(0,0),(d,0),(t,-h),(0,-h)],[(0,1,2),(0,2,3)])
        g.cyl(P,(-d,-w/2,.03),(-d,w/2,.03),.028,n=8); g.cyl(P,(-t,-w/2,h),(-t,w/2,h),.024,n=8)
        a,b=np.meshgrid(np.linspace(0,1,3 if core.LOD else 9),np.linspace(-w/2,w/2,3 if core.LOD else 13),indexing='ij'); sag=np.sin(a*np.pi)*(1-(2*b/w)**4)
        g.grid('net',np.stack([-t-(d-t)*a-.14*sag,b,h*(1-a)-.05*sag],-1),uv=np.stack([b,-h*(1-a)*1.05],-1)); g.quad('net',(-t,-w/2,h),(0,-w/2,h),(0,w/2,h),(-t,w/2,h))
def side(g,L,h,mesh='chainlink',post='galv',mid=3.0,z=0,low=3.,netm=None,gate=None,ads=None,adseed=0,rails=(0.05,),pr=.045,pad=None,ends=True,stay=True,last=True):
    """fence run along +x from 0..L at y=0, pitch side is +y. chain link to `low`, netting above."""
    n=max(1,round(L/mid)); s=L/n; low=min(low,h)
    gi=None if gate is None else int(gate*n)
    for i in range(n+1):
        if (i in (0,n) and not ends) or (i==n and not last): continue
        g.cyl(post,(i*s,0,z-.1),(i*s,0,z+h),pr,n=10)
        if core.LOD==0:
            g.box('concrete',(i*s,0,z+.04),(.32,.32,.1),.015); g.ball(post,(i*s,0,z+h),pr*1.15,8)
            if stay and i in (1,n-1) : g.cyl(post,(i*s+(-s if i==1 else s)*.98,0,z+h-.2),(i*s,0,z+.3),.022,n=6)
    lv=[l for l in (*rails,low,h) if l<=h]
    if core.LOD<2:
        for l in sorted(set(lv)):
            if gi is not None and l<2.2: g.cyl(post,(0,0,z+l),(gi*s,0,z+l),.024,n=8); g.cyl(post,((gi+1)*s,0,z+l),(L,0,z+l),.024,n=8)
            else: g.cyl(post,(0,0,z+l),(L,0,z+l),.024,n=8)
    def pan(m,x0,x1,z0,z1): t=MATS[m]['tile']; g.quad(m,(x0,.05,z+z0),(x1,.05,z+z0),(x1,.05,z+z1),(x0,.05,z+z1),[(x0/t,-z0/t),(x1/t,-z0/t),(x1/t,-z1/t),(x0/t,-z1/t)])
    if gi is None: pan(mesh,0,L,.02,low)
    else:
        a,b=gi*s,(gi+1)*s; w=min(1.3,s*.8); c=(a+b)/2
        if gi>0: pan(mesh,0,a,.02,low)
        pan(mesh,b,L,.02,low); pan(mesh,a,b,2.2,low); pan(mesh,a,c-w/2,.02,2.2); pan(mesh,c+w/2,b,.02,2.2)
        for x in (c-w/2,c+w/2): g.cyl(post,(x,0,z),(x,0,z+2.2),.03,n=8)
        g.cyl(post,(a,0,z+2.2),(b,0,z+2.2),.026,n=8)
        with g.push(c-w/2,0,z,rz=-62):  # open leaf
            for p,q in [((.03,0,.08),(w,0,.08)),((.03,0,2.12),(w,0,2.12)),((.03,0,1.1),(w,0,1.1)),((.03,0,.08),(.03,0,2.12)),((w,0,.08),(w,0,2.12))]: g.cyl(post,p,q,.02,n=8)
            g.quad(mesh,(.03,0,.08),(w,0,.08),(w,0,2.12),(.03,0,2.12)); g.box(paint('#202225'),(w-.08,0,1.05),(.12,.06,.18),.01)
    if h>low: pan(netm or mesh,0,L,low,h)
    if ads is not None:
        k=0
        for i in range(0,n-1,2):
            if gi is not None and i<=gi<=i+1: continue
            sign(g,(i*s+.08,.09,z+.12),(1,0,0),2*s-.16,ads[(k+adseed)%len(ads)],h=.85,back=True); k+=1
def fence(g,X,Y,h=6,gates=((0,.5),),**kw):
    """closed rectangle, half sizes X,Y. gates: (side index, position 0..1); sides 0:-y 1:+x 2:+y 3:-x"""
    gd=dict(gates)
    for i,(x,y,r,L) in enumerate([(-X,-Y,0,2*X),(X,-Y,90,2*Y),(X,Y,180,2*X),(-X,Y,270,2*Y)]):
        k=dict(kw); k['adseed']=i*3
        if kw.get('ads') is not None and isinstance(kw['ads'],dict): k['ads']=kw['ads'].get(i)
        with g.push(x,y,0,rz=r): side(g,L,h,gate=gd.get(i),last=False,**k)
def roofnet(g,X,Y,z,sag=.35,m='netgreen',cab='paint_3a4046',nx=None):
    paint('#3a4046'); nx=nx or max(2,round(2*X/6)); ny=2; k={0:4,1:2,2:1}[core.LOD]
    a,b=np.meshgrid(np.linspace(-X,X,nx*k+1),np.linspace(-Y,Y,ny*k*2+1),indexing='ij'); f=np.abs(np.sin((a+X)/(2*X)*nx*np.pi)); e=np.cos(b/Y*np.pi/2)
    Z=z-sag*(.35*f+.8*e**.8)*np.where(np.abs(b)>=Y-1e-6,0,1); t=MATS[m]['tile']; g.grid(m,np.stack([a,b,Z],-1),uv=np.stack([a/t,b/t],-1))
    if core.LOD<2:
        yy=np.linspace(-Y,Y,9)
        for i in range(nx+1): x=-X+2*X*i/nx; g.tube(cab,[(x,y,z-sag*.8*max(0,math.cos(y/Y*math.pi/2))**.8) for y in yy],.012,5)
def sign(g,p,d,w,i,h=None,back=False,depth=.05):
    """sign i from the atlas. p=bottom-left seen from front, d=horizontal direction; faces d x z"""
    h=h or w/8; p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d); nrmv=np.cross(d,(0,0,1)); 
    u0,v0=(i%2)*.5,(i//2)/16; e=.001; U=[(u0+e,v0+1/16-e),(u0+.5-e,v0+1/16-e),(u0+.5-e,v0+e),(u0+e,v0+e)]; up=np.array((0,0,h)); q=p+nrmv*0
    if back: # face points to +normal of the fence (pitch side)
        q=p+d*w; d2=-d; g.quad('signs',q,q+d2*w,q+d2*w+up,q+up,U)
        if core.LOD<2: g.quad(paint('#5b6166'),p-(-nrmv)*-.0+nrmv*.002,p+d*w+nrmv*.002,p+d*w+up+nrmv*.002,p+up+nrmv*.002)
    else:
        o=nrmv*(depth+.03); g.quad('signs',p+o,p+d*w+o,p+d*w+up+o,p+up+o,U)
        if core.LOD<2:
            c=p+d*w/2+up/2+o*.48; ang=math.degrees(math.atan2(d[1],d[0]))
            with g.push(*c,rz=ang): g.box(paint('#2a2d30'),(0,0,0),(w+.06,depth*.9,h+.06),.008)
def picture(g,m,p,d,w,h,uv=(0,0,1,1)):
    p=np.array(p,float); d=np.array(d,float); up=np.array((0,0,h)); a,b,c,e=uv; g.quad(m,p,p+d*w,p+d*w+up,p+up,[(a,e),(c,e),(c,b),(a,b)])
def lamp(g,x,y,z,aimx,aimy,w=.62,tilt=48):
    """LED floodlight fixture aimed to a point on the ground"""
    a=math.degrees(math.atan2(aimy-y,aimx-x)); tl=math.degrees(math.atan2(z,math.hypot(aimx-x,aimy-y)))
    with g.push(x,y,z,rz=a):
        if core.LOD<2:
            for s in (-1,1): g.box('galv',(0,s*(w/2+.03),.02),(.05,.012,.3))
            g.box('galv',(0,0,-.13),(.06,w+.08,.02))
        with g.push(0,0,.06,ry=tl):
            B=paint('#26292d'); g.box(B,(0,0,0),(.09,w,.42),.015)
            if core.LOD==0:
                for i in range(9): g.box(B,(-.08,-w/2+.06+i*(w-.12)/8,0),(.08,.014,.36))
            g.box('lamp',(.049,0,0),(.012,w-.07,.35),faces='X'); g.light((.1,0,0),(1,0,0))
def mast(g,x,y,h,aim,n=2,z=0,m='galv',spread=.8,r=.11,two=False,w=.62):
    g.cyl(m,(x,y,z),(x,y,z+h),r,r*.55,n=14)
    if core.LOD==0:
        g.box('concrete',(x,y,z+.1),(.7,.7,.3),.03); g.box(m,(x,y,z+.27),(.42,.42,.03))
        for a in (-.15,.15):
            for b in (-.15,.15): g.cyl(m,(x+a,y+b,z+.25),(x+a,y+b,z+.36),.018,n=6)
        g.box(m,(x+r*.9,y,z+1.1),(.03,.12,.34),.005)
    d=np.array([aim[0]-x,aim[1]-y],float); d/=np.linalg.norm(d); q=np.array([-d[1],d[0]]); rows=(0,.62) if two else (0,)
    for dz in rows:
        hw=spread*(n-1)/2+.3; a=np.array([x,y])-q*hw; b=np.array([x,y])+q*hw; zz=z+h-.12-dz; g.bar(m,(*a,zz),(*b,zz),.07,.07)
        for i in range(n): o=q*spread*(i-(n-1)/2); lamp(g,x+o[0]+d[0]*.16,y+o[1]+d[1]*.16,zz+.2,aim[0]+o[0]*4,aim[1]+o[1]*4,w)
# ---------------------------------------------------------------- buildings
def facade(g,m,p,d,W,H,op,z=0,frame='#e9ecec',rev=.18,sill=True):
    """wall from p along d (outside is to the right-hand side: d x z). op: (x,z,w,h,kind) kind in win,door,shop,roll,open"""
    p=np.array(p,float); d=np.array(d,float); ang=math.degrees(math.atan2(d[1],d[0])); t=MATS[m]['tile']
    with g.push(p[0],p[1],z,rz=ang):   # local: x along wall, outside = -y
        if core.LOD==2: op=[o for o in op if o[2]*o[3]>1.5]
        xs=sorted({0,W,*[round(o[0],4) for o in op],*[round(o[0]+o[2],4) for o in op]}); zs=sorted({0,H,*[round(o[1],4) for o in op],*[round(o[1]+o[3],4) for o in op]}); O=p[0]*abs(d[0])+p[1]*abs(d[1])
        for a,b in zip(zs,zs[1:]):
            run=None
            for i in range(len(xs)):
                solid=i<len(xs)-1 and not any(o[0]-1e-3<(xs[i]+xs[i+1])/2<o[0]+o[2] and o[1]<(a+b)/2<o[1]+o[3] for o in op)
                if solid and run is None: run=xs[i]
                if not solid and run is not None:
                    x0,x1=run,xs[i]; run=None; g.quad(m,(x0,0,a),(x1,0,a),(x1,0,b),(x0,0,b),[((x0+O)/t,-a/t),((x1+O)/t,-a/t),((x1+O)/t,-b/t),((x0+O)/t,-b/t)])
        F=paint(frame)
        for x,zz,w,h,k in op:
            r=rev if k!='roll' else .1; x1,z1=x+w,zz+h
            g.quad(m,(x,0,zz),(x,r,zz),(x,r,z1),(x,0,z1)); g.quad(m,(x1,r,zz),(x1,0,zz),(x1,0,z1),(x1,r,z1)); g.quad(m,(x,r,z1),(x1,r,z1),(x1,0,z1),(x,0,z1)); g.quad(m,(x,0,zz),(x1,0,zz),(x1,r,zz),(x,r,zz))
            if k=='open': continue
            if k=='roll': g.quad(tint('corrugated','#c9ced1'),(x,r,zz),(x1,r,zz),(x1,r,z1),(x,r,z1),[(0,0),(0,w),(-h*2,w),(-h*2,0)]); g.box(F,((x+x1)/2,r-.1,z1-.12),(w,.2,.24),.01); continue
            if k=='door': g.box(paint('#4a5258'),((x+x1)/2,r+.02,zz+h/2),(w-.1,.05,h-.05),.008); g.box('glass',((x+x1)/2,r-.01,zz+h*.68),(w*.5,.02,h*.36)); g.cyl('galv',(x1-.2,r-.07,zz+.95),(x1-.2,r-.07,zz+1.2),.014,n=6)
            else: g.quad('glass',(x,r,zz),(x1,r,zz),(x1,r,z1),(x,r,z1))
            if core.LOD<2:
                f=.06
                for a,b in [((x,r-.03,zz+f/2),(x1,r-.03,zz+f/2)),((x,r-.03,z1-f/2),(x1,r-.03,z1-f/2)),((x+f/2,r-.03,zz),(x+f/2,r-.03,z1)),((x1-f/2,r-.03,zz),(x1-f/2,r-.03,z1))]: g.bar(F,a,b,f,f)
                if k!='door':
                    nm=max(1,round(w/(1.5 if k=='shop' else .8)))
                    for i in range(1,nm): g.bar(F,(x+w*i/nm,r-.03,zz),(x+w*i/nm,r-.03,z1),.045,.05)
                    if k=='win' and h>1.1: g.bar(F,(x,r-.03,z1-h*.28),(x1,r-.03,z1-h*.28),.045,.05)
                if k=='win' and sill: g.box('concrete',((x+x1)/2,-.04,zz-.022),(w+.16,.24,.06),.01)
def house(g,m,x0,y0,x1,y1,H,ops,z=0,roof='flat',parapet=.5,cap='concrete',**kw):
    """ops: list for sides (-y,+x,+y,-x)"""
    cs=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; g.cov.append((*g.aabb(x0,y0,x1,y1,z),True)) if not any(o and any(q[4]=='open' for q in o) for o in ops) else None
    for i in range(4):
        a,b=np.array(cs[i],float),np.array(cs[(i+1)%4],float); L=np.linalg.norm(b-a); facade(g,m,a,(b-a)/L,L,H,ops[i] or [],z,**kw)
    g.collide(((x0+x1)/2,(y0+y1)/2,z+H/2),(x1-x0,y1-y0,H))
    if roof=='flat':
        t=.22; g.tops.append(('concrete',g.aabb(x0+t,y0+t,x1-t,y1-t,z+H)))
        for a,b,c,d in [(x0,y0,x1,y0+t),(x0,y1-t,x1,y1),(x0,y0+t,x0+t,y1-t),(x1-t,y0+t,x1,y1-t)]: g.box(m,((a+c)/2,(b+d)/2,z+H+parapet/2),(c-a,d-b,parapet),faces='xXyY'); g.box(cap,((a+c)/2,(b+d)/2,z+H+parapet+.03),(c-a+.1,d-b+.1,.07),.012)
def gable(g,x0,y0,x1,y1,z,rise,m='rooftile',wall=None,over=.5,th=.12):
    """ridge along x"""
    ym=(y0+y1)/2; hs=(y1-y0)/2; sl=rise/hs; e=over; t=MATS[m]['tile']; L=math.hypot(hs+e,(hs+e)*sl)
    for s in (-1,1):
        a=(x0-e,ym+s*(hs+e),z-e*sl); b=(x1+e,ym+s*(hs+e),z-e*sl); c=(x1+e,ym,z+rise); d=(x0-e,ym,z+rise); U=[(0,0),((x1-x0+2*e)/t,0),((x1-x0+2*e)/t,-L/t),(0,-L/t)]; up=np.array((0,0,th))
        if s<0: g.quad(m,*[np.array(q)+up for q in (a,b,c,d)],U)
        else: g.quad(m,*[np.array(q)+up for q in (b,a,d,c)],U)
        und=paint('#6b5038')
        if s<0: g.quad(und,b,a,d,c)
        else: g.quad(und,a,b,c,d)
        W='wood'; g.bar(W,(x0-e,a[1],a[2]+th/2),(x1+e,a[1],a[2]+th/2),.04,.2,.005)
        for x in (x0-e,x1+e): g.bar(W,(x,a[1],a[2]+th/2),(x,ym,z+rise+th/2),.04,.2,.005)
        if core.LOD<2: 
            G=paint('#8b9196'); g.cyl(G,(x0-e,a[1]+s*.08,a[2]+.02),(x1+e,a[1]+s*.08,a[2]+.02),.06,n=8); g.cyl(G,(x1-.1,a[1]+s*.08,a[2]),(x1-.1,ym+s*(hs+.06),a[2]-.4),.04,n=8); g.cyl(G,(x1-.1,ym+s*(hs+.06),a[2]-.4),(x1-.1,ym+s*(hs+.06),.1),.04,n=8)
    g.cyl(m,(x0-e,ym,z+rise+th),(x1+e,ym,z+rise+th),.11,n=10)
    if wall:
        t=MATS[wall]['tile']
        for x,s in ((x0,-1),(x1,1)):
            P=[(x,y0,z),(x,y1,z),(x,ym,z+rise)]; P=P if s>0 else [P[1],P[0],P[2]]; g.add(wall,P,[(s,0,0)]*3,[(q[1]*s/t,-q[2]/t) for q in P],[(0,1,2)])
def ac(g,x,y,z,rz=0):
    with g.push(x,y,z,rz=rz):
        W=paint('#e4e6e4'); g.box(W,(0,0,.36),(.85,.34,.62),.02)
        if core.LOD==0: g.cyl(paint('#33383c'),(-.12,-.175,.36),(-.12,-.18,.36),.24,n=20); [g.cyl(W,(-.12,-.185,.36),(-.12+.24*math.cos(a),-.185,.36+.24*math.sin(a)),.008,n=5) for a in np.arange(0,6.28,.785)]
        for s in (-1,1): g.box('galv',(s*.3,0,.025),(.05,.36,.05))
def solar(g,x,y,z,rz=0):
    """rooftop solar water heater, a staple of Turkish roofs"""
    with g.push(x,y,z,rz=rz):
        for s in (-.55,.55):
            with g.push(s,0,.35,rx=38): g.box(paint('#9aa0a4'),(0,0,0),(1.0,1.9,.08),.01); g.box('glass',(0,0,.045),(.92,1.82,.01),faces='Z')
        g.cyl(paint('#dfe3e6'),(-.85,1.0,1.55),(.85,1.0,1.55),.29,n=20)
        for s in (-.8,.8):
            for a,b in [((s,1.0,0),(s,1.0,1.4)),((s,-.75,0),(s,1.0,1.3)),((s,-.75,0),(s,1.0,0))]: g.bar('galv',a,b,.04)
def tank(g,x,y,z,r=.6,h=1.4,c='#2b6cb0'):
    g.cyl(paint(c),(x,y,z+.15),(x,y,z+.15+h),r,n=24); g.cyl(paint(c),(x,y,z+.15+h),(x,y,z+.3+h),r,r*.35,n=24); g.cyl(paint('#1b1d20'),(x,y,z+.3+h),(x,y,z+.36+h),r*.36,n=16)
    if core.LOD==0: [g.cyl(paint(c),(x,y,z+.15+h*k),(x,y,z+.19+h*k),r*1.025,n=24) for k in (.25,.5,.75)]
    g.box('galv',(x,y,z+.075),(r*2,r*2,.15))
def bench(g,x,y,z,L=2.4,rz=0,m='wood'):
    with g.push(x,y,z,rz=rz):
        n=1 if core.LOD else 3
        for i in range(n): g.box(m,(0,(i-(n-1)/2)*.13,.45),(L,.115 if n>1 else .38,.04),.006)
        for s in (-1,1): g.bar('galv',(s*L*.38,-.17,0),(s*L*.38,-.17,.43),.04); g.bar('galv',(s*L*.38,.17,0),(s*L*.38,.17,.43),.04); g.bar('galv',(s*L*.38,-.19,.42),(s*L*.38,.19,.42),.04)
def dugout(g,x,y,z,L=5,rz=0,c='#c1272d'):
    """team shelter, opens to -y"""
    with g.push(x,y,z,rz=rz):
        pr=[(-.55,2.15),(-.1,2.2),(.35,2.05),(.62,1.7),(.7,1.2),(.7,.1)]; k=max(2,round(L/1.25))
        for i in range(k+1): X=-L/2+L*i/k; g.tube(paint(c),[(X,a,b) for a,b in pr],.03,8,True); g.bar(paint(c),(X,.7,.04),(X,-.45,.04),.05)
        g.grid('glassclear',[[(X,a+.0,b+.03) for a,b in pr] for X in (-L/2,L/2)],flip=True)
        for a,b in (pr[0],pr[-1],pr[3]): g.cyl(paint(c),(-L/2,a,b),(L/2,a,b),.022,n=8)
        n=int(L/.55)
        for i in range(n): seat(g,-L/2+.3+i*(L-.6)/(n-1),.28,.42,c,180)
        g.box('galv',(0,.28,.38),(L-.2,.06,.06))
def seat(g,x,y,z,c,rz=0):
    """stadium seat; back towards -y when rz=0 (faces +y)"""
    P=paint(c)
    with g.push(x,y,z,rz=rz):
        if core.LOD==0: g.box(P,(0,.02,.0),(.43,.40,.05),.0); g.box(P,(0,-.2,.19),(.43,.045,.36),.0); g.box(P,(0,.2,-.02),(.43,.03,.05),faces='xXyY')
        else: g.box(P,(0,0,0),(.43,.4,.04),faces='YZ'); g.box(P,(0,-.2,.18),(.43,.04,.36),faces='yYZ')
def stairs(g,m,x,y,z,W,H,run=.28,rise=.17,rz=0,rail=True,under=True):
    """climbs along +y from (x,y,z)"""
    n=max(1,round(H/rise)); r=H/n
    with g.push(x,y,z,rz=rz):
        for i in range(n):
            if core.LOD==2 and i%3: continue
            k=3 if core.LOD==2 else 1; hh=min(H,r*(i+k)); b=0 if under else max(0,hh-.28); g.box(m,(0,(i+k/2)*run,(b+hh)/2),(W,run*k,hh-b))
        if rail and core.LOD<2:
            for s in (-1,1):
                X=s*(W/2-.05); g.cyl('galv',(X,0,.95),(X,n*run,H+.95),.024,n=8); g.cyl('galv',(X,0,.5),(X,n*run,H+.5),.014,n=6)
                for i in range(0,n+1,4): g.cyl('galv',(X,i*run,i*r),(X,i*run,i*r+.95),.02,n=6)
    return n*run
def railing(g,p,q,h=1.05,m='galv',mid=1.5):
    p,q=np.array(p,float),np.array(q,float); L=np.linalg.norm(q-p); n=max(1,round(L/mid)); up=np.array((0,0,1.))
    for k in (h,h*.66,h*.33) if core.LOD==0 else (h,): g.cyl(m,p+up*k,q+up*k,.022 if k==h else .012,n=8)
    if core.LOD<2: [g.cyl(m,p+(q-p)*i/n,p+(q-p)*i/n+up*h,.022,n=8) for i in range(n+1)]
def table(g,x,y,z,c='#f3f3f3',rz=0,par=None):
    if core.LOD==2 and not par: return
    with g.push(x,y,z,rz=rz):
        P=paint(c); g.box(P,(0,0,.73),(.85,.85,.04),.012); g.cyl(P,(0,0,.03),(0,0,.72),.035,n=8); g.cyl(P,(0,0,0),(0,0,.04),.28,.2,n=16)
        for a in range(4):
            with g.push(rz=a*90+7):
                with g.push(0,-.72,0):
                    g.box(P,(0,0,.44),(.44,.42,.035),.01); g.box(P,(0,-.2,.68),(.42,.03,.36),.01)
                    if core.LOD==0:
                        for i in (-.18,.18): g.bar(P,(i,.17,0),(i*.95,.15,.43),.03); g.bar(P,(i,-.2,0),(i*.95,-.19,.6),.03); g.bar(P,(i*1.15,-.18,.64),(i*1.15,.15,.62),.035); g.bar(P,(i*1.15,.13,.44),(i*1.15,.13,.62),.03)
        if par: parasol(g,0,0,0,par)
def parasol(g,x,y,z,c,r=1.45,h=2.5,c2='#f7f4ea'):
    g.cyl(paint('#d9dcdd'),(x,y,z),(x,y,z+h+.1),.025,n=8); 
    for i in range(8):
        a,b=i*math.pi/4,(i+1)*math.pi/4; m=tint('membrane',[c,c2][i%2],ds=True); A=np.array((x+r*math.cos(a),y+r*math.sin(a),z+h-.5)); B=np.array((x+r*math.cos(b),y+r*math.sin(b),z+h-.5)); T=np.array((x,y,z+h)); n=np.cross(A-T,B-T); D=np.array((0,0,-.16))
        g.add(m,[T,A,B],[n]*3,[(0,0),(r/2,0),(r/2,r/2)],[(0,1,2)]); g.add(m,[A,B,B+D,A+D],[(math.cos(a+.39),math.sin(a+.39),.2)]*4,[(0,0),(.3,0),(.3,.1),(0,.1)],[(0,2,1),(0,3,2)])
def bin_(g,x,y,z,c='#1f6b3a'): g.cyl(paint(c),(x,y,z+.1),(x,y,z+.85),.2,.24,n=14); g.cyl('galv',(x,y,z),(x,y,z+.1),.03,n=6)
def flagpole(g,x,y,z,h=9,rz=0):
    g.cyl('galv',(x,y,z),(x,y,z+h),.06,.035,n=12); g.ball(paint('#d4a72c'),(x,y,z+h+.06),.09,12); g.box('concrete',(x,y,z+.12),(.9,.9,.24),.03)
    W,H=2.7,1.8; a,b=np.meshgrid(np.linspace(0,1,2 if core.LOD==2 else 19),np.linspace(0,1,2 if core.LOD==2 else 7),indexing='ij'); w=.18*np.sin(a*9+b*1.2)*a
    with g.push(x,y,z,rz=rz): g.grid('flag',np.stack([.05+a*W*.97,w,h-.15-H+b*H-.18*a*a],-1),uv=np.stack([a,1-b],-1))
# ---------------------------------------------------------------- plants
def tree(g,x,y,z=0,h=7,r=2.4,seed=1):
    rr=np.random.default_rng(seed); c=np.array((x,y,z+h-r*.95)); th=h-r*1.6; g.tube('bark',[(x,y,z-.2),(x+.05,y,z+th*.6),(x+.1,y+.06,z+h-r)],[.17+h*.012,.13+h*.006,.07],10)
    if core.LOD<2:
        for i in range(6): a=i*1.05+rr.random(); g.cyl('bark',(x+.04,y,z+th*(.8+.08*i)),tuple(c+np.array((math.cos(a),math.sin(a),.15*i-.2))*r*.62),.055,.02,n=6)
    n=[460,120,20][core.LOD]; S=[.95,1.6,2.9][core.LOD]*r/2.4; P=[];N=[];U=[];I=[]
    for i in range(n):
        d=rr.standard_normal(3); d/=np.linalg.norm(d); q=c+d*np.array((1,1,.82))*r*(rr.random()**.35)*(.82+.18*math.sin(3*math.atan2(d[1],d[0])+seed)); w_=d+rr.standard_normal(3)*.45; w_/=np.linalg.norm(w_); a=np.cross(w_,rr.standard_normal(3)); a/=np.linalg.norm(a); b=np.cross(w_,a); s=S*rr.uniform(.7,1.15)/2; k=len(P)
        P+=[q-a*s-b*s,q+a*s-b*s,q+a*s+b*s,q-a*s+b*s]; nn=d+np.array((0,0,.35)); N+=[nn]*4; U+=[(0,1),(1,1),(1,0),(0,0)]; I+=[(k,k+1,k+2),(k,k+2,k+3)]
    g.add('leaf',P,N,U,I)
def spruce(g,x,y,z=0,h=11,seed=1):
    rr=np.random.default_rng(seed); g.cyl('bark',(x,y,z-.5),(x,y,z+h*.97),.02*h,.02,n=8); R=h*.21; P=[];N=[];U=[];I=[]; tiers=[20,11,6][core.LOD]
    for t in range(tiers):
        f=t/tiers; zz=z+h*(.1+.86*f); L=R*(1-f)**.85+.35; n=[9,6,4][core.LOD]; w=L*[.85,1.25,1.9][core.LOD]
        for i in range(n):
            a=6.283*(i+rr.random()*.5)/n+t*1.3; d=np.array((math.cos(a),math.sin(a),0)); s=np.array((-d[1],d[0],0)); dr=-.32-.25*(1-f); b=np.array((x,y,zz)); e=b+d*L*1.05+np.array((0,0,dr*L)); k=len(P); tw=rr.uniform(-.12,.12)*w; up=np.array((0,0,tw))
            P+=[b-s*w/2-up,b+s*w/2+up,e+s*w/2+up,e-s*w/2-up]; nn=d*.7+np.array((0,0,.75)); N+=[nn]*4; U+=[(0,1),(1,1),(1,0),(0,0)]; I+=[(k,k+2,k+1),(k,k+3,k+2)]
    g.add('spruce',P,N,U,I); g.cyl('spruce',(x,y,z+h*.9),(x,y,z+h),.12,.01,n=5)
def palm(g,x,y,z=0,h=7,seed=1):
    rr=np.random.default_rng(seed); a=rr.random()*6.28; ln_=h*.1; pa=[(x+ln_*math.cos(a)*t*t,y+ln_*math.sin(a)*t*t,z-.2+(h+.2)*t) for t in np.linspace(0,1,[18,7,3][core.LOD])]; rad=[.2-.07*i/len(pa)+(.02*(i%2) if core.LOD==0 else 0)+(.1 if i==0 else 0) for i in range(len(pa))]; g.tube('bark',pa,rad,12,True); top=np.array(pa[-1]); n=[26,16,9][core.LOD]; k=[7,4,2][core.LOD]
    for i in range(n):
        a=6.283*i/n*2.618; el=rr.uniform(-.25,1.15); L=rr.uniform(2.4,3.1)*h/7; w=.42*h/7; d=np.array((math.cos(a),math.sin(a),0)); s=np.array((-d[1],d[0],0)); q=top.copy(); G=[]; e=el
        for j in range(k+1):
            G.append([q-s*w+np.array((0,0,-.16)),q,q+s*w+np.array((0,0,-.16))]); q=q+(d*math.cos(e)+np.array((0,0,math.sin(e))))*L/k; e-=1.75/k
        u=np.stack(np.meshgrid(np.linspace(1,0,k+1),[0,.5,1],indexing='ij')[::-1],-1); g.grid('palm',G,uv=u)
def hedge(g,x0,y0,x1,y1,z,h=.9,w=.8,m='tea'):
    L=math.hypot(x1-x0,y1-y0); k=max(2,int(L/[.35,1.2,4][core.LOD])); d=np.array((x1-x0,y1-y0))/L; q=np.array((-d[1],d[0])); pr=[(-.5,-.35),(-.55,.45),(-.42,.85),(0,1),(.42,.85),(.55,.45),(.5,-.35)]; rr=np.random.default_rng(int(abs(x0*7+y0*13))); G=[]
    for i in range(k+1):
        p=np.array((x0,y0))+d*L*i/k; e=.04 if i in (0,k) else 1; G.append([(*(p+q*a*w*(1+rr.uniform(-.12,.12))*e),z+b*h*(1+rr.uniform(-.1,.1))*(.5 if e<1 else 1)) for a,b in pr])
    g.grid(m,G)
def container(g,x,y,z,rz=0,c='#1d6fa5',L=6.06,W=2.44,H=2.59,open_=None,kiosk=None):
    """shipping / site container, long side along x. open_ = service window facing -y; kiosk = sign id"""
    with g.push(x,y,z,rz=rz):
        m=tint('corrugated',c); f=paint(c); op=[]
        if open_: op=[(open_[0],1.0,open_[1],1.15,'win')]+([(open_[2],.05,.9,2.1,'door')] if len(open_)>2 else [])
        facade(g,m,(-L/2,-W/2),(1,0),L,H,op,rev=.08,sill=False); facade(g,m,(L/2,-W/2),(0,1),W,H,[],0); facade(g,m,(L/2,W/2),(-1,0),L,H,[]); facade(g,m,(-L/2,W/2),(0,-1),W,H,[])
        g.box(m,(0,0,H),(L,W,.03)); s=.12
        for a in (-1,1):
            for b in (-1,1): g.box(f,(a*(L/2-s/2+.02),b*(W/2-s/2+.02),H/2),(s,s,H),.012)
        for b in (-1,1):
            for zz in (.08,H-.05): g.box(f,(0,b*(W/2-.03),zz),(L,.088,.15),.012)
        for a in (-1,1):
            for zz in (.08,H-.05): g.box(f,(a*(L/2-.03),0,zz),(.088,W,.15),.012)
        g.collide((0,0,H/2),(L,W,H))
        if kiosk is not None: sign(g,(-L/2+.6,-W/2-.03,H+.05),(1,0,0),L-1.2,kiosk,h=(L-1.2)/7)
        if open_ and core.LOD<2: g.box('wood',(-L/2+open_[0]+open_[1]/2,-W/2-.2,.98),(open_[1]+.2,.42,.05),.01)
def awning(g,x,y,z,W,D,c='#c1272d',c2='#f7f4ea',n=10,drop=.55):
    """striped awning sloping towards -y"""
    for i in range(n):
        a,b=x+W*i/n,x+W*(i+1)/n; m=tint('membrane',[c,c2][i%2],ds=True); g.quad(m,(a,y-D,z-drop),(b,y-D,z-drop),(b,y,z),(a,y,z)); g.quad(m,(a,y-D,z-drop-.2),(b,y-D,z-drop-.2),(b,y-D,z-drop),(a,y-D,z-drop))
    for X in (x+.05,x+W-.05): g.bar('galv',(X,y,z-drop),(X,y-D,z-drop-.02),.03); 
def ballp(g,x,y,z=.06): 
    if core.LOD==0: g.ball(paint('#f7f7f7'),(x,y,z+.11),.11,16)
def parking(g,x0,y0,n,z=.02,w=2.5,d=5,flip=1):
    for i in range(n+1): g.box(paint('#e9e9e4'),(x0+i*w,y0+flip*d/2,z),(.1,d,.012),faces='Z')
    if core.LOD<2: [g.box('concrete',(x0+(i+.5)*w,y0+flip*(d-.7),z+.05),(1.6,.18,.11),.02) for i in range(n)]
def car(g,x,y,z=0,rz=0,c='#b8bec4'):
    """simple hatchback for scale"""
    g.oil.append((x,y,z,rz))
    with g.push(x,y,z,rz=rz):
        k=[17,9,5][core.LOD]; Xs=np.array([-2.0,-1.97,-1.75,-1.2,-.55,.25,.75,1.35,1.9,2.02]); 
        # body section: lower shell loft, cabin loft
        def loft(m,secs):
            G=[]
            for X,w,z0,z1,r in secs:
                a=np.linspace(0,2*np.pi,25 if core.LOD==0 else 13); q=4.5; cx=np.sign(np.cos(a))*np.abs(np.cos(a))**(2/q); sy=np.sign(np.sin(a))*np.abs(np.sin(a))**(2/q); G.append(np.stack([np.full_like(a,X),cx*w/2,(z0+z1)/2+sy*(z1-z0)/2],1))
            g.grid(m,np.array(G),flip=True); 
            for G_,s in ((G[0],1),(G[-1],-1)): c0=G_.mean(0); g.add(m,[c0,*G_],[(-s,0,0)]*(len(G_)+1),[(0,0)]*(len(G_)+1),[(0,i+1,i+2) if s<0 else (0,i+2,i+1) for i in range(len(G_)-1)])
        P=paint(c); loft(P,[(-2.02,1.45,.42,.72,0),(-1.96,1.66,.3,.86,0),(-1.7,1.74,.24,.95,0),(-.9,1.77,.22,.97,0),(.6,1.77,.22,.96,0),(1.2,1.75,.22,.9,0),(1.75,1.7,.25,.8,0),(1.97,1.56,.3,.7,0),(2.03,1.4,.38,.6,0)])
        loft('glass',[(-1.85,1.35,.85,.93,0),(-1.45,1.44,.85,1.34,0),(-1.05,1.42,.85,1.45,0),(-.2,1.42,.85,1.47,0),(.25,1.4,.85,1.4,0),(1.05,1.38,.85,.93,0)])
        g.grid(P,[[(X,Y,Z+.025-.05*(Y/.62)**2) for Y in np.linspace(-.62,.62,5)] for X,Z in ((-1.42,1.34),(-1.05,1.455),(-.2,1.475),(.2,1.41))])
        for X in (-1.28,1.28):
            for s in (-1,1): g.cyl(paint('#17181a'),(X,s*.68,.31),(X,s*.9,.31),.31,n=20); g.cyl(paint('#a9afb3'),(X,s*.9,.31),(X,s*.91,.31),.2,n=12)
        for s in (-1,1): g.box('lamp' if 0 else paint('#f3f5f0'),(1.9,s*.6,.66),(.16,.3,.1),.02); g.box(paint('#9b1c1c'),(-1.93,s*.66,.76),(.12,.22,.16),.02); g.box(P,(.55,s*.95,.98),(.16,.16,.12),.02)
