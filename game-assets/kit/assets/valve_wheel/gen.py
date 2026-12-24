import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from gen3 import *
W('# Valve wheel: cast handwheel (own mesh, turns about Z) on a rising stem gate valve, flanged pipe, gauge, chain and lock, steel stand. Metres, Z up.')
rg=random.Random(5); ZP=.300; c=lambda a:math.cos(math.radians(a)); s_=lambda a:math.sin(math.radians(a))
boltdef('_bolt',.0125,'bolt'); boltdef('_nut',.0125,'bolt',stud=True); boltdef('_nuts',.0085,'bolt',stud=True); boltdef('_bs',.0075,'zinc'); screwdef('_scr',.0042,'zinc')
# ---- pipe along X, weld neck flanges
for sg,n in((-1,'l'),(1,'r')):
    xrev(f'pipe_{n}',[(.0745,.262),(.0842,.262),(.0842,.500),(.0826,.5030),(.0765,.5030),(.0745,.500)],(0,0,ZP),'pipe',56,0,sgn=sg)
    xrev(f'flange_pipe_{n}',[(.0745,.1700),(.1060,.1700),(.1060,.1725),(.1410,.1725),(.1425,.1740),(.1425,.1920),(.1410,.1935),(.1130,.1935),(.0990,.2000),(.0880,.2450),(.0842,.2660),(.0745,.2660)],(0,0,ZP),'pipe',72,0,sgn=sg)
    xrev(f'weld_{n}',[(.0830,.2585)]+[(.0838+.0042*math.sin(pi*k/6),.2585+.0100*k/6) for k in range(1,6)]+[(.0830,.2685)],(0,0,ZP),'weld',64,0,sgn=sg)
    xrev(f'gasket_{n}',[(.0760,.1672),(.1075,.1672),(.1075,.1702),(.0760,.1702)],(0,0,ZP),'gasket',56,0,sgn=sg)
    xrev(f'flange_valve_{n}',[(.0600,.1455),(.1410,.1455),(.1425,.1470),(.1425,.1640),(.1410,.1655),(.1060,.1655),(.1060,.1680),(.0600,.1680)],(0,0,ZP),'cast_paint',72,0,sgn=sg)
    A=[];R=[]; 
    for k in range(8): a=22.5+45*k; A.append((sg*.1935,.1235*c(a),ZP+.1235*s_(a))); R.append((rg.uniform(0,60),0,0) )
    # heads outside, nuts inside: rotate the +Z prototype to +-X
    inst(f'fl_bolts_{n}','_nut',A,[(rg.uniform(0,60)*0,90*sg,0) for _ in A]); inst(f'fl_heads_{n}','_bolt',[(sg*.1455,y,z) for _,y,z in A],[(0,-90*sg,0) for _ in A])
    W(f'fl_shanks_{n} = union([cyl(0.0068,0.052,segs=12,axis="x",at=({sg*.1695:.4f},y,z)) for (y,z) in [{",".join("(%.5f,%.5f)"%(y,z) for _,y,z in A)}]]) | mat("bolt", metallic=1)')
# ---- valve body: cast shell, swelling in the middle, wedge chamber going up to the bonnet flange
xrev('body_barrel',[(.0600,-.1500),(.0900,-.1500),(.0900,-.1400),(.0850,-.1300),(.0880,-.1050),(.1010,-.0700),(.1060,-.0350),(.1070,0),(.1060,.0350),(.1010,.0700),(.0880,.1050),(.0850,.1300),(.0900,.1400),(.0900,.1500),(.0600,.1500)],(0,0,ZP),'cast_paint',64)
L=[]
for z,hx,hy,r in((.215,.040,.075,.030),(.235,.050,.092,.040),(ZP,.056,.108,.048),(.370,.056,.106,.048),(.405,.055,.098,.047),(.425,.058,.096,.050),(.436,.066,.102,.055)): L.append((z,rrect(hx,hy,r,5)))
loops('body_chamber',L,'cast_paint')
def oval(q=0.): return rrect(.092+q,.126+q,.060,6)
loops('body_flange',[(.430,oval(-.002)),(.4320,oval()),(.4500,oval()),(.4515,oval(-.002))],'cast_paint'); loops('bonnet_gasket',[(.4512,oval(-.004)),(.4545,oval(-.004))],'gasket')
loops('bonnet_flange',[(.4542,oval(-.002)),(.4555,oval()),(.4700,oval()),(.4720,oval(-.003))],'cast_paint')
loops('bonnet_dome',[(.470,rrect(.062,.094,.052,5)),(.482,rrect(.058,.088,.050,5)),(.500,rrect(.050,.070,.046,5)),(.516,rrect(.042,.050,.040,5)),(.530,rrect(.037,.039,.0365,5)),(.560,rrect(.036,.036,.0355,5))],'cast_paint')
B=[(sx*.074,sy*q) for sx in(-1,1) for q in(.040,) for sy in(-1,1)]+[(sx*.050,sy*.107) for sx in(-1,1) for sy in(-1,1)]
inst('bon_nuts','_nut',[(x,y,.4715) for x,y in B],[(0,0,rg.uniform(0,60)) for _ in B]); inst('bon_heads','_bolt',[(x,y,.4312) for x,y in B],[(180,0,rg.uniform(0,60)) for _ in B])
W('body_ribs = union([box(0.150,0.009,0.030) | bevel(all,0.003) | move(0,s*0.0,0.3) | move(0,0,-0.098) for s in [1]] + [box(0.0085,0.030,0.090) | bevel(all,0.003) | move(x,s*0.106,0.352) for s in [-1,1] for x in [-0.066,0.066]]) | mat("cast_paint")')
W('body_boss = union([cyl(0.0190,0.030,segs=32,axis="y",at=(0.100,-0.092,0.268)) | bevel(all,0.003), cyl(0.0190,0.026,segs=32,at=(0,0,0.196)) | bevel(all,0.003)]) | mat("cast_paint")')
W('body_plug = union([cyl(0.0125,0.008,segs=6,axis="y",at=(0.100,-0.111,0.268)) | bevel(all,0.0010), box(0.0110,0.012,0.0110,at=(0.100,-0.118,0.268)) | bevel(all,0.0010)]) | mat("bolt", metallic=1)','drain_plug = cyl(0.0125,0.010,segs=6,at=(0,0,0.180)) | bevel(all,0.001) | mat("bolt", metallic=1)')
# raised foundry text on the front bulge (faces -Y): flat pad + letters
box('body_pad',(.112,.010,.052),(0,-.1075,.315),'cast_paint',.0035,2)
def fr(z,y): return lambda x:f' | rot(90,0,0) | move({x:.5f},{y},{z})'
text('txt_a','HALVORN',.0165,'cast_paint',fr(.3265,-.1120),.0030); text('txt_b','DN150  PN16',.0125,'cast_paint',fr(.3055,-.1120),.0028)
def bk(z,y): return lambda x:f' | rot(90,0,180) | move({-x:.5f},{y},{z})'
box('body_padb',(.112,.010,.052),(0,.1075,.315),'cast_paint',.0035,2); text('txt_c','CAST 1987',.0165,'cast_paint',bk(.3265,.1120),.0030); text('txt_d','GG25  H 4471',.0125,'cast_paint',bk(.3055,.1120),.0028)
W('body_arrow = extrude2d([(-0.030,-0.005),(0.010,-0.005),(0.010,-0.013),(0.032,0),(0.010,0.013),(0.010,0.005),(-0.030,0.005)],0,0.003) | rot(90,0,0) | move(0,-0.1045,0.268) | mat("cast_paint")')
# ---- stuffing box, gland follower, packing, yoke
rev('gland_box',[(.0215,.556),(.0360,.556),(.0360,.572),(.0345,.575),(.0215,.575)],'cast_paint',40)
rev('packing',[(.0142,.573),(.0205,.573),(.0205,.5785),(.0142,.5790)],'packing',32)
W('gland_follower = extrude2d(slot2d(0.092,0.040,segs=16) | rotate2d(0),0,0.0110) | bevel(top_rim,0.0025) | cut(cyl(0.0140,0.1,segs=32)) | add(pipe(0.0200,0.0140,0.012,segs=32,at=(0,0,-0.004))) | move(0,0,0.5860) | mat("brass", metallic=1)'.replace(' | rotate2d(0)',''))
W('gland_studs = union([cyl(0.0052,0.075,segs=12,at=(s*0.034,0,0.585)) for s in [-1,1]]) | mat("bolt", metallic=1)'); inst('gland_nuts','_nuts',[(s*.034,0,.5975) for s in(-1,1)],[(0,0,12),(0,0,40)])
for s,n in((-1,'l'),(1,'r')):
    p=cat([(s*.030,0,.520),(s*.054,0,.548),(s*.0640,0,.590),(s*.0620,0,.650),(s*.0520,0,.700),(s*.0300,0,.724),(s*.012,0,.728)],4); W(f'yoke_{n} = sweep(rect2d(0.017,0.034), {L3(p)}, up=(0,1,0)) | bevel(sharp,0.003) | mat("cast_paint")')
    W(f'yoke_rib_{n} = sweep(rect2d(0.024,0.009), {L3(p[1:-2])}, up=(0,1,0)) | mat("cast_paint")')
rev('yoke_head',[(.0165,.708),(.0290,.708),(.0310,.711),(.0310,.735),(.0290,.739),(.0165,.739)],'cast_paint',40); rev('yoke_nut',[(.0145,.7385),(.0240,.7385),(.0240,.7445),(.0225,.7460),(.0145,.7460)],'brass',40,1)
W('grease_nipple = revolve([(0,0),(0.0050,0),(0.0050,0.005),(0.0030,0.007),(0.0030,0.010),(0.0042,0.0125),(0.0024,0.0160),(0,0.0165)],segs=14) | rot(90,0,0) | move(0,-0.0305,0.722) | mat("zinc", metallic=1)')
# rising stem with a real thread
W('stem_core = cyl(0.0118,0.330,segs=28,z0=0.560) | bevel(top_rim,0.002) | mat("stem", metallic=1)')
tp=[(.0128*c(a),.0128*s_(a),.606+.0082*a/360) for a in range(0,360*34+1,36) if not .7100<.606+.0082*a/360<.800]
lo=[p for p in tp if p[2]<=.7100]; hi=[p for p in tp if p[2]>=.800]
for n,P in(('a',lo),('b',hi)):
    if len(P)>8: W(f'stem_thread_{n} = sweep(rect2d(0.0030,0.0032), {L3(P)}, up=(0,0,1)) | mat("stem", metallic=1)')
W('position_plate = box(0.0025,0.016,0.090) | move(0.0755,0,0.632) | mat("tagplate", metallic=1)','position_arm = union([box(0.058,0.007,0.0040,at=(0.0420,-0.019,0.640)), pipe(0.0190,0.0120,0.008,segs=24,at=(0,0,0.640))]) | mat("zinc", metallic=1)','position_tip = extrude2d([(0,-0.004),(0.010,0),(0,0.004)],-0.002,0.002) | move(0.070,-0.019,0.640) | mat("red_tip")')
# ---- HANDWHEEL: scalloped rim, five dished spokes, hub with raised text
ZW=.780; RW=.190; n=120; V=[]
W(f'wheel_rim = sweep(circle2d(0.0150, segs=14), [({RW}*cos(i*pi/{n//2}),{RW}*sin(i*pi/{n//2}),{ZW}) for i in range({n})], closed=true, scales=1) | mat("wheel")'.replace(', scales=1',''))
W(f'_knob = sphere(1,segs=14,rings=8) | scale(0.0140,0.0085,0.0118) | mat("wheel")'); K=20; inst('wheel_grips','_knob',[((RW+.0075)*c(360/K*k),(RW+.0075)*s_(360/K*k),ZW) for k in range(K)],[(0,0,360/K*k) for k in range(K)])
for k in range(5):
    a=72*k+18; P=[(r*c(a+tw),r*s_(a+tw),z) for r,z,tw in((.020,ZW-.012,0),(.045,ZW-.014,0),(.080,ZW-.022,1.5),(.118,ZW-.022,4),(.150,ZW-.013,7),(.180,ZW-.001,9))]; W(f'wheel_spoke_{k} = sweep(ellipse2d(0.0135,0.0085,segs=14), {L3(cat(P,3))}, up=(0,0,1)) | mat("wheel")')
    q=P[1:5]; W(f'wheel_web_{k} = sweep(rect2d(0.0055,0.022), {L3([(x,y,z-.006) for x,y,z in cat(q,3)])}, up=(0,0,1)) | mat("wheel")')
rev('wheel_hub',[(.0125,ZW-.034),(.0260,ZW-.034),(.0275,ZW-.032),(.0300,ZW-.020),(.0480,ZW-.012),(.0500,ZW-.010),(.0500,ZW-.002),(.0485,ZW),(.0250,ZW),(.0235,ZW+.004),(.0125,ZW+.004)],'wheel',48)
def arc(n,txt,q,h,a0,d):
    G=[glyph(ch,h,d) if ch!=' ' else (None,h*.4) for ch in txt]; x=-sum(w for _,w in G)*1.1/2
    for k,(g,w) in enumerate(G):
        w*=1.1; an=math.radians(a0)-(x+w/2)/q; x+=w
        if g: W(f'{n}_{k} = {g} | rot(0,0,{math.degrees(an)-90:.3f}) | move({q*math.cos(an):.5f},{q*math.sin(an):.5f},{ZW-.0004}) | mat("wheel")')
arc('wheel_open','OPEN',.0372,.0120,90,.0026); arc('wheel_shut','SHUT',.0372,.0120,-90,.0026)
for i,sg in enumerate((1,-1)):
    A=[(.0372*c(a),.0372*s_(a),ZW+.0008) for a in range(-22,23,6)] if i==0 else [(.0372*c(a),.0372*s_(a),ZW+.0008) for a in range(158,203,6)]
    W(f'wheel_arrow_{i} = sweep(rect2d(0.0030,0.0030), {L3(A)}, up=(0,0,1)) | add(extrude2d([(0.0058,0),(-0.0058,0),(0,0.0095)],0,0.0024) | rot(0,0,{22 if i==0 else 202}) | move({A[-1][0]:.5f},{A[-1][1]:.5f},{ZW-.0003})) | mat("wheel")')
W(f'wheel_washer = pipe(0.0215,0.0120,0.003,segs=32,at=(0,0,{ZW+.0055})) | mat("zinc", metallic=1)',f'wheel_nut = cyl(0.0190,0.0165,segs=6,z0={ZW+.007}) | bevel(top_rim,0.0022) | cut(cyl(0.0115,0.1,segs=20,at=(0,0,{ZW}))) | mat("bolt", metallic=1)')
W(f'wheel_pin = sweep(circle2d(0.0016,segs=8), [(-0.026,0.004,{ZW+.026}),(-0.012,0.001,{ZW+.026}),(0.012,-0.001,{ZW+.026}),(0.022,0.003,{ZW+.024}),(0.027,0.012,{ZW+.020})]) | mat("zinc", metallic=1)')
# ---- gauge on the left pipe, with syphon loop and cock
gx=-.385; gz=ZP+.0842; W(f'gauge_boss = cyl(0.0170,0.020,segs=28,at=({gx},0,{gz+.006})) | bevel(top_rim,0.003) | mat("pipe")')
tube('gauge_pipe',[(gx,0,gz+.010),(gx,0,gz+.040),(gx,0,gz+.060)]+[(gx-.024+.024*c(t),.0145*t/360,gz+.070+.024*s_(t)) for t in range(0,361,18)]+[(gx-.0002,.0120,gz+.090),(gx,.0060,gz+.104),(gx,.0010,gz+.116),(gx,0,gz+.128)],.0062,'copper',12,1)
W(f'gauge_cock = union([cyl(0.0110,0.034,segs=6,at=({gx},0,{gz+.140})) | bevel(all,0.0010), cyl(0.0085,0.030,segs=20,axis="y",at=({gx},0,{gz+.140}))]) | mat("brass", metallic=1)',f'gauge_lever = box(0.0075,0.004,0.046) | bevel(all,0.0010) | rot(0,28,0) | move({gx+.010},-0.0175,{gz+.156}) | mat("red_tip")',f'gauge_stem = cyl(0.0095,0.022,segs=4,at=({gx},0,{gz+.166})) | mat("brass", metallic=1)')
gc=gz+.222; yrev('gauge_case',[(0,-.018),(.0440,-.018),(.0475,-.015),(.0480,.0100),(.0510,.0115),(.0510,.0165),(.0490,.0190),(.0455,.0190),(.0445,.0140),(0,.0140)],gx,0,gc,'stainless',56,1)
yrev('gauge_dial',[(0,.0140),(.0443,.0140),(.0443,.0152),(0,.0152)],gx,0,gc,'dial',48); W(f'gauge_needle = union([box(0.0020,0.0012,0.046) | move(0,0,0.012), cyl(0.0050,0.003,segs=20,axis="y")]) | rot(0,-52,0) | move({gx},-0.0170,{gc:.4f}) | mat("needle")')
# ---- stand: two saddles on legs with base plates
for i,x in enumerate((-.330,.330)):
    W(f'stand_saddle_{i} = pipe(0.0935,0.0850,0.060,segs=48,axis="x") | cut(box(0.1,0.3,0.2,at=(0,0,0.075))) | move({x},0,{ZP}) | mat("steel_paint")',f'stand_leg_{i} = union([box(0.056,0.010,0.205) , box(0.010,0.100,0.205) | move(-0.023,0,0), box(0.010,0.100,0.205) | move(0.023,0,0)]) | move({x},0,0.112) | mat("steel_paint")')
    W(f'stand_plate_{i} = box(0.130,0.190,0.0120) | bevel(vertical,0.010) | bevel(all,0.0012) | move({x},0,0.0060) | mat("steel_paint")',f'stand_gus_{i} = union([extrude2d([(0.050,0),(0.086,0),(0.086,0.008),(0.050,0.070)],-0.004,0.004) | rot(90,0,90*s) | move({x},0,0.012) for s in [-1,1]]) | mat("steel_paint")')
    inst(f'stand_anchors_{i}','_nuts',[(x+a,b,.0120) for a in(-.047,.047) for b in(-.074,.074)],[(0,0,rg.uniform(0,60)) for _ in range(4)])
    W(f'stand_clamp_{i} = pipe(0.0885,0.0843,0.026,segs=48,axis="x") | cut(box(0.1,0.3,0.2,at=(0,0,-0.102))) | move({x},0,{ZP}) | add([box(0.026,0.026,0.0050,at=({x},s*0.1000,{ZP+.0}+0.001)) for s in [-1,1]]) | mat("zinc", metallic=1)'); inst(f'stand_clampb_{i}','_bs',[(x,s*.1020,ZP+.0035) for s in(-1,1)],[(0,0,15),(0,0,33)])
W('stand_beam = box(0.62,0.030,0.040) | bevel(all,0.002) | move(0,0,0.060) | mat("steel_paint")')
# ---- chain and padlock from a spoke to the yoke, tag, wire seal
a=18+72*3; hk=(.118*c(a+4),.118*s_(a+4),ZW-.022); q=[(hk[0],hk[1],hk[2]+.014),(hk[0]-.013,hk[1]-.010,hk[2]),(hk[0]-.006,hk[1]-.004,hk[2]-.022),(hk[0]*.98,hk[1]*.9,.690),(-.0900,-.060,.650),(-.0780,-.030,.632),(-.0690,-.026,.622),(-.0560,-.0265,.620),(-.0480,-.012,.622),(-.0470,.010,.624),(-.0560,.0260,.626),(-.0720,.022,.628),(-.082,-.004,.632)]
chain('chain',cat(q,6),.0042,.0190,.0155,'chain'); padlock('lock',(-.0920,-.0400,.632),(0,8,40),1.0)
box('tag_plate',(.062,.0014,.088),(.0700,-.0480,.512),'tag',.0006,rot=(8,4,-14)); tube('tag_wire',cat([(.0640,-.0475,.548),(.0600,-.0440,.565),(.0580,-.0290,.580),(.0680,-.0180,.586),(.0760,-.0,.590),(.0660,.0200,.586),(.0540,.0050,.584),(.0560,-.0230,.578),(.0660,-.0460,.560),(.0660,-.0485,.549)],4),.0009,'zinc',6,1)
flush('valve_wheel')
