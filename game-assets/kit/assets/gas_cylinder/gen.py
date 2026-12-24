import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from gencommon import *
W('# Welding gas cylinder with valve guard, regulator and hose. Metres, Z up, front = -Y. Fictional brand NORDAX.')
R=.110
dn=dents([(-30,.50,.0060,.045,.06,.6),(65,.86,.0045,.035,.05,-.4),(170,.36,.0070,.05,.05,.2),(-110,.72,.0050,.03,.09,.5),(20,.20,.0035,.03,.03,0)],R)
z=[.045,.060,.075,.16,.24]+[.24+.03*i for i in range(1,23)]+[.94,1.0,1.06,1.10,1.13,1.150]
P=[(q,R) for q in z]+[(1.150+.128*math.sin(math.radians(a)),R*math.cos(math.radians(a))*(1 if a<60 else 1)+(.0) ) for a in (8,16,24,32,40,48,56,63,68)]
P[0]=(.045,.104); P+=[(1.279,.0385),(1.284,.0350)]
lathe('body',P,'body_paint',72,dn)
for i,zz in enumerate((.090,1.148)): W(f'weld_{i} = torus({R+.0002},0.0032,segs=72,rings=8) | scale(1,1,1.7) | move(0,0,{zz}) | mat("body_paint")')
# foot ring with drain slots
rev('foot_ring',[(.1015,0),(.1165,0),(.1175,.0035),(.1165,.0065),(.1120,.0100),(.1115,.052),(.1085,.0580),(.1015,.0580)],'body_paint',72,post=' | cut(cyl(0.0100,0.30,segs=16,axis="x",at=(0,0,0.030))) | cut(cyl(0.0100,0.30,segs=16,axis="y",at=(0,0,0.030)))')
rev('foot_weld',[(.107,.0530),(.1125,.0530),(.1140,.0565),(.1125,.0605),(.1100,.0635),(.107,.0635)],'body_paint',72)
rev('base_dome',[(0,.020),(.030,.022),(.060,.028),(.085,.037),(.103,.050),(.103,.056),(0,.056)],'body_paint',36)
# neck
rev('neck_ring',[(.020,1.272),(.0420,1.272),(.0440,1.275),(.0440,1.296),(.0420,1.299),(.020,1.299)],'neck_steel',40,1)
rev('date_ring',[(.030,1.2985),(.0405,1.2985),(.0425,1.3005),(.0425,1.3040),(.0405,1.3060),(.030,1.3060)],'yellow_plastic',40)
W('date_tab = box(0.026,0.020,0.0032) | bevel(vertical,0.005,segs=3) | move(0,-0.0500,1.3022) | rot(0,0,122) | mat("yellow_plastic")')
W(f'fuse_plug = cyl(0.0105,0.010,segs=6,z0=0) | bevel(top_rim,0.0012) | add(cyl(0.0055,0.0025,segs=14,z0=0.0095)) | rot(0,38,0) | move(0.0735,0,1.2420) | rot(0,0,60) | mat("brass", metallic=1)')
W(f'fuse_boss = cyl(0.0165,0.010,segs=24,z0=-0.004) | bevel(top_rim,0.002,segs=2) | rot(0,38,0) | move(0.0715,0,1.2395) | rot(0,0,60) | mat("shoulder_paint")')
# valve guard: collar with windows
g=.0880
W(f'guard = pipe({g},{g-.0045},0.190,segs=64,z0=1.235) | cut(box(0.106,0.10,0.135,at=(0,-{g},1.3575)) | bevel(all,0.012,segs=3)) | cut(box(0.10,0.080,0.095,at=({g},0.010,1.3500)) | bevel(all,0.014,segs=3)) | cut(box(0.10,0.080,0.095,at=(-{g},0.010,1.3500)) | bevel(all,0.014,segs=3)) | cut(box(0.074,0.10,0.060,at=(0,{g},1.3700)) | bevel(all,0.012,segs=3)) | mat("shoulder_paint")')
W(f'guard_rim = torus({g-.0020},0.0070,segs=64,rings=10) | move(0,0,1.4270) | mat("shoulder_paint")')
W(f'guard_welds = union([box(0.040,0.0065,0.0065) | bevel(all,0.002) | move(0,{-g+.0005},1.2280) | rot(0,0,a) for a in [45,135,225,315]]) | mat("shoulder_paint")')
W(f'guard_rivets = union([sphere(0.0042,segs=12,rings=6) | scale(1,0.55,1) | move(sx*0.0260,{g},z) | rot(0,0,0) for sx in [-1,1] for z in [1.3150,1.3310]]) | mat("shoulder_paint")')
W(f'guard_plate = box(0.066,0.0020,0.026,at=(0,{g+.0008},1.3230)) | mat("alu_plate", metallic=1)')
# valve
W('valve_base = cone(0.0205,0.0170,0.022,segs=28,z0=1.3030) | mat("brass", metallic=1)')
W('valve_body = box(0.0360,0.0340,0.064) | bevel(vertical,0.005,segs=2) | bevel(top_rim,0.003,segs=2) | move(0,0,1.3520) | mat("brass", metallic=1)')
W('valve_gland = cyl(0.0165,0.0140,segs=6,z0=1.3830) | bevel(top_rim,0.0015) | add(cyl(0.0110,0.0080,segs=20,z0=1.3960)) | mat("brass", metallic=1)')
W('valve_stem = cyl(0.0055,0.026,segs=14,z0=1.4000) | mat("steel", metallic=1)')
W('valve_relief = cyl(0.0100,0.012,segs=6,axis="y",at=(0,0.0220,1.3480)) | bevel(all,0.001) | add(cyl(0.0068,0.004,segs=16,axis="y",at=(0,0.0295,1.3480))) | cut(cyl(0.0022,0.02,segs=8,axis="y",at=(0,0.0330,1.3480))) | mat("brass", metallic=1)')
W('handwheel = torus(0.0300,0.0050,segs=48,rings=10) | cut(sphere(0.0050,segs=10,rings=6), at=[(0.0365*cos(i*pi/6),0.0365*sin(i*pi/6),0) for i in range(12)]) | add(cyl(0.0110,0.0120,segs=20)) | add([box(0.0260,0.0075,0.0050,at=(0.0170,0,0)) | bevel(all,0.0012) | rot(0,0,i*72) for i in range(5)]) | move(0,0,1.4170) | mat("wheel_paint")')
boltdef('_n5',.0060,'zinc'); inst('wheel_nut','_n5',[(0,0,1.4225)])
# regulator, axis toward front
rz=1.352
yrev('reg_nut',[(0,0),(.0150,0),(.0150,.008)],0,-.017,rz,'brass',24,1)
W(f'reg_hex = cyl(0.0215,0.0240,segs=6,axis="y",at=(0,-0.0400,{rz})) | bevel(all,0.0018) | mat("brass", metallic=1)')
yrev('reg_stem',[(0,0),(.0135,0),(.0135,.004),(.0105,.006),(.0105,.020),(.0135,.022),(.0135,.030),(0,.030)],0,-.051,rz,'brass',28,1)
yrev('reg_body',[(0,0),(.0260,0),(.0320,.003),(.0335,.006),(.0335,.026),(.0375,.0275),(.0385,.029),(.0385,.0345),(0,.0345)],0,-.078,rz,'brass',48,1)
yrev('reg_bonnet',[(0,0),(.0385,0),(.0385,.005),(.0370,.0070),(.0330,.0085),(.0320,.020),(.0270,.031),(.0190,.036),(.0190,.041),(0,.041)],0,-.1128,rz,'reg_paint',48)
boltdef('_rb',.0036,'zinc'); inst('reg_bolts','_rb',ringy(8,.0350,0,-.1196,rz,22.5),[(90,0,0)]*8)
yrev('reg_knob',[(0,0),(.0200,0),(.0225,.003)]+[(.0225,.030),(.0210,.034),(.0150,.0355),(.0130,.0340),(0,.0340)],0,-.1545,rz,'black_plastic',40,pre=' | cut(cyl(0.0022,0.030,segs=8,z0=0.004), at=[(0.0232*cos(i*pi/8),0.0232*sin(i*pi/8),0) for i in range(16)])')
yrev('reg_screw',[(0,0),(.0045,0),(.0045,.004),(0,.004)],0,-.1880,rz,'steel',14,1)
# side ports
W(f'reg_port_l = cyl(0.0105,0.018,segs=6,axis="x",at=(-0.0390,-0.0920,{rz})) | bevel(all,0.0010) | add(cyl(0.0062,0.006,segs=14,axis="x",at=(-0.0500,-0.0920,{rz}))) | mat("brass", metallic=1)')
W(f'reg_label = cyl(0.0225,0.0012,segs=2+30,axis="x",at=(0,0,0)) | scale(0,1,1) | move(9,9,9) | mat("x")' if 0 else '')
def gauge(k,x,zt,ang,needle):
    y0=-.0920; bx,bz=x*.45,rz+.030
    W(f'g{k}_stem = sweep(circle2d(0.0062,segs=12), {L3([(bx,y0,bz-.008),(bx+(x-bx)*.35,y0,bz+.006),(x,y0,zt-.022)])}) | mat("brass", metallic=1)')
    W(f'g{k}_hex = cyl(0.0088,0.010,segs=6,at=({x},{y0},{zt-.0325})) | bevel(all,0.0010) | mat("brass", metallic=1)')
    yrev(f'g{k}_case',[(0,0),(.0265,0),(.0285,.003),(.0285,.019),(.0305,.0200),(.0305,.0255),(.0290,.0270),(.0262,.0270),(.0258,.0225),(0,.0225)],x,y0+.012,zt,'gauge_chrome',44,1)
    yrev(f'g{k}_dial',[(0,0),(.0260,0),(.0260,.0012),(0,.0012)],x,y0+.012-.0222,zt,'gauge_face',36)
    W(f'g{k}_needle = box(0.0013,0.0009,0.0250) | move(0,0,0.0070) | rot(0,{needle},0) | move({x},{y0-.0122},{zt}) | mat("needle_red")',f'g{k}_pin = cyl(0.0028,0.0030,segs=12,axis="y",at=({x},{y0-.0130},{zt})) | mat("black_plastic")')
    boltdef('_gs%s'%k,.0016,'zinc'); inst(f'g{k}_screws','_gs%s'%k,ringy(3,.0282,x,y0-.0146,zt,30),[(90,0,0)]*3)
gauge('a',-.0340,rz+.0800,0,62); gauge('b',.0340,rz+.0800,0,-48)
# outlet: valve block to the right, flashback arrestor and hose tail pointing down
W(f'out_block = box(0.024,0.022,0.022) | bevel(all,0.003,segs=2) | move(0.0460,-0.0920,{rz}) | mat("brass", metallic=1)')
W(f'out_knob = cyl(0.0110,0.014,segs=24,axis="x",at=(0.0730,-0.0920,{rz})) | bevel(all,0.0015) | cut(box(0.03,0.0018,0.0018), at=[(0.073,-0.0920+0.0113*cos(i*pi/6),{rz}+0.0113*sin(i*pi/6)) for i in range(12)]) | add(cyl(0.0050,0.016,segs=12,axis="x",at=(0.0610,-0.0920,{rz}))) | mat("black_plastic")')
rev('arrestor',[(0,1.262),(.0080,1.262),(.0085,1.270),(.0125,1.272),(.0135,1.275),(.0135,1.284),(.0118,1.286),(.0118,1.302),(.0135,1.304),(.0135,1.316),(.0120,1.319),(.0095,1.320),(.0095,1.345),(0,1.345)],'arrestor_red',28,post=' | move(0.0460,-0.0920,0)')
W(f'arr_nut = cyl(0.0128,0.012,segs=6,at=(0.0460,-0.0920,1.3300)) | bevel(all,0.0012) | mat("brass", metallic=1)',f'arr_nut2 = cyl(0.0112,0.011,segs=6,at=(0.0460,-0.0920,1.2600)) | bevel(all,0.0012) | mat("brass", metallic=1)')
# hose wrapped round the shoulder of the body
rh=.0068; rr=R+rh-.0003; H=[(.0460,-.0920,1.258),(.0465,-.0930,1.232),(.0500,-.1030,1.190)]
a0=26; turns=2.55; N=int(turns*22)
A0=a0+360*turns*(N*N/(N+5))/N
for i in range(N+1):
    a=a0+360*turns*(i*i/(i+5))/N; zz=1.150-.055*(1-math.exp(-i/4))-.0480*turns*i/N+.010*math.sin(math.radians(a+40))*min(1,i/6)+.004*math.sin(math.radians(a*2.3))*min(1,i/6); rq=rr+.0015*(1+math.sin(math.radians(a*1.7))); H.append((rq*math.sin(math.radians(a)),-rq*math.cos(math.radians(a)),zz))
e=H[-1]; ae=A0
for da,dz in((8,-.022),(13,-.060),(15,-.110),(15.5,-.165)): q=math.radians(ae+da); H.append(((rr+.002)*math.sin(q),-(rr+.002)*math.cos(q),e[2]+dz))
hp=cat(H,2); n=len(hp); c=[0,n//3,2*n//3,n-1]
for i in range(3): tube('hose_'+'abc'[i],hp[c[i]:c[i+1]+1],rh,'hose',10)
q=hp[-1]
rev('hose_end',[(0,-.052),(.0050,-.052),(.0050,-.030),(.0078,-.028),(.0078,-.016),(.0098,-.014),(.0098,.004),(.0088,.007),(0,.007)],'brass',20,1,post=f' | move({q[0]:.5f},{q[1]:.5f},{q[2]:.5f})')
W(f'hose_end_hex = cyl(0.0112,0.009,segs=6,at=({q[0]:.5f},{q[1]:.5f},{q[2]-.022:.5f})) | bevel(all,0.0010) | mat("brass", metallic=1)')
W(f'hose_ferrule = pipe(0.0090,0.0060,0.014,segs=18,at=(0.0462,-0.0925,1.2480)) | cut(box(0.05,0.0012,0.0018), at=[(0.0462,-0.0925,1.2480+k*0.004) for k in [-1,0,1]]) | mat("zinc", metallic=1)')
# velcro tie holding the coil
ta=-20; zc=[p[2] for p in hp if abs((math.degrees(math.atan2(p[0],-p[1]))-ta+180)%360-180)<4 and p[2]>.8]; z0,z1=min(zc)-.0085,max(zc)+.0085; ri,ro=R+.0012,R+2*rh+.0048; print('tie',z0,z1)
W(f'coil_tie = sweep(rect2d(0.0018,0.022), {L3([(0,-ri,z0+.004),(0,-ri-.004,z0),(0,-ro+.003,z0),(0,-ro,z0+.004),(0,-ro,z1-.004),(0,-ro+.003,z1),(0,-ri-.004,z1),(0,-ri,z1-.004)])}, closed=true, up=(1,0,0)) | rot(0,0,{ta}) | mat("strap")',f'coil_tie_end = box(0.020,0.0020,0.034) | bevel(all,0.0008) | rot(5,0,0) | move(0,{-ro-.0024},{z0+.012}) | rot(0,0,{ta}) | mat("strap")')
# cylinder key on a chain hung from the guard, back left; and status tag front-left
W('_link = sweep(circle2d(0.0011, segs=6), [(0.0036,-0.0024,0),(0.0052,-0.0017,0),(0.0060,0,0),(0.0052,0.0017,0),(0.0036,0.0024,0),(-0.0036,0.0024,0),(-0.0052,0.0017,0),(-0.0060,0,0),(-0.0052,-0.0017,0),(-0.0036,-0.0024,0)], closed=true) | mat("zinc", metallic=1)')
ka=-68; kx,ky=.0975*math.sin(math.radians(ka)),-.0975*math.cos(math.radians(ka)); ox,oy=.121*math.sin(math.radians(ka)),-.121*math.cos(math.radians(ka))
C=[(kx,ky,1.296-.0098*i) if i<4 else (kx+(ox-kx)*min(1,(i-3)/5),ky+(oy-ky)*min(1,(i-3)/5),1.296-.0098*i) for i in range(12)]
inst('key_chain','_link',C,[(90*(i%2)+random.Random(i).uniform(-12,12),90,ka) for i in range(12)])
W(f'key_ring = torus(0.0085,0.0012,segs=24,rings=6) | rot(90,0,{ka}) | move({kx:.5f},{ky:.5f},1.3035) | mat("zinc", metallic=1)')
kz=C[-1][2]
W(f'key = (cyl(0.0052,0.090,segs=14,at=(0,0,-0.062)) | add(cyl(0.0052,0.070,segs=14,axis="x",at=(0,0,-0.018)) | bevel(all,0.0015)) | add(cyl(0.0088,0.022,segs=16,at=(0,0,-0.106)) | bevel(all,0.0012)) | cut(box(0.0080,0.0080,0.02,at=(0,0,-0.114))) | add(pipe(0.0068,0.0035,0.0040,segs=14,axis="y",at=(0,0,-0.0090)))) | rot(0,4,{ka}) | move({ox:.5f},{oy:.5f},{kz:.5f}) | mat("steel_dark", metallic=1)')
W('tag = box(0.052,0.0009,0.098) | cut(cyl(0.0032,0.02,segs=12,axis="y",at=(0,0,0.0410))) | rot(-7,6,0) | move(-0.0700,-0.0985,1.2060) | mat("tag_card")')
W(f'tag_wire = sweep(circle2d(0.0007,segs=5), {L3(cat([(-.0655,-.0945,1.2470),(-.0665,-.0985,1.2560),(-.0640,-.0900,1.2850),(-.0590,-.0720,1.2935),(-.0560,-.0640,1.2850),(-.0600,-.0800,1.2660),(-.0650,-.0935,1.2480)],4))}) | mat("zinc", metallic=1)')
save(os.path.expanduser('~/kit/assets/gas_cylinder/gas_cylinder.sculta'))
