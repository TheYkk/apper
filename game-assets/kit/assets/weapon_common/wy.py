"""wy.py: geometry helpers on top of sg.py (lofts along X or Z, helices, cords, tassels, rings, petals, chains). mm."""
from sg import *
D=math.radians
def lx(secs): return 'loft(['+','.join(f'({f(float(x))},{pts(p)})' for x,p in secs)+']) | rot(90,0,0) | rot(0,0,90)'
def lz(secs): return 'loft(['+','.join(f'({f(float(z))},{pts(p)})' for z,p in secs)+'])'
def U(xs): return 'union(['+', '.join(xs)+'])'
def tubev(P,R,s=10): return f'sweep(circle2d(1,segs={s}), {pts(P)}, scales=['+','.join(f(float(r)) for r in R)+'])'
def tube(P,r,s=8,closed=False): return f'sweep(circle2d({f(r)},segs={s}), {pts(P)}'+(', closed=true)' if closed else ')')
def flatr(P,w,t,up=(0,1,0),r=None,closed=False): return f'sweep(rect2d({w},{t},r={f(r or t*.4)},segs=2), {pts(P)}, up={pts([up])[1:-1]}'+(', closed=true)' if closed else ')')
def band(n,sec,x,w,o,m,e=1.2,lo=.2): part(n,lx([(x-w/2,sec(x-w/2,o*lo)),(x-w/2+e*.35,sec(x-w/2+e*.35,o*.78)),(x-w/2+e,sec(x-w/2+e,o)),(x+w/2-e,sec(x+w/2-e,o)),(x+w/2-e*.35,sec(x+w/2-e*.35,o*.78)),(x+w/2,sec(x+w/2,o*lo))]),m)
def bandz(n,sec,z,w,o,m,e=1.2,lo=.2): part(n,lz([(z-w/2,sec(z-w/2,o*lo)),(z-w/2+e*.35,sec(z-w/2+e*.35,o*.78)),(z-w/2+e,sec(z-w/2+e,o)),(z+w/2-e,sec(z+w/2-e,o)),(z+w/2-e*.35,sec(z+w/2-e*.35,o*.78)),(z+w/2,sec(z+w/2,o*lo))]),m)
def hel(x0,x1,N,ab,o=0,per=20,ph=0,sg_=1,e=2.0,c=lambda x:(0,0)):
    "helix along X around a superellipse whose half sizes come from ab(x)"
    h=[]; p=lambda v,R:R*math.copysign(abs(v)**(2/e),v)
    for i in range(int(N*per)+1): a=sg_*2*math.pi*i/per+ph; x=x0+(x1-x0)*i/(N*per); A,b=ab(x); q=c(x); h.append((x,q[0]+p(math.cos(a),A+o),q[1]+p(math.sin(a),b+o)))
    return h
def tassel(n,top,length,r0,r1,N,rc,m,seed=1,down=(0,0,-1),flat=.6,seg=5,wav=1.,k=6):
    "bundle of cords that falls from a point; returns the paths"
    rng=np.random.default_rng(seed); d=np.array(down,float); d/=np.linalg.norm(d); s=np.cross(d,(0,1,0)); s/=np.linalg.norm(s); y=np.array((0,1.,0)); T=np.array(top,float); out_=[]
    for i in range(N):
        a=i*2.39996; q=math.sqrt((i+.5)/N); L_=length*(.90+.14*rng.random()); ph=rng.random(3)*6.28; P=[]
        for u in np.linspace(0,1,k):
            r=r0+(r1-r0)*u**.7; w=wav*r1*.12*u*np.sin(ph[:2]+u*5); P.append(T+d*L_*u+s*(q*r*math.cos(a)+w[0])+y*(q*r*flat*math.sin(a)+w[1]*.6))
        out_.append(P)
    h=max(1,(N+1)//2)
    for j in range(0,N,h): part(f'{n}_{j//h}',U([tube(p,rc,seg) for p in out_[j:j+h]]),m)
    return out_
def torusat(R,r,c,ax='y',s=20,t=8,ex=''): return f'torus({f(R)},{f(r)},segs={s},rings={t})'+{'y':' | rot(90,0,0)','x':' | rot(0,90,0)','z':''}[ax]+ex+f' | move({f(c[0])},{f(c[1])},{f(c[2])})'
def ball(r,c,s=12,t=8,sc=None): return f'sphere({f(r)},segs={s},rings={t})'+(f' | scale({sc[0]},{sc[1]},{sc[2]})' if sc else '')+f' | move({f(c[0])},{f(c[1])},{f(c[2])})'
