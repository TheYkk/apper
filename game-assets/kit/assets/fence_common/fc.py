"""gen helpers for chain_link_fence, iron_gate, wooden_crate, pipe_section, air_vent (on top of road_common/gen3.py)"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from gen3 import *
cd=lambda a:math.cos(math.radians(a)); sd=lambda a:math.sin(math.radians(a))
import re,numpy as np
def Rm(x,y,z):
    "rotation matrix of Sculta's rot(x,y,z)"
    cx,sx,cy,sy,cz,sz=cd(x),sd(x),cd(y),sd(y),cd(z),sd(z); return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def eul(M):
    y=math.asin(max(-1,min(1,-M[2,0]))); x,z=(math.atan2(M[2,1],M[2,2]),math.atan2(M[1,0],M[0,0])) if abs(M[2,0])<.99999 else (0,math.atan2(-M[0,1],M[1,1]))
    if abs(M[2,0])>=.99999: x=0
    return tuple(math.degrees(v) for v in (x,y,z))
class moved:
    "with moved((rx,ry,rz),pivot): every exported part (also inst) written inside is turned about the pivot, then shifted"
    def __init__(s,rot,pivot=(0,0,0),shift=(0,0,0)): s.M=Rm(*rot); s.r=rot; s.p=np.array(pivot,float); s.s=np.array(shift,float)
    def __enter__(s): s.i=len(O)
    def __exit__(s,*a):
        t=s.p+s.s; x=f' | move({-s.p[0]:.5f},{-s.p[1]:.5f},{-s.p[2]:.5f}) | rot({s.r[0]},{s.r[1]},{s.r[2]}) | move({t[0]:.5f},{t[1]:.5f},{t[2]:.5f})'
        for i in range(s.i,len(O)):
            l=O[i]
            if l.startswith(('_','#')): continue
            m=re.search(r'at=(\[.*?\]), rot=(\[.*?\])',l) if '= inst(' in l else None
            if m:
                A=[tuple(s.M@(np.array(q)-s.p)+t) for q in eval(m[1])]; R=[eul(s.M@Rm(*q)) for q in eval(m[2])]
                O[i]=l[:m.start()]+f'at={L3(A)}, rot='+'['+','.join('(%.3f,%.3f,%.3f)'%q for q in R)+']'+l[m.end():]
            else: j=l.rfind(' | mat('); O[i]=l[:j]+x+l[j:]
def spiral(cx,cz,r0,r1,a0,a1,n=16):
    "flat spiral points in XZ, radius and angle (degrees) run together"
    return [(cx+(r0+(r1-r0)*i/n)*cd(a0+(a1-a0)*i/n),0,cz+(r0+(r1-r0)*i/n)*sd(a0+(a1-a0)*i/n)) for i in range(n+1)]
def flatbar(name,P,w,t,mat,y=0.,bev=0,seg=None):
    "flat bar bent in the XZ plane: w across Y, t thickness"
    W(f'{name} = sweep(rect2d({w},{t}), {L3([(p[0],y,p[2]) for p in P])}, up=(0,1,0))'+(f' | bevel(sharp,{bev})' if bev else '')+f' | mat("{mat}")')
def plank(name,p0,p1,w,t,nrm,mat,seed=0,rough=1.,n=8,post=''):
    "sawn board from p0 to p1; w wide, t thick along nrm; wavy waney edges, cupped faces. post: ops in board space (length along Z from 0, X = width, Y = -thickness)"
    r=random.Random(seed); D=np.array(p1,float)-np.array(p0,float); L=np.linalg.norm(D); D/=L; N=np.array(nrm,float); N/=np.linalg.norm(N); S=np.cross(N,D); M=np.stack([S,N,D],1)
    ch=min(t*.14,.0028); cu=r.uniform(-.0014,.0014)*rough; bow=r.uniform(-.0015,.0015)*rough; G=[]
    for i in range(n+1):
        u=i/n; q=u*L; a=w/2+(fb(q*7,seed*1.7,0,3)-.5)*.008*rough; b=w/2+(fb(q*7,seed*1.7+9,0,4)-.5)*.008*rough; T=t/2; o=bow*math.sin(pi*u)
        G.append((q,[(x,y+o) for x,y in((-a+ch,-T),(b-ch,-T),(b,-T+ch),(b,T-ch),(b-ch,T),(0,T+cu),(-a+ch,T),(-a,T-ch),(-a,-T+ch))]))
    e=eul(M); W(f'{name} = loft(['+','.join(f'({z:.5f},{P2(P)})' for z,P in G)+f']){post} | rot({e[0]:.4f},{e[1]:.4f},{e[2]:.4f}) | move({p0[0]:.5f},{p0[1]:.5f},{p0[2]:.5f}) | mat("{mat}")')
def notch(L,w,seed,k=3,d=.018):
    "broken board end: wedge cuts at z=L in board space"
    r=random.Random(seed); s=''
    for i in range(k): x=r.uniform(-.42,.42)*w; h=r.uniform(.5,1.6)*d; q=r.uniform(.05,.14)*w; s+=f' | cut(extrude2d([({x-q:.5f},{L+.01:.5f}),({x+r.uniform(-.5,.5)*q:.5f},{L-h:.5f}),({x+q:.5f},{L+.01:.5f})],-0.1,0.1) | rot(90,0,0))'
    return s
def torus(name,at,R,r,mat,axis='z',seg=32,s2=8,metal=0):
    P=[(R*cd(360*i/seg),R*sd(360*i/seg)) for i in range(seg)]; f={'z':lambda a,b:(at[0]+a,at[1]+b,at[2]),'x':lambda a,b:(at[0],at[1]+a,at[2]+b),'y':lambda a,b:(at[0]+a,at[1],at[2]+b)}[axis]
    W(f'{name} = sweep(circle2d({r},segs={s2}), {L3([f(*p) for p in P])}, closed=true) | mat("{mat}"{", metallic=1" if metal else ""})')
def mound(name,x,y,R,h,seed,mat='soil',n=24):
    "low irregular heap of earth"
    L=[]
    for k,(q,z) in enumerate(((1.,.0),(.93,.16),(.80,.42),(.60,.72),(.36,.93),(.10,1.))): L.append((z*h+(k==0)*0,[(x+R*q*(1+.34*(fb(cd(360*i/n)*2+5,sd(360*i/n)*2+5,k*.25,seed)-.5)*(1-.0*k))*cd(360*i/n),y+R*q*(1+.34*(fb(cd(360*i/n)*2+5,sd(360*i/n)*2+5,k*.25,seed)-.5))*sd(360*i/n)) for i in range(n)]))
    loops(name,L,mat)
def frame4(q,w,y0,y1,post='',c=.006):
    "square frame (half size q, bar width w) as four mitred bars: packs far better in UV space than a ring with a big empty middle"
    c=min(c,w*.8); b=q-w; T=[(-q+c,-q),(q-c,-q),(q-c/2,-q+c/2),(b,-b),(-b,-b),(-q+c/2,-q+c/2)]; return 'union(['+','.join(f'extrude2d({P2([(x*cd(a)-y*sd(a),x*sd(a)+y*cd(a)) for x,y in T])},{y0},{y1})' for a in(0,90,180,270))+'])'+post
