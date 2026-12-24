import os,sys,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from veh_gen import *
o=''
def arch(w,zt,zl,n=3.0,k=17,zc=1.165):
    """section left bottom -> over the top -> right bottom"""
    p=[(-w,zl),(-w,(zl+zc)/2)]
    for i in range(k):
        a=math.pi-math.pi*i/(k-1); c,s=math.cos(a),math.sin(a); p.append((w*math.copysign(abs(c)**(2/n),c),zc+(zt-zc)*abs(s)**(2/n)))
    return p+[(w,(zl+zc)/2),(w,zl)]
prof=[(-1.665,.235,1.335),(-1.655,.247,1.350),(-1.62,.255,1.362),(-1.50,.262,1.375),(-1.24,.268,1.388),(-.90,.272,1.398),(-.50,.275,1.402),(-.14,.276,1.402)]
S=lambda ys,zl:[[(x,y,z) for x,z in arch(*lerp(prof,y),zl)] for y in ys]
o+=sheet('nose_shell',S([-1.665,-1.655,-1.62,-1.52,-1.40,-1.250],.720),'body_paint',.0035)
o+=sheet('hood_shell',S([-1.243,-1.10,-.95,-.80,-.65,-.50,-.35,-.14],1.060),'body_paint',.0035)
# raised centre rib + side swage on the hood
o+=f"hood_rib = union([bar([(0,-1.60,1.366),(0,-1.24,1.3905),(0,-.90,1.4005),(0,-.50,1.4045),(0,-.16,1.4045)],0.050,0.012,0.004)]) | mat(\"body_paint\")\n"
for s,nm in((1,'r'),(-1,'l')): o+=f"hood_swage_{nm} = rod([({f(s*.2705)},-1.235,1.150),({f(s*.2745)},-0.90,1.150),({f(s*.2775)},-0.50,1.150),({f(s*.2785)},-0.145,1.150)],0.0055,8) | mat(\"body_paint\")\n"
# flat front with grille opening
a=arch(.235,1.335,.720); o+=f"_nf = {P2(a)}\nnose_front = exz(_nf | offset2d(0.001) | cut2d(rect2d(0.300,0.440,at=(0,0.965),r=0.03,segs=4)) , -1.672, -1.660) | mat(\"body_paint\")\n"
# hood edge bead
for nm,y in(('a',-1.243),('b',-.142)): o+=f"hood_bead_{nm} = rod({P2([(x*1.004,y,z+.001) for x,z in arch(*lerp(prof,y),1.060)])},0.0050,6) | mat(\"body_paint\")\n"
# rear clamshell fenders
RY,RZ=.75,.750
def fend(s,nm):
    g=[]; R=.835
    for i in range(23):
        a=math.radians(-2+166*i/22); row=[]
        for j,(x,dr) in enumerate([(.545,-.012),(.555,0),(.62,.006),(.72,.010),(.82,.006),(.895,0),(.922,-.012),(.930,-.040)]):
            row.append((s*x,RY+(R+dr)*math.cos(a),RZ+(R+dr)*math.sin(a)))
        g.append(row if s>0 else row[::-1])
    w=[]
    for i in range(17):
        a=math.radians(22+140*i/16); row=[(s*.545,RY+r*math.cos(a),RZ+r*math.sin(a)) for r in(.46,.60,.72,.825)]; w.append(row if s>0 else row[::-1])
    t=sheet('fender_r'+nm,g,'body_paint',.0035)+sheet('fender_wall_'+nm,w,'body_paint',.0035)
    t+=f"fender_bead_{nm} = rod({P2([(s*.930,RY+.795*math.cos(math.radians(-2+166*i/22)),RZ+.795*math.sin(math.radians(-2+166*i/22))) for i in range(23)])},0.0065,8) | mat(\"body_paint\")\n"; return t
o+=fend(1,'r')+fend(-1,'l')
# rear lugs: bars that follow the crown and wrap round the tyre
def lug(nm,s,R,w,ang,wd,h,n=6,x0=-.012):
    p=[]
    for i in range(n+1):
        u=i/n; x=x0+(w*.5-.004-x0)*u; dr=.004+.052*u**3.2; a=math.radians(ang)*(u*1.15-u*u*.15); r=R-h/2-dr; p.append((s*x,r*math.sin(a),r*math.cos(a)))
    return f"{nm} = sweep(rect2d({f(wd)},{f(h)},r=0.006,segs=1), {P2(p)}, up=(0,0,1), scales=[0.85,1.0,1.0,1.02,1.05,1.1,1.15]) | mat(\"rubber\")\n"
o+=lug('_lugA',1,.750,.40,17.5,.042,.050)+lug('_lugB',-1,.750,.40,17.5,.042,.050)
n=20; st=360/n
for s,nm in((1,'r'),(-1,'l')):
    o+=f"lugs_{nm}a = inst(_lugA, at=[({f(s*.735)},{RY},{RZ}) for i in range({n})], rot=[(i*{st},0,0) for i in range({n})], name=\"lugs_{nm}a\")\n"
    o+=f"lugs_{nm}b = inst(_lugB, at=[({f(s*.735)},{RY},{RZ}) for i in range({n})], rot=[(i*{st}+{st/2},0,0) for i in range({n})], name=\"lugs_{nm}b\")\n"
# formed steel seat pan with drain slots
g=[]
for i in range(13):
    v=i/12; row=[]
    for j in range(13):
        u=-1+2*j/12; y=.40+.42*v; hw=.225*(1-.10*abs(2*v-1)**3); z=1.075-.028*math.cos(u*1.2)*math.sin(v*3.1)+.055*abs(u)**4*v+(.0 if v<.70 else 2.2*(v-.70)**1.5)-.012*(1-v)**3*2; row.append((hw*u,y+(.02*(1-u*u) if v>.7 else 0)*-1,z))
    g.append(row)
o+=sheet('seat_cushion',g,'vinyl',.055,' | bevel(sharp,0.012,segs=3)'); o+=sheet('seat_pan',[[(x*1.05,y+.004,z-.040) for x,y,z in r] for r in g],'black_paint',.005)
open(os.path.join(D,'gen.part'),'w').write(o)
