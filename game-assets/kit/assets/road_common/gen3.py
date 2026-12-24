"""small additions to street_set2/gen2.py: noise, grass, leaves, broken slabs, axis lathes, chains, raised text"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_set2'))
from gen2 import *
sys.path.insert(0,os.path.expanduser("~/kit"))
from glyphs import glyph
def _hh(i,j,k,s): return random.Random((i*73856093)^(j*19349663)^(k*83492791)^(s*2654435)).random()
def vn(x,y=0.,z=0.,s=0):
    "smooth value noise 0..1"
    i,j,k=math.floor(x),math.floor(y),math.floor(z); f=[v*v*(3-2*v) for v in(x-i,y-j,z-k)]; r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): r+=_hh(i+a,j+b,k+c,s)*(f[0] if a else 1-f[0])*(f[1] if b else 1-f[1])*(f[2] if c else 1-f[2])
    return r
def fb(x,y=0.,z=0.,s=0,o=3): return sum(vn(x*2**i,y*2**i,z*2**i,s+i)*.5**i for i in range(o))/sum(.5**i for i in range(o))
def xrev(name,prof,at,mat,seg=32,metal=0,post='',sgn=1):
    "lathe along X (profile = radius, distance along +X; sgn=-1 mirrors it)"
    if prof[0][0]>0 and prof[-1][0]>0: prof=prof+[prof[0]]
    W(f'{name} = revolve([{",".join(f"({a:.5f},{b:.5f})" for a,b in prof)}], segs={seg}) | rot(0,{90*sgn},0) | move({at[0]:.5f},{at[1]:.5f},{at[2]:.5f}){post} | mat("{mat}"{", metallic=1" if metal else ""})')
def uni(name,L,mat,metal=0,post=''): W(f'{name} = union(['+','.join(L)+f']){post} | mat("{mat}"{", metallic=1" if metal else ""})')
def bx(s,at,bev=0,rot=None): return f'(box({s[0]:.5f},{s[1]:.5f},{s[2]:.5f})'+(f' | bevel(all,{bev})' if bev else '')+(f' | rot({rot[0]},{rot[1]},{rot[2]})' if rot else '')+f' | move({at[0]:.5f},{at[1]:.5f},{at[2]:.5f}))'
def text(name,txt,h,mat,place,depth=.003,track=1.06,metal=0,font='BarlowCondensed-Bold'):
    "raised text; place(x, y0) returns the sculta ops that put a letter lying in XY at offset x along the line"
    G=[glyph(c,h,depth,font) if c!=' ' else (None,h*.38) for c in txt]; x=-sum(w for _,w in G)*track/2
    for k,(g,w) in enumerate(G):
        w*=track
        if g: W(f'{name}_{k:02d} = {g}{place(x+w/2)} | mat("{mat}"{", metallic=1" if metal else ""})')
        x+=w
def grass(name,spots,mat='grass',h=(.06,.16),seed=0,wd=.0042):
    "tufts of bent blades. spots: (x,y,z,count,radius)"
    r=random.Random(seed); n=0
    for q,(x,y,z,c,R) in enumerate(spots):
        for i in range(c):
            a=r.uniform(0,2*pi); d=R*math.sqrt(r.random()); H=r.uniform(*h); ln=r.uniform(.15,.8)*H; w=wd*r.uniform(.7,1.3); bx_,by_=x+d*math.cos(a),y+d*math.sin(a); a+=r.uniform(-.8,.8); ca,sa=math.cos(a),math.sin(a); G=[]
            for t in(0,.3,.6,.85,1.):
                p=(bx_+ca*ln*t*t,by_+sa*ln*t*t,z-.006+H*(t-.28*(ln/H)*t*t*t)); ww=w*(1-.93*t**2); G.append([(p[0]-sa*ww,p[1]+ca*ww,p[2]+ww*.35),(p[0],p[1],p[2]),(p[0]+sa*ww,p[1]-ca*ww,p[2]+ww*.35)])
            sheet(f'{name}_{n:03d}',G,mat,.0006); n+=1
def leaf(n,x,y,z,Lf,a,seed,mat='leaf',tilt=0):
    r=random.Random(seed); Gd=[]; ph=r.uniform(0,6); cu=r.uniform(.07,.16); w=lambda t:(math.sin(pi*min(1,t**.75))*.36+.03*math.sin(t*22+ph)*math.sin(pi*t))*(t<.999)+.006
    for j in range(5):
        v=(j-2)/2; row=[]
        for i in range(8): t=i/7; X=(t-.5)*Lf; Y=v*w(t)*Lf; Zz=abs(v)**1.5*w(t)*Lf*.22+cu*Lf*(2*t-1)**2+tilt*Y; c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); row.append((x+X*c-Y*s,y+X*s+Y*c,z+.0008+Zz))
        Gd.append(row)
    sheet(n,Gd,mat,.0006)
def blob_loops(cx,cy,hx,hy,n,j,seed,ins=0,corner=.05,freq=3.):
    "broken outline of a square slab"
    P=[]; r=random.Random(seed)
    for i in range(n):
        t=i/n*4; s=int(t); u=(t-s)*2-1; x,y=[(1,u),(-u,1),(-1,-u),(u,-1)][s]; k=1-corner*max(0,abs(u)-.8)/.2; w=(fb(i*.21,seed*.0,0,5)-.5)*.05+r.uniform(-j,j)
        P.append((cx+x*(hx-ins+w)*k,cy+y*(hy-ins+w)*k))
    return P
def chain(name,pts,wire,L,W_,mat,close=False):
    "real links along a path; L = inner pitch length, W_ = outer width"
    d=[0]
    for a,b in zip(pts,pts[1:]): d.append(d[-1]+math.dist(a,b))
    n=max(2,round(d[-1]/L)); A=[];R=[]
    P=lambda s:next(tuple(a[c]+(b[c]-a[c])*(s-d0)/max(d1-d0,1e-9) for c in range(3)) for a,b,d0,d1 in zip(pts,pts[1:],d,d[1:]) if s<=d1+1e-9)
    ro=(W_-wire)/2; hl=(L+2*wire)/2-ro-wire*.5+wire*.0; pth=[(hl+ro*math.sin(math.radians(t)),ro*math.cos(math.radians(t)),0) for t in range(0,181,36)]+[(-hl-ro*math.sin(math.radians(t)),-ro*math.cos(math.radians(t)),0) for t in range(0,181,36)]
    W(f'_{name}_l = sweep(circle2d({wire/2:.5f}, segs=7), {L3(pth)}, closed=true) | mat("{mat}", metallic=1)')
    for i in range(n):
        a,b=P(d[-1]*i/n),P(d[-1]*(i+1)/n); m=tuple((a[c]+b[c])/2 for c in range(3)); v=[b[c]-a[c] for c in range(3)]; l=math.sqrt(sum(q*q for q in v)); A.append(m); R.append((90*(i%2)+12*math.sin(i*1.7),-math.degrees(math.asin(max(-1,min(1,v[2]/l)))),math.degrees(math.atan2(v[1],v[0]))))
    inst(name,f'_{name}_l',A,R)
def padlock(n,at,rot,s=1.,mat='brass',sh='stainless'):
    P=f' | scale({s},{s},{s}) | rot({rot[0]},{rot[1]},{rot[2]}) | move({at[0]:.5f},{at[1]:.5f},{at[2]:.5f})'
    W(f'{n}_body = box(0.040,0.020,0.034) | bevel(vertical,0.006,segs=2) | bevel(all,0.0012) | move(0,0,-0.036) | cut([box(0.05,0.0008,0.0012,at=(0,-0.0100,-0.026-0.006*i)) for i in range(4)]){P} | mat("{mat}", metallic=1)',f'{n}_shackle = sweep(circle2d(0.0033, segs=10), [(-0.0130,0,-0.022),(-0.0130,0,-0.004),(-0.0110,0,0.0040),(-0.0055,0,0.0095),(0,0,0.0110),(0.0055,0,0.0095),(0.0110,0,0.0040),(0.0130,0,-0.004),(0.0130,0,-0.022)]){P} | mat("{sh}", metallic=1)',f'{n}_key = cyl(0.0062,0.0020,segs=16,at=(0,0,-0.0535)) | cut(box(0.0016,0.0085,0.004,at=(0,0,-0.0545))){P} | mat("{sh}", metallic=1)')
_cat=cat
def cat(P,k=6,closed=False):
    "Catmull-Rom resampled to even spacing, so sweeps never get a too short segment"
    if closed: return _cat(P,k,True)
    Q=_cat(P,12); d=[0]
    for a,b in zip(Q,Q[1:]): d.append(d[-1]+math.dist(a,b))
    n=max(2,(len(P)-1)*k); o=[]; j=0
    for i in range(n+1):
        s=d[-1]*i/n
        while j<len(d)-2 and d[j+1]<s: j+=1
        t=(s-d[j])/max(d[j+1]-d[j],1e-9); o.append(tuple(Q[j][c]+(Q[j+1][c]-Q[j][c])*min(1,t) for c in range(3)))
    return o
