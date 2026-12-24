import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_set2'))
from gen2 import *
W('# Bus stop: glazed shelter with arched roof, light box, bench, timetable case, live display, stop flag, piece of pavement. Metres, Z up, front (road side) = -Y.')
rg=random.Random(21); G0=.120; XP=[-1.50,-.50,.50,1.50]; YB=.480; YF=-.360
boltdef('_bolt',.0095,'zinc'); boltdef('_nut',.0130,'anchor',stud=True); screwdef('_scr',.0050,'zinc')
# ---- pavement
W('bed = box(3.880,1.660,0.070) | move(0,-0.100,0.035) | mat("mortar")')
for i in range(4): x=-1.4625+.975*i; box(f'kerb_{i}',(.969,.150,.106),(x,-.875,.0645+rg.uniform(-.002,.002)),'granite',.010,2,rot=(0,rg.uniform(-.15,.15),rg.uniform(-.2,.2)))
for i in range(13): box(f'tactile_{i:02d}',(.2955,.2955,.055),(-1.80+.30*i,-.650,G0-.0275+rg.uniform(-.0022,.0010)),'tactile',.0035,1,rot=(rg.uniform(-.3,.3),rg.uniform(-.3,.3),0))
for r in range(3):
    for i in range(11):
        off=.195*(r%2); x0=-1.95+.39*i-off; x1=x0+.39; x0=max(x0,-1.95); x1=min(x1,1.95)
        if x1-x0<.05: continue
        box(f'paver_{r}{i:02d}',(x1-x0-.005,.4115,.055),((x0+x1)/2,-.292+.4165*r,G0-.0275+rg.uniform(-.0028,.0010)),'paver',.0045,1,rot=(rg.uniform(-.35,.35),rg.uniform(-.35,.35),0))
# ---- posts with feet
def post(n,x,y,h,sx=.060,sy=.070):
    W(f'post_{n} = box({sx},{sy},{h-G0:.4f}) | bevel(vertical,0.007,segs=2) | cut([box(0.0070,0.0100,{h-G0-.1:.4f},at=(s*{sx/2},0,0)) for s in [-1,1]]) | move({x},{y},{(h+G0)/2:.4f}) | mat("frame_paint")')
    box(f'foot_{n}',(.150,.140,.0120),(x,y,G0+.0065),'frame_paint',.002); W(f'foot_ribs_{n} = union([extrude2d([({sx/2-.002},0),(0.066,0),(0.066,0.010),({sx/2-.002},0.080)],-0.0035,0.0035) | rot(90,0,0) | rot(0,0,a) for a in [0,180]]) | move({x},{y},{G0+.0120}) | mat("frame_paint")')
    inst(f'foot_nuts_{n}','_nut',[(x+a,y+b,G0+.0120) for a in(-.055,.055) for b in(-.050,.050)],[(0,0,rg.uniform(0,60)) for _ in range(4)])
# arched roof
YR0,YR1=-.830,.640
def rz(y): u=(y-YR0)/(YR1-YR0); return 2.430+.150*math.sin(pi*(u*.82+.12))-.055*u
for i,x in enumerate(XP): post(f'b{i}',x,YB,rz(YB)-.045)
post('fl',-1.50,YF,rz(YF)-.045); post('fr',1.50,YF,rz(YF)-.045)
ys=[YR0+(YR1-YR0)*k/16 for k in range(17)]; XR=[-1.66,-.83,0,.83,1.66]
for i,x in enumerate(XR): W(f'roof_rib_{i} = sweep(rect2d(0.044,0.050), {L3([(x,y,rz(y)-.018) for y in ys])}, up=(1,0,0)) | mat("frame_paint")',f'roof_cap_{i} = sweep(rect2d(0.058,0.0060), {L3([(x,y,rz(y)+.0165) for y in ys])}, up=(1,0,0)) | mat("aluminium", metallic=1)'.replace('rect2d(0.058,0.0060)','rect2d(0.0060,0.058)').replace('', ''))
O[-2]=O[-2]
for i in range(4):
    a,b=XR[i]+.010,XR[i+1]-.010; sheet(f'roof_panel_{i}',[[(a+(b-a)*k/2,y,rz(y)+.0085) for y in ys] for k in range(3)],'polycarb',.0080)
A=[(x+s*.0,y,rz(y)+.0195) for x in XR for y in ys[1::3] for s in(0,)]; inst('roof_screws','_scr',A,[(0,0,rg.uniform(0,180)) for _ in A],[(1.1,1.1,1.1)]*len(A))
for n,y in(('m',.02),): W(f'roof_purlin_{n} = box(3.300,0.040,0.040) | bevel(all,0.004) | move(0,{y},{rz(y)-.052}) | mat("frame_paint")')
zb=rz(YB)-.062; box('beam_back',(3.300,.060,.070),(0,YB,zb),'frame_paint',.005); zf=rz(YF)-.062; 
for s,n in((-1,'l'),(1,'r')): box(f'beam_side_{n}',(.050,YB-YF-.06,.060),(s*1.50,(YB+YF)/2,min(zb,zf)-.004),'frame_paint',.005)
box('beam_mid',(2.940,.050,.060),(0,YF,zf),'frame_paint',.005)
# fascia, raised letters, end caps
zz=rz(YR0)-.012; box('fascia',(3.420,.036,.170),(0,YR0-.020,zz),'fascia',.005,2); W('fascia_ends = union(['+','.join(f'(box(0.012,0.048,0.182) | bevel(all,0.003) | move({s*1.716},{YR0-.020},{zz:.4f}))' for s in(-1,1))+']) | mat("frame_paint")')
box('fascia_trim',(3.420,.006,.012),(0,YR0-.041,zz-.074),'accent',.0015)
txt='HARBOUR ROAD'; GL=[glyph(c,.082,.010) if c!=' ' else (None,.040) for c in txt]; x=-1.18
for k,(g,w) in enumerate(GL):
    w*=1.07
    if g: W(f'letter_{k:02d} = {g} | rot(90,0,0) | move({x+w/2:.4f},{YR0-.0375:.4f},{zz+.012:.4f}) | mat("letter_white")')
    x+=w
# gutter and downpipe
gy=YR1+.020; W(f'gutter = extrude2d([(-0.035,0.040),(-0.035,-0.030),(-0.020,-0.042),(0.020,-0.042),(0.036,-0.026),(0.036,0.030),(0.042,0.030),(0.042,-0.030),(0.024,-0.048),(-0.024,-0.048),(-0.041,-0.034),(-0.041,0.040)],-1.70,1.70) | rot(90,0,90) | move(0,{gy},{rz(YR1)-.012:.4f}) | mat("aluminium", metallic=1)',f'gutter_ends = union([box(0.004,0.084,0.090) | move(s*1.700,{gy},{rz(YR1)-.016:.4f}) for s in [-1,1]]) | mat("aluminium", metallic=1)')
zg=rz(YR1)-.055; dx=1.565
tube('downpipe',cat([(dx,gy,zg),(dx,gy,zg-.06),(dx,YB+.060,zg-.18),(dx,YB+.046,zg-.27)],6)+[(dx,YB+.046,1.75),(dx,YB+.046,1.20),(dx,YB+.046,.70),(dx,YB+.046,.30)]+cat([(dx,YB+.046,.260),(dx,YB+.060,.205),(dx,YB+.105,.178)],5),.0240,'aluminium',16,1)
W(f'pipe_clips = union([pipe(0.0290,0.0235,0.026,segs=20,at=({dx},{YB+.046},z)) | add(box(0.030,0.016,0.026,at=({dx-.026},{YB+.034},z))) for z in [0.55,1.30,1.95]]) | mat("zinc", metallic=1)')
# ---- glazing: panes, clamps, rails
Zg0,Zg1=.330,2.130; t_=.0100
W(f'rail_low = box(2.940,0.034,0.044) | bevel(all,0.004) | move(0,{YB},{Zg0-.030}) | mat("frame_paint")',f'rail_low_side = box(0.034,0.770,0.044) | bevel(all,0.004) | move(-1.50,{(YB+YF)/2},{Zg0-.030}) | mat("frame_paint")')
def clamps(n,pts,ax):
    W(f'clamp_{n} = union(['+','.join(f'(box({.052 if ax=="x" else .034},{.034 if ax=="x" else .052},0.046) | bevel(all,0.004) | move({x:.4f},{y:.4f},{z:.4f}))' for x,y,z in pts)+']) | mat("aluminium", metallic=1)'); inst(f'clamp_scr_{n}','_scr',[(x-(0 if ax=='x' else .0170),y-(.0170 if ax=='x' else 0),z) for x,y,z in pts],[(90,0,20*k) if ax=='x' else (0,-90,20*k) for k in range(len(pts))])
for i in range(3):
    a,b=XP[i]+.042,XP[i+1]-.042; box(f'pane_b{i}',(b-a,t_,Zg1-Zg0),((a+b)/2,YB,(Zg0+Zg1)/2),'glass',.0012); clamps(f'b{i}',[(s,YB,z) for s in(a+.004,b-.004) for z in(.52,1.94)],'x')
a,b=YF+.047,YB-.047; box('pane_s',(t_,b-a,Zg1-Zg0),(-1.50,(a+b)/2,(Zg0+Zg1)/2),'glass',.0012); clamps('s',[(-1.50,s,z) for s in(a+.004,b-.004) for z in(.52,1.94)],'y')
W(f'setting_blocks = union([box(0.080,0.022,0.012,at=(x,{YB},{Zg0-.004})) for x in [-1.25,-0.75,-0.25,0.25,0.75,1.25]]) | mat("rubber")')
# ---- light box on the right end
bx,by,bw,bh,bd=1.500,.060,.740,1.520,.130; bz=1.270
W(f'adbox_body = box({bd},{bw},{bh}) | bevel(all,0.010,segs=2) | cut([box(0.030,{bw-.090},{bh-.090}) | move(s*{bd/2},0,0) for s in [-1,1]]) | cut([box(0.02,0.0055,0.09,at=(0.0+s*0.0,-0.26+0.026*i,{-bh/2})) for i in range(21) for s in [1]]) | move({bx},{by},{bz}) | mat("frame_paint")')
for s,n in((-1,'in'),(1,'out')):
    W(f'adbox_poster_{n} = box(0.0040,{bw-.092},{bh-.092}) | move({bx+s*(bd/2-.013):.4f},{by},{bz}) | mat("poster")',f'adbox_frame_{n} = box(0.0100,{bw-.020},{bh-.020}) | cut(box(0.05,{bw-.110},{bh-.110})) | bevel(all,0.0025) | move({bx+s*(bd/2+.002):.4f},{by},{bz}) | mat("aluminium", metallic=1)')
    inst(f'adbox_scr_{n}','_scr',[(bx+s*(bd/2+.0068),by+a*(bw/2-.032),bz+c) for a in(-1,1) for c in(-.70,-.25,.25,.70)],[(0,s*90,15*k) for k in range(8)]); W(f'adbox_lock_{n} = cyl(0.0130,0.010,segs=20,axis="x",at=({bx+s*(bd/2+.009):.4f},{by-bw/2+.030},{bz})) | cut(box(0.03,0.003,0.013,at=({bx+s*(bd/2+.014):.4f},{by-bw/2+.030},{bz}))) | mat("stainless", metallic=1)')
W(f'adbox_legs = union([box(0.070,0.050,{bz-bh/2-G0+.02:.4f}) | bevel(vertical,0.005) | move({bx},{by}+s*0.24,{(bz-bh/2+G0)/2:.4f}) for s in [-1,1]] + [box(0.120,0.110,0.010) | bevel(all,0.002) | move({bx},{by}+s*0.24,{G0+.005}) for s in [-1,1]]) | mat("frame_paint")')
W(f'adbox_ties = union([box(0.040,{(.540-.074*2)/1:.3f},0.012) | move({bx},{by},0) | move(0,0,z) for z in [{bz+bh/2-.002:.4f}]]) | mat("frame_paint")'); W(f'adbox_brackets = union([box(0.030,0.060,0.050) | bevel(all,0.003) | move({bx},y,z) for y in [{YF+.052},{YB-.058}] for z in [0.72,1.86]]) | mat("aluminium", metallic=1)'); W(f'adbox_header = box({bd+.004},{bw+.002},0.060) | bevel(all,0.004) | move({bx},{by},{bz+bh/2+.010}) | mat("fascia")')
tube('adbox_cable',cat([(bx,by+.10,bz-bh/2+.01),(bx,by+.12,.44),(bx+.004,by+.13,.32),(bx-.002,by+.125,.20),(bx,by+.12,.118)],5),.0095,'rubber',10)
# ---- bench
bxs=(-1.30,.62); BX=(bxs[0]+bxs[1])/2; L=bxs[1]-bxs[0]; sz=G0+.440
for k,(y,z,rx,h) in enumerate(((.020,sz,-3,.090),(.118,sz-.004,-1,.090),(.216,sz-.002,3,.090),(.330,sz+.215,76,.090),(.352,sz+.325,78,.090))): box(f'slat_{k}',(L,h,.034),(BX,y,z),'wood',.0050,2,rot=(rx,0,0))
for i,x in enumerate((-1.14,BX,.46)):
    W(f'bench_leg_{i} = union([sweep(rect2d(0.040,0.034), [({x},-0.020,{sz-.036}),({x},0.120,{sz-.040}),({x},0.262,{sz-.034}),({x},0.318,{sz+.020}),({x},0.345,{sz+.120}),({x},0.372,{sz+.365})], up=(1,0,0)), sweep(rect2d(0.040,0.034), [({x},0.075,{sz-.040}),({x},0.085,{G0+.250}),({x},0.050,{G0+.004})], up=(1,0,0)), sweep(rect2d(0.040,0.034), [({x},0.205,{sz-.040}),({x},0.195,{G0+.250}),({x},0.255,{G0+.004})], up=(1,0,0)), box(0.030,0.110,0.022,at=({x},0.140,{G0+.250})), box(0.064,0.300,0.012,at=({x},0.150,{G0+.006}))]) | mat("cast_paint")')
    inst(f'bench_nuts_{i}','_nut',[(x,-.0,G0+.012),(x,.150,G0+.012)],[(0,0,20),(0,0,50)],[(.8,.8,.8)]*2)
    inst(f'bench_bolts_{i}','_scr',[(x,y+d,z+.0165) for y,z in((.020,sz),(.118,sz-.004),(.216,sz-.002)) for d in(-.022,.022)],[(0,0,rg.uniform(0,180)) for _ in range(6)],[(1.3,1.3,1.0)]*6)
for i,x in enumerate((-.66,.02)): tube(f'bench_arm_{i}',cat([(x,-.015,sz+.010),(x,-.022,sz+.120),(x,.010,sz+.190),(x,.120,sz+.205),(x,.235,sz+.195),(x,.300,sz+.225)],5),.0130,'stainless',14,1)
# ---- timetable case on the middle bay
tx,ty,tz=.02,YB-.036,1.480
box('time_case',(.640,.046,.800),(tx,ty,tz),'aluminium',.006,2,metal=1,post=f' | cut(box(0.560,0.03,0.700,at=({tx},{ty-.024:.4f},{tz-.010})))'); box('time_sheet',(.562,.004,.702),(tx,ty-.0105,tz-.010),'timetable',0); box('time_header',(.640,.050,.052),(tx,ty-.001,tz+.422),'fascia',.004)
W(f'time_hinges = union([cyl(0.0060,0.060,segs=12,at=({tx-.322},{ty-.018:.4f},z)) for z in [1.24,1.72]]) | mat("zinc", metallic=1)',f'time_locks = union([cyl(0.0095,0.007,segs=18,axis="y",at=({tx+.300},{ty-.0255:.4f},z)) | cut(box(0.0110,0.004,0.0022,at=({tx+.300},{ty-.029:.4f},z))) for z in [1.24,1.72]]) | mat("stainless", metallic=1)')
# ---- live display under the middle beam
lx,ly,lz=-.80,YF-.002,zf-.170
box('live_box',(.620,.090,.190),(lx,ly,lz),'black_poly',.006,2,post=f' | cut([box(0.570,0.012,0.140,at=({lx},{ly}+s*0.045,{lz-.004})) for s in [-1,1]])'); W(f'live_screen = union([box(0.568,0.004,0.138,at=({lx},{ly}+s*0.0385,{lz-.004})) for s in [-1,1]]) | mat("led_screen")',f'live_hangers = union([box(0.030,0.030,0.080) | bevel(all,0.002) | move({lx}+s*0.2,{ly},{lz+.112}) for s in [-1,1]]) | mat("aluminium", metallic=1)',f'live_vents = union([box(0.0040,0.050,0.004,at=({lx}+s*0.3105,{ly},{lz-.05}+0.012*i)) for s in [-1,1] for i in range(9)]) | mat("black_poly")')
tube('live_cable',cat([(lx+.24,ly+.02,lz+.090),(lx+.27,ly+.035,lz+.125),(lx+.36,ly+.036,lz+.150),(lx+.60,ly+.034,zf-.012),(lx+1.0,ly+.034,zf-.016)],5),.0055,'rubber',8)
for i,x in enumerate((-1.0,.25,1.05)): box(f'lamp_{i}',(.420,.070,.030),(x,.02,rz(.02)-.088),'aluminium',.004,metal=1); box(f'lamp_glow_{i}',(.390,.050,.008),(x,.02,rz(.02)-.1045),'lamp_glow',.0015)
# solar panel and its bracket, on the roof
sy=.24; an=-13; W(f'solar = box(0.720,0.420,0.026) | bevel(all,0.003) | rot({an},0,0) | move(-1.20,{sy},{rz(sy)+.095:.4f}) | mat("aluminium", metallic=1)',f'solar_cells = box(0.690,0.390,0.004) | move(0,0,0.0130) | rot({an},0,0) | move(-1.20,{sy},{rz(sy)+.095:.4f}) | mat("solar")',f'solar_feet = union([box(0.030,0.030,0.110) | bevel(all,0.002) | move(x,y,{rz(sy)+.045:.4f}) for x in [-1.50,-0.90] for y in [{sy-.13},{sy+.13}]]) | mat("zinc", metallic=1)')
# ---- stop flag on its own pole
fx,fy_=-1.835,-.560; W(f'flag_pole = cyl(0.0260,2.830,segs=24,z0={G0}) | move({fx},{fy_},0) | mat("frame_paint")',f'flag_cap = sphere(0.0275,segs=20) | scale(1,1,0.6) | move({fx},{fy_},{G0+2.83}) | mat("black_poly")',f'flag_foot = revolve([(0.0255,0),(0.0700,0),(0.0700,0.010),(0.0420,0.016),(0.0330,0.060),(0.0255,0.064),(0.0255,0)],segs=32) | move({fx},{fy_},{G0+.001}) | mat("cast_paint")')
W(f'flag_plate = extrude2d({P2(rrect(.165,.210,.026,5))},-0.0025,0.0025) | rot(90,0,0) | move({fx-.205:.4f},{fy_},2.690) | mat("flag")',f'flag_edge = extrude2d({P2(rrect(.171,.216,.030,5))},-0.0060,0.0060,holes=[{P2(rrect(.164,.209,.025,5))}]) | rot(90,0,0) | move({fx-.205:.4f},{fy_},2.690) | mat("aluminium", metallic=1)')
for k,z in enumerate((2.425,2.305)): box(f'flag_tile_{k}',(.300,.0050,.106),(fx-.190,fy_,z),'flag_tile',.0012)
W(f'flag_clamps = union([box(0.066,0.062,0.030) | bevel(all,0.004) | move({fx},{fy_},z) for z in [2.840,2.540,2.365]]) | add([box(0.030,0.014,0.024,at=({fx-.040},{fy_},z)) for z in [2.840,2.540,2.365]]) | mat("aluminium", metallic=1)'); inst('flag_bolts','_bolt',[(fx,fy_-.0310,z) for z in(2.840,2.540,2.365)],[(90,0,10*k) for k in range(3)],[(.7,.7,.7)]*3)
box('pole_case',(.235,.030,.330),(fx,fy_-.040,1.480),'aluminium',.004,metal=1,post=f' | cut(box(0.200,0.02,0.290,at=({fx},{fy_-.056:.4f},1.480)))'); box('pole_sheet',(.202,.003,.292),(fx,fy_-.0480,1.480),'timetable2',0)
# ---- things people left behind
def cup(n,at,rot,s):
    P=f' | scale({s},{s},{s}) | rot({rot[0]},{rot[1]},{rot[2]}) | move({at[0]},{at[1]},{at[2]})'
    W(f'{n}_body = revolve([(0,0.002),(0.0290,0.002),(0.0290,0),(0.0305,0),(0.0420,0.1080),(0.0436,0.1088),(0.0436,0.1112),(0.0415,0.1112),(0.0296,0.006),(0,0.006)],segs=28){P} | mat("cup")',f'{n}_lid = revolve([(0,0.1165),(0.0340,0.1165),(0.0350,0.1205),(0.0385,0.1205),(0.0400,0.1130),(0.0450,0.1120),(0.0455,0.1080),(0.0440,0.1080),(0.0430,0.1105),(0,0.1105)],segs=28){P} | mat("cup_lid")')
cup('litter_cup',(.36,.060,sz+.018),(-3,0,20),1.); cup('litter_cup2',(.86,.330,G0+.040),(90,0,130),.92)
ux,uy=-1.30,-.085
W(f'umbrella = revolve([(0,0),(0.0040,0),(0.0050,0.050),(0.0130,0.075),(0.0260,0.330),(0.0330,0.560),(0.0290,0.640),(0.0120,0.680),(0.0080,0.690),(0,0.690)],segs=16) | cut([cyl(0.0085,0.9,segs=8,at=(0.0360*cos(i*pi/4),0.0360*sin(i*pi/4),0.45)) for i in range(8)]) | rot(-14,3,0) | move({ux},{uy},{G0+.002}) | mat("umbrella")')
W(f'umbrella_grip = sweep(circle2d(0.0095,segs=12), [(0,0,0.680),(0,0,0.760),(0,0.004,0.790),(0,0.020,0.812),(0,0.040,0.812),(0,0.055,0.792),(0,0.056,0.770)]) | rot(-14,3,0) | move({ux},{uy},{G0+.002}) | mat("grip_wood")',f'umbrella_tie = pipe(0.0325,0.0270,0.016,segs=16,at=(0,0,0.400)) | rot(-14,3,0) | move({ux},{uy},{G0+.002}) | mat("umbrella")')
sheet('litter_news',[[(-.36+.075*u+.006*math.sin(3*v),.100+.105*v,sz+.0195+.012*abs(u)**2+.004*math.sin(5*u+3*v)+(.010 if u>0 else 0)*v*v) for v in(-1,-.5,0,.5,1)] for u in(-2,-1.4,-.8,-.2,0,.2,.8,1.4,2)],'news',.0030)
def leaf(n,x,y,z,Lf,a,seed):
    r=random.Random(seed); Gd=[]; ph=r.uniform(0,6); cu=r.uniform(.07,.14); w=lambda t:(math.sin(pi*min(1,t**.75))*.36+.03*math.sin(t*22+ph)*math.sin(pi*t))*(t<.999)+.006
    for j in range(5):
        v=(j-2)/2; row=[]
        for i in range(8): t=i/7; X=(t-.5)*Lf; Y=v*w(t)*Lf; Zz=abs(v)**1.5*w(t)*Lf*.22+cu*Lf*(2*t-1)**2; c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); row.append((x+X*c-Y*s,y+X*s+Y*c,z+.0008+Zz))
        Gd.append(row)
    sheet(n,Gd,'leaf',.0006)
for i in range(13):
    if i<8: x,y=rg.uniform(-1.8,1.8),rg.choice((rg.uniform(.30,.68),rg.uniform(-.74,-.2))); z=G0
    else: x,y=rg.uniform(-1.6,1.6),rg.uniform(-.4,.5); z=rz(y)+.013; 
    leaf(f'leaf_{i:02d}',x,y,z+(.012 if i>=8 else 0),rg.uniform(.065,.095),rg.uniform(0,360),i+3)
W('ticket_0 = box(0.052,0.086,0.0006) | rot(0,0,24) | move(-0.42,-0.31,0.1212) | mat("ticket")','ticket_1 = box(0.052,0.086,0.0006) | rot(0,0,-50) | move(0.72,-0.52,0.1212) | mat("ticket")')
flush('bus_stop')
