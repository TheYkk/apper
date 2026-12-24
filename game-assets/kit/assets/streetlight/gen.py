import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_set2'))
from gen2 import *
W('# Streetlight: tapered octagonal pole, cast shoe with open wiring hatch, truss arm, LED-converted cobra head, banner, parking sign. Metres, Z up. Arm points to +X.')
rg=random.Random(9); H=5.30
R=lambda z:.0980-(.0980-.0560)*(z-.10)/(H-.10)     # across flats radius
def octl(r,c=.16):
    "octagon with softened corners"
    o=[]
    for i in range(8):
        a=math.radians(45*i+22.5); v=(r/math.cos(pi/8)*math.cos(a),r/math.cos(pi/8)*math.sin(a)); 
        for s in(-1,1): b=math.radians(45*(i+s)+22.5); w=(r/math.cos(pi/8)*math.cos(b),r/math.cos(pi/8)*math.sin(b)); o.append((v[0]+(w[0]-v[0])*c,v[1]+(w[1]-v[1])*c))
    return o
zs=[.10,.30,.70,1.10,1.60,2.10,2.60,3.10,3.60,4.10,4.60,5.00,H]
W('_hatch = box(0.082,0.110,0.250) | bevel(vertical,0.0) | move(0,-0.075,0.780)'.replace(' | bevel(vertical,0.0)',''))
loops('pole',[(z,octl(R(z))) for z in zs],'pole_paint',' | cut(_hatch)')
W(f'pole_cap = loft([({H-.012},{P2(octl(.0640))}),({H+.012},{P2(octl(.0640))}),({H+.030},{P2(octl(.050))}),({H+.044},{P2(octl(.028))}),({H+.048},{P2(octl(.010))})]) | mat("pole_paint")')
boltdef('_bs',.0062,'zinc'); boltdef('_nut',.0165,'anchor',stud=True); screwdef('_scr',.0045,'zinc'); boltdef('_bm',.0095,'zinc')
def P3(az,z,off=0): a=math.radians(az); r=R(z)+off; return (r*math.sin(a),-r*math.cos(a),z)
# ---- footing, base plate, shoe
def rock(r,j,sd,n=52): q=random.Random(sd); return [((r+q.uniform(-j,j))*math.cos(2*pi*i/n),(r+q.uniform(-j,j))*math.sin(2*pi*i/n)) for i in range(n)]
loops('footing',[(0,rock(.330,.004,1)),(.050,rock(.330,.003,2)),(.066,rock(.322,.003,2)),(.071,rock(.312,.003,2))],'concrete')
W('grout = box(0.400,0.400,0.016) | bevel(vertical,0.030,segs=2) | bevel(top_rim,0.008) | move(0,0,0.0760) | mat("mortar")')
W('base_plate = box(0.360,0.360,0.022) | bevel(vertical,0.022,segs=3) | bevel(top_rim,0.003) | move(0,0,0.0930) | mat("pole_paint")')
loops('base_shoe',[(.100,octl(.140)),(.112,octl(.142)),(.128,octl(.138)),(.150,octl(.126)),(.230,octl(.1160)),(.300,octl(.1110)),(.322,octl(.1130)),(.340,octl(.1130)),(.350,octl(.1070)),(.3505,octl(.090))],'pole_paint')
W('base_gussets = union([extrude2d([(0.120,0.103),(0.172,0.103),(0.172,0.112),(0.118,0.235),(0.110,0.235)],-0.005,0.005) | rot(90,0,0) | rot(0,0,a) for a in [0,90,180,270]]) | mat("pole_paint")')
A=[(s*.148,q*.148,.104) for s in(-1,1) for q in(-1,1)]; W(f'anchor_washers = union([box(0.050,0.050,0.0060) | bevel(vertical,0.005) | rot(0,0,p[0]*70) | move(p[0],p[1],0.1065) for p in {L3(A)}]) | mat("anchor", metallic=1)'); inst('anchor_nuts','_nut',[(x,y,.1090) for x,y,z in A],[(0,0,13+31*k) for k in range(4)])
# ---- wiring hatch: reinforced rim, fuse block, wires, door hanging on its chain
hz=.780; fy=-R(hz)
W(f'hatch_rim = box(0.110,0.026,0.282) | bevel(vertical,0.0) | bevel(all,0.004,segs=2) | cut(box(0.082,0.1,0.250)) | move(0,{fy-.004:.4f},{hz}) | mat("pole_paint")'.replace(' | bevel(vertical,0.0)',''))
box('hatch_rail',(.030,.004,.200),(0,-.0245,hz),'zinc',.0006,metal=1)
box('hatch_fuse',(.044,.030,.074),(0,-.042,hz+.050),'fuse_grey',.002,2); W(f'hatch_fuse_caps = union([cyl(0.0085,0.012,segs=20,axis="y",at=(x,-0.0605,{hz+.062})) | bevel(all,0.001) for x in [-0.011,0.011]]) | mat("fuse_red")'); W(f'hatch_terminals = union([box(0.0090,0.018,0.026) | bevel(all,0.001) | move(-0.018+0.012*i,-0.036,{hz-.048}) for i in range(4)]) | mat("terminal")')
inst('hatch_term_screws','_scr',[(-.018+.012*i,-.0452,hz-.048+dz) for i in range(4) for dz in(-.007,.007)],[(90,0,25*i) for i in range(8)],[(.55,.55,.55)]*8)
for i,(mt,x0,x1) in enumerate((('wire_brown',-.018,-.011),('wire_blue',-.006,.011),('wire_green',.006,.026),('wire_black',.018,-.028))):
    tube(f'hatch_wire_{i}a',cat([(x0,-.038,hz-.036),(x0-.004*(i-1.5),-.050-.004*i,hz-.018),(x1*.9,-.052-.003*i,hz-.002),(x1,-.044,hz+.014)],6),.0024,mt,8)
    tube(f'hatch_wire_{i}b',cat([(x0,-.038,hz-.060),(x0*1.1,-.052-.002*i,hz-.082),(x0*1.4,-.058+.004*i,hz-.104),(x0*.6,-.046,hz-.124)],6),.0024,mt,8)
tube('hatch_wire_loose',cat([(.030,-.040,hz+.120),(.033,-.066,hz+.085),(.037,-.092,hz+.040),(.040,-.112,hz-.020),(.030,-.118,hz-.075),(.018,-.112,hz-.100)],6),.0026,'wire_black',8)
W(f'hatch_wire_tip = cyl(0.0013,0.016,segs=8) | rot(20,40,0) | move(0.0125,-0.1105,{hz-.106}) | mat("copper", metallic=1)')
dr=f' | rot(5,0,0) | rot(0,17,0) | move(-0.075,{fy-.041:.4f},0.560) | mat("pole_paint")'
W(f'door = box(0.104,0.0045,0.276) | bevel(vertical,0.0012) | add(box(0.080,0.004,0.230,at=(0,-0.003,0)) | bevel(all,0.0015)) | cut(cyl(0.0050,0.05,segs=16,axis="y",at=(0,0,0.122))) | cut(cyl(0.0050,0.05,segs=16,axis="y",at=(0,0,-0.122))){dr}')
P=cat([(-.034,-.092,.672+.005),(-.030,-.112,.668),(-.036,-.116,.650),(-.040,-.119,.680)][:3]+[(-.040,-.122,.676)],5)
tube('door_lanyard',cat([(-.030,fy-.018,.690),(-.030,fy-.030,.675),(-.034,fy-.040,.672),(-.038,fy-.046,.680)],5),.0016,'zinc',7,1)
box('door_lock',(.022,.012,.022),(0,fy-.0235,hz+.1330),'zinc',.002,metal=1); inst('hatch_screws','_scr',[(0,fy-.018,hz-.1330)],[(90,0,0)])
# ---- arm: two tubes into clamps, struts, tension rod
XL=1.18; ux=.056
def armz(x): return 5.02+.30*(1-max(0,1-x/XL)**2.2)
up=[(x,0,armz(x)) for x in [.02,.10,.20,.32,.46,.60,.76,.92,1.06,XL,XL+.10]]; W(f'arm_top = sweep(circle2d(0.0270,segs=20), {L3(up)}, up=(0,1,0)) | mat("pole_paint")')
lowz=lambda x:4.62+(armz(.92)-.028-4.62)*(1-max(0,1-x/.92)**1.9)
lo=[(x,0,lowz(x)) for x in [.03,.10,.20,.30,.42,.54,.66,.78,.88,.92]]; W(f'arm_low = sweep(circle2d(0.0190,segs=16), {L3(lo)}, up=(0,1,0)) | mat("pole_paint")')
for i,x in enumerate((.20,.38,.56,.72)): a,b=lowz(x),armz(x+.03); W(f'arm_strut_{i} = sweep(circle2d(0.0095,segs=12), [({x},0,{a:.4f}),({x+.03},0,{b:.4f})]) | mat("pole_paint")',f'arm_weld_{i} = union([torus(0.0115,0.0042,segs=14,rings=6) | move({x},0,{a+.018:.4f}), torus(0.0115,0.0042,segs=14,rings=6) | move({x+.029},0,{b-.026:.4f})]) | mat("pole_paint")')
for n,z in(('t',5.035),('b',4.635)):
    r=R(z); W(f'clamp_{n} = loft([({z-.055},{P2(octl(r+.010))}),({z+.055},{P2(octl(r+.010))})]) | cut(loft([({z-.06},{P2(octl(r-.001))}),({z+.06},{P2(octl(r-.001))})])) | cut(box(0.3,0.007,0.2,at=(-0.15,0,{z}))) | mat("pole_paint")')
    W(f'clamp_ears_{n} = union([box(0.034,0.0070,0.104,at=({-r-.024:.4f},s*0.0075,{z})) | bevel(all,0.0015) for s in [-1,1]] + [cyl({.034 if n=="t" else .026},0.030,segs=24,axis="x",at=({r+.018:.4f},0,{z+.004}))]) | mat("pole_paint")')
    inst(f'clamp_bolts_{n}','_bm',[(-r-.026,s*.0110,z+d) for s in(-1,1) for d in(-.030,.030)],[(90 if s<0 else -90,0,15*k) for k,s in enumerate((-1,-1,1,1))])
# ---- luminaire: long axis x, built along z then laid down
hx,hzz=XL+.06,armz(XL)-.004
def sec(hw,top,bot,n=11):
    "half cross section: rounded top, flat bottom; local x = up, y = width"
    o=[(-bot,-hw*.93),(-bot,hw*.93),(-bot*.4,hw)]
    for i in range(n): a=pi/2-pi*i/(n-1); o.append((top*math.cos(a)**.8 if math.cos(a)>1e-6 else 0,hw*math.sin(a)))
    o.append((-bot*.4,-hw)); return o[::-1]
def lay(n,L,mat,post=''): W(f'{n} = loft(['+','.join(f'({z:.4f},{P2(p)})' for z,p in L)+f']){post} | rot(0,90,0) | mirror_fix | mat("{mat}")'.replace(' | mirror_fix','')+'') ; O[-1]=O[-1].replace('rot(0,90,0)',f'rot(0,90,0) | scale(1,1,1) | move({hx},0,{hzz})').replace(' | scale(1,1,1)','')
# after rot(0,90,0): local z -> +x, local x -> -z ; so negate the up axis in the sections
neg=lambda L:[(z,[(-x,y) for x,y in p][::-1]) for z,p in L]
hull=[(-.040,sec(.036,.034,.034)),(.030,sec(.046,.044,.034)),(.090,sec(.076,.066,.032)),(.160,sec(.112,.088,.030)),(.250,sec(.136,.100,.028)),(.380,sec(.146,.102,.027)),(.500,sec(.138,.092,.027)),(.590,sec(.112,.070,.027)),(.635,sec(.076,.044,.026)),(.648,sec(.050,.026,.022))]
lay('head_hull',neg(hull),'head_alu')
fins=[]
for i in range(9): y=-.064+.016*i; fins.append(f'box(0.250,0.0040,0.022) | bevel(all,0.0012) | move({hx+.335},{y:.4f},{hzz+.098-1.9*y*y*2.6:.4f})')
W(f'head_fins = union([{", ".join("("+q+")" for q in fins)}]) | mat("head_alu")')
def plan(k,dx=0): return [(x,y*k) for x,y in [(.150,-.098),(.240,-.122),(.380,-.133),(.500,-.124),(.580,-.100),(.622,-.066),(.630,0),(.622,.066),(.580,.100),(.500,.124),(.380,.133),(.240,.122),(.150,.098)]]
pl=lambda s,ox=.39:[(hx+ox+(x-ox)*s,y*s) for x,y in plan(1)]
W(f'head_gasket = extrude2d({P2(pl(1.0))},{hzz-.0335:.4f},{hzz-.0255:.4f}) | mat("rubber")')
W(f'head_door = extrude2d({P2(pl(1.03))},{hzz-.0530:.4f},{hzz-.0320:.4f},holes=[{P2([(x,y) for x,y in pl(.80)])}]) | bevel(all,0.0035,segs=2) | mat("head_alu")')
W(f'lens = loft([({hzz-.0780:.4f},{P2(pl(.50))}),({hzz-.0750:.4f},{P2(pl(.62))}),({hzz-.0660:.4f},{P2(pl(.74))}),({hzz-.0520:.4f},{P2(pl(.80))}),({hzz-.0440:.4f},{P2(pl(.81))})]) | mat("lens")')
W(f'head_latch = box(0.034,0.030,0.0045) | bevel(all,0.0012) | add(cyl(0.0042,0.040,segs=12,axis="y",at=(-0.014,0,0.004))) | move({hx+.652},0,{hzz-.036}) | rot(0,0,0) | mat("zinc", metallic=1)',f'head_hinges = union([cyl(0.0060,0.034,segs=12,axis="y",at=({hx+.140},s*0.062,{hzz-.040})) | add(box(0.026,0.026,0.006,at=({hx+.150},s*0.062,{hzz-.036}))) for s in [-1,1]]) | mat("zinc", metallic=1)')
inst('head_door_bolts','_bs',[(hx+x,y,hzz-.0530) for x,y in((.200,-.103),(.200,.103),(.500,-.112),(.500,.112),(.350,-.122),(.350,.122))],[(180,0,20*k) for k in range(6)],[(.85,.85,.85)]*6)
W(f'slip_collar = cyl(0.0400,0.070,segs=28,axis="x",at=({hx-.045},0,{hzz+.002})) | bevel(all,0.004,segs=2) | mat("head_alu")'); inst('slip_bolts','_bs',[(hx-.045+d,s*.0385,hzz+.002) for s in(-1,1) for d in(-.018,.018)],[(90 if s<0 else -90,0,20*s) for s in(-1,1) for d in(0,1)],[(1.1,1.1,1.1)]*4)
# photocell, pigeon spikes, nest twig
pz=hzz+.098
rev('photocell_base',[(0,0),(.0420,0),(.0430,.003),(.0430,.010),(.0400,.013),(0,.013)],'black_poly',32,post=f' | move({hx+.180},0,{pz-.012})'); rev('photocell',[(0,.012),(.0365,.012),(.0360,.045),(.0330,.053),(.0240,.058),(0,.060)],'cell_blue',32,post=f' | move({hx+.180},0,{pz-.012})')
W(f'photocell_window = box(0.004,0.026,0.020) | bevel(all,0.0015) | move({hx+.2155},0,{pz+.018}) | mat("cell_window")')
sp=[]; 
for i in range(9):
    x=.30+.085*i; z=armz(x)+.026
    for s,t in((-1,26),(0,0),(1,-26)): sp.append(f'cyl(0.0011,0.105,segs=5,z0=0) | rot({t*1.0},{rg.uniform(-14,14):.0f},0) | move({x+.004*s:.4f},{-.006*s:.4f},{z:.4f})')
W(f'spikes = union([{", ".join("("+q+")" for q in sp)}]) | mat("stainless", metallic=1)'); W('spike_strip = union(['+', '.join(f'(box(0.080,0.020,0.004) | rot(0,{-math.degrees(math.atan2(armz(.34+.085*i)-armz(.26+.085*i),.08)):.1f},0) | move({.30+.085*i:.3f},0,{armz(.30+.085*i)+.0275:.4f}))' for i in range(9))+']) | mat("clear_poly")')
# ---- banner on the -X side
bz0,bz1=2.62,3.92
for n,z in(('t',bz1),('b',bz0)):
    r=R(z); W(f'banner_arm_{n} = cyl(0.0125,0.620,segs=16,axis="x",at=({-r-.31:.4f},0,{z})) | mat("fibre_white")',f'banner_ball_{n} = sphere(0.0230,segs=20) | move({-r-.625:.4f},0,{z}) | mat("black_poly")')
    W(f'banner_socket_{n} = cyl(0.0220,0.080,segs=20,axis="x",at=({-r-.050:.4f},0,{z})) | bevel(all,0.003) | add(box(0.016,0.074,0.096,at=({-r-.007:.4f},0,{z})) | bevel(all,0.004)) | mat("head_alu")',f'banner_pin_{n} = cyl(0.0040,0.056,segs=8,at=({-r-.060:.4f},0,{z})) | mat("zinc", metallic=1)')
    for j,d in enumerate((-.036,.036)): W(f'band_{n}{j} = loft([({z+d-.008:.4f},{P2(octl(R(z+d)+.0022))}),({z+d+.008:.4f},{P2(octl(R(z+d)+.0022))})]) | cut(loft([({z+d-.02:.4f},{P2(octl(R(z+d)-.001))}),({z+d+.02:.4f},{P2(octl(R(z+d)-.001))})])) | mat("stainless", metallic=1)',f'band_buckle_{n}{j} = box(0.009,0.026,0.021) | bevel(all,0.002) | move({R(z+d)+.005:.4f},0,{z+d:.4f}) | mat("stainless", metallic=1)')
G=[]; bw0,bw1=-R(3.2)-.055,-R(3.2)-.590
for j in range(29):
    v=j/28; row=[]
    for i in range(15):
        u=i/14; x=bw0+(bw1-bw0)*u; z=bz1-(bz1-bz0)*v; amp=math.sin(pi*v)**.8; y=amp*(.050*math.sin(u*4.2+v*3.4+.4)+.016*math.sin(u*9+v*7))+.012*math.sin(u*pi)*amp; e=min(v,1-v); 
        if e<.03: y+=0
        row.append((x+.010*amp*math.sin(v*6),y,z))
    G.append(row)
G[0]=[(x,-.0145,z) for x,y,z in G[0]]; G[-1]=[(x,-.0145,z) for x,y,z in G[-1]]
sheet('banner',G,'banner',.0011)
for n,z in(('t',bz1),('b',bz0)): W(f'banner_sleeve_{n} = pipe(0.0155,0.0140,{bw0-bw1:.4f},segs=20,axis="x",at=({(bw0+bw1)/2:.4f},0,{z})) | mat("banner")')
# ---- parking sign on the front, stencil tag plate, outlet box, conduit
sz=2.33; r=R(sz); fy2=-r-.020
W(f'sign_plate = extrude2d({P2(rrect(.150,.225,.022,5))},-0.0013,0.0013) | rot(90,0,0) | move(0,{fy2:.4f},{sz}) | mat("sign")',f'sign_channel = box(0.040,0.016,0.420,at=(0,{-r-.009:.4f},{sz})) | cut(box(0.024,0.012,0.43,at=(0,{-r-.005:.4f},{sz}))) | mat("zinc", metallic=1)')
inst('sign_bolts','_bs',[(0,fy2-.0013,sz+d) for d in(-.185,.185)],[(90,0,10),(90,0,40)])
for j,d in enumerate((-.140,.140)): W(f'band_s{j} = loft([({sz+d-.009:.4f},{P2(octl(R(sz+d)+.0022))}),({sz+d+.009:.4f},{P2(octl(R(sz+d)+.0022))})]) | cut(loft([({sz+d-.02:.4f},{P2(octl(R(sz+d)-.001))}),({sz+d+.02:.4f},{P2(octl(R(sz+d)-.001))})])) | mat("stainless", metallic=1)',f'band_buckle_s{j} = box(0.026,0.009,0.021) | bevel(all,0.002) | move(0,{R(sz+d)+.005:.4f},{sz+d:.4f}) | mat("stainless", metallic=1)')
oz=3.30; r=R(oz); W(f'outlet_box = box(0.060,0.084,0.120) | bevel(all,0.005,segs=2) | move({r+.032:.4f},0,{oz}) | mat("black_poly")',f'outlet_lid = box(0.010,0.076,0.052) | bevel(all,0.003,segs=2) | rot(0,12,0) | move({r+.068:.4f},0,{oz+.026}) | mat("black_poly")',f'outlet_plate = box(0.004,0.070,0.108) | bevel(all,0.001) | move({r+.0625:.4f},0,{oz}) | mat("zinc", metallic=1)')
tube('outlet_conduit',cat([(R(oz)+.026,0,oz-.056),(R(3.1)+.022,0,3.14),(R(2.9)+.0115,0,2.98),(R(2.6)+.0100,0,2.60),(R(2.1)+.0100,0,2.10),(R(1.7)+.0100,0,1.75),(R(1.6)+.006,0,1.64),(R(1.6)-.02,0,1.60)],5),.0085,'black_poly',10)
W('conduit_clips = union([box(0.006,0.046,0.016,at=(x,0,z)) | bevel(all,0.001) | add(cyl(0.0120,0.016,segs=14,at=(x+0.004,0,z))) for (x,z) in ['+','.join(f'({R(z)+.004:.4f},{z})' for z in(1.90,2.62,2.95))+']]) | mat("zinc", metallic=1)')
# string of festoon bulbs left over from winter: cable wound round the pole
P=[]; 
for i in range(133): a=i/132; z=3.42+1.02*a; q=a*2*pi*4.2+.6; c=math.cos(((q*180/pi)%45-22.5)*pi/180); rr=R(z)/max(.924,c)+.006; P.append((rr*math.sin(q),-rr*math.cos(q),z))
for k in range(3): W(f'festoon_wire_{k} = sweep(circle2d(0.0030,segs=6), {L3(P[k*44:(k+1)*44+1])}) | mat("cable")')
W('_bulb = sphere(0.0150,segs=12,rings=8) | scale(1,1,1.25) | move(0,0,0.031) | mat("bulb")','_sock = cyl(0.0085,0.022,segs=10,z0=0) | bevel(top_rim,0.002) | mat("black_poly")')
A=[];Ro=[]
for i in range(6,132,11): x,y,z=P[i]; q=math.degrees(math.atan2(x,-y)); A.append((x,y,z)); Ro.append((118+rg.uniform(-12,12),rg.uniform(-10,10),q))
inst('festoon_sockets','_sock',A,Ro); inst('festoon_bulbs','_bulb',A,Ro)
# ---- leftover bike lock at the foot
P=[]
for i in range(40): q=2*pi*i/40; rr=.128+.022*math.sin(q*1+.5); P.append((rr*math.sin(q)*1.04,-rr*math.cos(q)*1.04,.405+.032*math.sin(q+2.6)+.006*math.sin(3*q)))
W(f'lock_cable = sweep(circle2d(0.0068,segs=10), {L3(P)}, closed=true) | mat("lock_blue")'); x,y,z=P[3]; W(f'lock_body = cyl(0.0150,0.062,segs=20,axis="x") | bevel(all,0.003,segs=2) | rot(0,-8,22) | move({x:.4f},{y-.003:.4f},{z-.001:.4f}) | mat("black_poly")')
flush('streetlight')
