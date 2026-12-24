import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from gencommon import *
W('# Traffic light on a steel pole: three lamp head with back plate, pedestrian signal, push button, street sign, detector camera. Metres, Z up, front = -Y.')
RP=.057
f2=lambda P:'['+','.join('(%.5f,%.5f)'%tuple(p) for p in P)+']'
boltdef('_bolt',.0095,'zinc'); boltdef('_bs',.0060,'zinc'); boltdef('_nut',.0150,'anchor_steel',stud=True); screwdef('_scr',.0050,'zinc')
# ---- three lamp head --------------------------------------------------------
HY=-.300; HZ=[3.420,3.060,2.700]; hw=.345; hh=.352
W(f'_sect = box({hw},0.170,{hh}) | bevel(all,0.016,segs=2) | cut(box(0.36,0.012,0.010,at=(0,0.03,{hh/2-.030}))) | cut(box(0.36,0.012,0.010,at=(0,0.03,{-hh/2+.030}))) | mat("yellow_poly")')
W(f'_door = box(0.334,0.034,0.340) | bevel(vertical,0.022,segs=3) | bevel(all,0.005,segs=2) | add(cyl(0.1620,0.016,segs=56,axis="y",at=(0,-0.020,0)) | bevel(all,0.002)) | cut(cyl(0.1450,0.08,segs=56,axis="y",at=(0,-0.030,0))) | mat("black_poly")')
for i,z in enumerate(HZ):
    n='ryg'[i]
    W(f'head_box_{n} = _sect | move(0,{HY},{z})',f'head_door_{n} = _door | move(0,{HY-.0980},{z})')
    W(f'head_gasket_{n} = box(0.338,0.006,0.344) | bevel(vertical,0.020,segs=2) | move(0,{HY-.0850},{z}) | mat("rubber")')
    yrev(f'lens_{n}',[(0,0),(.1470,0),(.1470,.006),(.1380,.0115),(.1150,.0190),(.0850,.0255),(.0500,.0300),(.0200,.0320),(0,.0325)],0,HY-.0985,z,f'lens_{n}',56)
    yrev(f'lens_ring_{n}',[(.1395,0),(.1500,0),(.1500,.006),(.1430,.0085),(.1395,.0070)],0,HY-.1060,z,'rubber',56,pre='')
    # cut-away hood, tilted down a little
    W(f'visor_{n} = pipe(0.1600,0.1568,0.250,segs=56,axis="y",at=(0,-0.125,0)) | cut(box(0.5,0.5,0.4,at=(0,-0.320,-0.245)) | rot(-26,0,0)) | add(cyl(0.1640,0.010,segs=56,axis="y",at=(0,-0.005,0)) | cut(cyl(0.1568,0.05,segs=56,axis="y"))) | rot(4,0,0) | move(0,{HY-.1180},{z}) | mat("black_poly")')
    inst(f'visor_screws_{n}','_bs',[(.1500*math.cos(math.radians(a)),HY-.1255,z+.1500*math.sin(math.radians(a))) for a in(38,142,218,322)],[(90,0,20*k) for k in range(4)],[(.8,.8,.8)]*4)
    # hinges and wing latches
    W(f'head_hinges_{n} = union([cyl(0.0075,0.040,segs=14,at=(-0.1765,{HY-.0900},{z}+dz)) | add(box(0.020,0.022,0.032,at=(-0.1680,{HY-.0840},{z}+dz))) for dz in [-0.105,0.105]]) | mat("black_poly")')
    W(f'head_latches_{n} = union([cyl(0.0050,0.046,segs=10,axis="y",at=(0.1790,{HY-.0940},{z}+dz)) | add(cyl(0.0095,0.010,segs=14,axis="y",at=(0.1790,{HY-.1160},{z}+dz))) | add(box(0.0045,0.012,0.034,at=(0.1790,{HY-.1220},{z}+dz)) | bevel(all,0.0015)) | add(box(0.016,0.030,0.020,at=(0.1730,{HY-.0760},{z}+dz)) | bevel(all,0.002)) for dz in [-0.105,0.105]]) | mat("zinc", metallic=1)')
for i in range(2): W(f'head_joint_{i} = box(0.290,0.130,0.012) | bevel(vertical,0.020,segs=2) | move(0,{HY},{(HZ[i]+HZ[i+1])/2}) | mat("rubber")')
top,bot=HZ[0]+hh/2,HZ[2]-hh/2
# back plate with louvres
sl=[(x,HY,2.560+k*.050) for x in(-.2650,.2650) for k in range(21)]
W(f'backplate = box(0.700,0.0035,1.420) | bevel(vertical,0.0015) | cut(box(0.352,0.05,1.074)) | cut(box(0.088,0.05,0.012), at={L3([(a,0,c-3.060) for a,b,c in sl])}) | move(0,{HY+.020},3.060) | mat("black_alu")')
W(f'backplate_edge = union([box(0.0035,0.022,1.420,at=(s*0.3500,{HY+.0290},3.060)) for s in [-1,1]] + [box(0.700,0.022,0.0035,at=(0,{HY+.0290},3.060+s*0.7100)) for s in [-1,1]]) | mat("black_alu")')
W(f'backplate_louvres = union([box(0.088,0.0028,0.0135) | rot(-42,0,0) | move(p[0],p[1]+0.0245,p[2]+0.0035) for p in {L3(sl)}]) | mat("black_alu")')
W(f'backplate_stays = union([box(0.040,0.0040,0.030,at=(s*0.1880,{HY+.0225},z)) | bevel(all,0.0010) for s in [-1,1] for z in [2.62,2.90,3.22,3.50]]) | mat("zinc", metallic=1)')
inst('backplate_bolts','_bs',[(s*.2000,HY+.0182,z) for s in(-1,1) for z in(2.62,2.90,3.22,3.50)],[(90,0,25*k) for k in range(8)])
# mounting arms, serrated hubs, pole saddles
def arm(k,z0,s):
    zc=z0+s*.095; P=[(0,HY,z0+s*.004),(0,HY,z0+s*.055),(0,HY+.006,z0+s*.073),(0,HY+.020,z0+s*.089),(0,HY+.040,zc),(0,HY+.120,zc),(0,-RP-.012,zc)]
    tube(f'arm_{k}',P,.0240,'yellow_paint',20)
    W(f'arm_hub_{k} = cyl(0.0440,0.026,segs=32,at=(0,{HY},{z0+s*.012})) | bevel(all,0.003) | cut(box(0.006,0.010,0.05), at=[(0.0450*cos(i*pi/9),{HY}+0.0450*sin(i*pi/9),{z0+s*.012}) for i in range(18)]) | add(cyl(0.0340,0.024,segs=6,at=(0,{HY},{z0+s*.034})) | bevel(all,0.002)) | mat("yellow_paint")')
    W(f'arm_saddle_{k} = box(0.092,0.060,0.150) | bevel(vertical,0.010,segs=2) | bevel(all,0.004) | move(0,{-RP-.018},{zc}) | cut(cyl({RP},0.4,segs=48,at=(0,0,{zc}))) | add(cyl(0.0340,0.022,segs=6,axis="y",at=(0,{-RP-.054},{zc})) | bevel(all,0.002)) | mat("yellow_paint")')
    for j,dz in enumerate((-.055,.055)):
        band(f'arm_{k}_{j}',zc+dz)
def band(n,z,hd=180):
    W(f'band_{n} = pipe({RP+.0022},{RP-.001},0.0190,segs=48,at=(0,0,{z})) | mat("stainless", metallic=1)',f'band_buckle_{n} = box(0.030,0.009,0.024) | bevel(all,0.002) | add(cyl(0.0050,0.012,segs=12,axis="y",at=(0.006,0.004,0))) | move(0,{RP+.0050},{z}) | rot(0,0,{hd-180}) | mat("stainless", metallic=1)')
arm('t',top,1); arm('b',bot,-1)
# ---- pole -------------------------------------------------------------------
zz=[.300,.420]+[.42+.13*i for i in range(1,26)]+[3.700]; lathe('pole',[(z,RP) for z in zz],'pole_paint',48)
rev('pole_cap',[(0,3.690),(.0620,3.690),(.0640,3.693),(.0640,3.712),(.0600,3.722),(.0480,3.738),(.0300,3.749),(.0120,3.754),(0,3.755)],'pole_paint',40)
inst('cap_screws','_scr',[(.0635*math.sin(a),-.0635*math.cos(a),3.702) for a in(.6,2.7,4.8)],[(90,0,math.degrees(a)) for a in(.6,2.7,4.8)])
# cast base: square foot flowing into the round collar
def sq(h,e,n=48):
    o=[]
    for i in range(n): a=2*pi*(i+.5)/n; c,s=math.cos(a),math.sin(a); k=(abs(c)**e+abs(s)**e)**(-1/e); o.append((h*k*c,h*k*s))
    return o
B=[(.058,.178,14),(.066,.180,14),(.082,.180,14),(.090,.172,12),(.098,.162,12),(.150,.150,10),(.230,.137,8),(.300,.124,6),(.345,.108,4),(.375,.091,2.8),(.392,.084,2.2),(.402,.086,2),(.424,.086,2),(.430,.082,2),(.4305,.060,2)]
W('base_cast = loft(['+','.join(f'({z},{f2(sq(h,e))})' for z,h,e in B)+']) | mat("pole_paint")')
W('base_door_rim = box(0.160,0.030,0.184) | bevel(vertical,0.014,segs=2) | cut(box(0.140,0.08,0.164)) | rot(-6,0,0) | move(0,-0.1400,0.2020) | mat("pole_paint")','base_door = box(0.137,0.020,0.161) | bevel(vertical,0.008,segs=2) | bevel(all,0.0022) | cut(box(0.090,0.010,0.090,at=(0,-0.0125,0.010)) | bevel(all,0.002)) | rot(-6,0,0) | move(0,-0.1430,0.2020) | mat("pole_paint")')
W('base_door_bolt = _bs | scale(1.5,1.5,1.5) | rot(84,0,0) | move(0,-0.1595,0.1430)')
W('base_ribs = union([box(0.012,0.030,0.110) | bevel(all,0.004) | rot(-7.5,0,0) | move(x,-0.1420,0.215) | rot(0,0,a) for x in [-0.095,0.095] for a in [90,180,270]]) | mat("pole_paint")')
W('base_plate = box(0.420,0.420,0.018) | bevel(vertical,0.024,segs=3) | bevel(top_rim,0.003) | move(0,0,0.0590) | mat("pole_paint")')
A=[(s*.1840,q*.1840,.0675) for s in(-1,1) for q in(-1,1)]
W(f'anchor_washers = union([box(0.044,0.044,0.0050) | bevel(vertical,0.004) | rot(0,0,p[0]*90) | move(p[0],p[1],0.0700) for p in {L3(A)}]) | mat("anchor_steel", metallic=1)')
inst('anchor_nuts','_nut',[(x,y,.0720) for x,y,z in A],[(0,0,13+31*k) for k in range(4)])
rg=random.Random(4)
def rock(r,n=44,j=.004): return [((r+rg.uniform(-j,j))*math.cos(2*pi*i/n),(r+rg.uniform(-j,j))*math.sin(2*pi*i/n)) for i in range(n)]
o1=rock(.345); W(f'footing = loft([(0,{f2(o1)}),(0.040,{f2(o1)}),(0.0485,{f2([(x*.982,y*.982) for x,y in o1])})]) | mat("concrete")','grout = box(0.440,0.440,0.012) | bevel(vertical,0.028,segs=2) | bevel(top_rim,0.007) | move(0,0,0.0480) | mat("mortar")')
# ---- push button station on the pole front ------------------------------------
bz=1.080; by=-RP-.030
W(f'pb_back = box(0.110,0.040,0.300) | bevel(vertical,0.012,segs=3) | bevel(all,0.003) | move(0,{-RP-.008},{bz+.060}) | cut(cyl({RP},0.6,segs=48,at=(0,0,{bz}))) | mat("yellow_paint")')
W(f'pb_body = box(0.122,0.042,0.136) | bevel(vertical,0.016,segs=3) | bevel(all,0.004,segs=2) | cut(cyl(0.0370,0.012,segs=40,axis="y",at=(0,-0.0210,0.004)) | bevel(all,0.0015)) | move(0,{by-.010},{bz}) | mat("yellow_paint")')
yrev('pb_ring',[(.0275,0),(.0365,0),(.0365,.0065),(.0345,.0090),(.0290,.0090),(.0275,.0070)],0,by-.0240,bz+.004,'stainless',40,1)
yrev('pb_button',[(0,0),(.0268,0),(.0268,.0100),(.0255,.0130),(.0200,.0146),(.0100,.0155),(0,.0157)],0,by-.0230,bz+.004,'stainless',40,1)
W(f'pb_led = cyl(0.0040,0.004,segs=14,axis="y",at=(0,{by-.0320},{bz+.0560})) | mat("led_red")',f'pb_led_bezel = pipe(0.0062,0.0040,0.004,segs=16,axis="y",at=(0,{by-.0318},{bz+.0560})) | mat("black_poly")')
W(f'pb_sign = box(0.128,0.0030,0.166) | bevel(vertical,0.0014) | move(0,{by-.0060},{bz+.1540}) | mat("sign_white")',f'pb_sign_frame = box(0.136,0.0070,0.174) | bevel(all,0.0025) | move(0,{by-.0012},{bz+.1540}) | mat("yellow_paint")')
inst('pb_screws','_scr',[(sx*.0510,by-.0310,bz+sz*.0580) for sx in(-1,1) for sz in(-1,1)]+[(0,by-.0072,bz+.2290),(0,by-.0072,bz+.0790)],[(90,0,33*k) for k in range(6)],[(.8,.8,.8)]*4+[(.7,.7,.7)]*2)
W(f'pb_speaker = union([cyl(0.0022,0.0020,segs=8,axis="y",at=(-0.0320+0.0070*i,{by-.0310},{bz}-0.0500-0.0060*j)) for i in range(4) for j in range(2)]) | mat("black_poly")')
for j,z in enumerate((bz-.060,bz+.190)): band(f'pb_{j}',z)
# ---- pedestrian signal, left of the pole ----------------------------------------
px,py,pz=-.330,-.045,2.120
W(f'ped_box = box(0.400,0.150,0.420) | bevel(all,0.014,segs=2) | cut(box(0.42,0.010,0.010,at=(0,0.02,0.18))) | cut(box(0.42,0.010,0.010,at=(0,0.02,-0.18))) | move({px},{py},{pz}) | mat("yellow_poly")')
W(f'ped_door = box(0.392,0.030,0.412) | bevel(vertical,0.020,segs=3) | bevel(all,0.004,segs=2) | cut(box(0.336,0.06,0.356) | bevel(vertical,0.012,segs=2)) | move({px},{py-.0880},{pz}) | mat("black_poly")',f'ped_gasket = box(0.394,0.006,0.414) | bevel(vertical,0.018,segs=2) | move({px},{py-.0755},{pz}) | mat("rubber")')
W(f'ped_face = box(0.340,0.006,0.360,at=({px},{py-.0880},{pz})) | mat("ped_face")')
W(f'ped_hood = (box(0.372,0.190,0.0032,at=(0,-0.095,0.1950)) | add([extrude2d([(0,0.1950),(-0.190,0.1950),(-0.110,-0.130),(0,-0.180)],-0.0016,0.0016) | rot(90,0,0) | rot(0,0,90) | move(s*0.1850,0,0) for s in [-1,1]])) | rot(3,0,0) | move({px},{py-.1010},{pz}) | mat("black_poly")')
W(f'ped_latches = union([cyl(0.0050,0.040,segs=10,axis="y",at=({px-.2080},{py-.0820},{pz}+dz)) | add(box(0.0045,0.012,0.034,at=({px-.2080},{py-.1060},{pz}+dz)) | bevel(all,0.0015)) | add(box(0.020,0.028,0.020,at=({px-.2020},{py-.0660},{pz}+dz)) | bevel(all,0.002)) for dz in [-0.13,0.13]]) | mat("zinc", metallic=1)')
for j,dz in enumerate((-.120,.120)):
    W(f'ped_mount_{j} = cyl(0.0230,0.080,segs=22,axis="x",at=({(px+.2-RP)/2:.4f},0,{pz+dz})) | add(cyl(0.0380,0.014,segs=6,axis="x",at=({px+.2070:.4f},0,{pz+dz})) | bevel(all,0.002)) | mat("yellow_paint")',f'ped_saddle_{j} = box(0.026,0.084,0.076) | bevel(all,0.005,segs=2) | move({-RP-.008},0,{pz+dz}) | cut(cyl({RP},0.3,segs=48,at=(0,0,{pz+dz}))) | mat("yellow_paint")'); band(f'ped_{j}a',pz+dz-.026); band(f'ped_{j}b',pz+dz+.026)
# ---- street name blade on the right ------------------------------------------------
sz=2.330
W(f'blade = box(0.640,0.0045,0.170) | bevel(vertical,0.0015) | move(0.400,0,{sz}) | mat("sign_blue")',f'blade_rails = union([box(0.640,0.012,0.010,at=(0.400,0,{sz}+s*0.0850)) | bevel(all,0.002) for s in [-1,1]]) | mat("aluminium", metallic=1)')
W(f'blade_clamp = box(0.040,0.030,0.200) | bevel(all,0.004,segs=2) | move({RP+.018},0,{sz}) | cut(cyl({RP},0.4,segs=48,at=(0,0,{sz}))) | mat("aluminium", metallic=1)'); inst('blade_bolts','_bs',[(RP+.0275,s*.0150,sz+q*.055) for s in(-1,1) for q in(-1,1)],[(90 if s<0 else -90,0,20) for s in(-1,1) for q in(-1,1)]); band('blade_a',sz-.085); band('blade_b',sz+.085)
# ---- detector camera on top, cables, junction box ---------------------------------
W('cam_post = cyl(0.0140,0.110,segs=18,z0=3.745) | add(cyl(0.0260,0.012,segs=24,z0=3.742) | bevel(top_rim,0.003)) | mat("zinc", metallic=1)','cam_yoke = box(0.070,0.026,0.006,at=(0,0,3.855)) | add([box(0.005,0.026,0.050,at=(s*0.0345,0,3.878)) for s in [-1,1]]) | mat("zinc", metallic=1)')
C='rot(9,0,0) | move(0,-0.015,3.900)'
W(f'cam_body = cyl(0.0310,0.170,segs=32,axis="y") | bevel(all,0.004,segs=2) | {C} | mat("cam_white")',f'cam_glass = cyl(0.0240,0.004,segs=28,axis="y",at=(0,-0.0850,0)) | {C} | mat("cam_glass")',f'cam_ring = pipe(0.0315,0.0240,0.008,segs=32,axis="y",at=(0,-0.0860,0)) | {C} | mat("black_poly")',f'cam_hood = pipe(0.0385,0.0365,0.210,segs=36,axis="y",at=(0,-0.020,0.002)) | cut(box(0.12,0.4,0.06,at=(0,0,-0.036))) | {C} | mat("cam_white")')
W('cam_knobs = union([cyl(0.0110,0.012,segs=16,axis="x",at=(s*0.0430,-0.004,3.892)) | cut(box(0.03,0.003,0.003), at=[(s*0.0430,-0.004+0.0112*cos(i*pi/4),3.892+0.0112*sin(i*pi/4)) for i in range(8)]) for s in [-1,1]]) | mat("black_poly")')
tube('cable_cam',cat([(0,.066,3.890),(.004,.110,3.885),(.010,.135,3.830),(.012,.125,3.740),(.010,.095,3.660),(.006,.072,3.610),(0,.054,3.600)],5),.0050,'cable',9)
tube('cable_head',cat([(.030,HY+.080,top-.040),(.060,HY+.125,top-.030),(.085,HY+.160,top-.120),(.080,HY+.205,top-.230),(.060,-.052,top-.260),(.035,-.040,top-.235)],6),.0075,'cable',10)
W(f'gland_head = cyl(0.0125,0.016,segs=6,axis="y",at=(0.030,{HY+.0900},{top-.040})) | add(cyl(0.0105,0.014,segs=16,axis="y",at=(0.030,{HY+.1020},{top-.040}))) | mat("black_poly")')
W(f'jbox = box(0.110,0.062,0.150) | bevel(all,0.006,segs=2) | move(0,{RP+.029},1.640) | mat("grey_poly")',f'jbox_lid = box(0.114,0.014,0.154) | bevel(all,0.004,segs=2) | move(0,{RP+.064},1.640) | mat("grey_poly")'); inst('jbox_screws','_scr',[(sx*.045,RP+.0705,1.640+q*.065) for sx in(-1,1) for q in(-1,1)],[(-90,0,40*k) for k in range(4)])
W(f'jbox_glands = union([cyl(0.0125,0.014,segs=6,at=(x,{RP+.030},1.722)) | add(cyl(0.0105,0.012,segs=14,at=(x,{RP+.030},1.734))) for x in [-0.028,0.028]]) | mat("black_poly")')
tube('cable_ped',cat([(-.028,RP+.030,1.735),(-.030,RP+.032,1.800),(-.070,RP+.036,1.880),(-.150,.080,1.900),(-.235,.060,1.880),(-.290,.030,1.870),(-.300,.010,1.895),(-.300,-.005,1.925)],6),.0065,'cable',10)
tube('conduit',cat([(.028,RP+.030,1.735),(.029,RP+.030,1.850),(.028,RP+.018,1.940),(.026,RP+.008,2.000),(.026,RP+.008,2.200),(.026,RP+.008,2.420),(.024,RP+.004,2.480),(.018,RP-.012,2.520)],4),.0070,'cable',10)
W('cable_ties = union([pipe(0.0092,0.0066,0.005,segs=14,at=(0.026,'+f'{RP+.008}'+',z)) | add(box(0.007,0.006,0.008,at=(0.036,'+f'{RP+.008}'+',z))) for z in [2.05,2.36]]) | mat("black_poly")')
save(os.path.expanduser('~/kit/assets/traffic_light/traffic_light.sculta'))
