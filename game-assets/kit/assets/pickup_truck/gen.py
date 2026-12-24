import os,sys,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from veh_gen import *
o=''
FY,RY,AZ,AR=-1.62,1.58,.43,.475
PR=[(.500,.925),(.525,.948),(.56,.958),(.62,.967),(.74,.974),(.86,.977),(.896,.980),(.908,.990),(.946,.990),(.958,.978),(1.05,.970),(1.13,.957),(1.17,.942),(1.198,.917),(1.212,.885),(1.219,.82),(1.221,.76),(1.222,.703)]
def droop(y): u=max(0,(-1.1-y)/1.3); return .036*u*u
def side(y):
    k=.030*max(0,(-1.95-y)/.45)**2+.016*max(0,(y-2.1)/.45)**2
    return [(x-(k if x>.9 else k*.5),y,z-droop(y)*min(1,max(0,(z-.95)/.24))) for z,x in PR]
ys=[-2.42+.0+i*(5.0/34) for i in range(35)]
def mir(g): return [[(-x,y,z) for x,y,z in r][::-1] for r in g]
G=[side(y) for y in ys]; G[0]=side(-2.45); G[-1]=side(2.60)
def body(nm,g,t): return f"{nm} = sheet(["+','.join(P2(r) for r in g)+f"], t={t})\n"
o+=body('_sr',G,.007)+body('_sl',mir(G),.007)
def arc(cy,z0,z1,n=22,r=AR):
    a0=math.pi-math.asin((z0-AZ)/r); a1=math.asin((z1-AZ)/r); return [(cy+r*math.cos(a0+(a1-a0)*i/n),AZ+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def flat3(p): return P2(p)
pan={'fender_front':([(-2.4405,1.30),(-2.4405,.600)]+arc(FY,.600,.503)+[(-.712,.503),(-.712,1.30)],.68),
'door_skin':([(-.706,.566),(.422,.566),(.422,1.196),(-.706,1.196)],.80),
'rocker':([(-.706,.503),(.422,.503),(.422,.559),(-.706,.559)],.80),
'cab_corner':([(.429,.503),(.648,.503),(.648,1.30),(.429,1.30)],.86),
'bed_side':([(.676,.560)]+arc(RY,.560,.600)+[(2.560,.600),(2.560,1.30),(.676,1.30)],.822)}
for nm,(p,x0) in pan.items():
    p=p[::-1]
    o+=f"{nm}_r = _sr | intersect(eyz({flat3(p)},{x0},1.1)) | mat(\"body_paint\")\n{nm}_l = _sl | intersect(eyz({flat3(p)},-1.1,-{x0})) | mat(\"body_paint\")\n"
# greenhouse
def gx(z): t=max(0,(z-1.19)/.61); return .917-.168*t**1.18
gg=[[(gx(z),y,z) for z in [1.19,1.25,1.31,1.38,1.45,1.52,1.59,1.66,1.73,1.77,1.81]] for y in [-.80,-.55,-.30,-.05,.20,.45,.70]]
o+=body('_gr',gg,.010)+body('_gl',mir(gg),.010)+body('_wr',[[(x-.004,y,z) for x,y,z in r] for r in gg],.005)+body('_wl',mir([[(x-.004,y,z) for x,y,z in r] for r in gg]),.005)
def rnd(p,r=.03,k=4):
    q=[];n=len(p)
    for i in range(n):
        a,b,c=p[i-1],p[i],p[(i+1)%n]; la=math.dist(a,b); lc=math.dist(c,b); s=(b[0]+(a[0]-b[0])*r/la,b[1]+(a[1]-b[1])*r/la); e=(b[0]+(c[0]-b[0])*r/lc,b[1]+(c[1]-b[1])*r/lc)
        for j in range(k+1): t=j/k; q.append(tuple((1-t)**2*s[m]+2*t*(1-t)*b[m]+t*t*e[m] for m in(0,1)))
    return q
win=rnd([(-.612,1.240),(.370,1.240),(.370,1.730),(-.214,1.730)]); wing=[(y+(.004 if y>0 else -.006),z) for y,z in win]
for s,q in((1,'r'),(-1,'l')):
    e=lambda p:f"eyz({P2(p)},{'.6,1.0' if s>0 else '-1.0,-.6'})"
    o+=f"door_frame_{q} = _g{q} | intersect({e([(-.690,1.199),(.422,1.199),(.422,1.778),(-.224,1.778)])}) | cut({e(win)}) | mat(\"body_paint\")\n"
    o+=f"cab_pillar_{q} = _g{q} | intersect({e([(.430,1.199),(.648,1.199),(.648,1.803),(.430,1.803)])}) | mat(\"body_paint\")\n"
    o+=f"a_pillar_{q} = _g{q} | intersect({e([(-.752,1.199),(-.698,1.199),(-.232,1.778),(.425,1.785),(.425,1.803),(-.268,1.803)])}) | mat(\"body_paint\")\n"
    vy=-.300; o+=f"glass_door_{q} = _w{q} | intersect({e([(y,z) for y,z in wing])}) | mat(\"glass\")\n"
    ring=[(s*(gx(z)+.004),y,z) for y,z in win]; ring.append(ring[0]); o+=f"win_seal_{q} = rod({P2(ring)},0.0065,6) | mat(\"rubber\")\n"
    o+=f"vent_bar_{q} = bar([({f(s*gx(1.24))},{vy},1.240),({f(s*gx(1.48))},{vy},1.480),({f(s*gx(1.73))},{f(vy+.0)},1.660)],0.016,0.018,0.003,1) | mat(\"black_paint\")\n"
    o+=f"drip_{q} = rod([({f(s*.893)},-.765,1.215),({f(s*.835)},-.520,1.510),({f(s*.764)},-.262,1.803),({f(s*.762)},.20,1.806),({f(s*.762)},.640,1.803)],0.0070,8) | mat(\"chrome\", metallic=1)\n"
U=[-1+i/7 for i in range(15)]
# roof, windshield, cowl, hood
wb=lambda u:-.745-.060*(1-u*u); wt=lambda u:-.262-.045*(1-u*u)
def roofz(u,y): return 1.803+.040*(1-abs(u)**3)
o+=sheet('roof',[[(u*.752,(wt(u) if r==0 else y),roofz(u,y)-d) for u in U] for r,(y,d) in enumerate([(-.3,.016),(-.22,.002),(.0,-.003),(.2,-.004),(.4,-.003),(.58,.002),(.640,.012),(.655,.030)])],'body_paint',.007)
o+=sheet('glass_wind',[[(u*(.868-.146*t),wb(u)+(wt(u)-wb(u))*t-.018*math.sin(t*math.pi),1.212+(roofz(u,0)-.030-1.212)*t) for u in U] for t in(0,.14,.28,.42,.56,.70,.85,1)],'glass',.005)
per=[(u*.868,wb(u)-.002,1.212) for u in U]+[((.868-.146*t),wb(1)+(wt(1)-wb(1))*t-.018*math.sin(t*math.pi)-.002,1.212+(1.773-1.212)*t) for t in(.2,.4,.6,.8)]+[(u*.722,wt(u)-.002,roofz(u,0)-.030) for u in U[::-1]]; per+=[(-x,y,z) for x,y,z in per[15:19][::-1]]; per.append(per[0])
o+=f"wind_seal = rod({P2(per)},0.0105,6) | mat(\"rubber\")\nwind_trim = rod({P2([(x*1.004,y-.007,z+.001) for x,y,z in per])},0.0045,6) | mat(\"chrome\", metallic=1)\n"
o+=sheet('cowl',[[(u*.868,a+(wb(u)+.01-a)*t,1.2265-.010*t+.018*(1-u**4)*(1-t)) for u in U] for a in(-.872,) for t in(0,.33,.66,1)],'black_paint',.004)
X=[-.697,-.690,-.60,-.50,-.42,-.385,-.36,-.25,-.12,0,.12,.25,.36,.385,.42,.50,.60,.690,.697]
def hz(x,y): b=.016*min(1,max(0,(.42-abs(x))/.06)); k=min(1,max(0,(y+2.36)/.25)); return 1.2245+.022*(1-(abs(x)/.7)**3)+b*k-droop(y)
o+=sheet('hood',[[(x,y,hz(x,y)-d) for x in X] for y,d in[(-2.432,.052),(-2.428,.024),(-2.410,.007),(-2.36,0),(-2.2,0),(-2.0,0),(-1.8,0),(-1.6,0),(-1.4,0),(-1.2,0),(-1.05,0),(-.90,0),(-.880,.004)]],'body_paint',.006)
# arch flares
for cy,nn in((FY,'f'),(RY,'b')):
    for s,q in((1,'r'),(-1,'l')):
        g=[]
        for i in range(25):
            a=math.radians(9+162*i/24); g.append([(s*x,cy+r*math.cos(a),AZ+r*math.sin(a)) for x,r in((.930,.452),(1.012,.456),(1.024,.466),(1.022,.490),(1.006,.512),(.972,.524))][::(1 if s>0 else -1)])
        o+=sheet(f'flare_{nn}{q}',g,'black_plastic',.005)
        g=[]
        for i in range(17):
            a=math.radians(8+164*i/16); g.append([(s*x,cy+r*math.cos(a),AZ+r*math.sin(a)) for x,r in((.50,.470),(.72,.482),(.935,.480))][::(1 if s>0 else -1)])
        o+=sheet(f'liner_{nn}{q}',g,'liner',.004)
        o+=f"flare_bolts_{nn}{q} = inst(_cap6, at={P2([(s*.9985,cy+.516*math.cos(math.radians(20+20*k)),AZ+.516*math.sin(math.radians(20+20*k))) for k in range(8)])}, rot=rep(8,{'_RT' if s>0 else '_LT'}), scale=[(1.3,1.3,1.3)], name=\"flare_bolts_{nn}{q}\")\n"
# side moulding + rub strip along the swage
for s,q in((1,'r'),(-1,'l')):
    for nm,a,b in(('f1',-2.40,-2.12),('f2',-1.12,-.722),('d',-.696,.412),('b1',.69,1.08),('b2',2.09,2.545)):
        ks=[side(a+(b-a)*k/4) for k in range(5)]; o+=f"strip_{nm}{q} = bar({P2([(s*(max(p[0] for p in k)+.002),k[0][1],.927-droop(k[0][1])*0) for k in ks])},0.010,0.024,0.003,1) | mat(\"chrome\", metallic=1)\n"
# pleated bench seat
def seat(nm,pts,w,n=33,amp=.007,mat='seat_vinyl'):
    g=[]
    for (y,z,ny,nz,am) in pts:
        row=[]
        for i in range(n):
            u=-1+2*i/(n-1); ph=abs(math.sin(u*math.pi*8)); edge=1-abs(u)**10; d=(amp*am*ph)-.030*(1-edge); row.append((u*w,y+ny*d,z+nz*d))
        g.append(row)
    return sheet(nm,g,mat,.05)
o+=seat('seat_base',[(-.165,.800,-1,0,0),(-.170,.850,-.9,.4,.3),(-.140,.885,-.5,.8,.6),(-.05,.900,0,1,1),(.08,.892,0,1,1),(.20,.882,0,1,1),(.32,.880,0,1,.6)],.74)
o+=seat('seat_back',[(.315,.90,-1,.1,.5),(.345,1.00,-1,.1,1),(.375,1.12,-1,.1,1),(.405,1.24,-1,.1,1),(.428,1.33,-.9,.3,.6),(.455,1.365,-.4,.9,.2),(.50,1.365,.4,.9,0),(.525,1.33,1,0,0)],.73)
open(os.path.join(D,'gen.part'),'w').write(o)
