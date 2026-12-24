import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_set2'))
from gen2 import *
W('# Street litter bin: flared steel slats, liner with a full bag, rain bonnet with ash tray, rubbish. Metres, Z up, front = -Y.')
rg=random.Random(5); NS=36; Z0=.105
# slat profile (radius, z): straight, flared lip rolling outwards
prof=[(.268,.150),(.270,.200),(.274,.330),(.278,.460),(.283,.590),(.291,.690),(.305,.770),(.326,.832),(.346,.868),(.358,.880),(.368,.876)]
def rad(z):
    for (a,b),(c,d) in zip(prof,prof[1:]):
        if b<=z<=d: return a+(c-a)*(z-b)/(d-b)
    return prof[0][0]
def dint(a,z):      # someone kicked it, and a car touched it
    d=0
    for A,Z,h,w,l in((-25,.42,.030,24,.17),(118,.62,.022,20,.16),(200,.36,.016,18,.14)): u=((a-A+180)%360-180)/w; v=(z-Z)/l; d+=h*max(0,1-math.hypot(u,v))**1.2
    return d
hw=.0165
for i in range(NS):
    a=360/NS*(i+.5); c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); G=[[],[],[]]; tw=rg.uniform(-.02,.02)*0
    for r,z in prof:
        rr=r-dint(a,z); w=hw*(1 if z<.7 else 1+.18*(z-.7)/.18)
        for k,u in enumerate((-w,0,w)): x,y=u,-rr; G[k].append((x*c-y*s,x*s+y*c,z))
    sheet(f'slat_{i:02d}',[G[0],G[1],G[2]],'steel_paint',.0046)
def hoop(n,z,off,h,t,mat='steel_paint',seg=72,metal=0):
    P=[]
    for i in range(seg): a=360*i/seg; r=rad(z)-dint(a,z)+off; P.append((r*math.sin(math.radians(a)),-r*math.cos(math.radians(a)),z))
    W(f'{n} = sweep(rect2d({t},{h}), {L3(P)}, closed=true, up=(0,0,1)) | mat("{mat}"{", metallic=1" if metal else ""})')
hoop('hoop_low',.185,-.0055,.038,.0060); hoop('hoop_mid',.500,-.0055,.034,.0060); hoop('hoop_up',.735,-.0055,.030,.0060); hoop('hoop_belt',.560,.0050,.010,.0050)
rev('rim_ring',[(.3630,.8690),(.3690,.8630),(.3780,.8630),(.3830,.8690),(.3830,.8770),(.3780,.8830),(.3690,.8830),(.3640,.8780)],'steel_paint',72)
# rivets where slats meet hoops
W('_riv = sphere(0.0056,segs=8,rings=5) | scale(1,1,0.55) | mat("steel_paint")')
for n,z in(('low',.185),('mid',.500),('up',.735)):
    A=[];Ro=[]
    for i in range(NS): a=360/NS*(i+.5); r=rad(z)-dint(a,z)+.0026; A.append((r*math.sin(math.radians(a)),-r*math.cos(math.radians(a)),z)); Ro.append((90,0,a))
    inst(f'rivets_{n}','_riv',A,Ro)
# floor pan, pedestal, base plate
rev('floor_pan',[(0,.128),(.262,.128),(.2665,.132),(.2665,.162),(.2625,.162),(.2590,.138),(0,.138)],'steel_paint',56)
rev('pedestal',[(.150,.050),(.150,.062),(.128,.068),(.112,.082),(.105,.104),(.112,.120),(.135,.129),(0,.129),(0,.050)],'steel_paint',40)
W('pedestal_ribs = union([box(0.0070,0.085,0.058) | bevel(all,0.0015) | move(0,-0.165,0.099) | rot(0,0,i*60+30) for i in range(6)]) | mat("steel_paint")')
rev('base_plate',[(0,.040),(.200,.040),(.204,.043),(.204,.049),(.201,.052),(0,.052)],'steel_paint',48)
boltdef('_nut',.0135,'anchor',stud=True); inst('anchor_nuts','_nut',[(.178*math.sin(a),-.178*math.cos(a),.052) for a in(0,pi/3*2,pi/3*4)],[(0,0,10),(0,0,37),(0,0,71)])
# concrete pad: broken paver
def pad(h,j,sd):
    r=random.Random(sd); P=rrect(h,h,.030,3); o=[]; n=len(P)
    for i in range(n):
        a,b=P[i],P[(i+1)%n]; m=max(1,int(math.dist(a,b)/.06))
        for k in range(m): t=k/m; q=1+r.uniform(-j,j); o.append(((a[0]+(b[0]-a[0])*t)*q,(a[1]+(b[1]-a[1])*t)*q))
    return o
loops('pad',[(0,pad(.330,.006,3)),(.030,pad(.332,.005,3)),(.0385,pad(.326,.004,3)),(.0410,pad(.318,.003,3))],'concrete')
# door with hinge and lock on the front-right: frame strip outside the slats
def arcbox(n,a0,a1,z0,z1,off,t,mat,k=8,metal=0,bev=0):
    G=[]
    for z in [z0+(z1-z0)*j/6 for j in range(7)]:
        row=[]
        for i in range(k+1): a=a0+(a1-a0)*i/k; r=rad(z)-dint(a,z)+off; row.append((r*math.sin(math.radians(a)),-r*math.cos(math.radians(a)),z))
        G.append(row)
    sheet(n,G,mat,t)
arcbox('sign_plate',-21,21,.585,.700,.0095,.0030,'sign'); arcbox('sign_back',-22.5,22.5,.578,.707,.0062,.0030,'steel_paint')
arcbox('recycle_plate',165,195,.585,.700,.0090,.0026,'sign2')
inst('sign_rivets','_riv',[((rad(z)+.0118)*math.sin(math.radians(a)),-(rad(z)+.0118)*math.cos(math.radians(a)),z) for a in(-19.5,19.5) for z in(.594,.691)],[(90,0,a) for a in(-19.5,19.5) for z in(0,1)],[(.75,.75,.75)]*4)
# ---- liner and bag
def rib(z): return .0022*(1 if (z*26)%1<.4 else 0)
rev('liner',[(.2300,.140),(.2350,.142),(.2400,.180),(.2430,.300),(.2460,.301),(.2470,.312),(.2440,.313),(.2480,.480),(.2510,.481),(.2520,.492),(.2490,.493),(.2560,.740),(.2620,.800),(.2700,.812),(.2700,.818),(.2580,.818),(.2500,.740),(.2350,.200),(.2300,.150)],'liner',56)
def bagloop(r,z,am,zz,f1,f2,sd,n=72): 
    return [((r+am*(math.sin(f1*t+sd)+.7*math.sin(f2*t+sd*2.3)))*math.sin(t),-(r+am*(math.sin(f1*t+sd)+.7*math.sin(f2*t+sd*2.3)))*math.cos(t),z+zz*(math.sin(f2*t*.5//1*1+sd)*0+math.sin(f1*t*.6//1*0+3*t+sd)+.6*math.sin(5*t+sd))) for t in [2*pi*i/n for i in range(n+1)]]
def cyc(L): L[-1]=L[0]; return L
bag=[cyc(bagloop(*q)) for q in((.292,.690,.0060,.0260,13,29,1.),(.290,.722,.0055,.0120,13,29,1.1),(.2850,.765,.0045,.0050,13,29,1.2),(.2820,.805,.0035,.002,13,31,1.3),(.2760,.828,.0025,.002,11,31,1.5),(.2640,.832,.0022,.002,11,31,1.6),(.2500,.815,.0035,.003,11,27,1.8),(.2440,.770,.0050,.005,11,27,2.),(.2360,.715,.0080,.008,9,23,2.2),(.2200,.690,.0100,.010,9,23,2.4))]
bag=[[(x*min(1,(rad(z)-.012)/math.hypot(x,y)) if math.hypot(x,y)>rad(z)-.012 else x, y*min(1,(rad(z)-.012)/math.hypot(x,y)) if math.hypot(x,y)>rad(z)-.012 else y,z) for x,y,z in L] for L in bag]
sheet('bag',bag,'bag',.0010)
# rubbish mound under everything
md=[]
for r in(.236,.19,.14,.09,.045,.004): md.append(cyc([(r*math.sin(t),-r*math.cos(t),.690+.075*(1-(r/.24)**2)+.014*math.sin(3*t+r*40)*(r/.2)+.010*math.sin(7*t+r*70)) for t in [2*pi*i/40 for i in range(41)]]))
sheet('mound',md,'mound',.002)
def crump(n,R,at,mat,sd,sc=(1,1,1),seg=14,j=.20):
    r=random.Random(sd); L=[]; m=9; off=[r.uniform(0,6) for _ in range(8)]
    for k in range(m):
        ph=-pi/2+pi*(k+.5)/m; z=R*math.sin(ph); q=R*math.cos(ph); L.append((z*sc[2],[((q*(1+j*math.sin(3*t+off[0]+k)+j*.8*math.sin(5*t+off[1]-k*1.7)+r.uniform(-j,j)*.6))*math.cos(t)*sc[0],(q*(1+j*math.sin(3*t+off[0]+k)+j*.8*math.sin(5*t+off[1]-k*1.7)+r.uniform(-j,j)*.6))*math.sin(t)*sc[1]) for t in [2*pi*i/seg for i in range(seg)]]))
    loops(n,L,mat,f' | rot({r.uniform(-60,60):.0f},{r.uniform(-60,60):.0f},{r.uniform(0,360):.0f}) | move({at[0]},{at[1]},{at[2]})')
crump('trash_paper_a',.042,(-.115,-.120,.785),'paper',1); crump('trash_wrap_a',.040,(.150,.070,.775),'wrap_red',2,(1.2,.9,.7)); crump('trash_paper_b',.036,(-.040,.165,.785),'paper',3,(1.2,1,.8)); crump('trash_foil',.030,(.055,-.185,.765),'foil',4)
crump('trash_bag',.062,(-.150,.060,.775),'bag_white',9,(1.1,1,.8),16,.12)
def cup(n,at,rot,s=1,crush=0,mat='cup'):
    P=f' | scale({s},{s},{s}) | rot({rot[0]},{rot[1]},{rot[2]}) | move({at[0]},{at[1]},{at[2]})'
    W(f'{n}_body = revolve([(0,0.002),(0.0290,0.002),(0.0290,0),(0.0305,0),(0.0420,0.1080),(0.0436,0.1088),(0.0436,0.1112),(0.0415,0.1112),(0.0296,0.006),(0,0.006)],segs=32){P} | mat("{mat}")')
    W(f'{n}_lid = revolve([(0,0.1165),(0.0340,0.1165),(0.0350,0.1205),(0.0385,0.1205),(0.0400,0.1130),(0.0450,0.1120),(0.0455,0.1080),(0.0440,0.1080),(0.0430,0.1105),(0,0.1105)],segs=32){P} | mat("cup_lid")')
    W(f'{n}_sleeve = revolve([(0.0345,0.030),(0.0362,0.030),(0.0412,0.078),(0.0396,0.078),(0.0345,0.030)],segs=32){P} | mat("card")')
cup('trash_cup_a',(.045,-.095,.775),(38,12,20)); cup('trash_cup_b',(-.165,-.030,.800),(100,0,60),.9)
def can(n,at,rot,mat):
    P=f' | rot({rot[0]},{rot[1]},{rot[2]}) | move({at[0]},{at[1]},{at[2]})'; L=[]
    r=random.Random(len(n)*7)
    pr=[(.0245,0),(.0270,.004),(.0325,.012),(.0330,.018),(.0330,.040),(.0330,.055),(.0330,.070),(.0330,.098),(.0325,.104),(.0275,.116),(.0268,.119),(.0275,.121)]
    for q,z in pr: d=max(0,1-abs(z-.055)/.035); L.append((z,[((q*(1-.32*d*max(0,math.cos(t-1)))+.0014*d*math.sin(6*t+z*200))*math.cos(t),(q*(1-.10*d)+.001*d*math.sin(5*t))*math.sin(t)) for t in [2*pi*i/28 for i in range(28)]]))
    loops(n,L,mat,' | cut(cyl(0.0255,0.004,segs=28,at=(0,0,0.1205)))'+P,1); W(f'{n}_tab = box(0.011,0.020,0.0012) | bevel(vertical,0.004,segs=2) | cut(cyl(0.0032,0.01,segs=10,at=(0,0.004,0))) | move(0,0.004,0.1200){P} | mat("alu", metallic=1)')
can('trash_can_a',(.110,-.060,.790),(70,20,0),'can_blue'); can('trash_can_b',(-.030,-.150,.770),(20,-65,30),'can_gold')
W('trash_bottle = revolve([(0,0),(0.0260,0),(0.0310,0.004),(0.0320,0.020),(0.0300,0.030),(0.0320,0.040),(0.0300,0.055),(0.0320,0.070),(0.0320,0.120),(0.0300,0.140),(0.0200,0.170),(0.0130,0.185),(0.0125,0.200),(0,0.200)],segs=28) | rot(62,0,-55) | move(-0.060,0.030,0.805) | mat("pet")','trash_bottle_cap = cyl(0.0150,0.016,segs=24,z0=0.196) | cut([box(0.0012,0.004,0.014,at=(0.0152*cos(i*pi/12),0.0152*sin(i*pi/12),0.206)) for i in range(24)]) | rot(62,0,-55) | move(-0.060,0.030,0.805) | mat("cap_red")')
# newspaper roll standing in the opening, pizza box corner
W('trash_news = sweep(ellipse2d(0.030,0.021,segs=20), [(0.120,0.110,0.720),(0.150,0.140,0.800),(0.185,0.172,0.905),(0.194,0.180,0.930)]) | mat("news")')
W('trash_news_leaf = '+'sheet(['+','.join(L3([(.150+.030*u+.055*v*.6,.146+.052*u*.4+.040*v-.020*u*v,.800+.120*v+.012*math.sin(4*u+3*v)) for v in(0,.33,.66,1)]) for u in(-1,-.5,0,.5,1))+'],t=0.0012) | mat("news")')
box('trash_box',(.190,.190,.032),(-.080,.115,.800),'pizza',.0015,rot=(48,-14,25))
sheet('trash_peel',[[(.02+.055*math.cos(b)*t+.008*(s_)*(-math.sin(b))*(1-t),-.02+.055*math.sin(b)*t+.008*s_*math.cos(b)*(1-t),.838-.030*t*t-.0+.012*math.sin(t*pi)) for t in(0,.25,.5,.75,1)] for b,s_ in((0.2,-1),(0.2,1),(1.8,-1),(1.8,1),(3.4,-1),(3.4,1),(4.9,-1),(4.9,1))],'peel',.0016)
# ---- bonnet on three posts with ash tray
for i,a in enumerate((60,180,300)):
    r0=.2700; s,c=math.sin(math.radians(a)),-math.cos(math.radians(a)); P=[(r*s,r*c,z) for r,z in((.262,.740),(.2620,.820),(.2620,.930),(.2600,.985),(.2500,1.016),(.236,1.030))]
    W(f'post_{i} = sweep(rect2d(0.0060,0.030), {L3(P)}, up=({-c:.5f},{s:.5f},0)) | mat("steel_paint")')
rev('bonnet',[(.2950,1.0050),(.3000,1.0050),(.3020,1.0100),(.2980,1.0280),(.2830,1.0600),(.2520,1.0920),(.2050,1.1180),(.1500,1.1340),(.1180,1.1390),(.1160,1.1350),(.1480,1.1290),(.2010,1.1130),(.2470,1.0880),(.2780,1.0570),(.2930,1.0260),(.2965,1.0110),(.2930,1.0090)],'bonnet_paint',72)
rev('ash_tray',[(0,1.1180),(.1120,1.1180),(.1180,1.1240),(.1185,1.1440),(.1230,1.1470),(.1230,1.1510),(.1160,1.1510),(.1135,1.1470),(.1120,1.1330),(0,1.1330)],'stainless',56,1)
W('ash_sand = '+f'loft([(1.1320,{P2([(.1120*math.cos(2*pi*i/40),.1120*math.sin(2*pi*i/40)) for i in range(40)])}),(1.1395,{P2([((.108+.003*math.sin(i*1.7))*math.cos(2*pi*i/40),(.108+.003*math.sin(i*1.7))*math.sin(2*pi*i/40)) for i in range(40)])}),(1.1425,{P2([(.05*math.cos(2*pi*i/40),.045*math.sin(2*pi*i/40)) for i in range(40)])})]) | mat("sand")')
W('ash_grill = union([box(0.226,0.0035,0.0045,at=(0,y,1.1475)) for y in [-0.060,-0.030,0,0.030,0.060]] + [box(0.0035,0.226,0.0045,at=(0,0,1.1475))]) | intersect(cyl(0.1140,0.1,segs=48,at=(0,0,1.1475))) | mat("stainless", metallic=1)')
for i in range(9):
    a=rg.uniform(0,2*pi); r=rg.uniform(.02,.095); x,y=r*math.cos(a),r*math.sin(a); t=rg.uniform(20,85) if i<5 else rg.uniform(-10,10)+0; z=1.1430 if i<5 else 1.1455; L=rg.uniform(.012,.026); az=rg.uniform(0,360)
    if i<5: t=rg.uniform(55,88)
    pst=f' | rot(0,{90-t:.0f},{az:.0f}) | move({x:.4f},{y:.4f},{z})'
    W(f'cig_{i} = cyl(0.0039,0.020,segs=10,z0={L*.5:.4f}){pst} | mat("cig_filter")',f'cig_paper_{i} = cyl(0.0038,{L*.5+.004:.4f},segs=10,z0=-0.004){pst} | mat("cig_paper")')
boltdef('_bs',.0068,'zinc'); A=[];Ro=[]
for a in(60,180,300):
    for z in(.780,.810): r=.2590; A.append((r*math.sin(math.radians(a)),-r*math.cos(math.radians(a)),z)); Ro.append((-90,0,a))
    r=.2400; A.append((r*math.sin(math.radians(a)),-r*math.cos(math.radians(a)),1.0980)); Ro.append((0,0,20))
inst('post_bolts','_bs',A,Ro)
W('bonnet_text_ring = pipe(0.2985,0.2945,0.012,segs=72,at=(0,0,1.0120)) | mat("bonnet_paint")')
# security chain: bonnet to rim with a small padlock
P=cat([(.250,-.130,1.020),(.285,-.150,.985),(.318,-.165,.930),(.335,-.172,.880),(.345,-.170,.850)],5); O_=[];Ro=[]
W('_lk = sweep(circle2d(0.0017,segs=6), [(0.0048*cos(i*pi/6),(0.0052 if i<=6 else -0.0052)+0.0048*sin(i*pi/6),0) for i in range(12)], closed=true) | mat("zinc", metallic=1)')
import itertools
seg=[math.dist(a,b) for a,b in zip(P,P[1:])]; tot=sum(seg); n=int(tot/.0135); 
def along(d):
    for a,b,l in zip(P,P[1:],seg):
        if d<=l: return tuple(a[k]+(b[k]-a[k])*d/l for k in range(3)),tuple((b[k]-a[k])/l for k in range(3))
        d-=l
    return P[-1],tuple((P[-1][k]-P[-2][k])/seg[-1] for k in range(3))
def eul(d,roll):
    "euler xyz that turns +Y to d with roll about it"
    x=(d[1],-d[0],0); q=math.hypot(*x[:2]) or 1; x=(x[0]/q,x[1]/q,0); z=(x[1]*d[2]-x[2]*d[1],x[2]*d[0]-x[0]*d[2],x[0]*d[1]-x[1]*d[0]); c,s=math.cos(roll),math.sin(roll); X=[c*x[k]+s*z[k] for k in range(3)]; Zv=[-s*x[k]+c*z[k] for k in range(3)]
    R=[[X[k],d[k],Zv[k]] for k in range(3)]; b=math.asin(max(-1,min(1,-R[2][0]))); return tuple(math.degrees(v) for v in (math.atan2(R[2][1],R[2][2]),b,math.atan2(R[1][0],R[0][0])))
for i in range(n+1): p,d=along(tot*i/n); O_.append(p); Ro.append(eul(d,(i%2)*pi/2+.3))
inst('chain','_lk',O_,Ro)
W('padlock = box(0.030,0.012,0.026) | bevel(all,0.002,segs=2) | move(0.352,-0.172,0.822) | mat("brass", metallic=1)','padlock_shackle = sweep(circle2d(0.0024,segs=8), [(0.352+0.0095*cos(i*pi/10),-0.172,0.840+0.012*sin(i*pi/10)) for i in range(11)]) | add([cyl(0.0024,0.012,segs=8,at=(0.352+s*0.0095,-0.172,0.836)) for s in [-1,1]]) | mat("steel_bright", metallic=1)')
# litter that missed
crump('trash_paper_c',.030,(.262,-.255,.066),'paper',12,(1.2,1,.7),14,.12); can('trash_can_c',(-.285,-.200,.073),(90,0,35),'can_blue')
flush('trash_can')
