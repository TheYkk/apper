"""helpers for assets whose .sculta file is written by a small Python generator"""
import math,random
pi=math.pi
O=[]; WS=18        # washer segments
def W(*s): O.extend(s)
def save(p): open(p,'w').write('\n'.join(O)+'\n')
F3=lambda p:'('+','.join(f'{v:.5f}' for v in p)+')'
L3=lambda P:'['+','.join(F3(p) for p in P)+']'
def pol(n,r,z,ph=0,c=(0,0)): return [(c[0]+r*math.sin(math.radians(ph+360*i/n)),c[1]-r*math.cos(math.radians(ph+360*i/n)),z) for i in range(n)]
def ringy(n,r,x,y,z,ph=0): return [(x+r*math.cos(math.radians(ph+360*i/n)),y,z+r*math.sin(math.radians(ph+360*i/n))) for i in range(n)]
def ringx(n,r,x,y,z,ph=0): return [(x,y+r*math.cos(math.radians(ph+360*i/n)),z+r*math.sin(math.radians(ph+360*i/n))) for i in range(n)]
def cat(P,k=6,closed=False):
    "Catmull-Rom through points"
    o=[];n=len(P)
    for i in range(n if closed else n-1):
        g=lambda j:P[j%n] if closed else (P[j] if 0<=j<n else tuple(2*P[max(0,min(n-1,j))][c]-P[max(0,min(n-1,2*max(0,min(n-1,j))-j))][c] for c in range(3)))
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for s in range(k): t=s/k; o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in range(3)))
    return o if closed else o+[P[-1]]
def tube(name,pts,r,mat,seg=10,metal=0,extra=''): W(f'{name} = sweep(circle2d({r}, segs={seg}), {L3(pts)}{extra}) | mat("{mat}"{", metallic=1" if metal else ""})')
def rev(name,prof,mat,seg=32,metal=0,post=''):
    if prof[0][0]>0 and prof[-1][0]>0: prof=prof+[prof[0]]      # hollow ring
    W(f'{name} = revolve([{",".join(f"({a:.5f},{b:.5f})" for a,b in prof)}], segs={seg}){post} | mat("{mat}"{", metallic=1" if metal else ""})')
def inst(name,proto,at,rot=None,scale=None):
    rot=rot or [(0,0,0)]*len(at); W(f'{name} = inst({proto}, name="{name}", at={L3(at)}, rot=['+','.join('(%.2f,%.2f,%.2f)'%tuple(r) for r in rot)+']'+(', scale=['+','.join('(%.3f,%.3f,%.3f)'%tuple(r) for r in scale)+']' if scale else '')+')')
def bolts(z='zinc'):
    W(f'''_hex = cyl(1.42, 0.22, segs=16, z0=0) | add(cyl(1, 0.80, segs=6, z0=0.20) | bevel(top_rim, 0.12)) | mat("{z}", metallic=1)''')
def boltdef(name,r,mat,stud=False,metal=1):
    "hex bolt head (or nut with stud) across-corner radius r, along +Z"
    s=f'{name} = cyl({r*1.38:.5f}, {r*.24:.5f}, segs={WS}, z0=0) | add(cyl({r:.5f}, {r*.82:.5f}, segs=6, z0={r*.2:.5f}) | bevel(top_rim, {r*.12:.5f}))'
    if stud: s+=f' | add(cyl({r*.56:.5f}, {r*.75:.5f}, segs=12, z0={r*.95:.5f}) | bevel(top_rim, {r*.1:.5f}))'
    W(s+f' | mat("{mat}"{", metallic=1" if metal else ""})')
def screwdef(name,r,mat,slot=True):
    s=f'{name} = cyl({r:.5f}, {r*.55:.5f}, segs=16, z0=0) | bevel(top_rim, {r*.2:.5f}, segs=2)'
    if slot: s+=f' | cut(box({r*.3:.5f}, {r*3:.5f}, {r*.4:.5f}, at=(0,0,{r*.52:.5f})))'
    W(s+f' | mat("{mat}", metallic=1)')
def dents(D,R):
    "D: (azimuth, z, depth, halfwidth, halfheight, twist). returns f(az,z) inward offset"
    def g(a,z):
        d=0
        for A,Z0,h,w,l,tw in D:
            u=((a-A+180)%360-180)*pi/180*R; v=z-Z0; p=u*math.cos(tw)+v*math.sin(tw); q=-u*math.sin(tw)+v*math.cos(tw); k=math.sqrt((p/w)**2+(q/l)**2)
            d+=h*max(0,1-k)**1.25*(1.1+.3*math.sin(p/w*4))-h*.12*math.exp(-((k-1.12)/.16)**2)
        return d
    return g
def lathe(name,prof,mat,n=64,dent=lambda a,z:0,metal=0):
    "literal loft of (z,r) loops, monotonic in z, with optional dents"
    W(f'{name} = loft(['+','.join(f'({z:.5f},['+','.join('(%.5f,%.5f)'%((r-dent(360*i/n,z))*math.sin(2*pi*i/n),-(r-dent(360*i/n,z))*math.cos(2*pi*i/n)) for i in range(n))+'])' for z,r in prof)+f']) | mat("{mat}"{", metallic=1" if metal else ""})')
def yrev(name,prof,x,y,z,mat,seg=32,metal=0,post='',pre=''):
    "lathe along -Y starting at y (profile = radius, distance toward the front)"
    W(f'{name} = revolve([{",".join(f"({a:.5f},{b:.5f})" for a,b in prof)}], segs={seg}){pre} | rot(90,0,0) | move({x:.5f},{y:.5f},{z:.5f}){post} | mat("{mat}"{", metallic=1" if metal else ""})')
def ribbed(r0,r1,h0,h1,n):
    "grooved cylinder profile between heights"
    o=[]; s=(h1-h0)/n
    for i in range(n): o+=[(r0,h0+s*i),(r0,h0+s*(i+.55)),(r1,h0+s*(i+.62)),(r1,h0+s*(i+.93))]
    return o
