"""Yew longbow, strung, with horn nocks, a leather quiver full of arrows and two loose arrows. mm. Bow lies along X with its back up (+Z), string below, quiver under the string."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'brass','iron','steel','silver'}
def lx(secs): return 'loft(['+','.join(f'({f(x)},{pts(p)})' for x,p in secs)+']) | rot(90,0,0) | rot(0,0,90)'
LT=860; BH=172                                   # half length to the nock, brace height
def cz(x): u=abs(x)/LT; return -(BH+4)*(.55*u**2+.45*u**3.2)
sl=lambda x:(cz(x+1)-cz(x-1))/2
BW=[(0,14.2,16.4),(60,14.6,16.2),(110,17.2,15.4),(300,16.4,14.4),(500,14.2,12.6),(680,11.0,10.4),(800,8.0,8.4),(868,6.2,7.0)]    # half width, half depth
def D_(a,b,n=9):
    "D section: flat rounded back up, deep belly down"
    top=[(a*.80,b),(a*.97,b*.80),(a,b*.42)]; bel=[(a*math.cos(t)**.85 if math.cos(t)>0 else 0,-b*math.sin(t)**.95+.05*b) for t in np.linspace(.12,math.pi/2,n)]
    r=[(0,b*1.03)]+top+bel; r[-1]=(0,r[-1][1]); return r+[(-p,q) for p,q in r[-2:0:-1]]
def bs(x,o=0): a,b=sitp(abs(x),BW); k=1/math.cos(math.atan(sl(x))); return [(p,q*k+cz(x)) for p,q in D_(a+o,b+o)]
bx=[62,85,110,150,200,250,300,350,400,450,500,550,600,650,700,745,790,830,866]
seg=[(62,200),(200,350),(350,500),(500,650),(650,866)]
for s,n in((1,'u'),(-1,'d')):
    for i,(a,b) in enumerate(seg): q=[s*x for x in bx if a<=x<=b]; part(f'limb_{n}{i}',lx([(x,bs(x)) for x in sorted(q)]),'yew')
# grip : leather wrap with braided collars and a pearl arrow plate
part('grip',lx([(x,bs(x,1.9+.5*math.cos(x/62*math.pi/2))) for x in np.linspace(-64,64,13)]),'leather')
def band(n,x,w,o,m,e=.9,s=bs): part(n,lx([(x-w/2,s(x-w/2,o*.15)),(x-w/2+e*.4,s(x-w/2,o*.8)),(x-w/2+e,s(x,o)),(x+w/2-e,s(x,o)),(x+w/2-e*.4,s(x+w/2,o*.8)),(x+w/2,s(x+w/2,o*.15))]),m)
for s,n in((1,'u'),(-1,'d')): band(f'grip_braid_{n}',s*66,9,3.6,'leather_dark',2.4); band(f'grip_ring_{n}',s*73,3.4,2.0,'silver')
part('arrow_plate',f'exzb({pts(spl([(82,-1),(94,6.2),(112,7.4),(130,3),(136,-1),(130,-5),(112,-7.6),(94,-7)],28,True))}, -18.6, -14.8, .5, 1) | move(0,0,{f(cz(108))})','pearl')
part('plate_pins','union(['+', '.join(f'cy(1.2,-18.9,-16,{x},{f(cz(108)+z)},10)' for x,z in((90,0),(126,-1)))+'])','silver')
# thread bindings on the limbs, silver bands
for s,n in((1,'u'),(-1,'d')):
    for i,(x,w) in enumerate(((150,16),(322,12),(505,12),(690,14))): band(f'bind_{n}{i}',s*x,w,1.0,'thread',.7)
    for i,x in enumerate((139.4,160.6)): band(f'bindring_{n}{i}',s*x,2.6,1.5,'silver',.7)
# horn nocks : carved cone, string groove, curled tip with a bead
for s,n in((1,'u'),(-1,'d')):
    P=spl([(838,cz(838)),(866,cz(866)),(892,cz(866)-17),(916,cz(866)-29),(938,cz(866)-31),(956,cz(866)-22),(965,cz(866)-9)],30); R=[(0,10.4,10.8),(.03,11.6,12.2),(.10,11.4,12.0),(.13,10.4,10.8),(.28,10.0,10.6),(.45,8.8,9.2),(.62,6.8,7.4),(.80,4.4,5.0),(.94,2.6,2.8),(1,1.4,1.4)]
    d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; m=len(P); rows=[]
    for i,(x,z) in enumerate(P):
        a,b=sitp(i/(m-1),R); tw=0
        rows.append([(s*(x-d[i][1]*b*math.sin(t)),a*math.cos(t),z+d[i][0]*b*math.sin(t)) for t in np.linspace(0,2*math.pi,18,endpoint=False)][::s])
    part(f'horn_{n}','sweep(circle2d(1,segs=18), '+pts([(s*x,0,z) for x,z in P])+', scales=['+','.join(f(sum(sitp(i/(m-1),R))/2) for i in range(m))+'])','horn')
    c=P[int(m*.40)]; part(f'horn_ring_{n}',f'torus(9.9,1.3,segs=26,rings=8) | rot(0,90,0) | rot(0,{f(-s*math.degrees(math.atan2(d[int(m*.40)][1],d[int(m*.40)][0])))},0) | move({f(s*c[0])},0,{f(c[1])})','silver')
    part(f'horn_bead_{n}',f'sphere(2.6,segs=14,rings=8,at=({f(s*P[-1][0])},0,{f(P[-1][1]+1)}))','silver')
# string : loops over the horns, three thick servings, two wool silencers
NX=904; NZ=cz(866)-24; ZS=NZ-2
STR=[]
def cord(n,p,r,m,k=8): STR.append(np.asarray(p,float)); part(n,f'sweep(circle2d({r},segs={k}), {pts(p)})',m)
zz=lambda x:ZS-0.0*x
xs=np.linspace(-850,850,13)
for i in range(6): cord(f'string_{i}',[(xs[2*i+j],0,zz(0)) for j in range(3)],1.55,'string')
cord('serving_mid',[(x,0,ZS) for x in(-75,-25,25,75)],2.3,'serving',10); part('nock_point',f'pipe(3.5,2.0,6,segs=18,axis="x",at=(6,0,{f(ZS)})) | bevel(all,.8)','brass')
for s,n in((1,'u'),(-1,'d')):
    cord(f'serving_{n}',[(s*x,0,z) for x,z in((760,ZS),(810,ZS),(858,ZS))],2.4,'serving',10)
    lp=[(858,0,ZS),(872,-5,ZS+.5),(886,-9.6,ZS+3),(899,-10.6,ZS+9),(908,-8,ZS+17),(911,0,ZS+21.5),(908,8,ZS+17),(899,10.6,ZS+9),(886,9.6,ZS+3),(872,5,ZS+.5),(858,0,ZS)]; cord(f'loop_{n}',[(s*x,y,z) for x,y,z in spl(lp,40)],1.9,'serving')
    X0=s*640; part(f'puff_{n}','union(['+', '.join(f'(cone(.5,2.6,17,segs=6) | rot(0,{-90+18*((i*7)%5-2)},0) | rot({f(i*137.5)},0,0) | rot(0,0,0) | move({f(X0+(i-9)*1.0)},0,{f(ZS)}))' if False else f'(loft([(0,{pts(ring(6,1.2))}),(8,{pts(ring(6,2.5))}),({13+(i*5)%4},{pts(ring(6,1.0))})]) | rot({f((i*137.5)%360)},0,0) | rot(0,0,{f(((i*53)%31)-15)}) | move({f(X0+(i-11)*.95)},0,{f(ZS)}))' for i in range(23))+'])','wool')
# ---- quiver -----------------------------------------------------------------------------------------
QZ=-318; QY=-16
QS=[(-330,24,31),(-322,27,35),(-250,29,38),(0,31,42),(200,33,46),(262,34.5,48)]
def qs(x,o=0,n=40): a,b=sitp(x,QS); return [(p+QY,q+QZ) for p,q in sel(0,0,a+o,b+o,n,2.25)]
qx=[-326,-300,-250,-200,-150,-100,-50,0,50,100,150,200,240,262]
for n,a,b in(('a',-326,-100),('b',-100,100),('c',100,262)): part(f'quiver_{n}',lx([(x,qs(x)) for x in qx if a<=x<=b]),'leather')
qb=lambda n,x,w,o,m,e=1.0:band(n,x,w,o,m,e,qs)
part('quiver_void',lx([(263,qs(262,-3)),(264.5,qs(262,-3))]),'void'); qb('quiver_lip',260,9,4.0,'leather_dark',3); qb('quiver_mouth',238,30,1.8,'leather_dark',1.2)
part('quiver_cap',lx([(-338,qs(-330,-15)),(-336,qs(-330,-6)),(-331,qs(-330,1.5)),(-318,qs(-320,2.6)),(-296,qs(-296,2.4)),(-294,qs(-294,.4))]),'leather_dark'); qb('quiver_cap_ring',-296,5,4.0,'brass')
for i,x in enumerate((-190,150)): qb(f'quiver_strap_{i}',x,17,2.6,'leather_dark',1.0)
fr=lambda x,z:QY-sitp(x,QS)[0]*max(0,1-abs(z/sitp(x,QS)[1])**2.25)**(1/2.25)
raw('_riv = sphere(3.2,segs=14,rings=6) | scale(1,1,0.6) | add(cyl(4.3,0.8,segs=16,z0=-0.4)) | mat("brass", metallic=1)')
inst('_riv','mouth_riv',[(238,fr(238,z)-2.0,QZ+z) for z in(-34,-17,0,17,34)],[(90,0,0)]*5); inst('_riv','cap_riv',[(-308,fr(-308,z)-2.6,QZ+z) for z in(-20,0,20)],[(90,0,0)]*3)
def buckle(n,x,z,o):
    y=fr(x,z)-o; T=lambda e:f'({e}) | move({x},{f(y)},{QZ+z})'
    part(f'{n}_frame',T('exzb(rect2d(27,25,r=4,segs=4) | cut2d(rect2d(18,16,r=2.4,segs=3)), -4.6, -.6, .9, 2)'),'brass'); part(f'{n}_pin',T('rbox(3,2.4,22,1,0,-4.4,0,1) | add(cyl(1.6,1,segs=8)) | add(cx(1.9,-11.5,11.5,-2.4,-9.8,12))'),'steel')
    part(f'{n}_keeper',T('rbox(21,5.6,5,1.2,0,-1.8,19.5,2)'),'leather_dark'); part(f'{n}_tail',T('exzb([(-7.6,11),(7.6,11),(7.6,31),(4,37),(-4,37),(-7.6,31)], -3.6, -.2, .7, 1)'),'leather_dark')
buckle('buckle_a',-190,-6,2.6); buckle('buckle_b',150,-6,2.6)
# pouch on the face with a flap, toggle and studs
part('pouch',f'exzb(rect2d(118,62,at=(-22,{QZ-2}),r=8,segs=4), {QY-49}, {QY-24}, 4, 3)','leather_dark'); part('pouch_flap',f'exzb([(-85,{QZ+33}),(41,{QZ+33}),(41,{QZ+4}),(24,{QZ-9}),(-6,{QZ-15}),(-22,{QZ-20}),(-38,{QZ-15}),(-68,{QZ-9}),(-85,{QZ+4})], {QY-53}, {QY-47}, 1.6, 2)','leather')
part('pouch_toggle',f'cx(4.2,-34,-10,{QY-57.4},{QZ-13},14) | bevel(all,1.6,segs=2)','horn'); part('pouch_loop',f'torus(6.4,1.3,segs=20,rings=6) | rot(90,0,0) | scale(.7,1,1.5) | move(-22,{QY-54.6},{QZ-15})','thread')
inst('_riv','pouch_riv',[(x,QY-53,QZ+z) for x,z in((-78,26),(34,26),(-78,6),(34,6))],[(90,0,0)]*4)
# shoulder strap
PATH={}
q=spl([(-190,QY+4,QZ-41),(-176,QY+6,QZ-62),(-120,QY+8,QZ-84),(-30,QY+8,QZ-93),(60,QY+8,QZ-88),(128,QY+6,QZ-68),(150,QY+4,QZ-47)],46); PATH['sling']=q; part('sling',f'sweep(rect2d(20,3,r=.9,segs=2), {pts(q)}, up=(0,1,0))','leather')
for i,(x,z) in enumerate(((-190,-43),(150,-49))): part(f'sling_ring_{i}',f'torus(10,2.0,segs=28,rings=8) | rot(90,0,0) | move({x},{QY+1},{QZ+z-3})','brass')
c=q[22]; part('sling_pad',f'sweep(rect2d(28,6.4,r=2.4,segs=2), {pts([(a,b_,c_) for a,b_,c_ in q[13:32]])}, up=(0,1,0))','leather_dark')
part('sling_studs','union(['+', '.join(f'sphere(2.2,segs=10,rings=6) | move({f(q[i][0])},{f(q[i][1]-1.8)},{f(q[i][2])})' for i in(4,6,8,10,35,37,39,41))+'])','brass')
# fleece lining at the mouth
rng=np.random.default_rng(4); a_=np.linspace(0,2*math.pi,30,endpoint=False)
part('fleece','union(['+', '.join(f'icosphere({f(5.2+rng.random()*2.6)},subdiv=1) | scale(1.1,1,1) | move({f(266+rng.random()*4)},{f(QY+31.5*math.copysign(abs(math.cos(a))**.89,math.cos(a)))},{f(QZ+44.5*math.copysign(abs(math.sin(a))**.89,math.sin(a)))})' for a in a_)+'])','wool')
# ---- arrows --------------------------------------------------------------------------------------------
AR=[]
def arrow(n,x0,x1,y,z,roll,col,head,rz=0,back=False):
    "shaft along +X from the head at x0 to the nock at x1 (nock end at +X when back is False)"
    T=lambda e:f'({e}) | rot({roll},0,0) | rot(0,{rz},0) | move({f((x0+x1)/2)},{f(y)},{f(z)})'; L_=(x1-x0)/2; AR.append((n,x0,x1,y,z,roll,rz))
    k=max(1,round(2*L_/330))
    for i in range(k): a,b=-L_+2*L_*i/k,-L_+2*L_*(i+1)/k; part(f'{n}_shaft{i}',T(f'cx(4.3,{f(a)},{f(b)},0,0,14)'),'ashwood')
    part(f'{n}_nock',T(f'cx(5.0,{f(L_-3)},{f(L_+15)},0,0,16) | bevel(all,1.6,segs=2) | cut(box(16,2.9,16,at=({f(L_+14)},0,0)))'),'horn')
    fp=[(L_-104,4),(L_-92,7.6),(L_-60,12.6),(L_-26,16.4),(L_-13,16.0),(L_-8,12),(L_-9,4)]; vz=', '.join(f'(box({w},4,{h}) | rot(0,{g},0) | move({f(x)},0,{f(zq)}))' for x,zq,w,h,g in((L_-72,11.4,1.3,7,34),(L_-41,14.6,1.5,8,30)))
    part(f'{n}_fletch_a',T(f'exz({pts(fp)}, -.45, .45) | cut([{vz}])'),'feather_cock'); part(f'{n}_fletch_b',T('union(['+', '.join(f'(exz({pts(fp)}, -.45, .45) | cut([{vz}]) | rot({r},0,0))' for r in(120,240))+'])'),col)
    part(f'{n}_bind',T(f'union([cx(5.0,{f(L_-110)},{f(L_-101)},0,0,16), cx(5.0,{f(L_-9)},{f(L_-3.4)},0,0,16)])'),'thread')
    if head: 
        part(f'{n}_socket',T(f'revolve([(0,0),(3.4,0),(4.4,14),(5.6,34),(5.8,36),(0,36)],segs=16) | rot(0,90,0) | move({f(-L_-30)},0,0)'),'iron')
        if head=='broad': part(f'{n}_head',T(f'exzb({pts([(-L_-72,0),(-L_-58,7.4),(-L_-34,13.4),(-L_-10,17.4),(-L_-21,5.2),(-L_-21,-5.2),(-L_-10,-17.4),(-L_-34,-13.4),(-L_-58,-7.4)])}, -2.0, 2.0, 1.3, 1)'),'iron')
        else: part(f'{n}_head',T('loft(['+','.join(f'({f(h)},{pts([(r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,2*math.pi,4,endpoint=False)])})' for h,r in((0,.3),(26,4.4),(46,6.0),(54,4.0),(58,3.2)))+f']) | rot(0,90,0) | move({f(-L_-88)},0,0)'),'iron')
for i,(dy,dz,x1,r) in enumerate([(-13,-26,452,20),(12,-29,430,75),(-4,-9,468,-12),(16,-4,441,50),(-15,10,436,100),(8,17,474,5),(-6,32,448,140)]): arrow(f'qa{i}',250,x1,QY+dy,QZ+dz,r,'feather' if i%3 else 'feather_grey',None,rz=0)
arrow('loose_a',-330,330,2,-238,15,'feather','broad',1.2); arrow('loose_b',-300,360,2,-448,0,'feather_grey','bodkin',-1.6)
if __name__=='__main__': out(os.path.dirname(os.path.abspath(__file__))+'/longbow.sculta')
