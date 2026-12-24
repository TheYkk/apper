import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from gen3 import *
W('# Road sign: solar flashing STOP sign with street name blades on a perforated steel post, set in a broken piece of verge. Metres, Z up, front = -Y.')
rg=random.Random(9); G0=.170; ZS=2.150; A_=.375; HP=.0255; YS=-.0315
boltdef('_bolt',.0105,'zinc'); boltdef('_nut',.0095,'zinc',stud=True); screwdef('_scr',.0040,'zinc'); boltdef('_bs',.0068,'zinc')
# ---- ground: soil block, concrete footing collar, kerb-side paving slab cracked in two, grass
S=[(z,blob_loops(0,0,.400,.340,72,j,sd,ins)) for z,j,sd,ins in((0,.010,1,.020),(.040,.010,2,.004),(.085,.009,3,0),(.120,.007,4,.006),(.138,.005,5,.016))]; loops('soil',S,'soil')
def slab(n,P,z0,z1,tilt,at):
    q=len(P); L=[]
    r=random.Random(len(n)*7+q); k=lambda s,j:[(x*s+r.uniform(-j,j),y*s+r.uniform(-j,j)) for x,y in P]
    loops(n,[(z0,k(.985,.002)),(z0+.008,k(1,.0015)),(z1-.006,k(1,.0012)),(z1-.0016,k(.992,.0010)),(z1,k(.982,.0010))],'paving',f' | rot({tilt[0]},{tilt[1]},{tilt[2]}) | move({at[0]},{at[1]},{at[2]})')
def dense(P,n=9):
    o=[]
    for a,b in zip(P,P[1:]+P[:1]):
        m=max(1,int(math.dist(a,b)/.022))
        o+=[(a[0]+(b[0]-a[0])*i/m,a[1]+(b[1]-a[1])*i/m) for i in range(m)]
    return o
crk=[(-.020,-.150),(-.035,-.110),(-.010,-.070),(-.028,-.030),(.000,.010),(-.018,.055),(.012,.095),(-.004,.150)]
def shift(P,x,y): return [(a-x,b-y) for a,b in P]
Lf=dense([(-.190,-.150)]+[(x-.004,y) for x,y in crk]+[(-.190,.150)]); Rt=dense([(.190,-.150),(.190,.150)]+[(x+.004,y) for x,y in crk[::-1]])
slab('slab_a',shift(Lf,-.10,0),-.030,.012,(1.1,-1.6,0),(-.305+.100,-.170,G0-.006)); slab('slab_b',shift(Rt,.09,0),-.030,.012,(-.6,1.8,1.5),(.075-.0,-.172,G0-.010))
slab('slab_c',dense([(-.120,-.150),(.045,-.150),(.030,-.080),(.060,-.010),(.020,.070),(.035,.150),(-.120,.150)]),-.030,.012,(.8,1.2,-1),(.315,-.168,G0-.004))
C=[]
for i in range(56): a=2*pi*i/56; q=.118+.012*math.sin(3*a+1)+.007*math.sin(7*a)+.004*math.sin(13*a+2); C.append((q*math.cos(a),q*math.sin(a)))
loops('footing',[(G0-.075,[(x*1.02,y*1.02) for x,y in C]),(G0-.012,C),(G0+.004,[(x*.96,y*.96) for x,y in C]),(G0+.013,[(x*.86,y*.86) for x,y in C]),(G0+.024,[(x*.46,y*.46) for x,y in C])],'footing',' | move(0,0.055,0)')
# the post stands at y=.055 so the sign sits over the slabs
Y0=.055
for k in range(4):
    r=random.Random(40+k); W(f'_st{k} = icosphere(1,subdiv=1) | scale({r.uniform(.8,1.2):.2f},{r.uniform(.6,.9):.2f},{r.uniform(.5,.7):.2f}) | mat("stone")')
    A=[];Ro=[];S=[]
    for i in range(9): x,y=rg.uniform(-.37,.37),rg.uniform(.02,.31); s=rg.uniform(.006,.020); A.append((x,y,.1385+s*.25)); Ro.append((rg.uniform(-20,20),rg.uniform(-20,20),rg.uniform(0,360))); S.append((s,s,s))
    inst(f'stones_{k}',f'_st{k}',A,Ro,S)
T=[(rg.uniform(-.36,.36),rg.uniform(.10,.30),.139,rg.randint(6,10),.028) for _ in range(11)]+[(.13*math.cos(a),Y0+.12*math.sin(a),G0-.012,6,.022) for a in(.4,1.6,2.6,3.7,5.5)]+[(-.105+.01*k,-.27+.055*k,G0-.018,4,.010) for k in range(5)]+[(.205,-.17+.06*k,G0-.018,4,.012) for k in range(3)]
grass('grass',T,h=(.05,.15),seed=4)
# dandelions
for k,(x,y,h) in enumerate(((-.250,.190,.150),(.270,.150,.120),(-.190,.235,.175))):
    tube(f'dand_stem_{k}',cat([(x,y,.134),(x+.006,y-.004,.134+h*.5),(x+.016,y-.010,.134+h)],3),.0017,'grass',6)
    W(f'dand_head_{k} = '+('sphere(0.0150,segs=12,rings=8)' if k==2 else 'revolve([(0,0),(0.004,0),(0.0060,0.004),(0.0150,0.0080),(0.0120,0.0115),(0.005,0.0125),(0,0.0125)],segs=20)')+f' | move({x+.016},{y-.010},{.134+h}) | mat("{"fluff" if k==2 else "dandelion"}")')
    for j in range(5):
        a=j*72+k*20; G=[]; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
        for t in(0,.25,.5,.75,1): w=.004+.012*math.sin(pi*t*.9)*(1.25 if int(t*4)%2 else .75); G.append([(x+ca*.085*t-sa*w*v,y+sa*.085*t+ca*w*v,.141+.022*math.sin(pi*t)+abs(v)*.003) for v in(-1,0,1)])
        sheet(f'dand_leaf_{k}{j}',G,'grass',.0008)
# ---- perforated square post in a larger sleeve
def perf(n,h,z0,z1,first,pitch,r,t,mat):
    m=int((z1-first-.02)/pitch)+1; H=','.join(f'circle2d({r},at=(0,{first+pitch*i-z0:.4f}),segs=10)' for i in range(m)); w=h*2
    for k in range(4): W(f'{n}_{k} = extrude2d([({-h+.0022},0),({h-.0022},0),({h-.0022},{z1-z0:.4f}),({-h+.0022},{z1-z0:.4f})],{h-t:.4f},{h:.4f},holes=[{H}]) | rot(90,0,{90*k}) | move(0,{Y0},{z0}) | mat("{mat}", metallic=1)')
    W(f'{n}_corners = union([extrude2d([({h-t:.4f},{h-.0022:.4f}),({h-.0022:.4f},{h-.0022:.4f}),({h-.0022:.4f},{h-t:.4f}),({h:.4f},{h-.0040:.4f}),({h-.0010:.4f},{h-.0010:.4f}),({h-.0040:.4f},{h:.4f})] ,0,{z1-z0:.4f}) | rot(0,0,90*k) | move(0,{Y0},{z0}) for k in range(4)]) | mat("{mat}", metallic=1)'.replace(f'({h-t:.4f},{h-.0022:.4f}),({h-.0022:.4f},{h-.0022:.4f}),({h-.0022:.4f},{h-t:.4f}),({h:.4f},{h-.0040:.4f}),({h-.0010:.4f},{h-.0010:.4f}),({h-.0040:.4f},{h:.4f})',f'({h-t:.4f},{h-t:.4f}),({h:.4f},{h-t:.4f}),({h:.4f},{h-.0030:.4f}),({h-.0009:.4f},{h-.0009:.4f}),({h-.0030:.4f},{h:.4f}),({h-t:.4f},{h:.4f})'))
perf('post_lo',HP,.230,1.290,.330,.0508,.0056,.0026,'galv'); perf('post_hi',HP,1.290,2.960,1.330,.0508,.0056,.0026,'galv')
perf('sleeve',.0300,.120,.420,.330,.0508,.0060,.0030,'galv_old')
inst('sleeve_bolts','_bolt',[(0,Y0-.0305,.3300+.0508),(.0305,Y0,.3300)],[(90,0,10),(0,90,25)]); inst('sleeve_nuts','_nut',[(0,Y0+.0305,.3300+.0508),(-.0305,Y0,.3300)],[(-90,0,20),(0,-90,5)])
# ---- octagon plate: grid sheet with a bent corner, waves and dimples from stones
YP=Y0+YS; hw=lambda v:min(A_,A_*math.sqrt(2)-abs(v)) if abs(v)<A_ else A_*(math.sqrt(2)-1)
HOL=[(.205,.118),(-.120,-.232),(.262,-.070)]
def yo(x,z):
    y=0
    d=(x-z)*.7071-.255                      # lower right corner folded back
    if d>0: y+=1.15*d*d/.12+.10*d
    d=(-x+z)*.7071-.330
    if d>0: y-=.35*d
    y+=.0014*math.sin(x*7+1)*math.sin(z*6)
    for a,b in HOL: y+=.0060*math.exp(-((x-a)**2+(z-b)**2)/.020**2)
    y+=.0075*math.exp(-((x+.215)**2+(z-.150)**2)/.045**2)
    return y
vs=sorted({round(-A_+2*A_*i/22,5) for i in range(23)}|{round(s*A_*(math.sqrt(2)-1),5) for s in(-1,1)}); G=[]
for v in vs:
    w=hw(v); G.append([(w*u/11,YP+yo(w*u/11,v),ZS+v) for u in range(-11,12)])
cu=' | cut(['+','.join(f'cyl(0.0052,0.2,segs=12,axis="y",at=({a},{YP},{ZS+b}))' for a,b in HOL)+'])'
sheet('sign_plate',G,'sign',.0030,cu)
for z in(ZS+.255,ZS-.255): k='t' if z>ZS else 'b'; W(f'sign_washer_{k} = cyl(0.0160,0.0022,segs=28,axis="y",at=(0,{YP-.0030},{z})) | mat("poly_black")')
inst('sign_bolts','_bolt',[(0,YP-.0040,ZS+q) for q in(.255,-.255)],[(90,0,11),(90,0,38)]); inst('sign_nuts','_nut',[(0,Y0+HP+.0005,ZS+q) for q in(.255,-.255)],[(-90,0,11),(-90,0,38)])
for i,q in enumerate((.165,-.165)):       # back stiffeners, Z section, bolted by U clamps
    W(f'stiff_{i} = extrude2d([(0,-0.020),(0.0025,-0.020),(0.0025,0),(0.0170,0),(0.0170,0.022),(0.0145,0.022),(0.0145,0.0025),(0,0.0025)],-0.300,{.300 if i==0 else .175}) | rot(90,0,90) | rot(0,0,0) | move(0,{YP+.0042},{ZS+q}) | mat("galv", metallic=1)'); inst(f'stiff_riv_{i}','_scr',[(x,YP+.0060,ZS+q-.011) for x in((-.27,-.18,-.09,.09,.18,.27) if i==0 else(-.27,-.18,-.09,.09,.155))],[(-90,0,20*k) for k in range(6-i)])
    W(f'stiff_clamp_{i} = sweep(rect2d(0.026,0.0032), [(-0.058,{YP+.0215},{ZS+q}),(-0.032,{YP+.0215},{ZS+q}),(-0.0290,{Y0+HP-.004},{ZS+q}),(-0.020,{Y0+HP+.0020},{ZS+q}),(0.020,{Y0+HP+.0020},{ZS+q}),(0.0290,{Y0+HP-.004},{ZS+q}),(0.032,{YP+.0215},{ZS+q}),(0.058,{YP+.0215},{ZS+q})], up=(0,0,1)) | mat("galv", metallic=1)'); inst(f'stiff_nuts_{i}','_nut',[(s*.047,YP+.0230,ZS+q) for s in(-1,1)],[(-90,0,15),(-90,0,40)],[(.8,.8,.8)]*2)
# 8 LED markers at the corners with wiring loom on the back
R8=.357; led=[]
for k in range(8):
    a=math.radians(22.5+45*k); x,z=R8*math.cos(a),R8*math.sin(a); y=YP+yo(x,z); led.append((x,y,z)); W(f'led_body_{k} = revolve([(0,0),(0.0165,0),(0.0165,0.003),(0.0140,0.0060),(0,0.0060)],segs=24) | rot(90,0,0) | move({x:.4f},{y-.0012:.4f},{ZS+z:.4f}) | mat("poly_black")',f'led_lens_{k} = revolve([(0,0),(0.0115,0),(0.0105,0.0035),(0.0060,0.0062),(0,0.0070)],segs=20) | rot(90,0,0) | move({x:.4f},{y-.0062:.4f},{ZS+z:.4f}) | mat("led_red")',f'led_back_{k} = cyl(0.0095,0.012,segs=16,axis="y",at=({x:.4f},{y+.0085:.4f},{ZS+z:.4f})) | mat("poly_black")')
for k in range(8):
    if k==5: continue
    a,b=led[k],led[(k+1)%8]; m=[tuple(a[c]*(1-t)*1.0+b[c]*t for c in range(3)) for t in(0,.25,.5,.75,1)]; P=[(x*(.965-.02*math.sin(pi*t)),YP+yo(x*.96,z*.96)+.0125-.004*math.sin(pi*t),ZS+z*(.965-.02*math.sin(pi*t))) for t,(x,y,z) in zip((0,.25,.5,.75,1),m)]; tube(f'loom_{k}',cat(P,3),.0026,'cable',7)
# ---- controller box and solar panel behind and above
box('ctrl_box',(.150,.075,.210),(0,Y0+HP+.0415,1.560),'ctrl_grey',.006,2); box('ctrl_lid',(.156,.012,.216),(0,Y0+HP+.0830,1.560),'ctrl_grey',.004,2)
inst('ctrl_scr','_scr',[(sx*.066,Y0+HP+.0890,1.560+sz*.095) for sx in(-1,1) for sz in(-1,1)],[(-90,0,30*k) for k in range(4)],[(1.3,1.3,1.2)]*4)
uni('ctrl_glands',[f'(cyl(0.0095,0.012,segs=6) | move({x},{Y0+.062},1.4500))' for x in(-.035,.035)]+[f'(cyl(0.0075,0.010,segs=16) | move({x},{Y0+.062},1.4410))' for x in(-.035,.035)],'poly_black')
W(f'ctrl_strap = union([box(0.066,0.0030,0.022,at=(0,{Y0-HP-.0010},z)) for z in [1.500,1.620]] + [box(0.0026,0.066,0.022,at=(s*0.0320,{Y0+.005},z)) for s in [-1,1] for z in [1.500,1.620]]) | mat("galv", metallic=1)')
yb=Y0+HP+.012
tube('cable_sign',cat([(.035,Y0+.062,1.438),(.036,Y0+.062,1.410),(.050,Y0+.055,1.402),(.062,Y0+.040,1.425),(.050,Y0+.030,1.520),(.040,Y0+.030,1.650),(.046,Y0+.026,1.760),(.085,YP+.030,1.790),(led[6][0],YP+.022,ZS+led[6][2]+.012)],4),.0034,'cable',8)
tube('cable_solar',cat([(-.035,Y0+.062,1.438),(-.036,Y0+.062,1.408),(-.052,Y0+.052,1.402),(-.058,Y0+.040,1.440),(-.044,Y0+.031,1.600),(-.040,Y0+.031,1.780),(-.036,Y0+.036,2.000),(-.034,Y0+.036,2.400),(-.034,Y0+.036,2.700),(-.030,Y0+.040,2.880),(-.020,Y0+.030,3.010)],3),.0034,'cable',8)
for i,z in enumerate((1.560,1.840,2.480,2.590,2.760)): h=HP+.0022; W(f'tie_{i} = sweep(rect2d(0.0016,0.0046), {L3([(h,Y0-h+.004,z),(h,Y0+h+.006,z),(h-.006,Y0+h+.014,z),(-h+.006-.010,Y0+h+.014,z),(-h-.012,Y0+h+.006,z),(-h-.0,Y0-h+.004,z),(-h+.004,Y0-h,z),(h-.004,Y0-h,z)])}, up=(0,0,1), closed=true) | add(box(0.006,0.010,0.006,at=({h+.003},{Y0+.010},{z}))) | mat("poly_black")')
tl=-32; P=f' | rot({-tl},0,0) | move(0,{Y0+.010},3.075)'
W(f'solar_frame = box(0.340,0.260,0.022) | bevel(all,0.0025) | cut(box(0.318,0.238,0.01,at=(0,0,0.0120))){P} | mat("alu", metallic=1)'.replace('-(-','(-'),f'solar_glass = box(0.319,0.239,0.0035) | move(0,0,0.0078){P} | mat("solar")',f'solar_jbox = box(0.070,0.055,0.018) | bevel(all,0.003) | move(0,0.03,-0.0190){P} | mat("poly_black")')
W(f'solar_mount = union([box(0.052,0.110,0.0050) | move(0,0,-0.0135){P}, box(0.0045,0.050,0.100,at=(0.0285,{Y0},2.985)), box(0.0045,0.050,0.100,at=(-0.0285,{Y0},2.985))]) | mat("galv", metallic=1)'); inst('solar_bolts','_bolt',[(.0310,Y0,2.945),(.0310,Y0+.004,3.010)],[(0,90,5),(0,90,40)],[(.8,.8,.8)]*2); inst('solar_nuts','_nut',[(-.0310,Y0,2.945),(-.0310,Y0+.004,3.010)],[(0,-90,5),(0,-90,40)],[(.8,.8,.8)]*2)
# ---- street blades: extruded aluminium with thick bulb edges, in cast cross brackets
pr=[(-.0800,-.0040),(-.0740,-.0040),(-.0720,-.0014),(.0720,-.0014),(.0740,-.0040),(.0800,-.0040),(.0800,.0040),(.0740,.0040),(.0720,.0014),(-.0720,.0014),(-.0740,.0040),(-.0800,.0040)]
for n,z,ln,off,rz in(('a',2.665,.760,.030,0),('b',2.850,.620,-.020,90)):
    # profile (height, thickness) extruded along the blade
    W(f'blade_{n} = extrude2d({P2(pr)},{-ln/2},{ln/2}) | rot(0,90,0) | rot(180,0,0) | move({off},0,0) | rot(0,0,{rz}) | move(0,{Y0},{z}) | mat("blade", metallic=1)')
    ymax=HP+.004
    if n=='a':
        for s in(-1,1): pass
# brackets: a strap round the post on both sides carries each blade
O[-1]=O[-1]; 
for i in range(len(O)):
    if O[i].startswith('blade_a'): O[i]=O[i].replace(f'move(0,{Y0},2.665)',f'move(0,{Y0-HP-.0080:.4f},2.665)')
    if O[i].startswith('blade_b'): O[i]=O[i].replace(f'move(0,{Y0},2.85)',f'move({HP+.0080:.4f},{Y0},2.85)')
for n,z in(('a',2.665),('b',2.850)):
    q=0 if n=='a' else 90; uni(f'bracket_{n}',[bx((.070,.006,.030),(0,-HP-.0145,dz),.0015) for dz in(-.055,.055)]+[bx((.070,.006,.030),(0,HP+.0040,dz),.0015) for dz in(-.055,.055)],'galv',1,f' | rot(0,0,{q}) | move(0,{Y0},{z})')
    R_=lambda x,y:(x,y) if q==0 else (-y,x); L=[(sx*.0295,-HP-.0178,dz) for sx in(-1,1) for dz in(-.055,.055)]; inst(f'bracket_bolts_{n}','_bs',[(*(lambda p:(p[0],p[1]+Y0))(R_(x,y)),z+dz) for x,y,dz in L],[(90,0,0+15*k) if q==0 else (0,90,15*k) for k in range(4)]); uni(f'bracket_rods_{n}',[f'cyl(0.0030,0.076,segs=8,axis="y",at=({sx*.0295},0.002,{dz}))' for sx in(-1,1) for dz in(-.055,.055)],'zinc',1,f' | rot(0,0,{q}) | move(0,{Y0},{z})')
# ---- supplementary plate and small parking plate
def plate(n,w,h,z,mat,x=0,rot=0,bend=0):
    L=[]
    for j in range(5):
        v=-h/2+h*j/4; L.append([(x+w*(i/8-.5),YP+.0007*math.sin(i)+bend*max(0,(i/8-.5)-.22)*.6*(1+j*.25),z+v) for i in range(9)])
    sheet(n,L,mat,.0024); inst(f'{n}_bolts','_bs',[(x,YP-.0030,z+d) for d in(-h*.34,h*.34)],[(90,0,12),(90,0,44)]); inst(f'{n}_nuts','_nut',[(x,Y0+HP+.0003,z+d) for d in(-h*.34,h*.34)],[(-90,0,12),(-90,0,44)],[(.75,.75,.75)]*2)
plate('allway',.450,.150,1.672,'plate_red',bend=.05); plate('notice',.225,.300,1.395,'plate_white',bend=-.06)
# ---- cable lock left behind: coiled cable, combination barrel; a lost glove on top of the sleeve bolt would be too much
q=[]; 
for i in range(0,48): a=i*22.5; q.append(((.052+.010*math.sin(i*.33))*math.cos(math.radians(a)),Y0+(.052+.010*math.cos(i*.41))*math.sin(math.radians(a)),.520+.0021*i+.012*math.sin(i*.39)))
tube('lock_cable',q,.0058,'lock_blue',9); e=q[-1]; s=q[0]; tube('lock_tail',cat([e,(e[0]+.03,e[1]-.045,e[2]-.02),(.040,Y0-.110,.500),(.010,Y0-.118,.420),(-.020,Y0-.105,.370)],4),.0058,'lock_blue',9)
W(f'lock_barrel = revolve([(0,-0.030),(0.0090,-0.030),(0.0105,-0.028),(0.0105,-0.016),(0.0122,-0.0155),(0.0122,-0.0085),(0.0112,-0.0080),(0.0122,-0.0075),(0.0122,-0.0005),(0.0112,0),(0.0122,0.0005),(0.0122,0.0075),(0.0112,0.0080),(0.0122,0.0085),(0.0122,0.0155),(0.0105,0.016),(0.0105,0.030),(0,0.030)],segs=20) | rot(20,30,0) | move(-0.032,{Y0-.098},0.342) | mat("poly_black")')
# post cap plate with reflector strips handled in texture; loose leaves
for i,(x,y,z,l,a) in enumerate(((-.22,-.14,G0+.013,.075,30),(.10,-.26,G0+.010,.062,140),(.30,-.09,G0+.012,.070,250),(-.30,.24,.155,.080,80),(.18,.26,.150,.066,10),(-.02,-.10,G0+.013,.058,310))): leaf(f'leaf_{i}',x,y,z,l,a,i+30)
flush('road_sign')
