import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from gen3 import *
W('# Wooden power pole, 9 m: double crossarm, pin insulators, fused cutouts, transformer, service rack, telecom splice, meter riser, guy wire. Metres, Z up. Line runs along Y; wire ends are cut square so spans can be attached.')
rg=random.Random(8); G0=.140; TOP=9.000
boltdef('_nut',.0150,'zinc',stud=True); boltdef('_bolt',.0150,'zinc'); boltdef('_bs',.0090,'zinc'); boltdef('_nails',.0060,'bolt')
R=lambda z:.1650-.0560*(z-G0)/(TOP-G0)
BX,BY=(lambda z:.030*math.sin(z*.55)),(lambda z:.018*math.sin(z*.42+1)-.012)
def rr(a,z):
    "pole radius with flats, checks (long cracks) and knots; a in degrees"
    r=R(z)*(1+.030*(fb(math.cos(math.radians(a))*1.7+9,math.sin(math.radians(a))*1.7,z*.55,3)-.5)*2)
    for A,z0,z1,d in((38,1.2,6.0,.012),(150,.3,3.6,.010),(-75,2.6,8.4,.014),(-150,5.0,8.9,.012),(100,6.2,9,.010)):
        if z0<z<z1:
            u=((a-(A+7*math.sin(z*1.3))+180)%360-180); r-=d*math.exp(-(u/5.)**2)*min(1,(z-z0)/.4,(z1-z)/.4 if z1<8.9 else 1)
    return r
zs=[G0-.12]+[G0+.05+i*(TOP-G0-.07)/46 for i in range(47)]; za=[1.2,2.4,3.6,4.8,6.0,7.2]; zs=[min(za,key=lambda q:abs(q-z)) if min(abs(q-z) for q in za)<.093 else z for z in zs]+[TOP-.004]
L=[(z,[(BX(z)+rr(360*i/36,z)*k*math.sin(2*pi*i/36),BY(z)-rr(360*i/36,z)*k*math.cos(2*pi*i/36)) for i in range(36)]) for z,k in [(z,1) for z in zs[:-1]]+[(TOP-.012,.985),(TOP,.93)]]
L=[l for i,l in enumerate(L) if i==0 or l[0]>L[i-1][0]+.002]; loops('pole',L,'wood')
def at(az,z,off=0): r=rr(az%360,z)+off; return (BX(z)+r*math.sin(math.radians(az)),BY(z)-r*math.cos(math.radians(az)),z)
def out(az): return (90,0,az)      # rot that turns +Z to the outward direction at azimuth az
def on(az,z,off=0): p=at(az,z,off); return f' | rot(90,0,0) | rot(0,0,{az}) | move({p[0]:.5f},{p[1]:.5f},{p[2]:.5f})'       # local: x right, y up, z out
W(f'pole_cap = revolve([(0,{TOP+.030}),({R(TOP)*.6:.4f},{TOP+.024}),({R(TOP)+.010:.4f},{TOP+.004}),({R(TOP)+.013:.4f},{TOP-.045}),({R(TOP)+.009:.4f},{TOP-.045}),({R(TOP)+.006:.4f},{TOP}),(0,{TOP+.018})],segs=36) | move({BX(TOP):.4f},{BY(TOP):.4f},0) | mat("galv", metallic=1)')
# ---- ground: soil mound, grass, stones
P=[]; S=[]
for z,ins,j,sd in((0,.030,.012,1),(.050,.004,.012,2),(.100,.006,.009,3),(.128,.035,.007,4)):
    r=random.Random(sd); S.append((z,[((.62-ins+.07*(fb(i*.23,0,0,5)-.5)*2+r.uniform(-j,j))*math.cos(2*pi*i/64),(.56-ins+.07*(fb(i*.23,0,0,5)-.5)*2+r.uniform(-j,j))*math.sin(2*pi*i/64)) for i in range(64)]))
for z,q in((.136,.42),(.150,.30),(.172,.21)): S.append((z,[(BX(G0)+q*(1+.10*(fb(i*.4,q*9,0,6)-.5)*2)*math.cos(2*pi*i/64),q*(1+.10*(fb(i*.4,q*9,0,6)-.5)*2)*math.sin(2*pi*i/64)) for i in range(64)]))
loops('soil',S,'soil')
T=[]
while len(T)<15:
    a,q=rg.uniform(0,2*pi),rg.uniform(.21,.52); T.append((q*math.cos(a),q*math.sin(a)*.92,.164-.08*(q-.2),rg.randint(6,9),.030))
grass('grass',T,h=(.08,.26),seed=2,wd=.0055)
for k in range(4):
    r=random.Random(60+k); W(f'_st{k} = icosphere(1,subdiv=1) | scale({r.uniform(.8,1.2):.2f},{r.uniform(.6,.9):.2f},{r.uniform(.5,.7):.2f}) | mat("stone")'); A=[];Ro=[];Sc=[]
    for i in range(9): a,q=rg.uniform(0,2*pi),rg.uniform(.22,.54); s=rg.uniform(.008,.034); A.append((q*math.cos(a),q*math.sin(a)*.9,.158-.08*(q-.2)+s*.2)); Ro.append((rg.uniform(-20,20),rg.uniform(-20,20),rg.uniform(0,360))); Sc.append((s,s,s))
    inst(f'stones_{k}',f'_st{k}',A,Ro,Sc)
for i in range(7): a,q=rg.uniform(0,2*pi),rg.uniform(.25,.5); leaf(f'leaf_{i}',q*math.cos(a),q*math.sin(a)*.9,.162-.08*(q-.2),rg.uniform(.08,.11),rg.uniform(0,360),i+70)
# ---- crossarms, front and back of the pole, with gains, spacer bolts, braces
ZA=8.300; ya=[BY(ZA)-R(ZA)-.040,BY(ZA)+R(ZA)+.040]; xa=BX(ZA)
for k,y in enumerate(ya): W(f'arm_{k} = box(2.440,0.088,0.115) | bevel(all,0.010,segs=2) | rot(0,{.35-.6*k},0) | move({xa},{y:.4f},{ZA}) | mat("arm_wood")')
for k,x in enumerate((-1.02,-.52,.52,1.02)): W(f'arm_rod_{k} = cyl(0.0080,{ya[1]-ya[0]+.15:.4f},segs=10,axis="y",at=({xa+x},{(ya[0]+ya[1])/2:.4f},{ZA})) | mat("zinc", metallic=1)')
A=[(xa+x,ya[0]-.0500,ZA) for x in(-1.02,-.52,0,.52,1.02)]; inst('arm_nuts_f','_nut',A,[(90,0,13*k) for k in range(5)]); inst('arm_nuts_b','_nut',[(x,ya[1]+.0500,z) for x,_,z in A],[(-90,0,13*k) for k in range(5)])
uni('arm_wash',[bx((.056,.005,.056),(x,y,z),.001) for x,_,z in A for y in(ya[0]-.0470,ya[1]+.0470)],'zinc',1); 
for k,(y,s) in enumerate(((ya[0]-.050,-1),(ya[1]+.050,1))):
    pz=7.640
    for m,sx in enumerate((-1,1)): W(f'brace_{k}{m} = sweep(rect2d(0.0055,0.034), {L3([(xa+sx*.640,y,ZA-.010),(xa+sx*.600,y,ZA-.050),(xa+sx*.300,(y+at(0 if s<0 else 180,pz,.006)[1])/2,(ZA+pz)/2-.02),(BX(pz)+sx*.020,at(0 if s<0 else 180,pz,.006)[1],pz)])}, up=(0,1,0)) | mat("galv", metallic=1)')
    inst(f'brace_nut_{k}','_nut',[(BX(pz),at(0 if s<0 else 180,pz,.012)[1],pz)]+[(xa+sx*.632,y+s*.004,ZA-.012) for sx in(-1,1)],[((90 if s<0 else -90),0,20*j) for j in range(3)])
# ---- pin insulators: brown porcelain with skirts, on steel pins
def insul(n,x,y,z,mat='porc'):
    W(f'{n}_pin = revolve([(0,-0.150),(0.0095,-0.150),(0.0095,-0.012),(0.0230,-0.010),(0.0230,0),(0.0130,0.004),(0.0115,0.110),(0,0.112)],segs=14) | move({x:.4f},{y:.4f},{z:.4f}) | mat("zinc", metallic=1)')
    W(f'{n}_body = revolve([(0.0160,0.080),(0.0250,0.045),(0.0330,0.043),(0.0350,0.047),(0.0360,0.078),(0.0540,0.052),(0.0600,0.052),(0.0620,0.057),(0.0520,0.090),(0.0440,0.104),(0.0720,0.092),(0.0790,0.092),(0.0810,0.098),(0.0700,0.120),(0.0440,0.136),(0.0350,0.146),(0.0330,0.156),(0.0360,0.166),(0.0420,0.172),(0.0410,0.186),(0.0330,0.196),(0.0180,0.202),(0,0.203)],segs=28) | move({x:.4f},{y:.4f},{z:.4f}) | mat("{mat}")')
PX=(-1.120,-.420,.760); zi=ZA+.0590; CZ=zi+.156
for k,x in enumerate(PX):
    for j,y in enumerate(ya): insul(f'ins_{k}{j}',xa+x,y,zi+(-.3+.6*j)*math.sin(math.radians(1))*x*-1)
    # conductor over both insulators, tied into the side groove
    Y=1.500; X=xa+x+.0405; sag=lambda y:-.030*(max(0,abs(y)-.25))**1.6
    W(f'wire_{k} = sweep(circle2d(0.0085,segs=10), {L3([(X+.0*y,y,CZ+sag(y)) for y in [-Y+2*Y*i/14 for i in range(15)]])}, up=(0,0,1)) | mat("conductor", metallic=1)')
    for j,y in enumerate(ya):
        h=[(X+.0125*math.cos(a*1.0),y+(-.165+.330*a/(2*pi*12)),CZ+sag(y)+.0125*math.sin(a)) for a in [2*pi*12*i/60 for i in range(61)] if abs(-.165+.330*a/(2*pi*12))>.040]
        for q,part in enumerate(([p for p in h if p[1]<y],[p for p in h if p[1]>y])): tube(f'tie_{k}{j}{q}',part,.0030,'tiewire',5,1)
        W(f'tie_loop_{k}{j} = torus(0.0365,0.0034,segs=24,rings=6) | move({xa+x},{y:.4f},{CZ-.0005}) | mat("tiewire", metallic=1)')
# neutral on a side bracket
zn=7.250; p=at(90,zn); W(f'neut_brk = box(0.150,0.046,0.0070) | bevel(all,0.001) | move({p[0]+.060:.4f},{p[1]:.4f},{zn+.045}) | add(box(0.0070,0.046,0.110,at=({p[0]+.004:.4f},{p[1]:.4f},{zn}))) | mat("galv", metallic=1)'); inst('neut_nuts','_nut',[(p[0]+.008,p[1],zn-.030)],[(0,90,0)],[(.8,.8,.8)])
insul('neut_ins',p[0]+.105,p[1],zn+.049,'porc_grey'); W(f'wire_neutral = sweep(circle2d(0.0075,segs=10), {L3([(p[0]+.105+.0395,y,zn+.205-.03*max(0,abs(y)-.25)**1.6) for y in [-1.5+3*i/12 for i in range(13)]])}, up=(0,0,1)) | mat("conductor", metallic=1)',f'neut_tie = torus(0.0365,0.0034,segs=24,rings=6) | move({p[0]+.105:.4f},{p[1]:.4f},{zn+.2045}) | mat("tiewire", metallic=1)')
# ---- fused cutouts hung on the front arm: porcelain body, brackets, fuse tube, one dropped open
for k,(x,opn) in enumerate(((-.800,0),(.330,1))):
    X=xa+x; Yc=ya[0]-.140; z=ZA-.080; T_=f' | rot(-14,0,0) | move({X},{Yc},{z})'
    uni(f'cutout_brk_{k}',[f'(box(0.046,0.110,0.0070) | bevel(all,0.001) | move({X},{ya[0]-.080},{ZA+.0020}))',f'(box(0.046,0.0070,0.090) | bevel(all,0.001) | move({X},{ya[0]-.050},{ZA-.028}))',f'(box(0.036,0.0070,0.120) | bevel(all,0.001) | move({X},{Yc+.010},{ZA-.055}))'],'galv',1)
    W(f'cutout_ins_{k} = revolve([(0,-0.170),(0.0200,-0.170),(0.0220,-0.140)'+''.join(f',(0.0230,{-.135+.036*i:.4f}),(0.0430,{-.128+.036*i:.4f}),(0.0440,{-.123+.036*i:.4f}),(0.0230,{-.113+.036*i:.4f})' for i in range(8))+f',(0.0200,0.170),(0,0.170)],segs=20){T_} | mat("porc_grey")')
    uni(f'cutout_ends_{k}',['(box(0.034,0.120,0.012) | bevel(all,0.002) | move(0,-0.045,0.168))','(box(0.034,0.120,0.012) | bevel(all,0.002) | move(0,-0.045,-0.168))','(box(0.040,0.020,0.050) | bevel(all,0.003) | move(0,-0.098,0.150))','(box(0.046,0.022,0.040) | bevel(all,0.003) | move(0,-0.098,-0.158))','(torus(0.0170,0.0035,segs=16,rings=6) | rot(0,90,0) | move(0,-0.118,0.172))'],'brass',1,T_)
    F_=f' | rot({0 if not opn else 128},0,0) | move(0,-0.100,-0.150){T_}'; W(f'cutout_tube_{k} = cyl(0.0125,0.290,segs=16,z0=0.006){F_} | mat("fuse_tube")',f'cutout_caps_{k} = union([cyl(0.0155,0.034,segs=16,z0=0), cyl(0.0155,0.034,segs=16,z0=0.268), torus(0.0150,0.0034,segs=16,rings=6) | rot(0,90,0) | move(0,-0.026,0.285)]){F_} | mat("brass", metallic=1)')
# ---- transformer can on the left side of the pole, facing the front quarter
ta=-62; zt=6.150; rt=.225; bp=at(ta,zt+.4,0); ux_,uy_=math.sin(math.radians(ta)),-math.cos(math.radians(ta)); tx,ty=bp[0]+ux_*(rt+.115),bp[1]+uy_*(rt+.115); M=f' | move({tx:.4f},{ty:.4f},{zt})'
W(f'tx_can = revolve([(0,0.030),(0.190,0.030),(0.205,0.026),(0.207,0),(0.218,0),(0.2200,0.020),({rt},0.040),({rt},0.160),({rt+.006},0.166),({rt+.006},0.186),({rt},0.192),({rt},0.560),({rt+.006},0.566),({rt+.006},0.586),({rt},0.592),({rt},0.742),({rt+.010},0.748),({rt+.010},0.762),(0,0.762)],segs=56){M} | mat("tx_paint")')
W(f'tx_lid = revolve([(0,0.832),(0.060,0.830),(0.150,0.815),(0.222,0.788),({rt+.014},0.778),({rt+.016},0.764),({rt+.010},0.760),(0,0.760)],segs=56){M} | mat("tx_paint")',f'tx_band = pipe({rt+.0195},{rt+.0135},0.026,segs=56,at=(0,0,0.766)) | add(box(0.050,0.030,0.026,at=(0,{-rt-.030},0.766))) | rot(0,0,{ta+118}){M} | mat("galv", metallic=1)')
for k in range(9):
    a=ta-104+k*26; W(f'tx_fin_{k} = extrude2d([(0,0.0),(0.070,0.030),(0.076,0.050),(0.076,0.400),(0.070,0.420),(0,0.450)],-0.0085,0.0085) | bevel(sharp,0.003) | rot(90,0,-90) | rot(0,0,0) | move(0,{-rt+.004},0.118) | rot(0,0,{a}){M} | mat("tx_paint")')
for j,z in enumerate((.090,.690)):
    d_=rt+.115-.002; W(f'tx_hang_{j} = union([box(0.130,0.012,0.090) | bevel(all,0.002) | move(0,{rt+.004},{z}), box(0.012,0.110,0.080) | bevel(all,0.002) | move(-0.045,{rt+.052},{z}), box(0.012,0.110,0.080) | bevel(all,0.002) | move(0.045,{rt+.052},{z}), box(0.150,0.010,0.150) | bevel(all,0.002) | move(0,{rt+.108},{z})]) | rot(0,0,{ta}){M} | mat("galv", metallic=1)')
    inst(f'tx_nuts_{j}','_nut',[(tx-ux_*(rt+.102)+c*.058*math.cos(math.radians(ta)),ty-uy_*(rt+.102)+c*.058*math.sin(math.radians(ta)),zt+z+e) for c in(-1,1) for e in(-.055,.055)],[(90,0,ta)]*4,[(.8,.8,.8)]*4)
def bush(n,x,y,z,h,sheds,r,rx=0,ry=0,mat='porc_grey'):
    s=h/sheds; W(f'{n} = revolve([(0,-0.010),({r*1.15},-0.010),({r*1.15},0.004),({r*.62},0.008)'+''.join(f',({r*.60},{.010+s*i:.4f}),({r},{.010+s*i+s*.25:.4f}),({r*1.02},{.010+s*i+s*.40:.4f}),({r*.60},{.010+s*i+s*.72:.4f})' for i in range(sheds))+f',({r*.50},{h+.012:.4f}),(0,{h+.014:.4f})],segs=22) | rot({rx},{ry},0) | move({x:.4f},{y:.4f},{z:.4f}) | mat("{mat}")')
    c=[0,0,h+.014]; a,b=math.radians(rx),math.radians(ry); y1,z1=-c[2]*math.sin(a),c[2]*math.cos(a); return (x+z1*math.sin(b),y+y1,z+z1*math.cos(b))
hv=bush('tx_hv',tx-.050,ty-.060,zt+.815,.260,6,.052,8,-8); W(f'tx_hvcap = union([cyl(0.0190,0.026,segs=16,at=({hv[0]:.4f},{hv[1]:.4f},{hv[2]:.4f})), cyl(0.0080,0.050,segs=10,at=({hv[0]:.4f},{hv[1]:.4f},{hv[2]+.020:.4f}))]) | mat("brass", metallic=1)')
ar=bush('tx_arrester',tx+.110,ty-.050,zt+.810,.190,5,.036,4,10,'polymer'); LV=[]
for k in range(3): 
    a=math.radians(ta-34+34*k); qx,qy=tx+math.sin(a)*(rt+.004),ty-math.cos(a)*(rt+.004); W(f'tx_lv_{k} = revolve([(0,0),(0.026,0),(0.026,0.008),(0.018,0.012),(0.018,0.022),(0.025,0.026),(0.018,0.034),(0.024,0.038),(0.015,0.048),(0,0.048)],segs=18) | rot(90,0,{math.degrees(a):.2f}) | move({qx:.4f},{qy:.4f},{zt+.665}) | mat("porc_grey")',f'tx_lvlug_{k} = box(0.022,0.050,0.034) | bevel(all,0.003) | rot(0,0,{math.degrees(a):.2f}) | move({qx+math.sin(a)*.066:.4f},{qy-math.cos(a)*.066:.4f},{zt+.665}) | mat("brass", metallic=1)'); LV.append((qx+math.sin(a)*.082,qy-math.cos(a)*.082,zt+.665))
W(f'tx_lugs = union([(torus(0.024,0.0065,segs=16,rings=6) | rot(0,90,0) | rot(0,0,{ta}+s*90) | move({tx:.4f}+sin(({ta}+s*90)*pi/180)*{rt+.012},{ty:.4f}-cos(({ta}+s*90)*pi/180)*{rt+.012},{zt+.725})) for s in [-1,1]]) | mat("tx_paint")',f'tx_valve = union([cyl(0.0150,0.034,segs=6,axis="y",at=(0,{-rt-.012},0.060)) | bevel(all,0.001), cyl(0.0095,0.030,segs=12,at=(0,{-rt-.020},0.045))]) | rot(0,0,{ta+8}){M} | mat("brass", metallic=1)')
pl=f' | rot(0,0,{ta+52}){M}'; W(f'tx_plate = box(0.110,0.0016,0.080) | move(0,{-rt-.0035},0.350){pl} | mat("txplate")')
# leads: phase 1 to cutout, cutout to HV bushing, arrester ground, LV to rack
def lead(n,P,r=.0070,mat='lead',k=5): tube(n,cat(P,k),r,mat,8)
X0=xa-.800; Yc=ya[0]-.140; ct=(X0,Yc-.09,ZA+.108-.0); cb=(X0,Yc-.02,ZA-.262)
lead('wire_tap_0',[(xa+PX[0]+.0405,-.420,CZ-.004),(xa-1.02,-.44,CZ-.05),(X0-.10,-.42,ZA+.14),(X0,Yc-.105,ZA+.110)])
lead('wire_drop_0',[(X0,Yc-.030,ZA-.250),(X0+.02,Yc-.05,ZA-.420),(X0+.12,Yc-.06,7.60),(hv[0]-.10,hv[1]-.05,7.45),(hv[0]-.02,hv[1]-.01,hv[2]+.10),(hv[0],hv[1],hv[2]+.040)])
X1=xa+.330; lead('wire_tap_1',[(xa+PX[2]+.0405-.081,.420,CZ-.004),(xa+.56,.20,CZ-.03),(xa+.42,-.16,ZA+.16),(X1,Yc-.105,ZA+.110)]); lead('wire_drop_1',[(X1,Yc-.030,ZA-.250),(X1-.01,Yc-.05,ZA-.44),(X1-.16,Yc+.02,7.62),(ar[0]+.05,ar[1]-.06,7.42),(ar[0],ar[1],ar[2]+.010)])
# service rack: three spools on the front, triplex cable leaves to the front
zr=5.350; p=at(8,zr); 
uni('rack',[f'(box(0.044,0.0060,0.560) | bevel(all,0.001) | move(0,0,0))']+[f'(box(0.044,0.070,0.0060) | bevel(all,0.001) | move(0,-0.036,{z}))' for z in(-.240,-.160,-.040,.040,.160,.240)],'galv',1,f' | rot(0,0,8) | move({p[0]:.4f},{p[1]-.003:.4f},{zr})'); A=[]
for k,z in enumerate((-.200,0,.200)):
    c=(p[0]+.052*math.sin(math.radians(8)),p[1]-.054,zr+z); W(f'spool_{k} = revolve([(0.0090,-0.036),(0.0300,-0.036),(0.0330,-0.030),(0.0320,-0.018),(0.0220,-0.007),(0.0220,0.007),(0.0320,0.018),(0.0330,0.030),(0.0300,0.036),(0.0090,0.036)],segs=20) | move({c[0]:.4f},{c[1]:.4f},{c[2]:.4f}) | mat("porc")',f'spool_pin_{k} = cyl(0.0070,0.110,segs=10,at=({c[0]:.4f},{c[1]:.4f},{c[2]:.4f})) | add(cyl(0.0120,0.008,segs=6,at=({c[0]:.4f},{c[1]:.4f},{c[2]+.052:.4f}))) | mat("zinc", metallic=1)'); A.append(c)
    lead(f'wire_lv_{k}',[LV[k],(LV[k][0]+.04*(k-.5),LV[k][1]-.09,LV[k][2]-.05),(p[0]-.17+.05*k,p[1]-.23-.03*k,6.30-.05*k),(p[0]-.10+.03*k,p[1]-.20,5.86+z*.6),(c[0]-.030,c[1]-.06,c[2]+.05),(c[0]-.026,c[1]-.008,c[2]),(c[0],c[1]+.0290,c[2]-.002),(c[0]+.029,c[1],c[2]-.004),(c[0]+.022,c[1]-.10,c[2]-.010),(c[0]+.050,c[1]-.42,c[2]-.020-.004*k),(c[0]+.090,c[1]-.95,c[2]-.075)],.0078,'cable_black',4)
inst('rack_nuts','_nut',[(p[0]-.0,p[1]-.006,zr+d) for d in(-.100,.100)],[(90,0,8),(90,0,30)],[(.8,.8,.8)]*2)
# ---- telecom: messenger strand through a bolt clamp, fat cable, splice case, coil of spare cable
zc=4.700; p=at(90,zc); x0=p[0]+.075; uni('tel_clamp',[bx((.012,.100,.060),(p[0]+.014,p[1],zc),.002),bx((.070,.030,.014),(p[0]+.045,p[1],zc),.002),bx((.018,.120,.046),(x0,p[1],zc+.004),.004)],'galv',1); inst('tel_nuts','_nut',[(x0+.010,p[1]+d,zc+.004) for d in(-.040,0,.040)],[(0,90,k*20) for k in range(3)],[(.7,.7,.7)]*3)
for n,z,r,m,dy in(('strand',zc+.008,.0050,'conductor',0),('trunk',zc-.040,.0165,'cable_black',0)): W(f'tel_{n} = sweep(circle2d({r},segs=10), {L3([(x0+(0 if n=="strand" else .004*math.sin(y*9)),y,z-(.012*abs(math.sin(y*6)) if n=="trunk" else 0)) for y in [-1.5+3*i/16 for i in range(17)]])}, up=(0,0,1)) | mat("{m}")')
W(f'tel_lash = union([torus(0.0265,0.0016,segs=10,rings=4) | scale(1,1,1.15) | rot(90,0,0) | move({x0},y,{zc-.020}) for y in [{",".join("%.3f"%(-1.4+.14*i) for i in range(21) if abs(-1.4+.14*i)>.10)}]]) | mat("zinc", metallic=1)')
yc=-.62; W(f'splice_case = revolve([(0,-0.270),(0.030,-0.270),(0.034,-0.225),(0.062,-0.205),(0.064,-0.200)'+''.join(f',(0.064,{-.175+.045*i:.3f}),(0.069,{-.170+.045*i:.3f}),(0.069,{-.158+.045*i:.3f}),(0.064,{-.153+.045*i:.3f})' for i in range(8))+f',(0.064,0.200),(0.062,0.205),(0.034,0.225),(0.030,0.270),(0,0.270)],segs=28) | rot(90,0,0) | move({x0+.004},{yc},{zc-.095}) | mat("splice_poly")',f'splice_seam = box(0.150,0.400,0.012) | bevel(all,0.002) | move({x0+.004},{yc},{zc-.095}) | mat("splice_poly")',f'splice_strap = union([box(0.012,0.024,0.130) | move({x0+.004},{yc}+d,{zc-.040}) for d in [-0.16,0.16]]) | mat("zinc", metallic=1)')
inst('splice_bolts','_bs',[(x0+.004+s*.0730,yc+d,zc-.088) for s in(-1,1) for d in(-.16,-.08,0,.08,.16)],[(0,0,9*k) for k in range(10)],[(.75,.75,.75)]*10)
q=[]; 
for i in range(0,41): a=math.radians(18*i); q.append((x0+.020+.012*math.sin(i*1.1),.62+.150*math.cos(a),zc-.215+.165*math.sin(a)+.004*math.sin(i)))
tube('tel_coil',q,.0085,'cable_black',8); uni('tel_ties',[f'(torus(0.0270,0.0030,segs=12,rings=5) | rot({ax},0,0) | move({x0+.020},{.62+y},{zc-.215+z}))' for ax,y,z in((90,0,.165),(0,.150,0),(0,-.150,0))],'tiewire')
# ---- riser: conduit with weather head, straps, meter box at eye level
ra=62; zz_=[.300,1.080]; PP=lambda z,off=.034:at(ra,z,off)
tube('riser_lo',[PP(.10),PP(.30),PP(.60),PP(.90),PP(1.200)],.0255,'conduit',16,1); tube('riser_hi',[PP(1.66),PP(2.1),PP(2.7),PP(3.3),PP(3.9),PP(4.36)],.0255,'conduit',16,1)
c=PP(4.36); W(f'riser_head = revolve([(0,0.105),(0.030,0.100),(0.048,0.080),(0.054,0.040),(0.050,0.010),(0.036,0),(0.030,-0.030),(0,-0.030)],segs=24) | rot(24,0,{ra}) | move({c[0]:.4f},{c[1]:.4f},{c[2]:.4f}) | mat("head_alu", metallic=1)')
for k in range(3): lead(f'riser_wire_{k}',[(c[0]+.03*ux_*-1,c[1]-.030,c[2]+.030+.01*k),(c[0]+.075,c[1]-.060-.015*k,c[2]+.012),(c[0]+.090+.02*k,c[1]-.10,c[2]-.060),(c[0]+.03,c[1]-.18,c[2]+.12),(A[k][0]+.06-.02*k,A[k][1]-.10,A[k][2]-.24),(A[k][0]+.030,A[k][1]-.15,A[k][2]-.016)],.0070,'cable_black',4)
for k,z in enumerate((.45,.95,1.95,2.55,3.15,3.75,4.20)):
    q=PP(z,.030); W(f'riser_strap_{k} = union([pipe(0.0290,0.0250,0.024,segs=20) | cut(box(0.08,0.04,0.05,at=(0,0.026,0))), box(0.100,0.0040,0.024) | cut(box(0.052,0.02,0.05)) | move(0,0.0245,0)]) | rot(0,0,{ra}) | move({q[0]:.4f},{q[1]:.4f},{z}) | mat("galv", metallic=1)')
    r_=math.radians(ra); inst(f'riser_scr_{k}','_nails',[(q[0]+s*.040*math.cos(r_)-(.0245)*math.sin(r_)*1,q[1]+s*.040*math.sin(r_)+.0245*math.cos(r_),z) for s in(-1,1)],[(90,0,ra)]*2)
m=PP(1.43,.075); B_=f' | rot(0,0,{ra}) | move({m[0]:.4f},{m[1]:.4f},1.430)'
W(f'meter_box = box(0.230,0.120,0.420) | bevel(all,0.009,segs=2){B_} | mat("tx_paint")',f'meter_ring = pipe(0.0930,0.0800,0.026,segs=40,axis="y") | move(0,-0.070,0.070){B_} | mat("galv", metallic=1)',f'meter_base = cyl(0.0810,0.020,segs=40,axis="y",at=(0,-0.066,0.070)){B_} | mat("poly_black")',f'meter_face = cyl(0.0700,0.0600,segs=40,axis="y",at=(0,-0.090,0.070)) | bevel(outer_rim,0.012,segs=3){B_} | mat("meter_face")')
W(f'meter_door = box(0.200,0.006,0.130) | bevel(all,0.0015) | move(0,-0.0625,-0.115){B_} | mat("tx_paint")',f'meter_hubs = union([cyl(0.0340,0.030,segs=20,at=(0,0.020,s*0.222)) for s in [-1,1]]){B_} | mat("zinc", metallic=1)',f'meter_seal = box(0.012,0.006,0.020) | move(0.090,-0.088,0.030){B_} | mat("seal")')
# ---- ground wire under a wood moulding, staples, rod
ga=205; tube('ground_wire_up',[at(ga,z,.0035) for z in(2.62,3.0,3.6,4.2,4.8,5.4,6.0,6.6,7.15)],.0035,'copper',7,1)
for i in range(3): z0,z1=.16+.82*i,.16+.82*(i+1)-.006; W(f'mould_{i} = sweep(rect2d(0.040,0.018), {L3([at(ga,z0,.006),at(ga,(z0+z1)/2,.006),at(ga,z1,.006)])}, up=({math.cos(math.radians(ga)):.4f},{math.sin(math.radians(ga)):.4f},0)) | mat("mould_wood")')
uni('mould_straps',[f'(box(0.056,0.0020,0.014) | rot(0,0,{ga}) | move({at(ga,z,.0168)[0]:.4f},{at(ga,z,.0168)[1]:.4f},{z}))' for z in(.35,.75,1.25,1.7,2.1,2.5)],'galv',1)
uni('staples',[f'(box(0.014,0.0060,0.0030) | rot(0,0,{ga}) | move({at(ga,z,.006)[0]:.4f},{at(ga,z,.006)[1]:.4f},{z}))' for z in [2.75+.36*i for i in range(12)]],'zinc',1)
g=at(ga,.2,.15); W(f'rod = cyl(0.0080,0.200,segs=12,z0=0.060) | move({g[0]:.4f},{g[1]:.4f},0) | mat("copper", metallic=1)',f'rod_clamp = box(0.030,0.026,0.020) | bevel(all,0.003) | move({g[0]:.4f},{g[1]:.4f},0.225) | mat("brass", metallic=1)'); tube('rod_wire',cat([at(ga,.150,.012),at(ga,.165,.05),at(ga,.200,.10),(g[0],g[1],.228)],4),.0035,'copper',7,1)
# ---- climbing steps, alternating, from 2.6 m
for k in range(12):
    z=2.60+.42*k; az=128 if k%2 else -128
    if 4.45<z<4.95 and az>0: continue
    a=math.radians(az); d=(math.sin(a),-math.cos(a)); q=at(az,z,-.01); L=[(q[0]+d[0]*s,q[1]+d[1]*s,z+h) for s,h in((0,0),(.06,0),(.130,0),(.138,.004),(.142,.012),(.142,.036))]; tube(f'step_{k}',L,.0078,'galv',10,1)
# ---- guy wire: eye bolt, strain insulator, yellow guard, anchor with its own soil patch
gz=7.850; ga_=90; a0=at(ga_,gz,.02); an=(2.750,.10,.150); V=[an[c]-a0[c] for c in range(3)]; f=lambda t:tuple(a0[c]+V[c]*t for c in range(3)); Lg=math.sqrt(sum(v*v for v in V)); pit=math.degrees(math.atan2(-V[2],V[0]))
W(f'guy_eye = torus(0.0230,0.0080,segs=18,rings=7) | rot(90,0,0) | move({a0[0]+.030:.4f},{a0[1]:.4f},{gz}) | add(box(0.060,0.060,0.008) | rot(0,90,0) | move({a0[0]-.016:.4f},{a0[1]:.4f},{gz})) | mat("galv", metallic=1)')
segs=[(.012,.30),(.345,.74)]
for k,(s,e) in enumerate(segs): tube(f'guy_wire_{k}',[f(s+(e-s)*i/6) for i in range(7)],.0062,'conductor',8,1)
c=f(.3225); W(f'guy_strain = revolve([(0,-0.075),(0.020,-0.072),(0.028,-0.050),(0.031,-0.020),(0.026,-0.012),(0.026,0.012),(0.031,0.020),(0.028,0.050),(0.020,0.072),(0,0.075)],segs=20) | scale(1.15,1,1.15) | rot(0,{90+pit:.3f},0) | move({c[0]:.4f},{c[1]:.4f},{c[2]:.4f}) | mat("porc")')
for k,(s,e) in enumerate(((.012,.060),(.262,.318),(.330,.385),(.700,.742))): 
    P=[]; 
    for i in range(41): t=s+(e-s)*i/40; o=f(t); a=i*.95; nx,nz=math.sin(math.radians(pit)),math.cos(math.radians(pit)); P.append((o[0]+.0085*math.cos(a)*nx,o[1]+.0085*math.sin(a),o[2]+.0085*math.cos(a)*nz))
    tube(f'guy_grip_{k}',P,.0042,'zinc',6,1)
W(f'guy_guard = pipe(0.0290,0.0240,2.000,segs=20) | cut(box(0.05,0.012,2.1,at=(0.028,0,0))) | rot(0,{90+pit:.3f},0) | move({f(.858)[0]:.4f},{f(.858)[1]:.4f},{f(.858)[2]:.4f}) | mat("guard_yellow")')
e=f(.985); tube('guy_rod',[f(.970),f(.99),f(1.008)],.0120,'galv',12,1); W(f'guy_thimble = torus(0.0260,0.0075,segs=18,rings=7) | rot(90,0,0) | move({f(.966)[0]:.4f},{f(.966)[1]:.4f},{f(.966)[2]:.4f}) | mat("galv", metallic=1)')
S=[]
for z,q in((0,.250),(.040,.275),(.080,.262),(.112,.205),(.140,.110),(.150,.055)): S.append((z,[(an[0]+q*(1+.14*(fb(i*.4,0,0,9)-.5)*2)*math.cos(2*pi*i/36),an[1]+q*(1+.14*(fb(i*.4,0,0,9)-.5)*2)*math.sin(2*pi*i/36)) for i in range(36)]))
loops('soil_guy',S,'soil'); grass('grass_guy',[(an[0]+.13*math.cos(t),an[1]+.13*math.sin(t),.118,7,.03) for t in(.3,1.5,2.9,4.2,5.4)],h=(.07,.22),seed=5,wd=.0055)
# ---- number tags, warning plate, loose nails
for k,(az,z,w,h,m) in enumerate(((0,1.980,.085,.230,'tag_num'),(-24,1.640,.150,.210,'tag_warn'),(2,2.300,.070,.070,'tag_disc'))): W(f'tag_{k} = box({w},{h},0.0022) | bevel(vertical,0.004){on(az,z,.0035)} | mat("{m}", metallic=1)'); inst(f'tag_nail_{k}','_nails',[at(az,z+d,.0042) for d in(-h*.42,h*.42)],[out(az)]*2)
A=[];Ro=[]
for i in range(34): az,z=rg.uniform(-120,120),rg.uniform(1.0,2.1); A.append(at(az,z,rg.uniform(-.001,.004))); Ro.append((90+rg.uniform(-25,25),0,az+rg.uniform(-20,20)))
W('_nl = cyl(0.0016,0.012,segs=5,z0=-0.004) | add(cyl(0.0036,0.0012,segs=7,z0=0.008)) | mat("bolt", metallic=1)'); inst('nails','_nl',A,Ro)
flush('power_pole')
