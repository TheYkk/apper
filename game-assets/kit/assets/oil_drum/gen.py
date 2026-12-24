import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from gencommon import *
W('# 200 litre steel drum with a rotary hand pump. Metres, Z up, front = -Y. Shell loops are literal because the dents are modelled in.')
R=.286
# ---- shell with dents ------------------------------------------------------
def prof(z):
    r=R
    for c in(.300,.585): r+=.0125*max(0,min(1,(.0335-abs(z-c))/.0215))
    for c in(.672,.700,.728,.756,.784,.105,.133,.161,.189): r+=.0032*max(0,math.cos(min(pi/2,abs(z-c)/.0135*pi/2)))
    if z<.045: r+=.004*(1-(z-.014)/.031)
    if z>.835: r+=.003*(z-.835)/.03
    return r
D=[(-38,.45,.024,.085,.075,1.),(28,.205,.011,.07,.05,.5),(75,.50,.016,.12,.05,-.6),(150,.42,.026,.10,.11,.3),(-120,.62,.014,.07,.05,.9),(-95,.35,.012,.09,.06,-.4),(195,.23,.012,.06,.05,0),(8,.795,.0085,.05,.035,.4),(12,.40,.006,.10,.04,.7)]
def dent(a,z):
    d=0
    for A,Z0,h,w,l,tw in D:
        u=((a-A+180)%360-180)*pi/180*R; v=z-Z0; p=u*math.cos(tw)+v*math.sin(tw); q=-u*math.sin(tw)+v*math.cos(tw)
        k=math.sqrt((p/w)**2+(q/l)**2); d+=h*max(0,1-k)**1.25*(1.1+.3*math.sin(p/w*4)) - h*.12*math.exp(-((k-1.12)/.16)**2)
    return d
zs=[.014,.030,.045]
def add(c,o): zs.extend(c+x for x in o)
for c in(.105,.133,.161,.189,.672,.700,.728,.756,.784): add(c,(-.0135,-.0055,.0,.0055))
for c in(.189,.784): zs.append(c+.0135)
for c in(.300,.585): add(c,(-.036,-.0335,-.0300,-.0220,-.0150,-.0120,0,.0120,.0150,.0220,.0300,.0335,.036))
zs+=[.070,.225,.250,.350,.375,.400,.425,.450,.475,.500,.525,.545,.625,.645,.82,.835,.850,.862]
zs=sorted(zs); zs=[z for i,z in enumerate(zs) if i==0 or z-zs[i-1]>.001]
n=84; loops=[]
for z in zs:
    e=min(1,(z-.014)/.05,(.862-z)/.05); hoop=1-.55*max(0,1-abs(abs(z-.4425)-.1425)/.036)
    P=[]
    for i in range(n):
        a=360*i/n; r=prof(z)-dent(a,z)*e*hoop+.0016*math.sin(2*math.radians(a)+1)*e; P.append((r*math.sin(math.radians(a)),-r*math.cos(math.radians(a))))
    loops.append(f'({z:.4f},['+','.join(f'({x:.5f},{y:.5f})' for x,y in P)+'])')
W('shell = loft(['+','.join(loops)+']) | mat("body_paint")')
W(f'weld_seam = box(0.0060, 0.0060, 0.20) | move(0,{-R-.0005},0) | rot(0,0,118) | move(0,0,0.445) | mat("body_paint")')
# chimes, bottom, lid
rev('chime_bottom',[(.270,.0175),(.273,.004),(.277,.0),(.2885,.0),(.2925,.003),(.2935,.008),(.2935,.018),(.2895,.024),(.284,.028),(.270,.028)],'body_paint',84)
rev('bottom',[(0,.0145),(.20,.0145),(.212,.0105),(.226,.0145),(.274,.0145),(.274,.030),(0,.030)],'body_paint',56)
rev('lid',[(0,.850),(.288,.850),(.2905,.853),(.2905,.8795),(.287,.8835),(.278,.8835),(.2735,.880),(.270,.8665),(.266,.8635),(.160,.8640),(.152,.8685),(.141,.8685),(.133,.8640),(.075,.8640),(.066,.8670),(0,.8670)],'lid_paint',84)
W('lid_ribs = union([box(0.040,0.012,0.0075,at=(0.108,0,0.8647)) | bevel(top_rim,0.003,segs=2) | bevel(vertical,0.005,segs=2) | rot(0,0,i*45+22.5) for i in range(8)]) | mat("lid_paint")')
# clamp ring: open arc closed by a bolt at azimuth 0..: gap to the front-left
G=-52; arc=[((.2935)*math.sin(math.radians(G+2.6+(360-5.2)*i/76)),-(.2935)*math.cos(math.radians(G+2.6+(360-5.2)*i/76)),.8690) for i in range(77)]
W(f'ring = sweep([(-0.0062,-0.0150),(0.0030,-0.0150),(0.0058,-0.0122),(0.0040,-0.0060),(0.0040,0.0060),(0.0058,0.0122),(0.0030,0.0165),(-0.0130,0.0165),(-0.0150,0.0140),(-0.0062,0.0125)], {L3(arc)}, up=(0,0,1)) | mat("ring_zinc", metallic=1)')
for k,s in(('a',-1),('b',1)):
    W(f'ring_lug_{k} = box(0.0085,0.030,0.0240) | bevel(all,0.0022,segs=2) | cut(cyl(0.0050,0.05,segs=14,axis="x")) | move({s*.0165},{-.3115},0.8690) | rot(0,0,{G}) | mat("ring_zinc", metallic=1)')
    W(f'ring_web_{k} = extrude2d([(0,0),({s*.034},0),({s*.004},-0.022),(0,-0.022)][::{"1" if s<0 else "1"}], 0.8665, 0.8715) | move({s*.0195},-0.2985,0) | rot(0,0,{G}) | mat("ring_zinc", metallic=1)'.replace('[::1]',''))
W(f'ring_bolt = cyl(0.0042,0.078,segs=14,axis="x",at=(0.004,-0.3150,0.8690)) | rot(0,0,{G}) | mat("zinc", metallic=1)')
W(f'ring_thread = union([torus(0.0043,0.0007,segs=14,rings=4) | rot(0,90,0) | move(0.0275+i*0.0019,-0.3150,0.8690) for i in range(8)]) | rot(0,0,{G}) | mat("zinc", metallic=1)')
boltdef('_nut',.0092,'zinc')
W(f'ring_head = _nut | rot(0,-90,0) | move(-0.0208,-0.3150,0.8690) | rot(0,0,{G})',f'ring_nut = _nut | rot(0,90,0) | move(0.0208,-0.3150,0.8690) | rot(0,0,{G})')
W(f'seal_wire = sweep(circle2d(0.0008, segs=6), {L3(cat([(-.0300,-.3150,.8655),(-.0325,-.327,.852),(-.0280,-.334,.828),(-.0200,-.3345,.813),(-.0150,-.3345,.822),(-.0210,-.329,.850),(-.0300,-.3150,.8735)],6))}) | rot(0,0,{G}) | mat("wire", metallic=1)')
W(f'seal_tag = cyl(0.0095,0.0050,segs=20,axis="y") | bevel(all,0.0012) | move(-0.0185,-0.3320,0.8050) | rot(0,0,{G}) | mat("seal_red")')
# bungs
BA=24; bx,by=.2130*math.sin(math.radians(BA)),-.2130*math.cos(math.radians(BA)); sx,sy=.222*math.sin(math.radians(204)),-.222*math.cos(math.radians(204))
W(f'bung_flange = cyl(0.0480,0.0045,segs=36,z0=0.8630) | bevel(top_rim,0.002,segs=2) | add(cyl(0.0415,0.0055,segs=8,z0=0.8660) | bevel(top_rim,0.0015)) | move({bx:.5f},{by:.5f},0) | mat("lid_paint")')
W(f'bung_plug = cyl(0.0340,0.0090,segs=36,z0=0.8700) | bevel(top_rim,0.0015) | cut(cyl(0.0265,0.02,segs=32,z0=0.8730)) | add(box(0.054,0.0085,0.0050,at=(0,0,0.8745))) | move({bx:.5f},{by:.5f},0) | mat("zinc", metallic=1)')
W(f'vent_flange = cyl(0.0290,0.0040,segs=30,z0=0.8630) | bevel(top_rim,0.0018,segs=2) | add(cyl(0.0225,0.0045,segs=8,z0=0.8655) | bevel(top_rim,0.0012)) | move({sx:.5f},{sy:.5f},0) | mat("lid_paint")')
W(f'vent_gasket = cyl(0.0185,0.0022,segs=28,z0=0.8695) | move({sx:.5f},{sy:.5f},0) | mat("rubber")')
W(f'vent_plug = cyl(0.0172,0.0065,segs=28,z0=0.8712) | bevel(top_rim,0.0012) | cut(cyl(0.0125,0.02,segs=28,z0=0.8735)) | add(cyl(0.0068,0.0075,segs=6,z0=0.8720)) | move({sx:.5f},{sy:.5f},0) | mat("zinc", metallic=1)')
# ---- rotary pump -----------------------------------------------------------
pz=1.085; P=lambda s:f'{s} | move({bx:.5f},{by:.5f},0)'
def pp(n,s,m,metal=0): W(f'pump_{n} = {P(s)} | mat("{m}"{", metallic=1" if metal else ""})')
pp('adaptor','cyl(0.0390,0.0170,segs=32,z0=0.8705) | bevel(all,0.002) | cut(box(0.008,0.010,0.03,at=(0,0,0.879)), at=[(0.0400*cos(i*pi/6),0.0400*sin(i*pi/6),0) for i in range(12)]) | add(cyl(0.0290,0.0200,segs=6,z0=0.8865) | bevel(top_rim,0.0025))','cast_iron',1)
W(f'pump_screw = cyl(0.0040,0.030,segs=12,axis="x",at=({bx+.036:.5f},{by:.5f},0.8970)) | add(box(0.0035,0.018,0.012,at=({bx+.0520:.5f},{by:.5f},0.8970)) | bevel(all,0.0014)) | mat("zinc", metallic=1)')
pp('pipe','cyl(0.0170,0.125,segs=24,z0=0.900)','zinc',1)
pp('pipe_nut','cyl(0.0265,0.0200,segs=6,z0=0.9880) | bevel(all,0.0025) | add(cyl(0.0225,0.008,segs=24,z0=1.0060))','cast_iron',1)
# body along y
def ypart(n,prof,seg,m,metal,post=''): W(f'pump_{n} = revolve([{",".join(f"({a},{b})" for a,b in prof)}], segs={seg}){post} | rot(90,0,0) | move({bx:.5f},{by:.5f},{pz}) | mat("{m}"{", metallic=1" if metal else ""})')
ypart('body',[(0,-.040),(.040,-.040),(.060,-.036),(.0660,-.030),(.0660,.020),(.0760,.0215),(.0775,.0235),(.0775,.0300),(0,.0300)],48,'pump_paint',0)
ypart('gasket',[(0,.0290),(.0770,.0290),(.0770,.0316),(0,.0316)],48,'rubber',0)
ypart('cover',[(0,.0310),(.0775,.0310),(.0775,.0375),(.0755,.0395),(.0620,.0400),(.0580,.0425),(.0540,.0425),(.0500,.0400),(.0300,.0410),(.0230,.0470),(.0205,.0560),(.0190,.0580),(0,.0580)],48,'pump_paint',0)
W(f'pump_lobes = union([cyl(0.0125,0.0170,segs=18,axis="y",at=({bx:.5f}+0.0735*cos((30+60*i)*pi/180),{by-.0305:.5f},{pz}+0.0735*sin((30+60*i)*pi/180))) | bevel(all,0.0012) for i in range(6)]) | mat("pump_paint")')
boltdef('_cb',.0070,'zinc'); inst('pump_bolts','_cb',ringy(6,.0735,bx,by-.0385,pz,30),[(90,0,0)]*6); inst('pump_nuts','_cb',ringy(6,.0735,bx,by-.0222,pz,30),[(-90,0,0)]*6)
W(f'pump_inlet = cone(0.0270,0.0230,0.040,segs=28,z0=1.0050) | add(cyl(0.0265,0.010,segs=28,z0=1.0030)) | move({bx:.5f},{by:.5f},0) | mat("pump_paint")')
W(f'pump_gland = cyl(0.0165,0.013,segs=6,axis="y",at=({bx:.5f},{by-.0625:.5f},{pz})) | bevel(all,0.0012) | mat("brass", metallic=1)')
W(f'pump_shaft = cyl(0.0082,0.050,segs=18,axis="y",at=({bx:.5f},{by-.0820:.5f},{pz})) | mat("steel", metallic=1)')
W(f'pump_grease = cyl(0.0050,0.006,segs=6,at=({bx:.5f},{by-.0510:.5f},{pz+.0235})) | add(cyl(0.0026,0.010,segs=10,at=({bx:.5f},{by-.0510:.5f},{pz+.0290}))) | add(sphere(0.0034,segs=10,rings=6,at=({bx:.5f},{by-.0510:.5f},{pz+.0345}))) | mat("brass", metallic=1)')
# crank
ca=-28; cy=by-.0960
W(f'crank_arm = (cyl(0.0175,0.0200,segs=26,axis="y") | bevel(all,0.0018) | add(sweep(rect2d(0.0140,0.0085,r=0.003,segs=3), [(0,0,0.008),(0,-0.002,0.050),(0,-0.012,0.085),(0,-0.013,0.170)])) | add(cyl(0.0125,0.0160,segs=20,axis="y",at=(0,-0.013,0.170)))) | rot(0,{ca},0) | move({bx:.5f},{cy:.5f},{pz}) | mat("crank_black")')
hx,hz=bx+.170*math.sin(math.radians(ca)),pz+.170*math.cos(math.radians(ca))
W(f'crank_nut = cyl(0.0105,0.008,segs=6,axis="y",at=({bx:.5f},{cy-.0135:.5f},{pz})) | add(cyl(0.0058,0.006,segs=12,axis="y",at=({bx:.5f},{cy-.0195:.5f},{pz}))) | mat("zinc", metallic=1)')
W(f'crank_pin = cyl(0.0050,0.112,segs=12,axis="y",at=({hx:.5f},{cy-.0600:.5f},{hz:.5f})) | mat("zinc", metallic=1)')
W(f'crank_grip = revolve([(0,0),(0.0110,0),(0.0128,0.004),(0.0120,0.014),(0.0150,0.040),(0.0155,0.055),(0.0140,0.072),(0.0118,0.080),(0.0120,0.0835),(0.0095,0.086),(0,0.086)],segs=24) | rot(90,0,0) | move({hx:.5f},{cy-.0230:.5f},{hz:.5f}) | mat("wood")')
# outlet elbow top right, hose
ox=bx+.058
W(f'pump_outlet = sweep(circle2d(0.0235,segs=24), {L3([(bx+.030,by,pz+.028),(bx+.052,by,pz+.052),(bx+.066,by,pz+.066),(bx+.082,by,pz+.076),(bx+.100,by,pz+.080),(bx+.118,by,pz+.080)])}) | mat("pump_paint")')
W(f'pump_outlet_flange = cyl(0.0290,0.0120,segs=28,axis="x",at=({bx+.120:.5f},{by:.5f},{pz+.080})) | bevel(all,0.0015) | mat("pump_paint")')
W(f'pump_union = cyl(0.0265,0.0190,segs=8,axis="x",at=({bx+.1350:.5f},{by:.5f},{pz+.080})) | bevel(all,0.002) | mat("brass", metallic=1)')
hs=[(bx+.140,by,pz+.080),(bx+.185,by-.002,pz+.076),(bx+.232,by-.008,pz+.035),(bx+.256,by-.018,pz-.06),(bx+.262,by-.030,pz-.20),(bx+.256,by-.060,pz-.36),(bx+.225,by-.100,pz-.485),(bx+.150,by-.145,pz-.535),(bx+.070,by-.160,pz-.500),(bx+.020,by-.150,pz-.40),(bx-.015,by-.128,pz-.26),(bx-.040,by-.110,pz-.13),(bx-.060,by-.092,pz-.06),(bx-.092,by-.050,pz-.030)]
hp=cat(hs,7); m=len(hp)//2
tube('hose_a',hp[:m+1],.0140,'hose',14); tube('hose_b',hp[m:],.0140,'hose',14)
W(f'hose_clamp_a = pipe(0.0162,0.0135,0.0110,segs=24,axis="x") | add(box(0.0110,0.012,0.0085,at=(0,-0.004,0.0185))) | add(cyl(0.0034,0.020,segs=8,axis="y",at=(0,-0.004,0.0190))) | rot(0,3,0) | move({bx+.158:.5f},{by-.0005:.5f},{pz+.0795}) | mat("zinc", metallic=1)')
# nozzle hung in a bracket on the pipe
e=hp[-1]; d=[e[i]-hp[-2][i] for i in range(3)]
nz=[e,(e[0]-.020,e[1]+.024,e[2]+.004),(e[0]-.036,e[1]+.048,e[2]-.006),(e[0]-.044,e[1]+.066,e[2]-.035),(e[0]-.046,e[1]+.074,e[2]-.075),(e[0]-.046,e[1]+.076,e[2]-.115)]
W(f'nozzle = sweep(circle2d(0.0110,segs=16), {L3(cat(nz,4))}) | mat("nozzle_alu", metallic=1)')
ang=math.degrees(math.atan2(.024,-.020))
W(f'nozzle_ferrule = cyl(0.0172,0.034,segs=20,axis="x") | bevel(all,0.0015) | cut([box(0.0022,0.05,0.0022,at=(-0.010+0.005*i,0,0.0172)) for i in range(5)]) | rot(0,0,{ang:.1f}) | move({e[0]-.002:.5f},{e[1]+.0024:.5f},{e[2]+.0006:.5f}) | mat("nozzle_alu", metallic=1)')
W(f'nozzle_tip = pipe(0.0128,0.0088,0.022,segs=20,at=({nz[-1][0]:.5f},{nz[-1][1]:.5f},{nz[-1][2]-.004:.5f})) | mat("brass", metallic=1)')
bzz=.963
W(f'bracket_clamp = pipe(0.0205,0.0165,0.020,segs=26,at=({bx:.5f},{by:.5f},{bzz})) | add(box(0.012,0.020,0.020,at=({bx:.5f},{by-.0270:.5f},{bzz})) | bevel(all,0.0015)) | mat("zinc", metallic=1)')
nx,ny=nz[-1][0],nz[-1][1]
W(f'bracket_arm = sweep(rect2d(0.0040,0.0160), {L3([(bx-.015,by+.004,bzz),(bx-.050,by+.012,bzz),(nx+.012,ny-.004,bzz)])}, up=(0,0,1)) | add(pipe(0.0162,0.0128,0.016,segs=24,at=({nx:.5f},{ny:.5f},{bzz}))) | mat("zinc", metallic=1)')
W(f'bracket_bolt = cyl(0.0040,0.026,segs=10,axis="x",at=({bx:.5f},{by-.0290:.5f},{bzz})) | add(cyl(0.0068,0.005,segs=6,axis="x",at=({bx-.0085:.5f},{by-.0290:.5f},{bzz}))) | add(cyl(0.0068,0.005,segs=6,axis="x",at=({bx+.0085:.5f},{by-.0290:.5f},{bzz}))) | mat("zinc", metallic=1)')
save(os.path.expanduser('~/kit/assets/oil_drum/oil_drum.sculta')); print('bung',bx,by,'vent',sx,sy,'noz',nx,ny,nz[-1][2],'crank',hx,hz)
