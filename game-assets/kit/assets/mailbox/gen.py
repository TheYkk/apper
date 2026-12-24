import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from gencommon import *
W('# Street collection mailbox: round top, pull-down hopper, collection door, four feet on a concrete pad. Metres, Z up, front = -Y. Fictional operator MERIDIAN POST.')
# body: width x .50, depth y .52, side profile in (y,z) with a half round top, extruded along x
BW,BD=.500,.520; z0,zs=.170,1.010; r=BD/2; dome=.245
def side(o=0,n=26,zb=z0):    # outline (y,z), offset outward by o
    P=[(-r-o,zb),(r+o,zb)]; return P+[((r+o)*math.cos(pi*i/n),zs+(dome+o)*math.sin(pi*i/n)) for i in range(n+1)]
f2=lambda P:'['+','.join('(%.5f,%.5f)'%p for p in P)+']'
def ext(P,x0,x1): return f'extrude2d({f2(P)}, {x0:.5f}, {x1:.5f}) | rot(90,0,0) | rot(0,0,90)'   # (y,z) outline, runs along +x
hz=.985    # hopper centre
W(f'body = {ext(side(),-BW/2+.004,BW/2-.004)} | cut(box(0.392,0.20,0.172,at=(0,{-r-.03},{hz}))) | mat("blue_paint")')
for k,s in(('l',-1),('r',1)):
    # side rims: rolled edge that overlaps the wrapper
    path=[(s*(BW/2-.001),y,z) for y,z in side(.0015,30)[1:]]+[(s*(BW/2-.001),-r-.0015,z0)]
    W(f'rim_{k} = sweep(circle2d(0.0075,segs=8), {L3([path[0]]+[(s*(BW/2-.001),y,z) for y,z in side(.0015,30)[2:]]+[path[-1]])}) | mat("blue_paint")')
    inner=side(-.040,22,z0+.045); outer=side(-.034,22,z0+.039)
    W(f'panel_{k} = {ext(inner,0,.0035)} | bevel(top_rim,0.001) | move({s*(BW/2-.0045)-(0 if s>0 else .0035):.5f},0,0) | mat("blue_paint")')
W(f'rivets_def = box(0.001,0.001,0.001)' if 0 else '_riv = sphere(0.0052,segs=12,rings=6) | scale(1,1,0.55) | mat("blue_paint")')
at=[];ro=[]
for s in(-1,1):
    for i in range(9): at.append((s*(BW/2-.0040),-r+.018,.215+i*.093 if i<8 else .965)); ro.append((0,s*90,0))
    for i in range(9): at.append((s*(BW/2-.0040),r-.018,.215+i*.093 if i<8 else .965)); ro.append((0,s*90,0))
    for i in range(1,10): a=pi*i/10; at.append((s*(BW/2-.0040),(r-.018)*math.cos(a),zs+(dome-.018)*math.sin(a))); ro.append((0,s*90,0))
inst('rivets_side','_riv',at,ro)
W(f'base_skirt = box({BW+.012},{BD+.012},0.052,at=(0,0,{z0+.012})) | bevel(vertical,0.008,segs=2) | bevel(top_rim,0.004,segs=2) | mat("blue_paint")')
# hopper: recessed frame, tilting door with pull bar, chute behind
def frame(n,w,h,iw,ih,d,y,z,bv):     # four welded bars, so the UV islands stay slim
    a,b=(w-iw)/2,(h-ih)/2
    for k,(sx,sz,x,q) in {'t':(w,b,0,(ih+b)/2),'b':(w,b,0,-(ih+b)/2),'l':(a,ih+.002,-(iw+a)/2,0),'r':(a,ih+.002,(iw+a)/2,0)}.items(): W(f'{n}_{k} = box({sx},{d},{sz}) | bevel(all,{bv}) | move({x},{y},{z+q}) | mat("blue_paint")')
frame('hop_frame',.436,.214,.372,.152,.016,-r-.006,hz,.0020)
W(f'hop_well = box(0.392,0.150,0.172) | cut(box(0.372,0.150,0.152,at=(0,-0.010,0))) | move(0,{-r+.0745},{hz}) | mat("inner_metal", metallic=1)')
tilt=17; hy=-r-.004; hb=hz-.073
def door(m): return f'{m} | rot({tilt},0,0) | move(0,{hy},{hb})'
W('hop_door = '+door('box(0.364,0.0075,0.146,at=(0,0,0.073)) | bevel(all,0.0025,segs=2)')+' | mat("blue_paint")')
W('hop_door_fold = '+door('box(0.352,0.028,0.0050,at=(0,-0.012,0.1435)) | bevel(all,0.0018)')+' | mat("blue_paint")')
W('hop_cheeks = union(['+', '.join(door(f'extrude2d([(0.002,0.004),(0.118,0.128),(0.112,0.139),(0.002,0.140)],-0.0015,0.0015) | rot(90,0,0) | rot(0,0,90) | move({x},0,0)') for x in(-.176,.176))+']) | mat("inner_metal", metallic=1)')
W('hop_tray = '+door('box(0.350,0.003,0.150,at=(0,0.0620,0.070)) | rot(0,0,0)')+' | mat("inner_metal", metallic=1)')
W('hop_handle = '+door('sweep(circle2d(0.0080,segs=14), '+L3([(-.092,-.002,.098),(-.092,-.020,.098)]+[(-.092+.016*(1-math.cos(a)),-.020-.016*math.sin(a),.098) for a in(pi/6,pi/3,pi/2)]+[(.092-.016*(1-math.cos(a)),-.020-.016*math.sin(a),.098) for a in(pi/2,pi/3,pi/6)]+[(.092,-.020,.098),(.092,-.002,.098)])+')')+' | mat("handle_steel", metallic=1)')
W('hop_handle_plates = union(['+', '.join(door(f'cyl(0.0165,0.004,segs=22,axis="y",at=({x},-0.0050,0.098)) | bevel(all,0.0010)') for x in(-.092,.092))+']) | mat("handle_steel", metallic=1)')
W(f'hop_hinge = cyl(0.0062,0.352,segs=14,axis="x",at=(0,{hy-.003:.5f},{hb-.002:.5f})) | cut(box(0.0016,0.03,0.03,at=(0,{hy-.003:.5f},{hb-.002:.5f})), at=[(x*0.050,0,0) for x in [-3,-2,-1,0,1,2,3]]) | mat("handle_steel", metallic=1)')
W(f'hop_visor = extrude2d([(0,0),(-0.050,-0.016),(-0.050,-0.0205),(0,-0.0060)],-0.205,0.205) | rot(90,0,0) | rot(0,0,90) | move(0,{-r-.008},{hz+.128}) | mat("blue_paint")')
screwdef('_scr',.0052,'handle_steel')
inst('hop_screws','_scr',[(sx*.2020,-r-.0135,hz+sz*.0915) for sx in(-1,-.33,.33,1) for sz in(-1,1)],[(90,0,37*i) for i in range(8)])
# collection door on the front, lower
dz0,dz1=.262,.820; dc=(dz0+dz1)/2
frame('cdoor_frame',.410,dz1-dz0+.040,.376,dz1-dz0+.004,.012,-r-.003,dc,.0018)
W(f'cdoor = box(0.368,0.013,{dz1-dz0-.004}) | bevel(all,0.0035,segs=2) | cut(box(0.300,0.012,0.205,at=(0,-0.0085,0.140)) | bevel(all,0.0025)) | cut(box(0.300,0.012,0.205,at=(0,-0.0085,-0.150)) | bevel(all,0.0025)) | move(0,{-r-.0040},{dc}) | mat("blue_paint")')
W(f'cdoor_ribs = union([box(0.262,0.006,0.010,at=(0,{-r-.0060},{dc-.150}+i*0.034)) | bevel(all,0.0024) for i in [-2,-1,0,1,2]]) | mat("blue_paint")')
for i,zz in enumerate((dz0+.080,dc,dz1-.080)):
    W(f'cdoor_hinge_{i} = cyl(0.0085,0.074,segs=16,at=(-0.1910,{-r-.0140},{zz:.4f})) | cut(box(0.04,0.04,0.0014,at=(-0.1910,{-r-.0140},{zz:.4f})), at=[(0,0,-0.0125),(0,0,0.0125)]) | add(sphere(0.0072,segs=12,rings=6,at=(-0.1910,{-r-.0140},{zz+.0370:.4f}))) | mat("handle_steel", metallic=1)')
# locks
W(f'lock_plate = box(0.044,0.0060,0.088) | bevel(vertical,0.004,segs=2) | bevel(all,0.0012) | move(0.1580,{-r-.0125},{dc+.004}) | mat("handle_steel", metallic=1)')
W(f'lock_cyl = cyl(0.0125,0.0110,segs=26,axis="y",at=(0.1580,{-r-.0165},{dc+.020})) | bevel(all,0.0012) | cut(box(0.0022,0.010,0.0090,at=(0.1580,{-r-.0220},{dc+.020}))) | mat("brass", metallic=1)')
W(f'lock_cover = cyl(0.0150,0.0024,segs=24,axis="y") | add(box(0.012,0.0024,0.022,at=(0,0,0.014))) | rot(0,38,0) | move(0.1720,{-r-.0178},{dc+.0400}) | mat("handle_steel", metallic=1)')
W(f'lock_pull = cyl(0.0078,0.018,segs=20,axis="y",at=(0.1580,{-r-.0220},{dc-.020})) | add(cyl(0.0120,0.0060,segs=24,axis="y",at=(0.1580,{-r-.0320},{dc-.020})) | bevel(all,0.0012)) | mat("handle_steel", metallic=1)')
inst('lock_screws','_scr',[(.1580+sx*.0155,-r-.0150,dc+.004+sz*.0375) for sx in(-1,1) for sz in(-1,1)],[(90,0,31*i) for i in range(4)],[(.62,.62,.62)]*4)
# schedule holder (between hopper and door) and number plate
W(f'info_frame = box(0.262,0.0070,0.044) | bevel(vertical,0.003,segs=2) | cut(box(0.246,0.02,0.029)) | bevel(all,0.0012) | move(0,{-r-.0035},0.8640) | mat("handle_steel", metallic=1)',f'info_card = box(0.250,0.0030,0.033,at=(0,{-r-.0020},0.8640)) | mat("card")')
# times plate on the crown front
ta=math.radians(41.7); ny,nz=-math.cos(ta),math.sin(ta); cy0,cz0=-.1990,1.1676; T=lambda d:f'rot({-41.7},0,0) | move(0,{cy0+ny*d:.5f},{cz0+nz*d:.5f})'
W(f'times_frame = box(0.190,0.0170,0.106) | bevel(all,0.0030,segs=2) | cut(box(0.170,0.010,0.086,at=(0,-0.0095,0))) | {T(-.0030)} | mat("handle_steel", metallic=1)',f'times_card = box(0.172,0.0030,0.088) | {T(.0005)} | mat("card")')
inst('times_screws','_scr',[(sx*.0897,cy0+ny*.0050+nz*sz*.0478,cz0+nz*.0050-ny*sz*.0478) for sx in(-1,1) for sz in(-1,1)],[(90-41.7,0,0)]*4,[(.6,.6,.6)]*4)
# back access plate, vents, data plate
W(f'back_plate = box(0.300,0.0050,0.360) | bevel(vertical,0.010,segs=3) | bevel(all,0.0012) | move(0,{r+.0015},0.5200) | mat("blue_paint")')
inst('back_screws','_scr',[(sx*.136,r+.0040,.5200+sz*.166) for sx in(-1,1) for sz in(-1,0,1)],[(-90,0,23*i) for i in range(6)])
W(f'back_vents = union([(extrude2d([(0,0),(0.010,-0.012),(0.010,-0.0145),(0,-0.0145)],-0.090,0.090) | rot(90,0,0) | rot(0,0,90) | move(0,{r-.001},0.930+i*0.026)) for i in range(4)]) | mat("blue_paint")')
W(f'data_plate = box(0.110,0.0016,0.062,at=(0,{r+.0008},0.800)) | mat("alu_plate", metallic=1)')
inst('data_rivets','_riv',[(sx*.048,r+.0016,.800+sz*.0240) for sx in(-1,1) for sz in(-1,1)],[(-90,0,0)]*4,[(.5,.5,.5)]*4)
# legs: cast feet with flanges, anchors
for i,(sx,sy) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
    x,y=sx*.205,sy*.210
    W(f'leg_{i} = loft([(0.058,{f2([(-.034,-.034),(.034,-.034),(.034,.034),(-.034,.034)])}),(0.066,{f2([(-.032,-.032),(.032,-.032),(.032,.032),(-.032,.032)])}),(0.090,{f2([(-.023,-.023),(.023,-.023),(.023,.023),(-.023,.023)])}),(0.150,{f2([(-.026,-.026),(.026,-.026),(.026,.026),(-.026,.026)])}),(0.175,{f2([(-.034,-.034),(.034,-.034),(.034,.034),(-.034,.034)])})]) | bevel(vertical,0.006,segs=2) | move({x},{y},0) | mat("blue_paint")')
    W(f'foot_{i} = box(0.098,0.098,0.0110) | bevel(vertical,0.012,segs=3) | bevel(top_rim,0.0025,segs=2) | move({x},{y},0.0565) | mat("blue_paint")')
W('_anch = cyl(0.0125,0.0022,segs=18,z0=0) | add(cyl(0.0098,0.0078,segs=6,z0=0.0020) | bevel(top_rim,0.0010)) | add(cyl(0.0058,0.0110,segs=12,z0=0.0090) | bevel(top_rim,0.0010)) | mat("anchor_steel", metallic=1)')
inst('anchors','_anch',[(sx*.205+dx*.0385,sy*.210+dx*.0385*(1 if sx*sy<0 else -1),.0620) for sx in(-1,1) for sy in(-1,1) for dx in(-1,1)],[(0,0,17*i) for i in range(8)])
# concrete pad, chipped corners
rg=random.Random(8)
def rough(p,q,st,am):
    n=max(1,int(math.dist(p,q)/st)); nx,ny=-(q[1]-p[1]),q[0]-p[0]; l=math.hypot(nx,ny); return [(p[0]+(q[0]-p[0])*i/n+nx/l*(rg.uniform(-am,am) if i else 0),p[1]+(q[1]-p[1])*i/n+ny/l*(rg.uniform(-am,am) if i else 0)) for i in range(n)]
C=[(-.315,-.325),(.250,-.325),(.283,-.304),(.315,-.262),(.315,.325),(-.262,.325),(-.300,.300),(-.315,.255)]; E=[]
for a,b in zip(C,C[1:]+C[:1]): E+=rough(a,b,.028,.0022)
sc=lambda k:[(x*k,y*k) for x,y in E]
W(f'pad = loft([(0,{f2(sc(1))}),(0.0440,{f2(sc(1))}),(0.0510,{f2(sc(.988))})]) | mat("concrete")')
W('grout = union([box(0.112,0.112,0.006,at=(sx*0.205,sy*0.210,0.0500)) | bevel(top_rim,0.004) for sx in [-1,1] for sy in [-1,1]]) | mat("mortar")')
# weeds and leaves at the feet, letters peeking out of the hopper
W('hop_letter_a = '+door('box(0.180,0.0016,0.110) | rot(-6,3,0) | move(-0.060,0.0300,0.1000)')+' | mat("paper")','hop_letter_b = '+door('box(0.150,0.0022,0.100) | rot(-3,-5,0) | move(0.050,0.0390,0.0960)')+' | mat("kraft")')
save(os.path.expanduser('~/kit/assets/mailbox/mailbox.sculta'))
