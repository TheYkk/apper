import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_set2'))
from gen2 import *
W('# Traffic cone with clip-on warning lamp and torn barrier tape. Metres, Z up, front = -Y.')
rg=random.Random(7); N=72; Z0,Z1=.046,.742
R=lambda z:.1420+(z-Z0)/(Z1-Z0)*(.0300-.1420)
D=dents([(-30,.20,.020,.060,.055,.5),(75,.33,.012,.05,.045,-.4),(170,.26,.022,.07,.06,.2),(-110,.50,.010,.035,.05,0),(20,.60,.006,.03,.03,0)],.09)
def shift(z): k=max(0,(z-.10)/.64); return (.020*k**2,-.008*k**1.6)
def ring(z,off,dent=1,inset=0):
    e=min(1,max(0,(z-Z0-.02)/.05),max(0,(Z1-.02-z)/.05)); cx,cy=shift(z); o=[]
    for i in range(N):
        a=360*i/N; r=R(z)+off-(D(a,z)*e if dent else 0)+.0012*math.sin(2*math.radians(a)+z*5)*e; o.append((cx+r*math.sin(math.radians(a)),cy-r*math.cos(math.radians(a))))
    return o[::-1]
zs=[(.040,.024),(.046,.0225),(.050,.0150),(.056,.0070),(.066,.0020),(.080,0)]+[(.080+.0225*i,0) for i in range(1,13)]
zs=[(z,o) for z,o in zs if z<.352]+[(.355,0),(.357,-.0016),(.380,-.0016),(.405,-.0016),(.430,-.0016),(.4680,-.0016),(.470,0),(.490,0),(.510,0),(.532,0),(.534,-.0016),(.555,-.0016),(.580,-.0016),(.6060,-.0016),(.608,0),(.630,0),(.650,0),(.652,.0022),(.660,.0030),(.668,.0022),(.670,0),(.690,0),(.710,0),(.7180,.0010),(.722,.0042),(.7280,.0052),(.7350,.0045),(.7400,.0015),(.742,-.002)]
inner=[(z,ring(z,-.0052)) for z in(.030,.08,.15,.20,.26,.32,.38,.44,.50,.56,.62,.68,.760)]
W('_core = loft(['+','.join(f'({z:.5f},{P2(p)})' for z,p in inner)+'])')
loops('cone_shell',[(z,ring(z,o)) for z,o in zs],'pvc_orange',' | cut(_core)')
def sleeve(n,a,b):
    k=6; H=[a+(b-a)*i/k for i in range(k+1)]; Zs=[a-.0005,a+.0006]+H[1:-1]+[b-.0006,b+.0005]; o=[-.0010]+[.0004]*(len(Zs)-2)+[-.0010]
    W(f'_c{n} = loft(['+','.join(f'({z:.5f},{P2(ring(z,-.0026))})' for z in [a-.01]+H+[b+.01])+'])'); loops(n,[(z,ring(z,q)) for z,q in zip(Zs,o)],'reflective',f' | cut(_c{n})')
sleeve('sleeve_low',.3580,.4670); sleeve('sleeve_top',.5350,.6050)
# collar seam welds, moulded ribs on the skirt
for n,z in(('a',.3565),('b',.4688),('c',.5333),('d',.6068)):
    P=[(*p,z) for p in ring(z,.0006)[::2]]; W(f'sleeve_bead_{n} = sweep(circle2d(0.0011,segs=6), {L3(P)}, closed=true) | mat("pvc_orange")')
W('skirt_ribs = union([box(0.0080,0.016,0.050) | bevel(all,0.0024,segs=2) | rot(-24,0,0) | move(0,-0.1440,0.0640) | rot(0,0,a) for a in [15,45,75,105,135,165,195,225,255,285,315,345]]) | mat("pvc_orange")')
# ---- recycled rubber base, octagonal corners, lugs and feet
hb=.203
def oct(h,c): return [(h,-h+c),(h,h-c),(h-c,h),(-h+c,h),(-h,h-c),(-h,-h+c),(-h+c,-h),(h-c,-h)]
def rockoct(h,c,z):
    P=oct(h,c); o=[]
    for i in range(8):
        a,b=P[i],P[(i+1)%8]; m=6 if i%2 else 3
        m=8 if i%2==0 else 3
        for k in range(m): t=k/m; o.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    return o
bmp=[rg.uniform(-.0012,.0012) for _ in range(44)]
def base(h,c,z): return (z,[(x*(1+q*4),y*(1+q*4)) for (x,y),q in zip(rockoct(h,c,z),bmp)])
W('_well = cyl(0.1290,0.2,segs=64)')
loops('rubber_base',[base(hb-.005,.040,.010),base(hb,.042,.0145),base(hb,.042,.0300),base(hb-.0035,.041,.0345),base(hb-.016,.036,.0375),base(hb-.019,.035,.0405)],'rubber',' | cut(_well)')
rev('rubber_collar',[(.1300,.036),(.1790,.036),(.1775,.0440),(.1720,.0475),(.1660,.0480),(.1640,.0465),(.1300,.0465)],'rubber',72)
W('base_feet = union([cyl(0.0240,0.0115,segs=20,z0=0) | bevel(bottom_rim,0.002) | move(x,y,0) for (x,y) in [(0.158,0.158),(-0.158,0.158),(0.158,-0.158),(-0.158,-0.158),(0.175,0),(-0.175,0),(0,0.175),(0,-0.175)]]) | mat("rubber")')
W('base_lugs = union([box(0.052,0.0090,0.0060) | bevel(top_rim,0.002) | move(0,-0.1895+0.013*j,0.0385) | rot(0,0,a) for a in [45,135,225,315] for j in [-1.8,-0.6,0.6]]) | mat("rubber")')
W('base_grips = union([box(0.074,0.016,0.0120) | bevel(all,0.003,segs=2) | move(0,-0.1960,0.0330) | rot(0,0,a) for a in [90,270]]) | mat("rubber")')
W('base_arrows = union([extrude2d([(-0.013,0),(0,-0.013),(0.013,0),(0.006,0),(0.006,0.010),(-0.006,0.010),(-0.006,0)],0.0385,0.0425) | move(0,-0.1870,0) | rot(0,0,a) for a in [0,180]]) | mat("rubber")')
# ---- warning lamp with hollow foot that slips over the cone tip
cx,cy=shift(.742); LZ=.689
def mv(z=0): return f' | rot(0,0,-14) | move({cx:.4f},{cy:.4f},{LZ+z:.4f})'
W('lamp_foot = revolve([(0.0560,0),(0.0585,0.004),(0.0560,0.012),(0.0500,0.062),(0.0560,0.070),(0.0560,0.078),(0.0,0.078),(0.0,0.060),(0.0400,0.056),(0.0480,0.0)],segs=40)'+mv()+' | mat("lamp_yellow")')
W('lamp_foot_ribs = union([box(0.0040,0.0090,0.058) | bevel(all,0.0012) | rot(-5.5,0,0) | move(0,-0.0545,0.037) | rot(0,0,i*30+15) for i in range(12)])'+mv()+' | mat("lamp_yellow")')
body=[(.074,.056,.036,.012),(.078,.0600,.0400,.014),(.090,.0625,.0425,.015),(.172,.0645,.0445,.016),(.178,.0665,.0465,.017),(.186,.0665,.0465,.017),(.189,.0640,.0440,.016)]
W('lamp_case = loft(['+','.join(f'({z},{P2(rrect(a,b,r,5))})' for z,a,b,r in body)+']) | cut(box(0.0300,0.006,0.050,at=(0,-0.0462,0.124)) | bevel(all,0.002))'+mv()+' | mat("lamp_yellow")')
W('lamp_case_ribs = union([box(0.0035,0.0040,0.066,at=(x,s*0.0445,0.128)) | bevel(all,0.001) for s in [-1,1] for x in ([-0.046,-0.038,-0.030,0.030,0.038,0.046])])'+mv()+' | mat("lamp_yellow")')
W('lamp_gasket = loft([(0.1885,'+P2(rrect(.0625,.0425,.015,5))+'),(0.1925,'+P2(rrect(.0625,.0425,.015,5))+')])'+mv()+' | mat("rubber")')
hd=[(.192,.0660,.0460,.017),(.196,.0675,.0475,.018),(.206,.0660,.0460,.018),(.214,.0540,.0380,.018),(.226,.0420,.0330,.016)]
W('lamp_head = loft(['+','.join(f'({z},{P2(rrect(a,b,r,5))})' for z,a,b,r in hd)+'])'+mv()+' | mat("lamp_yellow")')
LC=.306
W(f'lamp_bezel = cyl(0.0935,0.052,segs=64,axis="y") | bevel(all,0.004,segs=2) | cut(cyl(0.0815,0.2,segs=64,axis="y")) | move(0,0,{LC})'+mv()+' | mat("lamp_yellow")')
W(f'lamp_bezel_teeth = union([box(0.0075,0.044,0.0045) | bevel(all,0.0012) | move(0,0,0.0940) | rot(0,i*11.25,0) for i in range(32) if i<14 or i>18]) | move(0,0,{LC})'+mv()+' | mat("lamp_yellow")')
prof=[(0,0),(.0832,0),(.0832,.006),(.0780,.0115),(.0600,.0190),(.0380,.0240),(.0160,.0262),(0,.0266)]
for n,s in(('front',90),('back',-90)):
    W(f'lamp_lens_{n} = revolve({P2(prof)},segs=64) | rot({s},0,0) | move(0,{-.0215 if s>0 else .0215},{LC})'+mv()+' | mat("lens")')
    W(f'lamp_lens_ring_{n} = revolve([(0.0800,0.0),(0.0900,0.0),(0.0885,0.0045),(0.0820,0.0055),(0.0800,0.0040)]+[(0.0800,0.0)],segs=64) | rot({s},0,0) | move(0,{-.0255 if s>0 else .0255},{LC})'+mv()+' | mat("rubber")')
screwdef('_scr',.0034,'zinc'); boltdef('_blt',.0062,'zinc')
W('_lampS = _scr'); 
def lp(x,y,z):
    a=math.radians(-14); return (cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a),LZ+z)
inst('bezel_screws','_scr',[lp(.0870*math.cos(math.radians(a)),s*.0258,LC+.0870*math.sin(math.radians(a))) for s in(-1,1) for a in(45,135,225,315)],[(90 if s<0 else -90,0,-14) for s in(-1,1) for a in range(4)],[(.75,.75,.75)]*8)
inst('case_screws','_scr',[lp(sx*.0440,s*.0405,.0835) for s in(-1,1) for sx in(-1,1)],[(90 if s<0 else -90,0,-14) for s in(-1,1) for a in range(2)])
W('lamp_sensor = cyl(0.0125,0.010,segs=24,z0=0.0) | bevel(top_rim,0.003,segs=2) | move(0,0,0.4000)'+mv()+' | mat("rubber")','lamp_sensor_eye = sphere(0.0075,segs=18) | move(0,0,0.4085)'+mv()+' | mat("sensor")')
W('lamp_switch = cyl(0.0098,0.008,segs=20,axis="y") | bevel(all,0.001) | add(box(0.0045,0.010,0.017,at=(0,-0.006,0)) | bevel(all,0.001) | rot(0,35,0)) | move(0,-0.0445,0.133)'+mv()+' | mat("rubber")')
W('lamp_bolt = cyl(0.0052,0.150,segs=14,axis="x") | move(0,0,0.200)'+mv()+' | mat("zinc", metallic=1)','lamp_bolt_nut = union([cyl(0.0098,0.008,segs=6,axis="x",at=(s*0.0715,0,0.200)) | bevel(all,0.001) for s in [-1,1]])'+mv()+' | mat("zinc", metallic=1)')
W('lamp_handle = sweep(circle2d(0.0032,segs=8), bezier([(-0.0665,0.030,0.195),(-0.080,0.075,0.215),(0.080,0.075,0.215),(0.0665,0.030,0.195)],segs=16))'+mv()+' | mat("zinc", metallic=1)')
# strap from lamp to cone and a cable tie
P=[(*p,.679) for p in ring(.679,.0030)[::3]]; W(f'cable_tie = sweep(rect2d(0.0014,0.0048), {L3(P)}, closed=true, up=(0,0,1)) | mat("rubber")'); q=ring(.679,.004)[N-9]; box('cable_tie_lock',(.009,.007,.0075),(q[0],q[1],.679),'rubber',.001,rot=(0,0,-20))
# ---- torn barrier tape: loop, knot, two tails
zt=.503; lo=[];hi=[]
for i in range(N+1):
    a=i%N; w=.0035*math.sin(a*.26)+.002*math.sin(a*.7); p=ring(zt-.012+w,.0022)[a]; q_=ring(zt+.012+w*.4,.0022+.0012*math.sin(a*1.1)**2)[a]; lo.append((*p,zt-.012+w)); hi.append((*q_,zt+.012+w*.4))
mid=[tuple((u+v)/2 + (.0015*(u-(cx if k==0 else cy if k==1 else 0))/.08*math.sin(i*.9) if k<2 else 0) for k,(u,v) in enumerate(zip(a,b))) for i,(a,b) in enumerate(zip(lo,hi))]
sheet('tape_loop',[lo,mid,hi],'tape',.0007)
kx,ky=ring(zt,.006)[N-12]; ka=math.degrees(math.atan2(kx,-ky))
W(f'tape_knot = box(0.026,0.013,0.021) | bevel(all,0.005,segs=2) | rot(0,18,0) | rot(0,0,{ka:.1f}) | move({kx:.4f},{ky:.4f},{zt}) | mat("tape")')
def tail(n,da,L,wd,seed,sw):
    r=random.Random(seed); G=[]; m=16
    for i in range(m+1):
        s=i/m; z=zt-.004-L*s; a=math.radians(ka+da+sw*s**1.4*30+6*math.sin(s*7+seed)); rr=(R(max(z,Z0+.03))+.016+.012*math.sin(s*9+seed)+.010*s); c=shift(z); tw=.9*math.sin(s*5+seed)*s; row=[]
        for j in range(4):
            u=(j/3-.5)*wd*(1 if i else .35); zz=z+(.012*math.sin(j*2.3+seed) if i==m else 0)+u*.25*s; rad=rr+u*math.sin(tw)+.0022*math.sin(j*2+i); row.append((c[0]+rad*math.sin(a)+u*math.cos(tw)*math.cos(a),c[1]-rad*math.cos(a)+u*math.cos(tw)*math.sin(a),zz))
        G.append(row)
    sheet(n,G,'tape',.0007)
tail('tape_tail_a',4,.330,.046,2,1); tail('tape_tail_b',-10,.190,.044,5,-1)
flush('traffic_cone')
