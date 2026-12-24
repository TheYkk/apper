import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from gen3 import *
W('# Concrete road barrier (safety shape), 3 m, broken corner with bare rebar, steel end loops, bolted warning board, sandbag and weeds. Metres, Z up, front = -Y, length along X.')
rg=random.Random(3); LX=1.500; H=.810
boltdef('_bolt',.0140,'zinc'); boltdef('_nut',.0140,'bolt',stud=True); boltdef('_bs',.0080,'zinc')
# half profile (y,z), front side, from the bottom to the top; dense enough to take chips
key=[(.290,0),(.300,.010),(.300,.075),(.292,.086),(.122,.320),(.112,.345),(.081,.790),(.071,.806),(.060,H)]
def dens(P,s):
    o=[]
    for a,b in zip(P,P[1:]):
        m=max(1,round(math.dist(a,b)/s)); o+=[(a[0]+(b[0]-a[0])*i/m,a[1]+(b[1]-a[1])*i/m) for i in range(m)]
    return o+[P[-1]]
hp=dens(key,.046); prof=[(-y,z) for y,z in hp]+[(y,z) for y,z in hp[::-1]]      # left side up, over the top, right side down
bot=[(hp[0][0]*(1-2*i/8),0) for i in range(1,8)]; prof=prof+bot; NP=len(prof)
# chips: (x, y, z, radius, depth) points on the surface pushed inwards along the local normal
CH=[(-.62,-.081,.80,.075,.030),(-.52,-.081,.80,.045,.018),(.10,-.081,.80,.050,.020),(.93,.081,.80,.090,.034),(.38,.081,.80,.040,.014),(-1.10,-.300,.04,.090,.030),(-.95,-.300,.02,.055,.020),(.62,-.300,.05,.070,.022),(.25,.300,.03,.100,.034),(-.72,.300,.05,.065,.022),(-.30,-.12,.33,.060,.010),(.80,-.115,.33,.085,.016),(1.46,-.24,.13,.085,.030),(1.48,.10,.50,.070,.026),(-1.48,-.09,.62,.070,.030),(-1.49,.26,.10,.080,.030),(-1.48,-.30,.05,.085,.040)]
def cen(p): return (0,.20) if p[1]<.33 else (0,p[1]-.03)
def brk(x):
    "height of the break surface at the right end"
    if x<1.02: return 9
    t=(x-1.02)/.48; return .81-.40*(t**.72)-.030*(fb(x*16,1,0,4)-.5)*2+.022*(fb(x*38,2,0,7)-.5)*2
xs=sorted({round(-LX+2*LX*i/46,4) for i in range(47)}|{round(1.02+.03*i,4) for i in range(17)}|{c[0]+d for c in CH for d in(-.03,0,.03) if abs(c[0]+d)<1.47}|{-1.494,1.494}); xs=[xs[0]]+[b for a,b in zip(xs,xs[1:]) if b-a>.0055]
if xs[-1]<LX-1e-4: xs.append(LX)
L=[]
for x in xs:
    P=[]; clip=[]; zb=brk(x); ed=.012 if abs(x)>LX-.001 else 0
    for i,(y,z) in enumerate(prof):
        cy,cz=cen((y,z)); nx,nz=cy-y,cz-z; l=math.hypot(nx,nz) or 1; d=.0016*(fb(x*9,y*9,z*9,2)-.5)*2+ed
        for a,b,c,r,dp in CH:
            q=math.sqrt((x-a)**2+(y-b)**2+(z-c)**2)/r
            if q<1.25: d+=dp*max(0,1-q**1.6*(.75+.6*fb(x*40,y*40,z*40,9)))
        Y,Z=y+nx/l*d,z+nz/l*d
        clip.append(z>.02 and Z>zb)
        if z==0: Z=0
        P.append((Y,max(0,Z)))
    I=[i for i,c in enumerate(clip) if c]
    if I:       # clipped points spread evenly over the rough break surface, front to back
        hy=.081+(.79-zb)*.031/.445 if zb>.345 else .122+(.320-zb)*.7265
        for k,i in enumerate(I):
            u=(k/(len(I)-1))*2-1 if len(I)>1 else 0; e=1-abs(u)**6; P[i]=(u*hy*(.985-.02*fb(x*50,u*3,3,3)),zb-.012*(1-e)+.035*u*.35+e*.034*(fb(x*30,u*4.5,0,12)-.5)*2+e*.016*(fb(x*70,u*9,1,13)-.5)*2)
    L.append((x,[(-Z,Y) for Y,Z in P]))      # loft axis z -> x after rot(0,90,0): (x,y,z)->(z,y,-x)
def ccw(Q): return Q if sum(Q[i][0]*Q[(i+1)%len(Q)][1]-Q[(i+1)%len(Q)][0]*Q[i][1] for i in range(len(Q)))>0 else Q[::-1]
cuts=','.join(f'box(0.300,1.2,0.150) | bevel(vertical,0.001) | move({x},0,0.005)' for x in(-.70,.70))
arch=[f'(extrude2d([(-0.165,-0.1),(0.165,-0.1),(0.165,0.045),(0.140,0.078),(0.105,0.090),(-0.105,0.090),(-0.140,0.078),(-0.165,0.045)],-0.6,0.6) | rot(90,0,0) | move({x},0,0))' for x in(-.70,.70)]
W(f'barrier_body = loft(['+','.join(f'({x:.4f},{P2(ccw(p))})' for x,p in L)+f']) | rot(0,90,0) | cut([{",".join(arch)}]) | cut(box(0.12,0.080,0.50,at=(-1.50,0,0.40))) | cut(box(0.12,0.080,0.30,at=(1.50,0,0.28))) | cut([cyl(0.045,0.10,segs=28,at=(x,0,0.80)) for x in [-0.75,0.55]]) | cut([cyl(0.0140,0.05,segs=16,axis="y",at=(x,s*0.0995,0.560)) for x in [-1.05,-0.35,0.35] for s in [-1,1]]) | mat("concrete")')
# tie hole plugs, lifting loops in their pockets
W('tie_plugs = union([cyl(0.0130,0.02,segs=16,axis="y",at=(x,s*0.0800,0.560)) for x in [-1.05,0.35] for s in [-1,1]]) | mat("mortar")')
for i,x in enumerate((-.75,.55)): tube(f'lift_loop_{i}',cat([(x-.026,0,.745),(x-.026,0,.790),(x-.018,.002,.814),(x,.003,.823),(x+.018,.002,.814),(x+.026,0,.790),(x+.026,0,.745)],4),.0065,'rebar',10,1)
# end connection loops and the drop pin on the left end
def loop(n,x,z,s,hw=.026,ln=.075,bend=0): tube(n,cat([(x-s*.09,-hw,z),(x,-hw,z),(x+s*ln*.7,-hw*.98,z+bend*.6),(x+s*ln,-hw*.45,z+bend),(x+s*ln*1.03,hw*.45,z+bend),(x+s*ln*.7,hw*.98,z+bend*.6),(x,hw,z),(x-s*.09,hw,z)],4),.0085,'rebar',12,1)
for k,z in enumerate((.255,.300,.520,.565)): loop(f'end_loop_l{k}',-1.442,z,-1,bend=(0,.006,-.010,.004)[k],ln=.125)
for k,z in enumerate((.240,.285)): loop(f'end_loop_r{k}',1.442,z,1,bend=(.004,-.030)[k],ln=.120)
W('drop_pin = cyl(0.0125,0.500,segs=20,z0=0.180) | bevel(bottom_rim,0.005) | add(cyl(0.0210,0.014,segs=20,z0=0.676)) | add(sweep(circle2d(0.0050,segs=10),[(-0.012,0,0.690),(-0.013,0,0.712),(0,0,0.728),(0.013,0,0.712),(0.012,0,0.690)])) | rot(0,1.5,0) | move(-1.533,0,0) | mat("pin", metallic=1)')
# rebar cage where the corner is gone
def rb(n,P,r=.0062):
    Q=cat(P,4); tube(n,Q,r,'rebar',10,1); d=[0]
    for a,b in zip(Q,Q[1:]): d.append(d[-1]+math.dist(a,b))
    m=int(d[-1]/.020); A=[];R=[]
    for i in range(1,m):
        s=d[-1]*i/m; j=max(k for k in range(len(d)) if d[k]<=s); j=min(j,len(Q)-2); t=(s-d[j])/max(d[j+1]-d[j],1e-9); a,b=Q[j],Q[j+1]; v=[b[c]-a[c] for c in range(3)]; l=math.sqrt(sum(q*q for q in v)); A.append(tuple(a[c]+v[c]*t for c in range(3))); R.append((14,90-math.degrees(math.asin(max(-1,min(1,v[2]/l)))),math.degrees(math.atan2(v[1],v[0]))))
    if A: inst(n+'_ribs','_rib',A,R)
W('_rib = cyl(0.0074,0.0030,segs=10) | mat("rebar", metallic=1)')
rb('rebar_top_f',[(1.02,-.045,.742),(1.16,-.046,.742),(1.30,-.050,.735),(1.42,-.060,.700),(1.52,-.085,.640),(1.560,-.105,.590)])
rb('rebar_top_b',[(1.02,.045,.742),(1.14,.045,.744),(1.26,.050,.760),(1.36,.060,.800),(1.43,.080,.855)])
rb('rebar_mid',[(1.14,-.070,.545),(1.36,-.074,.545),(1.47,-.080,.540),(1.57,-.094,.515)])
for k,(x,lean) in enumerate(((1.185,.010),(1.375,.050))): rb(f'rebar_hoop_{k}',[(x,-.078,.440),(x+lean*.5,-.064,.600),(x+lean,-.050,.725),(x+lean*1.1,-.030,.757),(x+lean*1.1,.030,.757),(x+lean,.050,.725),(x+lean*.5,.064,.600),(x,.078,.440)],.0055)
for k,(x,y,z) in enumerate(((1.190,-.047,.742),(1.190,.047,.746),(1.205,.0,.757))): W(f'tie_wire_{k} = torus(0.0095,0.0011,segs=14,rings=6) | rot({30+k*40},70,{20*k}) | move({x},{y},{z}) | mat("rebar", metallic=1)')
# rubble that fell off, stones, dust pile
def rock(n,x,y,z,s,seed,mt='rubble',sub=2):
    r=random.Random(seed); W(f'{n} = icosphere({s},subdiv={sub}) | scale({r.uniform(.9,1.35):.2f},{r.uniform(.7,1.):.2f},{r.uniform(.55,.8):.2f}) | deform("noise",amount={s*.55:.4f},scale={1.1/s:.2f},octaves=3,seed={seed}) | rot({r.uniform(-25,25):.0f},{r.uniform(-25,25):.0f},{r.uniform(0,360):.0f}) | move({x},{y},0) | align_z0({z}) | mat("{mt}")')
for k,(x,y,s) in enumerate(((1.66,-.20,.075),(1.58,-.36,.050),(1.76,-.05,.045),(1.42,-.42,.034),(1.70,.13,.055),(1.52,.36,.038),(1.80,-.33,.026),(1.63,-.47,.020),(1.33,-.37,.018))): rock(f'rubble_{k}',x,y,0,s,k+3,sub=2 if s>.03 else 1)
for k in range(3): W(f'_cr{k} = icosphere(1,subdiv=1) | scale(1.1,{.7+.1*k:.1f},{.55+.1*k:.2f}) | mat("rubble")')
for k in range(3):
    A=[];R=[];S=[]
    for i in range(22): a=rg.uniform(0,2*pi); q=abs(rg.gauss(0,.17)); s=rg.uniform(.003,.010); x,y=1.60+q*math.cos(a),-.12+1.3*q*math.sin(a); A.append((x,y,s*.75)); R.append((rg.uniform(-30,30),rg.uniform(-30,30),rg.uniform(0,360))); S.append((s,s,s))
    inst(f'crumbs_{k}',f'_cr{k}',A,R,S)
# ---- raised maker's text in a sunk panel on the front slope, date and weight at the back
def slope(z,y,s):   # upper web leans 4 degrees
    an=90-4; return (lambda x:f' | rot({an},0,0) | move({x:.5f},{y},{z})') if s<0 else (lambda x:f' | rot({an},0,0) | move({x:.5f},{y},{z}) | rot(0,0,180)')
fy=lambda z:-(.112-(z-.345)*.031/.445)
text('cast_a','HALVORN PRECAST',.0500,'concrete',lambda x:f' | rot(86,0,0) | move({x-.02:.4f},{fy(.470)+.0010:.4f},0.470)',.0052); text('cast_b','TB3-810   2350 KG',.0300,'concrete',lambda x:f' | rot(86,0,0) | move({x-.02:.4f},{fy(.415)+.0010:.4f},0.415)',.0045)
text('cast_c','MERIDIAN ROADS 1994',.0420,'concrete',lambda x:f' | rot(86,0,0) | move({x:.4f},{fy(.455)+.0010:.4f},0.455) | rot(0,0,180)',.0050)
# ---- bolted warning board on two steel uprights, front top
bz=1.010; ux=(-.98,.02); by=-.062
for i,x in enumerate(ux):
    W(f'board_post_{i} = extrude2d([(-0.030,0),(0.030,0),(0.030,0.028),(0.0255,0.028),(0.0255,0.0045),(-0.0255,0.0045),(-0.0255,0.028),(-0.030,0.028)],0.640,1.165) | move({x},0,0) | rot(0,0,0) | move(0,{-.092-.012:.4f},0) | rot(-1.2,0,0) | move(0,0.0166,0) | mat("galv", metallic=1)')
    W(f'board_base_{i} = box(0.120,0.0060,0.150) | bevel(all,0.0010) | rot(-4,0,0) | move({x},{fy(.680)-.0030:.4f},0.680) | mat("galv", metallic=1)'); inst(f'board_anch_{i}','_nut',[(x+a,fy(z)-.0060,z) for a in(-.043,.043) for z in(.632,.728)],[(86,0,12*k) for k in range(4)],[(.75,.75,.75)]*4)
W(f'board = box(1.420,0.0220,0.220) | bevel(all,0.0030) | cut(extrude2d([(0.40,0.2),(0.80,0.2),(0.80,-0.2),(0.700,-0.2),(0.698,-0.075),(0.676,-0.060),(0.688,-0.030),(0.655,-0.012),(0.672,0.020),(0.640,0.036),(0.660,0.066),(0.632,0.084),(0.640,0.2)],-0.1,0.1) | rot(90,0,0)) | move(-0.480,-0.1090,{bz}) | mat("board")')
inst('board_bolts','_bolt',[(x+0,-.1205,bz+dz) for x in ux for dz in(-.055,.055)],[(90,0,17*k) for k in range(4)],[(.8,.8,.8)]*4); W(f'board_washers = union([cyl(0.0205,0.0018,segs=24,axis="y",at=(x,-0.1204,z)) for x in [{ux[0]},{ux[1]}] for z in [{bz-.055},{bz+.055}]]) | mat("zinc", metallic=1)')
inst('board_nuts','_nut',[(x,-.0900+.004,bz+dz) for x in ux for dz in(-.055,.055)],[(-90,0,17*k) for k in range(4)],[(.7,.7,.7)]*4)
# reflectors: amber markers on the top, white on the side
for i,(x) in enumerate((-1.32,-.32,.86)):
    W(f'refl_base_{i} = extrude2d([(-0.050,0),(0.050,0),(0.044,0.010),(0.020,0.014),(0.016,0.075),(-0.016,0.075),(-0.020,0.014),(-0.044,0.010)],-0.034,0.034) | bevel(all,0.002) | rot(90,0,90) | move({x},0,0.8085) | mat("refl_body")',f'refl_lens_{i} = union([box(0.0030,0.058,0.050) | bevel(all,0.0008) | move(0,0,0)]) | move(0,0,0) | rot(0,0,90) | move({x},-0.0175,0.848) | mat("refl_amber")',f'refl_lensb_{i} = box(0.0030,0.058,0.050) | bevel(all,0.0008) | rot(0,0,90) | move({x},0.0175,0.848) | mat("refl_amber")')
for i,x in enumerate((-1.25,.66,1.08)):
    for s,nn in((-1,'f'),(1,'b')): 
        if x>1 and s<0: continue
        W(f'side_refl_{nn}{i} = cyl(0.0420,0.008,segs=32) | bevel(top_rim,0.002) | rot({86 if s<0 else -86},0,0) | move({x},{s*(-fy(.655)+.003):.4f},0.655) | mat("refl_body")',f'side_lens_{nn}{i} = cyl(0.0350,0.0035,segs=32) | bevel(top_rim,0.001) | rot({86 if s<0 else -86},0,0) | move({x},{s*(-fy(.655)+.0085):.4f},0.655) | mat("refl_white")')
# ---- sandbag slumped on the foot at the left, second one on the ground
def bag(n,P0,a,s,mt,seed,sag=0):
    L=[];N=19
    for i in range(N):
        t=i/(N-1); u=(t-.5)*2; w=(1-abs(u)**3.2)**.5*.5+.02; hh=(1-abs(u)**4)**.5*.5+.012
        ring=[]
        for k in range(30):
            th=2*pi*k/30; c,s_=math.cos(th),math.sin(th); e=.62; yy=w*.30*math.copysign(abs(c)**e,c); zz=hh*.135*math.copysign(abs(s_)**e,s_); m=1+.10*(fb(u*2.4+5,c*1.6,s_*1.6,seed)-.5)*2+.035*math.sin(9*th+u*7)*abs(u)**2+.05*(fb(u*7,c*5,s_*5,seed+4)-.5)*2-.05*math.exp(-((fb(u*2.5+3,c*2,s_*2,seed+9)-.5)/.035)**2); ring.append((-(zz*m+.012*math.sin(u*3+c*2)),yy*m))
        L.append((u*.23,ccw(ring)))
    W(f'{n} = loft(['+','.join(f'({z:.4f},{P2(p)})' for z,p in L)+f']) | rot(0,90,0) | rot({a[0]},{a[1]},{a[2]}) | move({P0[0]},{P0[1]},{P0[2]}) | mat("{mt}")')
bag('sandbag_a',(-1.02,-.500,.0805),(0,0,12),1,'sandbag',3); bag('sandbag_b',(-1.24,-.360,.182),(31,-5,-6),1,'sandbag',8)
W('bag_neck = revolve([(0,0),(0.016,0),(0.012,0.012),(0.020,0.030),(0.034,0.048),(0.030,0.050),(0.010,0.030),(0,0.026)],segs=14) | rot(0,84,14) | move(-0.800,-0.452,0.080) | mat("sandbag")','bag_tie = torus(0.0135,0.0030,segs=16,rings=8) | rot(0,84,14) | move(-0.788,-0.4495,0.081) | mat("tie_blue")')
# weeds in the drain slots and along the foot, leaves
T=[(-.70+rg.uniform(-.13,.13),-.29+rg.uniform(-.02,.02),.004,6,.02) for _ in range(3)]+[(rg.uniform(-.40,.52),-.312,.004,6,.012) for _ in range(4)]+[(rg.uniform(-1.4,1.3),.312,.004,6,.014) for _ in range(5)]
grass('grass',T,h=(.05,.17),seed=6)
for i,(x,y,l,a) in enumerate(((-.62,-.38,.080,30),(-.80,-.34,.070,120),(.66,-.36,.085,200),(.20,-.40,.066,300),(.75,-.40,.074,70),(-.42,-.37,.062,250),(.60,-.27,.070,20),(.10,.37,.075,140))): leaf(f'leaf_{i}',x,y,.001,l,a,i+50)
P_=[(0,.0225),(.0005,.0265),(.009,.0325),(.014,.0330)]+[(.014+.0086*k,.0330) for k in range(1,11)]+[(.105,.0325),(.116,.0275),(.119,.0268)]
lathe('can',P_,'can',28,dents([(20,.055,.011,.022,.034,.2),(205,.070,.009,.026,.022,.9),(110,.030,.006,.016,.030,.4)],.033),1); O[-1]=O[-1].replace(' | mat(',' | rot(90,0,38) | move(0.420,-0.420,0) | align_z0(0) | mat(')
W('can_end = pipe(0.0262,0.0243,0.004,segs=28,at=(0,0,0.119)) | rot(90,0,38) | move(0.420,-0.420,0.0325) | mat("can", metallic=1)','can_hole = extrude2d(ellipse2d(0.0085,0.0120,at=(0.008,0)),0.1185,0.1198) | rot(90,0,38) | move(0.420,-0.420,0.0325) | mat("tie_blue")')
flush('concrete_barrier'); print('stations',len(xs),'ring',NP)
