# rooftop style diner sign on an angle iron stand: sheet metal cabinet with painted lettering, neon tubes on glass standoffs, transformer on the back
import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common'))
from hg import *
g=G(); FY=-.045; BY=.045; TD=.036        # cabinet front and back, tube depth in front of the panel
X0,X1,Z0,Z1=-.560,.560,.300,.980; LX,LZ,LR=-.360,.985,.245
OUT=lambda o:f'(rect2d({f(X1-X0-2*o)},{f(Z1-Z0-2*o)},at=(0,{f((Z0+Z1)/2)}),r={f(.030-o*.5)},segs=5) | union2d(circle2d({f(LR-o)},at=({LX},{LZ}),segs=56)))'
# ---------- cabinet
g('cab_front',f'extrude2d({OUT(.004)},0,.0020) | rot(90,0,0){mv(0,FY+.002,0)}','panel_paint')
CUTS=[(-.620,-.20),(-.20,.18),(.18,.620)]; ZC=[(.28,.66),(.66,1.26)]
for i,(a,b) in enumerate(CUTS):
    for j,(c,d) in enumerate(ZC): g(f'cab_side_{i}{j}',f'extrude2d({OUT(0)} | cut2d({OUT(.0022)}),{f(-BY)},{f(-FY+.0060)}) | rot(90,0,0) | intersect({fb(a,b,-.2,.2,c,d)})','side_paint')
for i,(a,b) in enumerate(CUTS):
    for j,(c,d) in enumerate(ZC): g(f'cab_lip_{i}{j}',f'extrude2d({OUT(-.0030)} | cut2d({OUT(.0110)}),0,.0030) | rot(90,0,0){mv(0,FY-.0040,0)} | intersect({fb(a+.0003,b-.0003,-.2,.2,c+.0003,d-.0003)})','trim_steel',1)
g('back_sheet',f'extrude2d({OUT(.003)},0,.0020) | rot(90,0,0){mv(0,BY-.0020,0)}','back_galv',1)
def outpts(o,step):
    """points along the cabinet outline, with outward normals"""
    r=LR-o; x0,x1,z0,z1=X0+o,X1-o,Z0+o,Z1-o; q=[]
    a0=math.asin((z1-LZ)/r); a1=math.pi-math.asin(-(math.sqrt(max(0,r*r-(x0-LX)**2)))/r) if 0 else None
    xr=LX+r*math.cos(a0); zl=LZ-math.sqrt(max(0,r*r-(x0-LX)**2)); al=math.atan2(zl-LZ,x0-LX)%(2*math.pi)
    seg=[((xr,z1),(x1,z1)),((x1,z1),(x1,z0)),((x1,z0),(x0,z0)),((x0,z0),(x0,zl))]
    for a,b in seg:
        L=math.dist(a,b); n=max(1,round(L/step)); q+=[(a[0]+(b[0]-a[0])*(k+.5)/n,a[1]+(b[1]-a[1])*(k+.5)/n) for k in range(n)]
    n=round((al-a0)*r/step); q+=[(LX+r*math.cos(a0+(al-a0)*(k+.5)/n),LZ+r*math.sin(a0+(al-a0)*(k+.5)/n)) for k in range(n)]
    return q
g.screws('lip_rivet','small',[(x,FY-.0068,z) for x,z in outpts(.0045,.105)],'-y','rivet',10)
g.hexes('back_bolt',[(x,BY-.0002,z) for x,z in outpts(.022,.200)],'+y',k=.62)
# ---------- neon tubes
PATHS=[]; TUB=[]
def dens(p,step):
    o=[p[0]]
    for q in p[1:]:
        if math.dist(q,o[-1])>=step: o.append(q)
    if math.dist(o[-1],p[-1])<step*.6 and len(o)>2: o[-1]=p[-1]
    elif o[-1]!=p[-1]: o.append(p[-1])
    return o
def fil(P3,R):
    """round every corner with a true arc of radius R (points share one y)"""
    o=[P3[0]]; y=P3[0][1]
    for a,b,c in zip(P3,P3[1:],P3[2:]):
        u=((b[0]-a[0]),(b[2]-a[2])); v=((c[0]-b[0]),(c[2]-b[2])); lu=math.hypot(*u); lv=math.hypot(*v); u=(u[0]/lu,u[1]/lu); v=(v[0]/lv,v[1]/lv); th=math.atan2(u[0]*v[1]-u[1]*v[0],u[0]*v[0]+u[1]*v[1])
        t=R*math.tan(abs(th)/2); p=(b[0]-u[0]*t,b[2]-u[1]*t); n=max(2,round(abs(th)/.42)); sg=1 if th>0 else -1; cx,cz=p[0]-u[1]*R*sg,p[1]+u[0]*R*sg
        for k in range(n+1): w=th*k/n; dx,dz=p[0]-cx,p[1]-cz; o.append((cx+dx*math.cos(w)-dz*math.sin(w),y,cz+dx*math.sin(w)+dz*math.cos(w)))
    return o+[P3[-1]]
def tube2(n,pts,mat,r=.0066,smooth=False,step=.013,depth=TD,ends=True,wob=0,corner_r=.022,sup=.21,s=9,cn=5):
    """pts: (x,z) list. Glass tube at constant depth whose ends turn back into the panel"""
    y=FY-depth; P3=[(x,y,z) for x,z in pts]
    if smooth: P3=dens(crp(P3,.004),step)
    else: P3=fil(P3,corner_r) if len(P3)>2 else P3
    if wob: P3=[(x,y-wob*math.sin(k/max(1,len(P3)-1)*math.pi*2),z) for k,(x,y,z) in enumerate(P3)]
    PATHS.append(dict(n=n,mat=mat,r=r,p=[(x,z) for x,_,z in P3]))
    i=0;k=0; L=0; j=0
    while i<len(P3)-1:      # pieces under about 0.45 m
        L=0;j=i
        while j<len(P3)-1 and (L<.24 or len(P3)-1-j<3): L+=math.dist(P3[j],P3[j+1]); j+=1
        g(f'tube_{n}_{k}',tube(P3[i:j+1],r,bez=False,s=s),mat); i=j;k+=1
    if ends:
        for e,(a,b) in enumerate(((P3[0],P3[1]),(P3[-1],P3[-2]))):
            d=[a[i]-b[i] for i in range(3)]; l=math.sqrt(sum(c*c for c in d)); d=[c/l for c in d]
            rr_=r*2.0; c=[a[i] for i in range(3)]; arc=[(a[0],a[1],a[2])]+[(a[0]+d[0]*rr_*math.sin(t),y+rr_*(1-math.cos(t)),a[2]+d[2]*rr_*math.sin(t)) for t in(.4,.8,1.2,1.5708)]; last=arc[-1]; arc.append((last[0],FY-.004,last[2]))
            g(f'riser_{n}_{e}',tube(arc,r*1.04,bez=False,s=s),'tube_blackout'); X_,Z_=last[0],last[2]
            g(f'boot_{n}_{e}',rv([(r*1.0,0),(r*2.1,0),(r*2.1,.0025),(r*1.75,.0040),(r*1.65,.0120),(r*1.25,.0145),(r*1.0,.0145)] and [(0,0),(r*2.1,0),(r*2.1,.0025),(r*1.75,.0040),(r*1.65,.0120),(r*1.25,.0145),(0,.0145)],(X_,FY+.0002,Z_),'-y',18),'boot_rubber')
    # glass standoffs with a tie wire
    D=[0]; 
    for a,b in zip(P3,P3[1:]): D.append(D[-1]+math.dist(a,b))
    m=max(1,round(D[-1]/sup)); 
    for q in range(m):
        t=D[-1]*(q+.5)/m; j=max(i for i in range(len(D)) if D[i]<=t); j=min(j,len(P3)-2); u=(t-D[j])/max(1e-9,D[j+1]-D[j]); a,b=P3[j],P3[j+1]; x,z=[a[i]+(b[i]-a[i])*u for i in(0,2)]; an=math.degrees(math.atan2(b[2]-a[2],b[0]-a[0])); TUB.append((n,q,x,z,an,r,depth))
def LT(pts,x,z,h): return [(x+a*h,z+b*h) for a,b in pts]
H=.215; LB=.682; W_=.62*H
xs=[-.118,.030,.188,.342]
tube2('L',LT([(0,1),(0,0),(.52,0)],xs[0],LB,H),'neon_pink',.0072); tube2('U',LT([(0,1),(0,0),(.55,0),(.55,1)],xs[1],LB,H),'neon_pink',.0072,corner_r=.045); tube2('N',LT([(0,0),(0,1),(.15,1),(.41,0),(.56,0),(.56,1)],xs[2],LB,H),'neon_pink',.0072,corner_r=.0125,cn=4); tube2('A',LT([(0,0),(.24,1),(.38,1),(.62,0)],xs[3],LB,H),'neon_pink',.0072,corner_r=.0125,cn=4); tube2('Abar',LT([(.17,.34),(.45,.34)],xs[3],LB,H),'neon_pink',.0060,sup=.3)
sc=.096; sx,sz=-.455,.478
din=[(.86,.80),(.62,1.0),(.28,.98),(.02,.62),(.04,.25),(.30,.02),(.62,.14),(.84,.55),(.98,1.2),(1.10,1.85),(1.04,2.10),(.90,2.08),(.86,1.80),(.87,1.0),(.92,.35),(1.08,.04),(1.30,.14),(1.50,.55),(1.60,.93),(1.72,1.05),(1.82,.90),(1.79,.45),(1.88,.08),(2.06,.06),(2.20,.40),(2.29,.88),(2.42,1.05),(2.53,.88),(2.50,.45),(2.50,.12),(2.60,-.02),(2.70,.14),(2.74,.55),(2.92,.98),(3.12,.94),(3.20,.55),(3.22,.15),(3.38,.02),(3.58,.20),(3.82,.48),(4.14,.66),(4.18,.93),(3.96,1.04),(3.76,.75),(3.80,.25),(4.06,.02),(4.36,.22),(4.62,.80),(4.70,1.12),(4.86,1.18),(4.98,1.0),(5.18,.96),(5.27,.80),(5.21,.35),(5.33,.05),(5.60,.10),(5.92,.36),(6.25,.52)]
def dy(k): return 0
tube2('diner',[(sx+a*sc,sz+b*sc) for a,b in din],'neon_aqua',.0046,smooth=True,step=.0058,depth=.034,wob=0,sup=.20)
tube2('idot',[(sx+(1.90+.10*math.cos(t))*sc,sz+(1.42+.10*math.sin(t))*sc) for t in [k*math.pi/5 for k in range(10)]],'neon_aqua',.0042,smooth=True,step=.005,sup=.3,s=7)
# moon: one closed crescent, tips joined by electrodes at the bottom
MO=(LX-.004,LZ-.002); R1=.150; dxm,R2=.062,.118
A0=math.radians(52); outer=[(MO[0]+R1*math.cos(t),MO[1]+R1*math.sin(t)) for t in [A0+(2*math.pi-2*A0)*k/44 for k in range(45)]]
px0,pz0=outer[0]; cx=MO[0]+dxm; Rb=math.hypot(px0-cx,pz0-MO[1]); b0=math.atan2(pz0-MO[1],px0-cx); inner=[(cx+Rb*math.cos(t),MO[1]+Rb*math.sin(t)) for t in [2*math.pi-b0-(2*math.pi-2*b0)*k/34 for k in range(35)]]
tube2('moon_a',outer,'neon_gold',.0070,smooth=True,step=.016,sup=.24); tube2('moon_b',inner[1:-1],'neon_gold',.0060,smooth=True,step=.015,sup=.24)
tube2('star',[(LX+.066+(.0355+.0135*math.cos(5*t))*math.sin(t+.15),LZ+.006+(.0355+.0135*math.cos(5*t))*math.cos(t+.15)) for t in [math.pi+.12+(2*math.pi-.30)*k/70 for k in range(71)]],'neon_white',.0044,smooth=True,step=.0062,sup=.16,s=7)
# coffee cup with steam
CX_,CZ=.300,.408
tube2('cup',[(CX_-.078,CZ+.108),(CX_-.074,CZ+.050),(CX_-.050,CZ+.010),(CX_,CZ),(CX_+.050,CZ+.010),(CX_+.074,CZ+.050),(CX_+.078,CZ+.108),(CX_+.040,CZ+.112),(CX_-.040,CZ+.112),(CX_-.066,CZ+.110)],'neon_white',.0056,smooth=True,step=.012,sup=.22)
tube2('handle',[(CX_+.094,CZ+.092),(CX_+.128,CZ+.088),(CX_+.132,CZ+.052),(CX_+.106,CZ+.030),(CX_+.088,CZ+.034)],'neon_white',.0050,smooth=True,step=.009,sup=.3)
tube2('saucer',[(CX_-.115,CZ-.018),(CX_-.070,CZ-.030),(CX_,CZ-.034),(CX_+.070,CZ-.030),(CX_+.115,CZ-.018)],'neon_white',.0050,smooth=True,step=.016,sup=.13)
for i,(dx,z1) in enumerate(((-.040,.225),(.002,.245),(.044,.225))): tube2(f'steam{i}',[(CX_+dx+.011*math.sin(k*.38+i),CZ+.140+(z1-.140)*k/24) for k in range(25)],'neon_orange' if i<2 else 'neon_dead',.0044,smooth=True,step=.009,sup=.3,s=7)
# OPEN LATE, single stroke block letters
h=.050; bz=.366; x=-.440; Q=.60
LET={'O':[(.12,1),(0,.82),(0,.18),(.12,0),(Q-.12,0),(Q,.18),(Q,.82),(Q-.12,1),(.26,1)],'P':[(0,0),(0,1),(Q,1),(Q,.45),(.12,.45)],'E':[(Q,1),(0,1),(0,0),(Q,0)],'N':[(0,0),(0,1),(.23,1),(Q-.23,0),(Q,0),(Q,1)],'L':[(0,1),(0,0),(Q-.05,0)],'A':[(0,0),(Q/2-.14,1),(Q/2+.14,1),(Q,0)],'T':[(0,1),(Q+.1,1)]}
for i,c in enumerate('OPEN LATE'):
    if c!=' ':
        q=LT(LET[c],x,bz,h); m='neon_red' if i!=7 else 'neon_red'; m='neon_dead' if i==8 else m
        tube2(f's{i}{c}',q,m,.0038,corner_r=.0056,cn=3,sup=.4,s=7,depth=.026)
        if c=='E': tube2(f's{i}bar',LT([(.16,.5),(Q-.08,.5)],x,bz,h),m,.0036,sup=.4,s=7,depth=.026)
        if c=='T': tube2(f's{i}bar',LT([(Q/2+.05,.80),(Q/2+.05,0)],x,bz,h),m,.0036,sup=.4,s=7,depth=.026)
        if c=='A': tube2(f's{i}bar',LT([(.21,.33),(.40,.33)],x,bz,h),m,.0034,sup=.4,s=7,depth=.026)
    x+=.0560 if c!=' ' else .030
# border in two circuits plus the arc round the moon
o=.036; r=LR-o; xr=LX+r*math.cos(math.asin((Z1-o-LZ)/r)); zl=LZ-math.sqrt(r*r-(X0+o-LX)**2); al=math.atan2(zl-LZ,X0+o-LX)%(2*math.pi); a0=math.asin((Z1-o-LZ)/r)
tube2('border_a',[(xr+.030,Z1-o),(X1-o,Z1-o),(X1-o,Z0+o-.004),(.030,Z0+o-.004)],'neon_blue',.0060,corner_r=.035,depth=.030,sup=.25); tube2('border_b',[(-.012,Z0+o-.004),(X0+o,Z0+o-.004),(X0+o,zl-.030)],'neon_blue',.0060,corner_r=.035,depth=.030,sup=.25)
tube2('border_c',[(LX+r*math.cos(t),LZ+r*math.sin(t)) for t in [a0+.07+(al-a0-.16)*k/50 for k in range(51)]],'neon_blue',.0060,smooth=True,step=.018,depth=.030,sup=.25)
for i,(n,q,x_,z_,an,r_,dp) in enumerate(TUB):
    g(f'stand_{i:02d}',rv([(0,0),(.0062,0),(.0062,.0016),(.0030,.0032),(.0026,dp-r_-.0040),(.0040,dp-r_-.0015),(.0040,dp-r_+.0006),(0,dp-r_+.0006)],(x_,FY,z_),'-y',10),'standoff'); g(f'tie_{i:02d}',f'torus({f(r_+.0005)},.0007,segs=14,rings=4) | rot(0,90,0) | rot(0,{-an:.2f},0){mv(x_,FY-dp,z_)}','copper',1)
json.dump(dict(paths=PATHS,FY=FY,TD=TD,box=[X0,X1,Z0,Z1],lobe=[LX,LZ,LR]),open(f'{HERE}/paths.json','w'))
# ---------- stand: two angle iron posts, feet, braces
def angle(a,b,t,L,x,y,z,xf=''): return f'extrude2d({P([(0,0),(a,0),(a,t),(t,t),(t,b),(0,b)])},0,{f(L)}){xf}{mv(x,y,z)}'
for i,s in enumerate((-1,1)):
    X=s*.400; g(f'post_{i}',angle(-s*.038 if 0 else .038,.038,.0045,.900,X-.019,BY+.001,.0060),'iron_paint')
    g(f'foot_{i}',f'extrude2d({P([(-.022,0),(.022,0),(.022,.0050),(-.0170,.0050),(-.0170,.044),(-.022,.044)])},-.300,.260) | rot(90,0,0){mv(X,0,0)}','iron_paint')
    g(f'brace_{i}',[f'{fb(X-.0165,X-.0120,-.0140,.0140,0,.470)} | move(0,0,0) | rot(0,0,0)'] if 0 else [f'sweep({P([(-.0022,-.014),(.0022,-.014),(.0022,.014),(-.0022,.014)])},{P([(X-.0150,.255,.030),(X-.0150,.0660,.480)])},up=(1,0,0))'],'iron_paint')
    g(f'gusset_{i}',f'extrude2d({P([(0,0),(.090,0),(.018,.085),(0,.085)])},0,.0045) | rot(90,0,90){mv(X-.0150,.047,.0052)}','iron_paint')
    g.hexes(f'foot_bolt_{i}',[(X+.010,y,.0050) for y in(-.235,-.120,.150,.272)],'z',k=.8); g.hexes(f'post_bolt_{i}',[(X-.0145,.068,z) for z in(.462,.030)]+[(X-.0145,.240,.032)],'+x',k=.75)
    g(f'cab_bracket_{i}',[fb(X-.050,X+.050,BY,BY+.0050,z-.016,z+.016) for z in(.350,.860)],'iron_paint'); g.hexes(f'cab_bolt_{i}',[(X+dx,BY+.0050,z) for z in(.350,.860) for dx in(-.038,.038)],'+y',k=.75)
g('cross_rail',f'extrude2d({P([(0,0),(.032,0),(.032,.004),(.004,.004),(.004,.032),(0,.032)])},-.400,.400) | rot(90,0,90) | move(0,{f(BY+.005)},.160)','iron_paint'); g.hexes('rail_bolt',[(s*.400+.004,BY+.0092,.180) for s in(-1,1)],'+y',k=.75)
# ---------- back: transformer, junction box, conduit, cables, plug
TX,TZ=.080,.640; YB=BY
g('trafo_plate',plate(.300,.180,.0030,.006,(TX,YB,TZ),'+y'),'galv',1); g('trafo_box',pillow(.250,.140,.088,.010,.006,.001,(TX,YB+.0030,TZ),'+y',s=4,n=4),'trafo_paint'); g('trafo_lid',frame(.244,.134,.0065,.0050,.010,(TX,YB+.070,TZ),'+y'),'trafo_paint'); g('trafo_fins',[fb(TX-.100+k*.0130,TX-.0975+k*.0130,YB+.090,YB+.099,TZ-.052,TZ+.052) for k in range(4)]+[fb(TX+.0615+k*.0130,TX+.064+k*.0130,YB+.090,YB+.099,TZ-.052,TZ+.052) for k in range(4)],'trafo_paint')
g('trafo_label',plate(.092,.066,.0008,.001,(TX,YB+.0908,TZ+.014),'+y'),'label_alu',1); g('trafo_warn',plate(.080,.030,.0005,.001,(TX,YB+.0908,TZ-.046),'+y'),'label_warn')
g.hexes('trafo_bolt',[(TX+a*.138,YB+.0030,TZ+b*.078) for a in(-1,1) for b in(-1,1)],'+y',k=.8)
for i,s in enumerate((-1,1)): g(f'bushing_{i}',rv([(0,0),(.0200,0),(.0200,.006),(.0130,.010),(.0165,.014),(.0165,.018),(.0120,.022),(.0150,.026),(.0150,.030),(.0100,.034),(.0060,.044),(0,.044)],(TX+s*.125,YB+.045,TZ+.030),'+x' if s>0 else '-x',24),'ceramic')
def gto(n,p,r=.0042,m='cable_gto'): cord(g,n,p,r,m,piece=.3,s=8)
gto('gto_a',[(TX-.166,YB+.045,TZ+.030),(TX-.200,YB+.046,TZ+.040),(TX-.250,YB+.040,TZ+.110),(-.250,YB+.030,.860),(-.262,YB+.026,.900),(-.262,YB+.004,.930)]); gto('gto_b',[(TX+.166,YB+.045,TZ+.030),(TX+.210,YB+.048,TZ+.020),(.330,YB+.040,.560),(.330,YB+.030,.480),(.320,YB+.026,.440),(.318,YB+.004,.420)])
gto('gto_c',[(-.262,YB+.004,.880),(-.268,YB+.030,.860),(-.300,YB+.034,.700),(-.290,YB+.030,.560),(-.220,YB+.032,.470),(-.080,YB+.030,.440),(-.030,YB+.026,.430),(-.020,YB+.004,.424)])
for i,(x_,z_) in enumerate(((-.262,.930),(.318,.420),(-.262,.880),(-.020,.424))): g(f'grommet_{i}',rv([(0,0),(.0140,0),(.0140,.0030),(.0095,.0060),(.0080,.0120),(0,.0120)],(x_,YB-.0002,z_),'+y',20),'boot_rubber')
g('cable_clips',[fb(x_-.012,x_+.012,YB+.0,YB+.0020,z_-.005,z_+.005) for x_,z_ in((-.250,.800),(-.300,.700),(-.180,.452),(.330,.520))]+[f'torus(.0062,.0016,segs=14,rings=5) | rot({r0},0,{r1}){mv(x_,YB+.032,z_)}' for x_,z_,r0,r1 in((-.251,.850,0,0),(-.300,.700,0,0),(-.150,.452,90,90),(.330,.520,0,0))],'zinc',1)
JX,JZ=.330,.760
g('jbox',pillow(.100,.100,.050,.008,.004,.001,(JX,YB,JZ),'+y',s=4,n=3),'galv',1); g('jbox_cover',plate(.104,.104,.0024,.006,(JX,YB+.0500,JZ),'+y'),'galv',1); g.screws('jbox_scr','pan',[(JX+a*.041,YB+.0524,JZ+b*.041) for a,b in((-1,-1),(1,1),(1,-1),(-1,1))],'+y','screw'); g('switch_plate',plate(.032,.050,.0014,.003,(JX,YB+.0522,JZ),'+y'),'boot_rubber'); g('switch_lever',f'cyl(.0036,.020,segs=12,z0=0){ROT["+y"]} | rot(24,0,0){mv(JX,YB+.0530,JZ-.002)}','steel',1)
g('knockouts',[cyl(.0110,.0016,(JX+.050,YB+.026,JZ+.022),'+x',18),cyl(.0110,.0016,(JX,YB+.026,JZ+.050),'z',18)],'galv',1)
g('conduit',tube(corner([(JX-.050,YB+.026,JZ),(JX-.095,YB+.026,JZ),(JX-.095,YB+.026,TZ-.010),(TX+.122,YB+.026,TZ-.010)],.026,6),.0095,bez=False,s=14),'galv',1); g('conduit_nuts',[f'cyl(.0150,.012,segs=6,axis="x",at=({f(x_)},{f(YB+.026)},{f(z_)})) | add(cyl(.0125,.022,segs=18,axis="x",at=({f(x_)},{f(YB+.026)},{f(z_)})))' for x_,z_ in((JX-.057,JZ),(TX+.133,TZ-.010))],'zinc',1)
g('gland',rv([(0,0),(.0130,0),(.0130,.008),(.0100,.012),(.0080,.022),(0,.022)],(JX,YB+.026,JZ-.050),'-z',18),'boot_rubber')
cord(g,'cord',[(JX,YB+.026,JZ-.068),(JX+.004,YB+.030,.600),(JX+.040,YB+.034,.420),(.4300,YB+.060,.250),(.4350,YB+.080,.090),(.4500,YB+.120,.0080),(.4900,YB+.190,.0050),(.4300,YB+.260,.0050),(.3000,YB+.250,.0052),(.2100,YB+.230,.0110)],.0044,'cord_black'); plug(g,(.158,YB+.222,0),ang=8)
g('cord_ties',[f'torus(.0062,.0012,segs=14,rings=5) | rot(8,0,0){mv(JX+.012,YB+.031,.540)}'],'label_warn'); g('maker_plate',plate(.110,.040,.0010,.003,(-.130,YB,.350),'+y'),'label_alu',1); g.screws('maker_scr','tiny',[(-.130+a*.050,YB+.0010,.350) for a in(-1,1)],'+y','rivet')
g('drain_holes',[cyl(.0040,.0006,(x_,-.0+.02,Z0+.0003),'-z',12) for x_ in(-.3,0,.3)],'black')
g.write()
