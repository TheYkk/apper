import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from gencommon import *
import gencommon; gencommon.WS=12; W('# End suction centrifugal water pump: motor, guarded coupling, bearing bracket, volute, gate valve, gauge, steel base on a concrete plinth. Metres, Z up, front = -Y. Shaft along X.')
f2=lambda P:'['+','.join('(%.5f,%.5f)'%tuple(p) for p in P)+']'
S=.400                                   # shaft height
def xrev(name,prof,x,mat,seg=40,metal=0,y=0,z=S,post='',d=1):
    "lathe along +X (d=1) or -X, profile = (radius, distance)"
    if prof[0][0]>0 and prof[-1][0]>0: prof=prof+[prof[0]]
    W(f'{name} = revolve([{",".join(f"({a:.5f},{b:.5f})" for a,b in prof)}], segs={seg}) | rot(0,{90*d},0) | move({x:.5f},{y:.5f},{z:.5f}){post} | mat("{mat}"{", metallic=1" if metal else ""})')
boltdef('_b10',.0088,'zinc'); boltdef('_b8',.0068,'zinc'); boltdef('_b6',.0052,'zinc'); boltdef('_nut',.0135,'anchor_steel',stud=True); boltdef('_fn',.0105,'zinc',stud=True); boltdef('_fh',.0105,'zinc'); screwdef('_scr',.0040,'zinc')
RX=lambda n:[(0,90,0)]*n
LX=lambda n:[(0,-90,0)]*n
# ---- plinth and base frame ----------------------------------------------------
rg=random.Random(12)
def rough(p,q,st,am):
    n=max(1,int(math.dist(p,q)/st)); nx,ny=-(q[1]-p[1]),q[0]-p[0]; l=math.hypot(nx,ny); return [(p[0]+(q[0]-p[0])*i/n+nx/l*(rg.uniform(-am,am) if i else 0),p[1]+(q[1]-p[1])*i/n+ny/l*(rg.uniform(-am,am) if i else 0)) for i in range(n)]
C=[(-.690,-.270),(.640,-.270),(.668,-.258),(.690,-.225),(.690,.270),(-.655,.270),(-.690,.240)]; E=[]
for a,b in zip(C,C[1:]+C[:1]): E+=rough(a,b,.030,.0022)
W(f'plinth = loft([(0,{f2(E)}),(0.0760,{f2(E)}),(0.0860,{f2([(x*.987,y*.968) for x,y in E])})]) | mat("concrete")')
W('grout = box(1.250,0.440,0.016) | bevel(vertical,0.010) | bevel(top_rim,0.009) | move(0,0,0.0890) | mat("mortar")')
bz=.092
for k,s in(('f',-1),('b',1)):
    W(f'base_channel_{k} = extrude2d([(0,0),(0.055,0),(0.055,0.008),(0.010,0.0105),(0.010,0.0695),(0.055,0.072),(0.055,0.080),(0,0.080)], -0.600, 0.600) | rot(90,0,0) | rot(0,0,90) | scale(1,{-s},1) | move(0,{s*.200},{bz}) | mat("pump_paint")')
W(f'base_cross = union([box(0.050,0.386,0.066,at=(x,0,{bz+.040})) | bevel(all,0.003) for x in [-0.565,-0.03,0.565]]) | mat("pump_paint")')
W(f'base_top = box(1.180,0.300,0.008) | bevel(all,0.0015) | move(0,0,{bz+.0780}) | mat("pump_paint")')
W(f'base_welds = union([box(0.046,0.007,0.007) | bevel(all,0.0022) | move(x+dx,s*0.1510,{bz+.0835}) for x in [-0.50,-0.30,-0.10,0.10,0.30,0.50] for dx in [0] for s in [-1,1]]) | mat("pump_paint")')
W(f'base_lugs = union([box(0.060,0.050,0.010) | bevel(vertical,0.008,segs=2) | cut(cyl(0.0085,0.05,segs=14)) | move(x,s*0.2230,{bz+.006}) for x in [-0.52,0.0,0.52] for s in [-1,1]]) | mat("pump_paint")')
inst('anchor_nuts','_nut',[(x,s*.2250,bz+.0108) for x in(-.52,0,.52) for s in(-1,1)],[(0,0,19*k) for k in range(6)])
bt=bz+.082
# drip tray under the seal, drain pipe
W(f'tray = box(0.200,0.200,0.026) | bevel(vertical,0.008,segs=2) | cut(box(0.190,0.190,0.026,at=(0,0,0.0050)) | bevel(vertical,0.006,segs=2)) | move(0.245,0,{bt+.0130}) | mat("galv", metallic=1)')
W(f'tray_drain = cyl(0.0080,0.110,segs=16,axis="y",at=(0.245,-0.1500,{bt+.0110})) | add(cyl(0.0115,0.016,segs=6,axis="y",at=(0.245,-0.1080,{bt+.0110}))) | mat("galv", metallic=1)')
# ---- motor ---------------------------------------------------------------------
mx=-.330; RM=.112
xrev('motor_core',[(0,0),(RM,0),(RM,.300),(0,.300)],mx-.150,'motor_paint',56)
fins=[a for a in range(0,360,9) if not(60<a<120) and not(236<a<304)]
W(f'motor_fins = union([box(0.292,0.0034,0.024) | move(0,0,{RM+.0085}) | rot(a,0,0) for a in {[90-a for a in fins]}]) | move({mx},0,{S}) | mat("motor_paint")')
for k,x,d in(('de',mx+.148,1),('nde',mx-.148,-1)):
    xrev(f'motor_bell_{k}',[(0,0),(.1360,0),(.1380,.003),(.1380,.020),(.1340,.024),(.1150,.030),(.0800,.040),(.0560,.050),(.0540,.060),(.0480,.063),(0,.063)] if k=='de' else [(0,0),(.1360,0),(.1380,.003),(.1380,.018),(.1300,.022),(0,.024)],x,'motor_paint',56,d=d)
    inst(f'motor_bolts_{k}','_b6',ringx(4,.1290,x+d*(.0225 if k=='de' else .0190),0,S,45),(RX if d>0 else LX)(4))
W(f'motor_ribs = union([box(0.030,0.0070,0.062) | rot(0,-68,0) | move(0.034,0,0.0850) | rot(a,0,0) for a in [0,60,120,180,240,300]]) | move({mx+.148},0,{S}) | mat("motor_paint")')
# fan cowl with real grille
cx=mx-.166
xrev('cowl',[(.1300,0),(.1420,0),(.1420,.100),(.1380,.112),(.1280,.119),(.1160,.121),(.1160,.1180),(.1270,.1160),(.1350,.1100),(.1385,.099),(.1385,.004),(.1300,.004)],cx,'motor_paint',56,d=-1)
W(f'cowl_grille = union([torus(r,0.0021,segs=36,rings=5) for r in [0.030,0.044,0.058,0.072,0.086,0.100,0.1135]] + [box(0.092,0.0042,0.0036,at=(0.072,0,0)) | rot(0,0,a) for a in [0,45,90,135,180,225,270,315]] + [cyl(0.0300,0.0032,segs=30)]) | rot(0,90,0) | move({cx-.1190:.4f},0,{S}) | mat("motor_paint")')
W(f'fan = union([box(0.080,0.0040,0.030) | rot(28,0,0) | move(0.070,0,0) | rot(0,0,a) for a in range(0,360,40)] + [cyl(0.0340,0.034,segs=24)]) | rot(0,90,0) | move({cx-.080:.4f},0,{S}) | mat("black_plastic")'.replace('range(0,360,40)','[0,40,80,120,160,200,240,280,320]'))
inst('cowl_screws','_scr',[(cx-.014,.1420*math.cos(a),S+.1420*math.sin(a)) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)],[(math.degrees(a)*1.0-90+0,0,0) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)])
W(f'motor_feet = union([box(0.240,0.052,0.014,at=({mx},s*0.1120,{bt+.0190})) | bevel(all,0.003) for s in [-1,1]] + [box(0.016,0.034,0.130,at=({mx}+dx,s*0.0960,{bt+.0830})) | bevel(all,0.004) for s in [-1,1] for dx in [-0.095,0.095]] + [box(0.200,0.014,0.120,at=({mx},s*0.0840,{bt+.0830})) | bevel(all,0.004) for s in [-1,1]]) | mat("motor_paint")')
W(f'motor_shims = union([box(0.060,0.054,0.0120,at=({mx}+dx,s*0.1120,{bt+.0060})) for s in [-1,1] for dx in [-0.095,0.095]]) | mat("steel", metallic=1)')
inst('motor_foot_bolts','_fh',[(mx+dx,s*.1200,bt+.0260) for s in(-1,1) for dx in(-.095,.095)],[(0,0,17*k) for k in range(4)])
W(f'lift_eye = torus(0.0200,0.0062,segs=28,rings=10) | rot(90,0,0) | move(0,0,0.0300) | add(cyl(0.0170,0.0080,segs=24,at=(0,0,0.0040))) | add(cyl(0.0090,0.012,segs=14,at=(0,0,0.0080))) | move({mx+.115},0,{S+.1080}) | mat("zinc", metallic=1)',f'lift_boss = cyl(0.0220,0.030,segs=24,at=({mx+.115},0,{S+.0960})) | bevel(all,0.002) | mat("motor_paint")')
# terminal box
tx,tz=mx-.030,S+.158
W(f'tbox_neck = box(0.110,0.096,0.050) | bevel(vertical,0.010,segs=2) | move({tx},0,{S+.1150}) | mat("motor_paint")',f'tbox = box(0.150,0.130,0.064) | bevel(vertical,0.012,segs=3) | bevel(all,0.003) | move({tx},0,{tz+.012}) | mat("motor_paint")',f'tbox_gasket = box(0.148,0.128,0.0030) | bevel(vertical,0.010,segs=2) | move({tx},0,{tz+.0452}) | mat("rubber")',f'tbox_lid = box(0.156,0.136,0.016) | bevel(vertical,0.013,segs=3) | bevel(top_rim,0.005,segs=2) | move({tx},0,{tz+.0545}) | mat("motor_paint")',f'tbox_plate = box(0.090,0.068,0.0050) | bevel(all,0.0018) | move({tx},0,{tz+.0635}) | mat("motor_paint")')
inst('tbox_bolts','_b6',[(tx+a*.064,b*.054,tz+.0620) for a in(-1,1) for b in(-1,1)],[(0,0,21*k) for k in range(4)])
W(f'gland = cyl(0.0165,0.012,segs=6,axis="y",at=({tx-.030},-0.0700,{tz+.012})) | add(cyl(0.0150,0.012,segs=24,axis="y",at=({tx-.030},-0.0810,{tz+.012}))) | add(cyl(0.0165,0.013,segs=6,axis="y",at=({tx-.030},-0.0920,{tz+.012}))) | mat("brass", metallic=1)',f'gland_blank = cyl(0.0165,0.008,segs=6,axis="y",at=({tx+.034},-0.0680,{tz+.012})) | bevel(all,0.0012) | mat("brass", metallic=1)')
cab=cat([(tx-.030,-.095,tz+.012),(tx-.031,-.130,tz+.008),(tx-.036,-.172,tz-.030),(tx-.046,-.190,tz-.110),(tx-.060,-.188,tz-.220),(tx-.075,-.182,tz-.300),(tx-.110,-.190,bt+.050),(tx-.150,-.215,bt+.022),(tx-.175,-.238,bt-.030),(tx-.195,-.250,.112),(tx-.245,-.247,.0990),(tx-.320,-.242,.0980)],6)
m=len(cab)//2; tube('cable_a',cab[:m+1],.0098,'cable',12); tube('cable_b',cab[m:],.0098,'cable',12)
W(f'motor_plate = box(0.108,0.0022,0.074,at=({mx},{-RM-.0100},{S})) | mat("alu_plate", metallic=1)',f'motor_plate_pad = box(0.120,0.020,0.086) | bevel(all,0.003) | move({mx},{-RM-.0005},{S}) | mat("motor_paint")')
inst('plate_rivets','_scr',[(mx+a*.049,-RM-.0112,S+b*.032) for a in(-1,1) for b in(-1,1)],[(90,0,30)]*4,[(.55,.55,.5)]*4)
earth=cat([(mx+.105,-.140,bt+.028),(mx+.130,-.160,bt+.050),(mx+.165,-.172,bt+.030),(mx+.185,-.168,bt+.012)],5)
tube('earth_wire',earth,.0036,'earth_wire',8); W(f'earth_lugs = union([cyl(0.0095,0.0030,segs=16,at=({mx+.105},-0.1390,{bt+.0268})), cyl(0.0095,0.0030,segs=16,at=({mx+.185},-0.1660,{bt+.0030}))]) | mat("copper", metallic=1)'); inst('earth_bolts','_b6',[(mx+.185,-.1660,bt+.0040)])
xrev('shaft_motor',[(0,0),(.0190,0),(.0190,.060),(0,.060)],mx+.205,'steel',24,1)
# ---- coupling and guard ---------------------------------------------------------
gx=-.052
xrev('hub_a',[(0,0),(.0340,0),(.0340,.022),(.0520,.024),(.0535,.026),(.0535,.040),(0,.040)],gx-.044,'cast_iron',36,1); xrev('hub_b',[(0,0),(.0340,0),(.0340,.022),(.0520,.024),(.0535,.026),(.0535,.040),(0,.040)],gx+.056,'cast_iron',36,1,d=-1)
W(f'spider = union([cyl(0.0480,0.014,segs=30)] + [box(0.022,0.020,0.020) | bevel(all,0.004) | move(0.0460,0,0) | rot(0,0,a) for a in [0,60,120,180,240,300]]) | rot(0,90,0) | move({gx+.006},0,{S}) | mat("spider_yellow")')
slots=[(x,a) for x in(-.045,-.015,.015,.045) for a in(-75,-45,-15,15,45,75)]
G=.0860
W(f'guard = extrude2d([({G}*cos(i*pi/18),{G}*sin(i*pi/18)) for i in range(19)] + [({G}, -0.160)][:0] + [(-{G},-0.187),(-{G-.003},-0.187)] + [({G-.003}*cos(pi-i*pi/18),{G-.003}*sin(pi-i*pi/18)) for i in range(19)] + [({G-.003},-0.187),({G},-0.187)], -0.078, 0.078)'.replace(f' + [({G}, -0.160)][:0]','')+f' | rot(90,0,0) | rot(0,0,90) | cut({"["+",".join(f"box(0.0165,0.0100,0.08) | bevel(vertical,0.0040,segs=2) | move({x},0,{G}) | rot({a},0,0)" for x,a in slots)+"]"}) | cut({"["+",".join(f"box(0.0165,0.30,0.0100) | bevel(all,0.003) | move({x},0,{z})" for x in(-.045,-.015,.015,.045) for z in(-.030,-.060,-.090,-.120))+"]"}) | move({gx},0,{S}) | mat("guard_paint")')
W(f'guard_feet = union([box(0.156,0.034,0.0040) | bevel(vertical,0.004) | move({gx},s*{G+.0150},{bt+.0420}) for s in [-1,1]]) | mat("guard_paint")',f'guard_stands = union([box(0.020,0.030,0.040,at=({gx}+dx,s*{G+.0150},{bt+.0200})) | bevel(all,0.002) for s in [-1,1] for dx in [-0.055,0.055]]) | mat("pump_paint")')
inst('guard_bolts','_b8',[(gx+dx,s*(G+.0160),bt+.0440) for s in(-1,1) for dx in(-.055,.055)],[(0,0,27*k) for k in range(4)])
# ---- bearing bracket ---------------------------------------------------------------
xrev('shaft_pump',[(0,0),(.0180,0),(.0180,.330),(0,.330)],.010,'steel',24,1)
xrev('bearing',[(0,0),(.0500,0),(.0520,.002),(.0520,.012),(.0600,.014),(.0620,.016),(.0620,.030),(.0560,.034),(.0520,.045),(.0520,.110),(.0560,.122),(.0660,.128),(.0680,.130),(.0680,.142),(.0500,.146),(0,.146)],.055,'pump_paint',44)
xrev('bearing_cover',[(0,0),(.0420,0),(.0460,.004),(.0460,.012),(0,.012)],.0560,'pump_paint',36,d=-1); inst('bearing_bolts','_b6',ringx(6,.0540,.0690,0,S,30),LX(6)); inst('bearing_cover_bolts','_scr',ringx(4,.0360,.0455,0,S,45),LX(4))
W(f'bearing_ribs = union([box(0.062,0.0065,0.020) | bevel(all,0.0022) | move(0.130,0,0.0580) | rot(a,0,0) for a in [35,-35,75,-75,125,-125]]) | move(0,0,{S}) | mat("pump_paint")')
W(f'bearing_foot = box(0.060,0.150,0.012,at=(0.130,0,{bt+.0060})) | bevel(all,0.003) | add(box(0.040,0.060,0.180,at=(0.130,0,{(bt+S)/2-.02:.4f})) | bevel(vertical,0.012,segs=2)) | add([extrude2d([(0,0),(0.036,0),(0,0.110)],-0.005,0.005) | rot(90,0,0) | rot(0,0,90*s) | move(0.130,s*0.028,{bt+.010}) for s in [-1,1]]) | mat("pump_paint")')
inst('bearing_foot_bolts','_fh',[(.130,s*.0610,bt+.0120) for s in(-1,1)],[(0,0,11),(0,0,40)])
W(f'breather = cyl(0.0105,0.014,segs=6,at=(0.110,0,{S+.0570})) | add(cyl(0.0070,0.012,segs=14,at=(0.110,0,{S+.0680}))) | add(cyl(0.0135,0.014,segs=22,at=(0.110,0,{S+.0790})) | bevel(top_rim,0.004,segs=2)) | mat("brass", metallic=1)')
W(f'sight_ring = pipe(0.0165,0.0110,0.012,segs=28,axis="y",at=(0.150,-0.0560,{S-.012})) | mat("brass", metallic=1)',f'sight_glass = cyl(0.0112,0.008,segs=24,axis="y",at=(0.150,-0.0550,{S-.012})) | mat("oil_glass")')
W(f'grease = union([cyl(0.0050,0.008,segs=6,at=(x,0,{S+z})) | add(cyl(0.0028,0.010,segs=10,at=(x,0,{S+z+.007}))) | add(sphere(0.0037,segs=10,rings=6,at=(x,0,{S+z+.0125}))) for x in [0.0780]]) | mat("brass", metallic=1)'.replace(f'{S+z}' if 0 else '~','') if 0 else f'grease = cyl(0.0050,0.010,segs=6,at=(0.0780,0,{S+.0640})) | add(cyl(0.0028,0.010,segs=10,at=(0.0780,0,{S+.0720}))) | add(sphere(0.0037,segs=10,rings=6,at=(0.0780,0,{S+.0780}))) | mat("brass", metallic=1)')
# open lantern and packing gland
W(f'lantern = pipe(0.0975,0.0860,0.084,segs=48,axis="x",at=(0.2430,0,{S})) | cut(box(0.058,0.30,0.092,at=(0.2400,0,{S})) | bevel(all,0.010,segs=2)) | cut(box(0.058,0.070,0.30,at=(0.2400,0,{S})) | bevel(all,0.010,segs=2)) | mat("pump_paint")')
xrev('lantern_flange',[(0,0),(.0980,0),(.1020,.003),(.1020,.010),(0,.010)],.1950,'pump_paint',48)
xrev('gland_box',[(0,0),(.0380,0),(.0400,.002),(.0400,.030),(0,.030)],.258,'pump_paint',32)
W(f'gland_follower = cyl(0.0285,0.022,segs=26,axis="x",at=(0.2420,0,{S})) | add(box(0.0090,0.096,0.034,at=(0.2350,0,{S})) | bevel(all,0.004)) | mat("brass", metallic=1)',f'gland_studs = union([cyl(0.0042,0.056,segs=12,axis="x",at=(0.2380,s*0.0390,{S})) for s in [-1,1]]) | mat("zinc", metallic=1)'); inst('gland_nuts','_b6',[(.2305,s*.0390,S) for s in(-1,1)],LX(2))
# ---- volute -------------------------------------------------------------------------
vx=.345; V=[]
for i in range(15):
    q=-1+2*i/14; q=math.sin(q*pi/2); t_=q*.0560; ins=.046*(1-math.sqrt(max(0,1-abs(q)**2.6))); P=[]
    for k in range(72): a=2*pi*k/72; r=.138+.046*(((a+pi*.5)%(2*pi))/(2*pi))**1.0; 
    P=[]
    for k in range(72):
        a=2*pi*k/72; u=((a/(2*pi)-.02)%1); r=.140+.044*u; e=.98-u
        if u>.90: r=.140+.044*(.90-(u-.90)*9.0*1.0)            # blend back at the cut-water
        P.append((-(r-ins)*math.cos(a),-(r-ins)*math.sin(a)))
    V.append(f'({t_:.5f},{f2(P)})')
W(f'volute = loft([{",".join(V)}]) | rot(0,90,0) | move({vx},0,{S}) | mat("pump_paint")')
xrev('casing_ring',[(0,0),(.1360,0),(.1390,.003),(.1390,.0130),(.1360,.0160),(0,.0160)],.2830,'pump_paint',56); inst('casing_bolts','_b8',ringx(10,.1210,.2840,0,S,18),LX(10))
W(f'casing_feet = union([box(0.070,0.060,0.014,at=({vx},s*0.1130,{bt+.0070})) | bevel(all,0.003) for s in [-1,1]] + [extrude2d([(0.070,0),(0.128,0),(0.128,0.012),(0.105,0.130),(0.070,0.130)],-0.009,0.009) | rot(90,0,0) | rot(0,0,90*s) | move({vx},0,{bt+.010}) for s in [-1,1]]) | mat("pump_paint")')
inst('casing_foot_bolts','_fh',[(vx+dx,s*.1240,bt+.0138) for s in(-1,1) for dx in(-.020,.020)],[(0,0,13*k) for k in range(4)])
W(f'drain_plug = cyl(0.0140,0.012,segs=20,axis="y",at=({vx},-0.1220,{S-.108})) | add(cyl(0.0098,0.014,segs=6,axis="y",at=({vx},-0.1330,{S-.108})) | bevel(all,0.001)) | mat("brass", metallic=1)')
W(f'volute_arrow = extrude2d([(-0.050,-0.007),(0.014,-0.007),(0.014,-0.017),(0.050,0),(0.014,0.017),(0.014,0.007),(-0.050,0.007)],0,0.004) | bevel(top_rim,0.0012) | rot(0,0,0) | rot(0,90,0) | rot(20,0,0) | move({vx+.0540},0.0,{S+.115}) | mat("pump_paint")' if 0 else '')
# discharge neck and flange
W(f'neck = loft([({S+.100},{f2([(.047*math.cos(2*pi*k/36),.056*math.sin(2*pi*k/36)) for k in range(36)])}),({S+.165},{f2([(.043*math.cos(2*pi*k/36),.047*math.sin(2*pi*k/36)) for k in range(36)])}),({S+.205},{f2([(.0405*math.cos(2*pi*k/36),.0405*math.sin(2*pi*k/36)) for k in range(36)])}),({S+.265},{f2([(.0405*math.cos(2*pi*k/36),.0405*math.sin(2*pi*k/36)) for k in range(36)])})]) | move({vx},0,0) | mat("pump_paint")')
W(f'neck_ribs = union([extrude2d([(0.036,0.110),(0.075,0.110),(0.066,0.160),(0.045,0.232),(0.036,0.232)],-0.0045,0.0045) | bevel(all,0.0015) | rot(90,0,0) | rot(0,0,a) for a in [90,270]]) | move({vx},0,{S}) | mat("pump_paint")')
def flange(n,z,mat,r=.0800,h=.017): W(f'{n} = cyl({r},{h},segs=48,z0={z:.4f}) | bevel(all,0.002) | add(cyl({r*.62:.4f},{h+.012},segs=36,z0={z-.006:.4f}) | bevel(all,0.004)) | move({vx},0,0) | mat("{mat}")')
def fbolts(n,z0,z1,r=.0640,k=8):   # studs through a flange pair
    P=[(vx+r*math.cos(pi/k+2*pi*i/k),r*math.sin(pi/k+2*pi*i/k)) for i in range(k)]; inst(n+'_h','_fh',[(x,y,z0) for x,y in P],[(180,0,9*i) for i in range(k)]); inst(n+'_n','_fn',[(x,y,z1) for x,y in P],[(0,0,23*i) for i in range(k)])
z1=S+.250; flange('neck_flange',z1,'pump_paint'); W(f'flange_gasket_a = cyl(0.0720,0.003,segs=44,z0={z1+.0170}) | move({vx},0,0) | mat("gasket")'); flange('valve_flange_lo',z1+.020,'valve_paint'); fbolts('fl_bolts_a',z1,z1+.037)
# gate valve, bonnet to the front
vz=z1+.125
W(f'valve_body = sphere(0.0600,segs=40,rings=22) | scale(1,0.92,1) | add(cyl(0.0440,0.180,segs=36)) | add(torus(0.0590,0.0040,segs=40,rings=8) | rot(90,0,0) | move(0,-0.012,0)) | move({vx},0,{vz}) | mat("valve_paint")')
flange('valve_flange_hi',vz+.0720,'valve_paint'); zt=vz+.0890; W(f'flange_gasket_b = cyl(0.0720,0.003,segs=44,z0={zt}) | move({vx},0,0) | mat("gasket")'); flange('pipe_flange',zt+.003,'pipe_paint'); fbolts('fl_bolts_b',vz+.0720,zt+.020)
W(f'pipe_up = pipe(0.0380,0.0330,0.080,segs=36,z0={zt+.010}) | move({vx},0,0) | mat("pipe_paint")',f'pipe_weld = torus(0.0385,0.0034,segs=36,rings=8) | move({vx},0,{zt+.0270}) | mat("pipe_paint")',f'pipe_cap = cyl(0.0395,0.0100,segs=36,z0={zt+.0850}) | bevel(top_rim,0.003) | move({vx},0,0) | mat("blue_cap")')
W(f'valve_bonnet_lo = box(0.104,0.012,0.082) | bevel(all,0.004) | add(cyl(0.0420,0.040,segs=32,axis="y",at=(0,0.022,0))) | move({vx},-0.0720,{vz}) | mat("valve_paint")',f'valve_bonnet_hi = box(0.104,0.012,0.082) | bevel(all,0.004) | add(cone(0.0360,0.0200,0.045,segs=30) | rot(90,0,0) | move(0,-0.026,0)) | move({vx},-0.0865,{vz}) | mat("valve_paint")',f'bonnet_gasket = box(0.100,0.0030,0.078,at=({vx},-0.0793,{vz})) | mat("gasket")')
inst('bonnet_bolts','_b8',[(vx+a*.0420,-.0922,vz+b*.0305) for a in(-1,1) for b in(-1,1)],[(90,0,15*k) for k in range(4)])
W(f'valve_gland = cyl(0.0195,0.018,segs=6,axis="y",at=({vx},-0.1420,{vz})) | bevel(all,0.0015) | mat("brass", metallic=1)',f'valve_stem = cyl(0.0075,0.090,segs=16,axis="y",at=({vx},-0.1850,{vz})) | mat("steel", metallic=1)')
W(f'handwheel = torus(0.0740,0.0082,segs=56,rings=12) | add(cyl(0.0165,0.018,segs=24)) | add([sweep(rect2d(0.0120,0.0065,r=0.002,segs=2), [(0.010,0,0),(0.034,0,0.004),(0.058,0,0.003),(0.072,0,0)]) | rot(0,0,a) for a in [0,72,144,216,288]]) | rot(90,0,0) | move({vx},-0.2120,{vz}) | mat("wheel_red")',f'wheel_nut = cyl(0.0110,0.008,segs=6,axis="y",at=({vx},-0.2240,{vz})) | add(cyl(0.0060,0.007,segs=12,axis="y",at=({vx},-0.2300,{vz}))) | mat("zinc", metallic=1)')
# gauge on a siphon from the neck
gz=S+.182; gX=vx+.105
W(f'gauge_pipe = sweep(circle2d(0.0060,segs=12), {L3(cat([(vx+.034,-.020,gz),(vx+.060,-.045,gz),(vx+.085,-.066,gz),(gX,-.074,gz+.012),(gX,-.074,gz+.040)],5))}) | mat("brass", metallic=1)',f'gauge_cock = cyl(0.0095,0.020,segs=6,at=({gX},-0.0740,{gz+.034})) | add(cyl(0.0068,0.026,segs=14,axis="x",at=({gX+.010},-0.0740,{gz+.034}))) | add(box(0.0045,0.010,0.036,at=({gX+.0240},-0.0740,{gz+.046})) | bevel(all,0.0015)) | mat("brass", metallic=1)')
yrev('gauge_case',[(0,0),(.0370,0),(.0395,.003),(.0395,.022),(.0420,.0235),(.0420,.0295),(.0400,.0315),(.0365,.0315),(.0360,.0265),(0,.0265)],gX,-.062,gz+.088,'gauge_chrome',48,1)
yrev('gauge_dial',[(0,0),(.0362,0),(.0362,.0012),(0,.0012)],gX,-.0882,gz+.088,'gauge_face',40)
W(f'gauge_needle = box(0.0016,0.0010,0.0340) | move(0,0,0.0090) | rot(0,-38,0) | move({gX},-0.0906,{gz+.088}) | mat("needle_black")',f'gauge_pin = cyl(0.0034,0.0034,segs=12,axis="y",at=({gX},-0.0914,{gz+.088})) | mat("needle_black")',f'gauge_stem = cyl(0.0080,0.016,segs=6,at=({gX},-0.0740,{gz+.0460})) | mat("brass", metallic=1)')
# suction side
def xfl(n,x,mat,r=.0960,h=.018): W(f'{n} = cyl({r},{h},segs=52,axis="x") | bevel(all,0.002) | add(cyl({r*.64:.4f},{h+.012},segs=36,axis="x") | bevel(all,0.004)) | move({x+h/2:.4f},0,{S}) | mat("{mat}")')
xrev('suction_neck',[(0,0),(.0900,0),(.0860,.012),(.0700,.026),(.0560,.040),(.0520,.055),(.0520,.110),(0,.110)],.385,'pump_paint',44)
xfl('suction_flange',.482,'pump_paint'); W(f'flange_gasket_c = cyl(0.0870,0.003,segs=44,axis="x",at=(0.5015,0,{S})) | mat("gasket")'); xfl('suction_pipe_flange',.503,'pipe_paint')
P=[(.0780*math.cos(pi/8+2*pi*i/8),S+.0780*math.sin(pi/8+2*pi*i/8)) for i in range(8)]; inst('fl_bolts_c_h','_fh',[(.482,y,z) for y,z in P],LX(8)); inst('fl_bolts_c_n','_fn',[(.521,y,z) for y,z in P],RX(8))
W(f'suction_pipe = pipe(0.0500,0.0445,0.105,segs=40,axis="x",at=(0.5700,0,{S})) | mat("pipe_paint")',f'suction_weld = torus(0.0505,0.0038,segs=40,rings=8) | rot(0,90,0) | move(0.5320,0,{S}) | mat("pipe_paint")',f'suction_cap = cyl(0.0520,0.012,segs=40,axis="x",at=(0.6210,0,{S})) | bevel(all,0.003) | mat("blue_cap")')
W(f'prime_plug = cyl(0.0125,0.022,segs=20,at=(0.4400,0,{S+.0600})) | add(cyl(0.0095,0.012,segs=6,at=(0.4400,0,{S+.0750})) | bevel(all,0.001)) | mat("brass", metallic=1)')
# pump data plate on the bearing bracket side of the base and a strut
W(f'pump_plate = box(0.104,0.0020,0.056,at=(0.200,-0.2008,{bz+.0400})) | mat("alu_plate", metallic=1)'); inst('pump_plate_rivets','_scr',[(.200+a*.0465,-.2016,bz+.040+b*.0225) for a in(-1,1) for b in(-1,1)],[(90,0,0)]*4,[(.55,.55,.5)]*4)
save(os.path.expanduser('~/kit/assets/water_pump/water_pump.sculta'))
