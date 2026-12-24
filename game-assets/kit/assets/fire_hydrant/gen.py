import math,random,os
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
random.seed(4); pi=math.pi
F=TTFont(os.path.expanduser('~/lib/fonts/BarlowCondensed-Bold.ttf')); GS=F.getGlyphSet(); CM=F.getBestCmap(); CAP=F['OS/2'].sCapHeight
def glyph(ch,h,n=3):
    p=DecomposingRecordingPen(GS); g=GS[CM[ord(ch)]]; g.draw(p); s=h/CAP; C=[];c=[]
    for op,a in p.value:
        if op=='moveTo': c=[a[0]]
        elif op=='lineTo': c.append(a[0])
        elif op=='qCurveTo':
            a=list(a); q=c[-1]
            for i in range(len(a)-1):
                ct=a[i]; e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2)
                m=max(1,n if len(a)<=2 else 2)
                for k in range(1,m+1): t=k/m; c.append(tuple((1-t)**2*q[j]+2*t*(1-t)*ct[j]+t*t*e[j] for j in(0,1)))
                q=e
        elif op=='curveTo':
            q=c[-1]
            for k in range(1,n+1): t=k/n; c.append(tuple((1-t)**3*q[j]+3*t*(1-t)**2*a[0][j]+3*t*t*(1-t)*a[1][j]+t**3*a[2][j] for j in(0,1)))
        elif op in('closePath','endPath'):
            if len(c)>1 and math.dist(c[0],c[-1])<1: c.pop()
            C.append(c)
    w=g.width; out=[]
    for c in C:
        c=[p for i,p in enumerate(c) if math.dist(p,c[i-1])>4]
        # drop collinear
        k=[]
        for i,p in enumerate(c):
            a,b=c[i-1],c[(i+1)%len(c)]
            if abs((p[0]-a[0])*(b[1]-p[1])-(p[1]-a[1])*(b[0]-p[0]))>60: k.append(p)
        out.append([((x-w/2)*s,(y-CAP/2)*s) for x,y in k])
    area=lambda c:sum(c[i-1][0]*c[i][1]-c[i][0]*c[i-1][1] for i in range(len(c)))/2
    out.sort(key=lambda c:-abs(area(c))); fix=lambda c,s:c if area(c)*s>0 else c[::-1]
    return w*s,fix(out[0],1),[fix(c,1) for c in out[1:]]
fp=lambda c:'['+','.join(f'({x:.5f},{y:.5f})' for x,y in c)+']'
O=[]; W=O.append
def ringtext(name,txt,h,R,z,a0,d=.0032,track=1.06,mat='body_paint',sink=.003):
    """letters wrapped round a vertical cylinder; a0 = azimuth of centre in degrees from front"""
    L=[(None if c==' ' else glyph(c,h)) for c in txt]; ws=[(h*.32 if l is None else l[0]*track) for l in L]; x=-sum(ws)/2; k=0
    for l,w in zip(L,ws):
        if l:
            th=math.degrees((x+w/2)/R)+a0; k+=1
            ho=f', holes=[{",".join(fp(c) for c in l[2])}]' if l[2] else ''
            W(f'{name}_{k} = extrude2d({fp(l[1])}, {-sink}, {d}{ho}) | rot(90,0,0) | move(0,{-R:.5f},{z}) | rot(0,0,{th:.3f}) | mat("{mat}")')
        x+=w
def chain(name,A,B,length,pitch,first=0):
    """catenary links between A and B in the vertical plane through both"""
    dx=math.hypot(B[0]-A[0],B[1]-A[1]); dz=B[2]-A[2]; yaw=math.degrees(math.atan2(B[1]-A[1],B[0]-A[0]))
    lo,hi=1e-3,5.
    tgt=math.sqrt(length**2-dz**2)
    for _ in range(200):
        a=(lo+hi)/2; v=2*a*math.sinh(min(dx/2/a,300)); 
        if v>tgt: lo=a
        else: hi=a
    x0=dx/2-a*math.asinh(dz/(2*a*math.sinh(dx/2/a))); f=lambda x:a*math.cosh((x-x0)/a); c0=A[2]-f(0)
    N=6000; P=[(i/N*dx,f(i/N*dx)+c0) for i in range(N+1)]; S=[0]
    for p,q in zip(P,P[1:]): S.append(S[-1]+math.dist(p,q))
    n=max(3,round(S[-1]/pitch)); at=[];ro=[]
    import bisect
    def pt(s): i=min(N,bisect.bisect_left(S,s)); return P[i]
    for i in range(n):
        p,q=pt(S[-1]*i/n),pt(S[-1]*(i+1)/n); mx,mz=(p[0]+q[0])/2,(p[1]+q[1])/2; pit=-math.degrees(math.atan2(q[1]-p[1],q[0]-p[0])); u=mx/dx
        at.append(f'({A[0]+u*(B[0]-A[0]):.5f},{A[1]+u*(B[1]-A[1]):.5f},{mz:.5f})'); ro.append(f'({(first+i)%2*90+random.uniform(-9,9):.1f},{pit:.2f},{yaw:.2f})')
    W(f'{name} = inst(_link, name="{name}", at=[{",".join(at)}], rot=[{",".join(ro)}])'); print(name,n,'links, lowest',min(p[1] for p in P))
src=open('body.txt').read().split('#@')
W(src[0])
ringtext('cast_brand','HALVORN',.036,.1005,.3125,0)
ringtext('cast_works','FOUNDRY & VALVE WORKS',.0135,.1005,.2770,0,d=.0022)
ringtext('cast_year','1962',.030,.1005,.3125,128)
ringtext('cast_size','B 84  M.J.',.0135,.1005,.2770,128,d=.0022)
ringtext('cast_psi','250 PSI',.022,.1005,.3125,-128)
ringtext('cast_heat','HT 0417',.0135,.1005,.2770,-128,d=.0022)
ringtext('cast_shoe','HV 5 1/4 VO',.018,.0985,.160,0,d=.0025)
chain('chain_front',(.0600,-.1740,.4035),(.0770,-.0917,.3425),.205,.0148)
chain('chain_right',(.1705,-.004,.4100),(.1130,-.004,.3600),.175,.0148)
chain('chain_left',(-.1705,-.004,.4100),(-.1130,-.004,.3600),.175,.0148)
W(src[1])
# pad outline with broken edges, split by a crack into slabs
def rough(p,q,step,amp):
    n=max(1,int(math.dist(p,q)/step)); nx,ny=-(q[1]-p[1]),q[0]-p[0]; l=math.hypot(nx,ny); return [(p[0]+(q[0]-p[0])*i/n+nx/l*(random.uniform(-amp,amp) if i else 0),p[1]+(q[1]-p[1])*i/n+ny/l*(random.uniform(-amp,amp) if i else 0)) for i in range(n)]
h=.235
c1=rough((-.075,-h),(-.105,-.15),.016,.006)+rough((-.105,-.15),(-.10,0),.03,.004)+[(-.10,0)]          # front crack to under the flange
c2=rough((h,.09),(.15,.115),.016,.006)+rough((.15,.115),(.05,.05),.03,.004)+[(.05,.05)]
c3=rough((-.02,h),(.01,.16),.016,.006)+rough((.01,.16),(0,.05),.03,.004)+[(0,.05)]
cen=[(0,0)]
def edge(P): 
    o=[]
    for a,b in zip(P,P[1:]): o+=rough(a,b,.022,.0028)
    return o+[P[-1]]
def slab(cut_a,per,cut_b): return cut_a[::-1][0:0]+cen+cut_a[::-1]+edge(per)[1:-1]+cut_b+[]
A=slab(c1,[c1[0],(.150,-h),(.172,-.212),(.215,-.196),(h,-.150),c2[0]],c2)
B=slab(c2,[c2[0],(h,.225),(.225,h),c3[0]],c3)
C=slab(c3,[c3[0],(-.19,h),(-.222,.214),(-h,.17),(-h,-.225),(-.225,-h),c1[0]],c1)
def shrink(p,g):   # inward offset for the crack gap
    n=len(p); o=[]
    for i in range(n):
        a,b,c=p[i-1],p[i],p[(i+1)%n]; e1=(b[0]-a[0],b[1]-a[1]);e2=(c[0]-b[0],c[1]-b[1]); l1=math.hypot(*e1);l2=math.hypot(*e2)
        nx=-e1[1]/l1-e2[1]/l2; ny=e1[0]/l1+e2[0]/l2; l=max(math.hypot(nx,ny),.6); o.append((b[0]+nx/l*g,b[1]+ny/l*g))
    return o
for nm,p,z,tl in(('a',A,.060,(.35,.0,0)),('b',B,.0565,(-.5,.5,0)),('c',C,.0590,(0,-.35,0))):
    q=shrink(p,.0014); t=shrink(p,.0052)
    W(f'pad_{nm} = loft([(0,{fp(q)}),({z-.005:.4f},{fp(q)}),({z:.4f},{fp(t)})]) | mat("concrete")')
at=[];ro=[];sc=[]
for i in range(16):
    a=random.choice([-.9,2.2,.55,-2.0,3.6])+random.uniform(-.35,.35); r=random.uniform(.198,.222); at.append(f'({r*math.sin(a):.4f},{-r*math.cos(a):.4f},{.0605+random.uniform(-.0005,.001):.4f})'); ro.append(f'({random.uniform(0,360):.0f},{random.uniform(0,360):.0f},{random.uniform(0,360):.0f})'); s=random.uniform(.35,1.1); sc.append(f'({s:.2f},{s*.8:.2f},{s*.65:.2f})')
W(f'rubble = inst(_stone, name="rubble", at=[{",".join(at)}], rot=[{",".join(ro)}], scale=[{",".join(sc)}])')
for i,(a,r,s) in enumerate([(-62,.183,1.),(-40,.186,.6),(35,.184,.75),(100,.185,1.1),(150,.187,.7),(-120,.184,.9),(-155,.186,.6),(-20,.176,.5)]):
    x,y=r*math.sin(math.radians(a)),-r*math.cos(math.radians(a))
    B=[]
    for k in range(5):
        q=random.uniform(-.026,.026)*s; e=random.uniform(-.007,.007)*s; b=random.uniform(.55,1.)*s*(1-.45*abs(q)/(.026*s))
        B.append(f'(sphere(0.0125, segs=11, rings=7) | deform("noise", amount=0.0045, scale=170, octaves=2, seed={i*7+k}) | scale({b*1.15:.2f},{b*.95:.2f},{b*.62:.2f}) | move({q:.4f},{e:.4f},{random.uniform(-.001,.001):.4f}))')
    W(f'moss_{i} = union([{", ".join(B)}]) | rot(0,0,{a:.0f}) | move({x:.4f},{y:.4f},{0.0705 if r<.185 else 0.0685}) | mat("moss")')
open(os.path.expanduser('~/kit/assets/fire_hydrant/fire_hydrant.sculta'),'w').write('\n'.join(O)+'\n')
