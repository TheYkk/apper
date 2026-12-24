import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_set2'))
from gen2 import *
W('# Manhole: cast iron cover (own mesh, lifts out) in its frame, brick neck, cut-out piece of road. Metres, Z up. Road surface z = 0.24')
rg=random.Random(11); T=.240
def ang(a): return math.radians(a)
# ---- road block with a broken outline
nN=96; h0=.560
def out(z,j,ins=0,seed=0):
    r=random.Random(seed); o=[]; base=rrect(h0-ins,h0-ins,.030,1); per=[]
    P=[]
    for i in range(nN):
        t=i/nN*4; s=int(t); u=(t-s)*2-1; x,y=[(1,u),(-u,1),(-1,-u),(u,-1)][s]; k=1-.05*max(0,abs(u)-.8)/.2
        w=.010*math.sin(i*.55+1)+.007*math.sin(i*1.31+2)+.005*math.sin(i*2.7); q=(h0-ins+w+r.uniform(-j,j))*k; P.append((x*q,y*q))
    return P
W('_bore = cyl(0.3620,1,segs=64)','_bore2 = cyl(0.3700,1,segs=64)')
loops('road_base',[(0,out(0,.010,.006,1)),(.050,out(0,.013,.0,2)),(.105,out(0,.010,.004,3)),(.140,out(0,.008,.012,4))],'subbase',' | cut(_bore2)')
loops('road_binder',[(.138,out(0,.006,.012,5)),(.165,out(0,.007,.004,6)),(.192,out(0,.005,.010,7))],'binder',' | cut(_bore2)')
loops('road_top',[(.191,out(0,.004,.016,8)),(.215,out(0,.005,.006,9)),(.234,out(0,.004,.010,10)),(T,out(0,.004,.018,10))],'asphalt',' | cut(cyl(0.455,0.2,segs=80,at=(0,0,0.30))) | cut(_bore2)')
# repair collar of darker asphalt around the frame, sunk and lumpy
co=[]; 
for z,q in((.200,.459),(.2365,.4555),(.2395,.450)): co.append((z,[((q+.0025*math.sin(i*.9)+.003*math.sin(i*.37+1))*math.cos(2*pi*i/80),(q+.0025*math.sin(i*.9)+.003*math.sin(i*.37+1))*math.sin(2*pi*i/80)) for i in range(80)]))
loops('road_patch',co,'patch',' | cut(_bore2)')
# loose stones broken off the edges
for k in range(4):
    r=random.Random(40+k); W(f'_st{k} = icosphere(1,subdiv=1) | scale({r.uniform(.8,1.2):.2f},{r.uniform(.6,.9):.2f},{r.uniform(.5,.7):.2f})  | mat("stone")')
for k in range(4):
    A=[];Ro=[];S=[]
    for i in range(9):
        a=rg.uniform(0,2*pi); q=rg.uniform(.47,.70); x,y=q*math.cos(a),q*math.sin(a)
        if max(abs(x),abs(y))>.52: x*=.8;y*=.8
        if math.hypot(x,y)<.375: continue
        s=rg.uniform(.0025,.0060); A.append((x,y,T+s*.35)); Ro.append((rg.uniform(-20,20),rg.uniform(-20,20),rg.uniform(0,360))); S.append((s,s,s))
    inst(f'grit_{k}',f'_st{k}',A,Ro,S)
# ---- brick neck and mortar
W('neck_mortar = pipe(0.3660,0.3010,0.1360,segs=64,z0=0) | mat("mortar")')
W('_brick = box(0.094,0.062,0.0370) | bevel(all,0.0035) | mat("brick")')
for c in range(3):
    A=[];Ro=[]
    for i in range(18): a=360/18*(i+.5*(c%2)); q=.3290+rg.uniform(-.0035,.0035); A.append((q*math.sin(ang(a)),-q*math.cos(ang(a)),.0225+c*.0455)); Ro.append((rg.uniform(-1.5,1.5),rg.uniform(-1.5,1.5),a+rg.uniform(-1.5,1.5)))
    inst(f'neck_brick_{c}','_brick',A,Ro)
tube('neck_rung',cat([(-.130,.330,.085),(-.130,.280,.085),(-.100,.236,.080),(0,.230,.078),(.100,.236,.080),(.130,.280,.085),(.130,.330,.085)],4),.0110,'rung',12,1)
W('neck_rung_grip = union([cyl(0.0135,0.006,segs=12,axis="x",at=(-0.075+0.015*i,0.2325,0.0785)) for i in range(11)]) | mat("rung", metallic=1)')
# ---- frame
fr=[(.3020,.128),(.3700,.128),(.3700,.150),(.3560,.160),(.3530,.200),(.3560,.222),(.3720,.230),(.3745,.2330),(.3745,.2410),(.3720,.2432),(.3280,.2432),(.3258,.2412),(.3240,.2060),(.3225,.1985),(.3020,.1985)]
rev('frame_ring',fr,'iron_frame',96,1)
W('frame_ribs = union([box(0.0180,0.0090,0.0036) | bevel(top_rim,0.0012) | move(0.3500,0,0.2442) | rot(0,0,i*7.5) for i in range(48) if i%12!=6]) | mat("iron_frame", metallic=1)')
W('frame_lugs = union([box(0.034,0.050,0.0052) | bevel(top_rim,0.0015) | move(0.3500,0,0.2435) | rot(0,0,i*90+45) for i in range(4)]) | mat("iron_frame", metallic=1)')
boltdef('_bolt',.0085,'bolt'); inst('frame_bolts','_bolt',[(.350*math.cos(ang(a)),.350*math.sin(ang(a)),.2455) for a in(45,135,225,315)],[(0,0,17*k) for k in range(4)])
# ---- cover. Rotated 23 degrees so the road paint no longer lines up
CT=.2405; RT=23
cr=f' | rot(0,0,{RT})'
pr=[(0,.2040),(.2900,.2040),(.3165,.2000),(.3195,.2015),(.3222,.2385),(.3205,CT+.0002),(.3180,CT+.0035),(.3060,CT+.0035),(.3040,CT),(.2560,CT),(.2545,CT+.0030),(.2485,CT+.0030),(.2470,CT),(.0880,CT),(.0865,CT+.0030),(.0815,CT+.0030),(.0800,CT),(0,CT)]
holes=' | cut([cyl(0.0085,0.2,segs=16,at=(0.2280*cos(i*pi/4+0.3927),0.2280*sin(i*pi/4+0.3927),0.24)) for i in range(8)])'
keys=' | cut([box(0.062,0.026,0.020,at=(s*0.2780,0,0.2440)) | bevel(vertical,0.010,segs=2) for s in [-1,1]]) | cut([box(0.030,0.0125,0.2,at=(s*0.2780,0,0.24)) for s in [-1,1]]) | cut([cyl(0.0185,0.012,segs=28,at=(0.28*cos(a*pi/180),0.28*sin(a*pi/180),0.2410)) for a in [22,202]])'
rev('cover_plate',pr,'iron',96,1,post=holes+keys+cr)
# raised lettering
def arc(n,txt,q,h,a0,flip=False,d=.0036,tr=1.06):
    G=[glyph(c,h,d) if c!=' ' else (None,h*.36) for c in txt]; x=-sum(w for _,w in G)*tr/2; parts=[]
    for g,w in G:
        w*=tr; an=(x+w/2)/q; x+=w
        if g is None: continue
        th=ang(a0)-an if not flip else ang(a0)+an; rz=math.degrees(th)-90 if not flip else math.degrees(th)+90
        parts.append(f'{g} | rot(0,0,{rz:.3f}) | move({q*math.cos(th):.5f},{q*math.sin(th):.5f},{CT-.0004:.5f})')
    for k,p_ in enumerate(parts): W(f'cover_{n}_{k} = {p_}{cr} | mat("iron", metallic=1)')
arc('text_top','CITY OF MERIDIAN',.2800,.0300,90); arc('text_bot','STORM DRAIN',.2800,.0300,270,True)
arc('text_hub','HALVORN IRON WORKS',.0700,.0105,90,d=.0024); arc('text_hub2','1987',.0700,.0105,270,True,d=.0024)
W(f'cover_stars = union([extrude2d([(0.0085*(1 if i%2==0 else 0.42)*sin(i*pi/5),0.0085*(1 if i%2==0 else 0.42)*cos(i*pi/5)) for i in range(10)],0,0.0036) | move(0.28*cos(a*pi/180),0.28*sin(a*pi/180),{CT-.0003}) for a in [164,344]]){cr} | mat("iron", metallic=1)')
# crest: waves, drop and a fish in the hub
W(f'cover_waves = union([sweep(rect2d(0.0040,0.0040), [(-0.046+0.004*i,-0.020-0.011*k+0.0035*sin(i*0.9+k),{CT+.0008}) for i in range(24) if (-0.046+0.004*i)**2+(-0.020-0.011*k)**2<0.0535**2]) for k in range(3)]){cr} | mat("iron", metallic=1)')
W(f'cover_drop = extrude2d([(0.0,0.050),(0.010,0.034),(0.0175,0.020),(0.0190,0.010),(0.0150,0.000),(0.0080,-0.0055),(0,-0.0070),(-0.0080,-0.0055),(-0.0150,0.000),(-0.0190,0.010),(-0.0175,0.020),(-0.010,0.034)][::1],0,0.0040) | move(0,0,{CT-.0004}){cr} | mat("iron", metallic=1)' .replace('[::1]',''))
# tread studs: hex lattice of lozenges, directions alternate
W('_stud = box(0.0225,0.0100,0.0046) | bevel(vertical,0.0032) | bevel(top_rim,0.0014) | mat("iron", metallic=1)')
A=[];Ro=[]; c,s=math.cos(ang(RT)),math.sin(ang(RT))
for i in range(-14,15):
    for j in range(-14,15):
        x,y=i*.0190,j*.0190; q=math.hypot(x,y)
        if not .0990<q<.2330 or any(math.hypot(x-.228*math.cos(k*pi/4+.3927),y-.228*math.sin(k*pi/4+.3927))<.0215 for k in range(8)): continue
        A.append((x*c-y*s,x*s+y*c,CT+.0014)); Ro.append((0,0,RT+(45 if (i+j)%2 else -45)))
print('studs',len(A)); h=len(A)//2; 
if len(A)>250: inst('cover_studs_a','_stud',A[:h],Ro[:h]); inst('cover_studs_b','_stud',A[h:],Ro[h:])
else: inst('cover_studs','_stud',A,Ro)
W(f'cover_vent_rims = union([pipe(0.0145,0.0088,0.0040,segs=20,at=(0.2280*cos(i*pi/4+0.3927),0.2280*sin(i*pi/4+0.3927),{CT+.0010})) | bevel(all,0.0008) for i in range(8)]){cr} | mat("iron", metallic=1)')
q=[(.280*math.cos(ang(k)),.280*math.sin(ang(k))) for k in(22,202)]; A=[(x*c-y*s,x*s+y*c,.2350) for x,y in q]
W('_lock = cyl(0.0165,0.0040,segs=28,z0=0) | bevel(top_rim,0.0008) | add(cyl(0.0098,0.0062,segs=5,z0=0.003) | bevel(top_rim,0.001)) | mat("bolt", metallic=1)'); inst('cover_locks','_lock',A,[(0,0,20),(0,0,55)])
# ribs below
W(f'cover_under = union([box(0.260,0.012,0.040) | bevel(all,0.002) | move(0.155,0,0.1860) | rot(0,0,i*45) for i in range(8)] + [pipe(0.166,0.154,0.034,segs=48,at=(0,0,0.189)), cyl(0.036,0.044,segs=32,at=(0,0,0.184)), pipe(0.284,0.272,0.030,segs=64,at=(0,0,0.190))]){cr} | mat("iron", metallic=1)')
# ---- street litter: leaves, bottle cap, cigarette ends, crushed can
def leaf(n,x,y,z,L,a,seed,mt='leaf'):
    r=random.Random(seed); G=[]; m=9; ph=r.uniform(0,6); cu=r.uniform(.10,.22)
    w=lambda t:(math.sin(pi*min(1,t**.75))*.36+.03*math.sin(t*22+ph)*math.sin(pi*t))*(t<.999)+.006
    for j in range(5):
        v=(j-2)/2; row=[]
        for i in range(m+1):
            t=i/m; X=(t-.5)*L; Y=v*w(t)*L; Z=abs(v)**1.5*w(t)*L*.22+cu*.7*L*(2*t-1)**2*(.6+.4*math.sin(ph))+.003*L*math.sin(9*t+v); ca,sa=math.cos(ang(a)),math.sin(ang(a)); row.append((x+X*ca-Y*sa,y+X*sa+Y*ca,z+.0008+Z))
        G.append(row)
    sheet(n,G,mt,.0006)
for i,(x,y,z,L,a) in enumerate(((.415,-.330,.2405,.085,25),(.345,-.395,.2405,.070,110),(-.440,.200,.2405,.078,200),(.330,.150,.2465,.066,300),(-.120,-.455,.2400,.072,160),(.180,.470,.2400,.080,75),(-.175,.060,.2470,.074,40))): leaf(f'leaf_{i}',x,y,z,L,a,i+3)
W('cap = revolve([(0,0.0050),(0.0105,0.0050),(0.0128,0.0040),(0.0136,0.0000),(0.0142,0.0000),(0.0135,0.0046),(0.0108,0.0060),(0,0.0060)],segs=42) | cut([box(0.004,0.0016,0.0060) | move(0.0148,0,0) | rot(0,0,i*360/21) for i in range(21)]) | rot(8,-6,0) | move(-0.4350,-0.2300,0.2415) | mat("cap", metallic=1)')
for i,(x,y,a) in enumerate(((-.400,-.300,30),(-.455,-.330,-50),(.452,.260,80))): W(f'cig_{i} = cyl(0.0040,0.021,segs=12,axis="x",at=(-0.0105,0,0)) | mat("cig_filter")',f'cig_paper_{i} = cone(0.0039,0.0036,0.011,segs=12) | rot(0,{84+i*3},0) | move(0.0055,0,-0.0002) | mat("cig_paper")'); O[-2]=O[-2].replace(' | mat',f' | rot(0,0,{a}) | move({x},{y},0.2440) | mat'); O[-1]=O[-1].replace(' | mat',f' | rot(0,0,{a}) | move({x},{y},0.2440) | mat')
flush('manhole_cover')
