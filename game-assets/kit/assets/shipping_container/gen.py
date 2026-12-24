import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from gen3 import *
W('# Shipping container, 20 ft standard box. Doors face -Y, right door (own mesh, hinge x=+1.150 y=-3.010) stands open. Metres, Z up.')
rg=random.Random(12); HX=1.219; HY=3.029; H=2.591; CX,CY,CZ=.162,.178,.118
boltdef('_nut',.0125,'zinc',stud=True); boltdef('_bs',.0090,'zinc'); screwdef('_riv',.0065,'zinc',False)
def D(L):
    "dents: (a, b, depth, ra, rb)"
    def f(a,b):
        s=0
        for A,B,d,ra,rb in L: q=math.sqrt(((a-A)/ra)**2+((b-B)/rb)**2); s+=d*max(0,1-q)**1.3*(1+.25*math.sin(a*30+b*20))
        return s
    return f
# ---- corner castings, hollow, with their slots
for sx in(-1,1):
    for sy in(-1,1):
        for z0,n in((0,'b'),(H-CZ,'t')):
            k=f'{"l" if sx<0 else "r"}{"f" if sy<0 else "k"}{n}'; zc=z0+CZ/2
            W(f'casting_{k} = box({CX},{CY},{CZ}) | bevel(all,0.007,segs=2) | cut(box({CX-.024},{CY-.024},{CZ-.050})) | cut(extrude2d(slot2d(0.124,0.0635,segs=14),-0.2,0.2) | rot(0,0,90)) | cut(extrude2d(slot2d(0.079,0.051,segs=14),0,0.2) | rot(0,0,0) | rot(90,0,0) | rot(0,0,{0 if sy<0 else 180})) | cut(extrude2d(slot2d(0.079,0.051,segs=14),0,0.2) | rot(90,0,0) | rot(0,0,{90 if sx>0 else -90})) | move({sx*(HX-CX/2)},{sy*(HY-CY/2)},{zc}) | mat("casting", metallic=1)')
Zb,Zt=.0125,H-.006
# ---- posts: front (blind end) angled, door end thick J posts
for sx,n in((-1,'l'),(1,'r')):
    m=lambda P:[(p[0]*sx,p[1]) for p in P] if sx>0 else [(p[0]*sx,p[1]) for p in P][::-1]
    W(f'post_k{n} = extrude2d({P2(m([(1.070,3.022),(1.070,2.980),(1.130,2.972),(1.170,2.935),(1.176,2.868),(1.214,2.868),(1.214,3.010),(1.202,3.022)]))},{CZ-.002},{H-CZ+.002}) | mat("frame")')
    W(f'post_f{n} = extrude2d({P2(m([(1.158,-3.018),(1.202,-3.018),(1.214,-3.006),(1.214,-2.865),(1.176,-2.865),(1.176,-2.958),(1.158,-2.958)]))},{CZ-.002},{H-CZ+.002}) | mat("frame")')
    # side rails
    W(f'rail_top_{n} = box(0.060,{2*HY-2*CY+.004:.4f},0.060) | bevel(all,0.006,segs=2) | move({sx*(HX-.036)},0,{H-.052}) | mat("frame")')
    pr=[(0,0),(.046,0),(.046,.0055),(.0055,.0055),(.0055,.1500),(.034,.1500),(.034,.1560),(0,.1560)]; W(f'rail_bot_{n} = extrude2d({P2([(-y,x) for x,y in pr][::1])},{-HY+CY-.002},{HY-CY+.002}) | rot(90,0,0) | mat("frame")')
    # C rail: profile in (x,z): x inwards from the outer face
    O.pop(); Q=[(sx*(HX-.006-a),.024+b) for a,b in pr]; Q=Q if sx<0 else Q[::-1]
    fp=','.join(f'box(0.4,0.355,0.115,at=({sx*1.2},{y},0.0815))' for y in(-1.025,1.025)); W(f'rail_bot_{n} = extrude2d({P2(Q)},{-(HY-CY+.002)},{HY-CY+.002}) | rot(90,0,0) | cut([{fp}]) | mat("frame")')
    for i,y in enumerate((-1.025,1.025)): uni(f'fork_{n}{i}',[bx((.016,.375,.010),(sx*(HX-.010),y,.1420),.002),bx((.016,.010,.122),(sx*(HX-.010),y-.182,.083),.002),bx((.016,.010,.122),(sx*(HX-.010),y+.182,.083),.002),bx((.012,.360,.010),(sx*(HX-.010),y,.027),.002)],'frame')
for i,y in enumerate((-1.025,1.025)): W(f'fork_tube_{i} = box(2.40,0.364,0.122) | cut(box(2.60,0.352,0.110)) | move(0,{y},0.0830) | mat("under")')
W(f'cross_members = union([box(2.330,0.045,0.120,at=(0,y,0.085)) | cut(box(2.40,0.040,0.108,at=(0,y+0.006,0.085))) for y in [{",".join("%.3f"%y for y in(-2.70,-2.42,-2.14,-1.86,-1.58,-1.30,-.76,-.50,-.25,0,.25,.50,.76,1.30,1.58,1.86,2.14,2.42,2.70))}]]) | mat("under")')
# ---- corrugated sheets
def corr(L,p=.278,d=.036,a=.072,b=.068):
    "trapezoid wave points (s, depth) over length L; crests out = 0"
    n=round(L/p); p=L/n; o=[]
    for i in range(n): s=-L/2+i*p; o+=[(s+.0,0),(s+a/2,0),(s+a/2+b,d),(s+p-a/2-b,d),(s+p-a/2,0)] if i==0 else [(s+a/2,0),(s+a/2+b,d),(s+p-a/2-b,d),(s+p-a/2,0)]
    return o+[(L/2,0)]
ZL,ZH=.174,H-.076; zs=[ZL+(ZH-ZL)*i/9 for i in range(10)]
DR=D([(-1.55,.75,.075,.55,.42),(.65,1.45,.040,.35,.55),(2.05,.55,.055,.40,.30),(-.4,2.0,.030,.5,.25)]); DL=D([(1.2,.9,.070,.60,.40),(-1.9,1.5,.050,.40,.50),(-.2,.5,.040,.35,.25)])
for sx,n,f in((-1,'l',DL),(1,'r',DR)): 
    G=[[(sx*(HX-.0125-d-f(y,z)),y,z) for y,d in corr(5.742)] for z in zs]; sheet(f'side_{n}',G if sx>0 else [r[::-1] for r in G],'panel',.0030)
DB=D([(.45,1.2,.060,.42,.50),(-.7,1.9,.035,.3,.3)]); sheet('end_wall',[[(-x,3.006-d*1.2-DB(x,z),z) for x,d in corr(2.150,.250,.036,.080,.050)] for z in zs],'panel',.0030)
for n,x_ in(('l',-1),('r',1)): pass
box('end_rail_bot',(2.12,.060,.150),(0,2.985,.100),'frame',.005,2); box('end_rail_top',(2.12,.060,.070),(0,2.985,H-.047),'frame',.005,2)
for l in [q for q in O if q.startswith(('side_','end_wall ='))]: O.append('inwall_'+l)
# roof: shallow cross ribs, sagging, dents from other boxes; plates by the corner castings
RD=D([(.3,-.6,.040,.55,.60),(-.5,1.6,.030,.45,.50),(.6,2.3,.035,.3,.35)]); ys=[]
for y,d in corr(5.60,.209,.020,.091,.0135): ys.append((y,d))
sheet('roof',[[(x,y,H-.022-d*(1 if abs(x)<1.0 else 0)-.006*(1-(x/1.17)**2)-RD(x,y)) for y,d in ys] for x in(-1.165,-1.03,-.99,-.60,-.20,.20,.60,.99,1.03,1.165)],'roof',.0025); O.append(O[-1].replace('roof = ','inwall_roof = ',1))
for sx in(-1,1):
    for sy in(-1,1): box(f'roof_plate_{"l" if sx<0 else "r"}{"f" if sy<0 else "k"}',(.330,.230,.005),(sx*.900,sy*(HY-.135),H-.0085),'frame',.001)
W(f'roof_ends = union([box(2.12,0.150,0.004,at=(0,s*2.870,{H-.020})) for s in [-1,1]]) | mat("roof")')
# ---- door end frame: header, sill, cam keepers
box('header',(2.12,.075,.110),(0,-2.978,H-.062),'frame',.005,2); box('header_lip',(2.310,.012,.030),(0,-2.945,H-.128),'frame',.002); box('sill',(2.12,.100,.140),(0,-2.965,.093),'frame',.005,2); box('sill_lip',(2.300,.030,.012),(0,-2.945,.168),'frame',.002)
uni('sill_plates',[bx((.140,.060,.006),(x,-2.985,.166),.001) for x in(-.905,-.255,.255,.905)],'frame')
BX=(-.905,-.255,.255,.905)
for i,x in enumerate(BX):
    for j,(z,s) in enumerate(((.118,1),(H-.075,-1))):
        uni(f'keeper_{i}{j}',[bx((.128,.010,.066),(x,-3.0165+.003,z),.002),bx((.020,.030,.060),(x-.046,-3.030+.004,z),.004),bx((.020,.030,.060),(x+.046,-3.030+.004,z),.004),bx((.020,.030,.030),(x+.012*s,-3.030+.004,z-s*.012),.004)],'frame')
# ---- hinge lugs on the posts
ZHN=(.420,.980,1.560,2.160)
for sx,n in((-1,'l'),(1,'r')): uni(f'hinge_lugs_{n}',[f'(extrude2d([(-0.030,-0.010),(0.014,-0.020),(0.020,-0.012),(0.022,0),(0.014,0.018),(-0.030,0.020)],{z+d-.012:.4f},{z+d+.012:.4f}) | scale({sx},1,1) | move({sx*1.176},-3.020,0))' for z in ZHN for d in(-.052,.052)],'frame'); uni(f'hinge_pins_{n}',[f'(cyl(0.0085,0.150,segs=12) | add(cyl(0.0130,0.008,segs=12,at=(0,0,0.075))) | move({sx*1.182},-3.0215,{z}))' for z in ZHN],'zinc',1)
# ---- a door leaf modelled closed; left stays, right is swung about its hinge
def door(n,sx,post):
    x0,x1=.010*1,1.148; W_=x1-x0; xc=sx*(x0+x1)/2; z0,z1=.182,H-.142; Y=-2.990; k=lambda s:f'{n}_{s}'
    P=lambda s:s+post
    def add_(i0):
        for i in range(i0,len(O)):
            if not O[i].startswith('_'): j=O[i].rindex(' | mat('); O[i]=O[i][:j]+post+O[i][j:]
    i0=len(O)
    # frame of the leaf and pressed panel with 3 wide horizontal swages... a vertical trapezoid pair on each side
    W(f'{k("frame")} = union([{bx((.062,.050,z1-z0),(sx*(x0+.031),Y,(z0+z1)/2),.004)},{bx((.062,.050,z1-z0),(sx*(x1-.031),Y,(z0+z1)/2),.004)},{bx((W_-.10,.050,.100),(xc,Y,z0+.050),.004)},{bx((W_-.10,.050,.100),(xc,Y,z1-.050),.004)}]) | mat("frame")')
    dd=D([(.25,1.0,.030,.22,.30),(-.2,.55,.045,.25,.25)] if sx>0 else [(-.15,.8,.040,.30,.25)]); zz=[z0+.095+(z1-z0-.19)*t for t in(0,.105,.135,.20,.23,.32,.42,.45,.52,.55,.65,.74,.77,.84,.87,.94,1)]; sw=[0,0,1,1,0,0,0,1,1,0,0,0,1,1,0,0,0]
    G=[[(xc+u,Y-.012+.026*s_+dd(u*sx,z)*.7,z) for u in [(-W_/2+.055)+(W_-.11)*i/7 for i in range(8)]] for z,s_ in zip(zz,sw)]; sheet(k('panel'),G,'panel',.0028)
    # gasket: double lip rubber all round
    g=lambda s,at:bx(s,at,.003); uni(k('gasket'),[g((.022,.034,z1-z0+.05),(sx*(x0-.002),Y+.006,(z0+z1)/2)),g((.022,.034,z1-z0+.05),(sx*(x1+.006),Y+.006,(z0+z1)/2)),g((W_+.02,.034,.026),(xc,Y+.006,z0-.010)),g((W_+.02,.034,.026),(xc,Y+.006,z1+.010))],'rubber')
    uni(k('gasket_strip'),[bx((.028,.004,z1-z0-.02),(sx*(x0+.022),Y-.0265,(z0+z1)/2),.001),bx((.028,.004,z1-z0-.02),(sx*(x1-.022),Y-.0265,(z0+z1)/2),.001),bx((W_-.06,.004,.028),(xc,Y-.0265,z0+.022),.001),bx((W_-.06,.004,.028),(xc,Y-.0265,z1-.022),.001)],'zinc',1)
    A=[(sx*(x0+.022),Y-.0282,z0+.09+.235*i) for i in range(10)]+[(sx*(x1-.022),Y-.0282,z0+.09+.235*i) for i in range(10)]+[(sx*(x0+.14+.17*i),Y-.0282,z) for i in range(6) for z in(z0+.022,z1-.022)]
    r=post
    W(f'{k("rivets")} = union(['+','.join(f'(cyl(0.0060,0.0035,segs=8) | rot(90,0,0) | move({a:.4f},{b:.4f},{c_:.4f}))' for a,b,c_ in A)+']) | mat("zinc", metallic=1)')
    uni(k('hinges'),[f'(extrude2d([(0.034,-0.0365),(0.052,-0.0365),(0.060,-0.028),(0.052,-0.0135),(-0.110,0.002),(-0.110,-0.007),(-0.05,-0.010)],{z-.036:.4f},{z+.036:.4f}) | scale({sx},1,1) | move({sx*1.134},-3.0060,0))' for z in ZHN],'frame'); uni(k('hinge_welds'),[bx((.075,.009,.006),(sx*1.060,-3.0135,z+d),.002) for z in ZHN for d in(-.037,.037)],'frame')
    for i,xb in enumerate((.255,.905)):
        x=sx*xb; yb=-3.0600; W(f'{k("bar%d"%i)} = cyl(0.0170,{H-.31:.4f},segs=16) | move({x},{yb},{H/2-.002:.4f}) | mat("bar", metallic=1)')
        uni(k(f'cams{i}'),[f'(extrude2d([(-0.050,-0.010),(-0.030,-0.019),(0.030,-0.019),(0.050,-0.010),(0.044,0.022),(0.026,0.034),(0.020,0.016),(-0.020,0.016),(-0.026,0.034),(-0.044,0.022)],-0.026,0.026) | bevel(all,0.003) | move({x},{yb},{z}))' for z in(.160,H-.122)],'bar',1)
        uni(k(f'collars{i}'),[f'cyl(0.0245,0.022,segs=16,at=({x},{yb},{z}))' for z in(.62,.76,1.30,1.44,1.98,2.12)],'bar',1)
        uni(k(f'guides{i}'),[bx((.110,.006,.100),(x,-3.0205,z),.0015) for z in(.69,1.37,2.05)]+[bx((.056,.050,.012),(x,-3.0450,z+d),.003) for z in(.69,1.37,2.05) for d in(-.040,.040)]+[f'(pipe(0.0275,0.0178,0.080,segs=16) | move({x},{yb},{z}))' for z in(.69,1.37,2.05)],'frame')
        uni(k(f'guidenuts{i}'),[f'(cyl(0.0110,0.0085,segs=6) | rot(90,0,0) | move({x+a},-3.0275,{z+c_}))' for z in(.69,1.37,2.05) for a in(-.040,.040) for c_ in(-.030,.030)],'zinc',1)
        # handle: hub, bar, latch bracket
        d=-1 if i==0 else -1; hx=x+sx*(-1 if i==1 else 1)*0; s=(1 if i==0 else -1)*sx; zh=1.075+.09*i; L=.520
        uni(k(f'hub{i}'),[bx((.050,.030,.070),(x,yb-.018,zh),.004)],'bar',1); tube(k(f'handle{i}'),cat([(x,yb-.030,zh),(x+s*.08,yb-.040,zh-.004),(x+s*.22,yb-.030,zh-.012),(x+s*L*.8,yb-.018,zh-.018),(x+s*L,yb-.018,zh-.020)],3),.0110,'handle',10,1); O[-1]=O[-1]
        uni(k(f'grip{i}'),[f'(box(0.140,0.012,0.034) | bevel(all,0.004) | move({x+s*(L-.05)},{yb-.018},{zh-.020}))'],'handle',1)
        hx=x+s*(L-.11); uni(k(f'latch{i}'),[bx((.080,.006,.150),(hx,-3.0200,zh-.02),.0015),bx((.060,.066,.010),(hx,-3.0530,zh-.042),.002),bx((.060,.010,.030),(hx,-3.0820,zh-.030),.002),bx((.050,.008,.075),(hx,-3.0880,zh+.018),.002),bx((.030,.050,.010),(hx,-3.0650,zh+.050),.002)],'frame'); uni(k(f'latchpin{i}'),[f'(cyl(0.0060,0.075,segs=10) | rot(90,0,0) | move({hx},-3.0600,{zh+.052}))',f'(cyl(0.0110,0.006,segs=6) | rot(90,0,0) | move({hx},-3.0960,{zh+.052}))'],'zinc',1)
    add_(i0)
door('dl',-1,''); HA=112
door('dr',1,f' | move(-1.182,3.0215,0) | rot(0,0,{HA}) | move(1.182,-3.0215,0)')
# bolt seal, padlock and lock box on the left door
uni('dl_lockbox',[bx((.150,.070,.012),(-.080,-3.0560,1.560),.003),bx((.150,.012,.110),(-.080,-3.0900,1.510),.003),bx((.012,.070,.110),(-.150,-3.0560,1.510),.003),bx((.012,.070,.110),(-.012,-3.0560,1.510),.003)],'frame'); padlock('dl_lock',(-.080,-3.0580,1.500),(0,0,0),1.6)
W('dl_seal = cyl(0.0090,0.026,segs=14,at=(-0.665,-3.1035,1.062)) | add(cyl(0.0045,0.075,segs=10,at=(-0.665,-3.1035,1.100))) | add(cyl(0.0085,0.007,segs=14,at=(-0.665,-3.1035,1.139))) | mat("seal")')
# CSC plate and rivets on the left door, document holder
box('dl_csc',(.200,.0016,.300),(-.600,-3.0065,.660-.18),'csc',0); W('dl_cscriv = union([(cyl(0.0050,0.004,segs=8) | rot(90,0,0) | move(-0.600+a,-3.0075,0.480+c)) for a in [-0.090,0.090] for c in [-0.140,0.140]]) | mat("zinc", metallic=1)')
# ---- vents on the sides
for sx,n in((-1,'l'),(1,'r')):
    for i,y in enumerate((-2.45,2.45)): W(f'vent_{n}{i} = box(0.030,0.215,0.090) | bevel(all,0.005) | cut([box(0.012,0.012,0.060,at=({sx}*0.016,-0.085+0.0215*k,-0.006)) for k in range(9)]) | move({sx*(HX-.012)},{y},2.330) | mat("vent")'); inst(f'vent_riv_{n}{i}','_riv',[(sx*(HX+.0030),y+a,2.330+c_) for a in(-.099,.099) for c_ in(-.036,.036)],[(0,90*sx,0)]*4)
# weld beads
W(f'welds = union([box(0.010,5.70,0.008,at=(s*{HX-.013},0,{ZL+.006})) for s in [-1,1]] + [box(0.010,5.70,0.008,at=(s*{HX-.013},0,{ZH-.002})) for s in [-1,1]]) | mat("frame")')
# ---- inside: plank floor, lashing rings, lining, cargo
fy0,fy1=-2.900,2.940; n=10; w=2.300/n
for i in range(n): box(f'floor_{i}',(w-.004,fy1-fy0,.028),(-1.15+w*(i+.5),(fy0+fy1)/2,.1700),'floor',.002,1)
W(f'floor_screws = union([cyl(0.0060,0.0015,segs=8,at=(x,y,0.1846)) for x in [{",".join("%.3f"%(-1.15+w*(i+.5)+d) for i in range(n) for d in(-.07,.07))}] for y in [-2.70,-2.14,-1.30,-0.50]]) | mat("zinc", metallic=1)')
W('_lash = torus(0.0260,0.0045,segs=14,rings=6) | scale(1,1.25,1) | add(cyl(0.0075,0.030,segs=8,axis="y",at=(0.0260,0,0))) | mat("zinc", metallic=1)')
for sx,k in((-1,'l'),(1,'r')): A=[(sx*1.150,y,z) for y in(-2.3,-1.1,.1,1.3,2.4) for z in(.235,2.440)]; inst(f'lash_{k}','_lash',A,[(12*math.sin(i*2),62*sx if False else (118 if sx<0 else 62),0) for i in range(10)])
# pallet and crates
def pallet(k,x,y,rz):
    P=f' | rot(0,0,{rz}) | move({x},{y},0.1845) | mat("pallet")'
    W(f'cargo_pal{k}_t = union([box(1.000,0.098,0.020) | bevel(all,0.0015) | move(0,-0.549+0.1575*i,0.134) for i in range(8)]){P}'.replace('0.1575*i','0.15686*i'),f'cargo_pal{k}_b = union([box(1.000,0.098,0.020) | bevel(all,0.0015) | move(0,y,0.010) for y in [-0.549,0,0.549]] + [box(0.098,1.196,0.018) | move(x,0,0.115) for x in [-0.45,0,0.45]]){P}',f'cargo_pal{k}_k = union([box(0.098,0.145,0.086) | bevel(vertical,0.003) | move(x,y,0.063) for x in [-0.45,0,0.45] for y in [-0.525,0,0.525]]){P}')
pallet(0,-.560,-1.650,3)
cz=.1845+.144
def carton(k,x,y,z,s,rz): W(f'cargo_box{k} = box({s[0]},{s[1]},{s[2]}) | bevel(all,0.006,segs=2) | rot(0,0,{rz}) | move({x},{y},{z+s[2]/2:.4f}) | mat("carton")',f'cargo_flap{k} = union([box({s[0]-.006},0.0016,0.0016) | move(0,0,{s[2]/2:.4f})]) | rot(0,0,{rz}) | move({x},{y},{z+s[2]/2:.4f}) | mat("tape")')
carton(0,-.800,-1.930,cz,(.46,.54,.46),4); carton(1,-.320,-1.900,cz,(.46,.54,.46),1); carton(2,-.790,-1.360,cz,(.46,.50,.40),3); carton(3,-.310,-1.350,cz,(.46,.50,.52),5); carton(4,-.560,-1.900,cz+.46,(.56,.50,.38),-6)
# a drum and a rolled strap further in
rev('cargo_drum',[(0,.012),(.270,.012),(.272,0),(.292,0),(.294,.010),(.286,.018),(.286,.290),(.297,.300),(.286,.312),(.286,.580),(.297,.592),(.286,.604),(.286,.862),(.294,.870),(.292,.880),(.272,.880),(.270,.866),(0,.866)],'drum',40,0,' | move(0.560,-1.350,0.1846)'); W('cargo_bungs = union([cyl(0.030,0.012,segs=16,at=(0.560+a,-1.350+b,1.056)) for (a,b) in [(0.17,0.05),(-0.17,-0.06)]]) | mat("zinc", metallic=1)')
tube('cargo_strap',cat([(-.560,-2.200,cz-.02),(-.560,-2.215,cz+.30),(-.560,-2.180,cz+.82),(-.560,-1.900,cz+.850),(-.555,-1.640,cz+.840),(-.550,-1.350,cz+.545),(-.545,-1.095,cz+.500),(-.545,-1.090,cz-.02)],4),.004,'strap',6); O[-1]=O[-1].replace('circle2d(0.004, segs=6)','rect2d(0.0030,0.045)').replace(') | mat(',', up=(1,0,0)) | mat(',1)
flush('shipping_container')
