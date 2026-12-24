# tubular barn lantern (hurricane lamp), lit: soldered tank with raised lettering, side air tubes, perforated crown, wire guard, bail
import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common')); sys.path.insert(0,os.path.expanduser('~/kit'))
from hg import *
from glyphs import word,glyph
g=G(); c_,s_=math.cos,math.sin
def pol(r,a,z): return (r*c_(math.radians(a)),r*s_(math.radians(a)),z)
def ringp(R,r,z,n=48,k=6): return f'torus({f(R)},{f(r)},segs={n},rings={k}){mv(0,0,z)}'
# ---------- tank
g('tank_body',rv([(0,.0060),(.070,.0060),(.0725,.0030),(.0725,0),(.0780,0),(.0800,.0035),(.0800,.0065),(.0790,.0080),(.0835,.0105),(.0848,.0140),(.0848,.0440),(.0835,.0480),(.0800,.0500)],n=64)+'' if 0 else rv([(0,.0060),(.070,.0060),(.0725,.0030),(.0725,0),(.0780,0),(.0800,.0035),(.0800,.0065),(.0790,.0080),(.0835,.0105),(.0848,.0140),(.0848,.0440),(.0835,.0480),(.0800,.0500),(0,.0500)],n=64),'paint_red')
g('tank_bead_low',ringp(.0846,.0014,.0145,64),'paint_red'); g('tank_bead_top',ringp(.0838,.0020,.0465,64),'paint_red')
g('tank_dome',rv([(0,.0480),(.0815,.0480),(.0812,.0510),(.0770,.0548),(.0690,.0590),(.0600,.0625),(.0560,.0635),(.0545,.0655),(.0520,.0660),(.0480,.0690),(.0330,.0715),(0,.0715)],n=64),'paint_red')
g('tank_solder',ringp(.0812,.0019,.0500,64),'solder',1); g('tank_seam',f'box(.0050,.0016,.0310,at=(0,.0850,.0292))','solder',1)
R_=.0846
for t,h,z,fn in(('GALEHAVEN',.0105,.0315,'BarlowCondensed-Bold'),('No. 2 STORM',.0062,.0200,'BarlowCondensed-Bold')):
    from glyphs import outline
    A=[outline(c,h,fn,2)[1]+.0014 for c in t]; x=-sum(A)/2
    for i,(c,a) in enumerate(zip(t,A)):
        s,_=glyph(c,h,.0014,fn,2); xm=x+a/2; x+=a
        if s: g(f'emb_{t[:2].strip()}_{i}',s+f' | rot(90,0,0) | move(0,{f(-R_+.0003)},{f(z)}) | rot(0,0,{math.degrees(xm/R_):.3f})','paint_red')
g('emb_frame',[ringp(.0847,.0007,z,64) for z in(.0255,)],'paint_red') if 0 else None
# filler neck, cap and chain
fa=-38; fx,fy,_=pol(.0610,fa,0); T=lambda e:e+f' | rot(0,16,{fa}){mv(fx,fy,.0610)}'
g('fill_neck',T(rv([(0,-.004),(.0145,-.004),(.0145,.0030),(0,.0030)],n=28)),'brass',1)
g('fill_cap',T(cut(rv([(0,.0030),(.0158,.0030),(.0162,.0045),(.0162,.0100),(.0150,.0118),(.0100,.0124),(.0085,.0140),(0,.0143)],n=40),un([cyl(.0008,.02,(.0166*c_(k*math.pi/16),.0166*s_(k*math.pi/16),.0),n=5) for k in range(32)]))),'brass',1); g('fill_gasket',T(rv([(.0130,.0022),(.0156,.0022),(.0156,.0032),(.0130,.0032),(.0130,.0022)],n=28)),'rubber')
for k in range(9):
    q=k/8; a=fa+26*q; p=pol(.0610+.012*q,a,.0720-.0125*q-.003*s_(q*3.14)); g(f'chain_{k}',f'torus(.0024,.0006,segs=12,rings=5) | rot({90*(k%2)},0,{a+90}){mv(*p)}','brass',1)
# ---------- burner
g('burn_collar',rv([(0,.0690),(.0330,.0690),(.0345,.0705),(.0345,.0745),(.0310,.0765),(0,.0765)],n=44),'brass',1); g('burn_knurl',cut(rv([(.0,.0750),(.0300,.0750),(.0300,.0810),(0,.0810)],n=44),un([cyl(.0009,.02,(.0304*c_(k*math.pi/22),.0304*s_(k*math.pi/22),.074),n=5) for k in range(44)])),'brass',1)
g('burn_gallery',cut(rv([(.0270,.0800),(.0300,.0810),(.0430,.0890),(.0450,.0905),(.0450,.0925),(.0425,.0925),(.0285,.0838),(.0270,.0820),(.0270,.0800)],n=48),un([f'cyl(.0017,.02,segs=8,z0=-.01) | rot(0,-28,0){mv(.0360,0,.0855)} | rot(0,0,{k*15})' for k in range(24)])),'brass',1)
g('globe_plate',cut(rv([(.0180,.0925),(.0440,.0925),(.0470,.0945),(.0470,.0975),(.0452,.0975),(.0440,.0950),(.0180,.0945),(.0180,.0925)],n=52),un([f'cyl(.0019,.02,segs=8,z0=.085){mv(*[v for v in pol(r,k*360/n+o,0)])}' for r,n,o in((.0385,28,0),(.0325,24,4),(.0265,18,0)) for k in range(n)])),'tin',1)
g('burn_cone',cut(rv([(.0215,.0925),(.0232,.0935),(.0225,.0985),(.0190,.1050),(.0130,.1095),(.0118,.1090),(.0178,.1040),(.0212,.0980),(.0215,.0925)],n=40),'box(.0185,.0060,.03,at=(0,0,.105))',un([f'cyl(.0013,.05,segs=7,axis="x",at=(0,0,.0965)) | rot(0,0,{k*18+9})' for k in range(10)])),'brass',1)
g('wick_tube',cut('box(.0168,.0050,.0340,at=(0,0,.0905))','box(.0152,.0034,.05,at=(0,0,.10))'),'brass',1); g('wick',f'box(.0150,.0032,.0400,at=(0,0,.0900)) | bevel(vertical,.0008)','wick')
ka=20; kn=lambda e:e+f' | rot(0,0,{ka-0})'
g('wick_shaft',kn('cyl(.0015,.0700,segs=10,axis="x",at=(.0450,0,.0850))'),'brass',1); g('wick_knob',kn(cut(rv([(0,0),(.0088,0),(.0094,.0008),(.0094,.0026),(.0088,.0034),(.0030,.0036),(.0030,.0060),(0,.0060)],(.0780,0,.0850),'+x',28),un([cyl(.0009,.02,(.0760,.0097*c_(k*math.pi/10),.0850+.0097*s_(k*math.pi/10)),'+x',5) for k in range(20)]))),'brass',1)
# ---------- globe with bead rims, both walls
out=[(.0385,.0962),(.0402,.0966),(.0404,.0985),(.0398,.1005),(.0445,.1070),(.0510,.1170),(.0550,.1290),(.0562,.1410),(.0545,.1540),(.0500,.1680),(.0440,.1810),(.0392,.1905),(.0368,.1975),(.0366,.2030),(.0374,.2042),(.0372,.2056),(.0354,.2058)]
g('globe',rv(out+[(r-.0019,z) for r,z in out[-3:2:-1]]+[(.0385,.0962)],n=56),'glass')
# ---------- flame
g('flame_outer',f'loft([{",".join(f"({f(z)},{P([(w*c_(a)+ox,d*s_(a)) for a in [2*math.pi*k/20 for k in range(20)]])})" for z,w,d,ox in((.1085,.0066,.0024,0),(.1100,.0084,.0040,0),(.1130,.0098,.0056,0),(.1170,.0102,.0062,.0002),(.1220,.0092,.0058,.0006),(.1280,.0070,.0046,.0010),(.1340,.0046,.0032,.0010),(.1400,.0024,.0018,.0004),(.1455,.0004,.0004,-.0004)))}])','flame'); g('flame_core',f'loft([{",".join(f"({f(z)},{P([(w*c_(a)+ox,d*s_(a)) for a in [2*math.pi*k/16 for k in range(16)]])})" for z,w,d,ox in((.1090,.0060,.0018,0),(.1120,.0066,.0032,0),(.1160,.0062,.0036,.0002),(.1220,.0048,.0030,.0006),(.1280,.0026,.0018,.0009),(.1325,.0003,.0003,.0009)))}])','flame_core')
# ---------- side tubes with pressed ribs, brackets
for s,n in((-1,'l'),(1,'r')):
    raw=[tuple(a) for a in crp([(s*.0700,0,.0520),(s*.0820,0,.0590),(s*.0893,0,.0720),(s*.0903,0,.0950),(s*.0903,0,.1500),(s*.0893,0,.1880),(s*.0835,0,.2140),(s*.0690,0,.2340),(s*.0490,0,.2425),(s*.0300,0,.2445)],.002)]; q=[raw[0]]
    for p in raw:
        if math.dist(p,q[-1])>.0076: q.append(p)
    q[-1]=raw[-1]; m=len(q)//2
    prof=P([(.0068*math.copysign(abs(c_(a))**.8,c_(a)),.0098*math.copysign(abs(s_(a))**.8,s_(a))) for a in [2*math.pi*k/14 for k in range(14)]])
    for k,(a,b) in enumerate(((0,m+1),(m,len(q)))): g(f'tube_{n}_{k}',f'sweep({prof},{P(q[a:b])},up=(0,1,0))','paint_red')
    g(f'tube_flange_{n}',rv([(0,0),(.0150,0),(.0152,.0012),(.0115,.0030),(.0105,.0050),(0,.0050)],(0,0,0),n=26)+rt(0,s*28,0)+mv(s*.0750,0,.0548),'paint_red'); g(f'tube_solder_{n}',f'torus(.0106,.0013,segs=26,rings=6)'+rt(0,s*40,0)+mv(s*.0785,0,.0592),'solder',1)
    g(f'tube_band_{n}',[f'extrude2d(rect2d(.0170,.0225,r=.007,segs=3),0,.0045){mv(s*.0903,0,z)}' for z in(.0900,.1640)],'tin',1)
    g(f'ear_{n}',f'extrude2d(slot2d(.0190,.0100,segs=6),0,.0016) | rot(0,90,0){mv(s*.0955-.0008,0,.2010)}','tin',1); g(f'ear_plate_{n}',fb(s*.0905-.0060,s*.0905+.0060,-.0020,.0020,.1990,.2030),'tin',1)
    g(f'ear_rivet_{n}',rv([(0,0),(.0034,0),(.0032,.0012),(0,.0024)],(s*.0963,0,.1960),'+x' if s>0 else '-x',14),'tin',1)
g('cross_bar',[fb(-.0880,-.0445,-.0030,.0030,.0950,.0962),fb(.0445,.0880,-.0030,.0030,.0950,.0962)],'tin',1)
# globe guard wires: two hoops and four crossing uprights
def gr(z):
    for (r0,z0),(r1,z1) in zip(out,out[1:]):
        if z0<=z<=z1 and z1>z0: return r0+(r1-r0)*(z-z0)/(z1-z0)
    return .04
g('guard_hoops',[ringp(gr(z)+.0030,.0010,z,52,6) for z in(.1200,.1700)],'tin',1)
for k in range(4):
    a0=45+k*90; g(f'guard_wire_{k}',tube([pol((max(gr(z),.0415)+.0042) if z<.190 else .0457-.0028*(z-.190)/.0100,a0+(z-.0975)*260*(1 if k%2 else -1),z) for z in [.0955+i*.0066 for i in range(17)]],.0010,bez=False,s=6),'tin',1)
g('guard_clips',[f'box(.0030,.0060,.0040) | move({f(gr(z)+.0036)},0,{f(z)}) | rot(0,0,{45+k*90+(z-.0975)*260*(1 if k%2 else -1):.2f})' for k in range(4) for z in(.1200,.1700)],'solder',1)
# ---------- chimney, crown, cap
g('hood_skirt',rv([(.0350,.2050),(.0420,.2000),(.0438,.2004),(.0438,.2020),(.0400,.2060),(.0360,.2120),(.0330,.2230),(.0318,.2230),(.0345,.2115),(.0350,.2050)],n=48),'tin',1)
g('hood_chamber',cut(rv([(0,.2220),(.0345,.2220),(.0360,.2240),(.0360,.2560),(.0345,.2580),(0,.2580)],n=52),un([f'cyl(.0023,.02,segs=8,axis="x",at=(.0360,0,{f(z)})) | rot(0,0,{f(k*15+o)})' for z,o in((.2300,0),(.2370,7.5),(.2440,0),(.2510,7.5)) for k in range(24)])),'paint_red')
g('hood_inner',cyl(.0325,.0330,(0,0,.2235),n=40),'soot'); g('hood_beads',[ringp(.0360,.0014,z,52) for z in(.2235,.2565)],'paint_red')
g('hood_cap',rv([(.0290,.2580),(.0400,.2560),(.0428,.2545),(.0440,.2552),(.0436,.2570),(.0370,.2640),(.0270,.2715),(.0170,.2760),(.0080,.2785),(0,.2790),(0,.2600),(.0290,.2600)],n=52),'paint_red'); g('hood_cap_ribs',[f'box(.0220,.0024,.0022) | rot(0,37,0){mv(.0330,0,.2680)} | rot(0,0,{k*30+15})' for k in range(12)],'paint_red')
g('lift_stem',cyl(.0026,.0140,(0,0,.2770),n=12),'tin',1); g('lift_spring',tube([(.0048*c_(k*math.pi/5),.0048*s_(k*math.pi/5),.2788+k*.00019) for k in range(46)],.0008,bez=False,s=5),'steel',1); g('lift_ring',f'torus(.0088,.0014,segs=28,rings=7) | rot(90,0,18){mv(0,0,.2985)}','steel',1); g('lift_washer',rv([(0,0),(.0068,0),(.0068,.0010),(0,.0014)],(0,0,.2872),n=20),'tin',1)
# globe tilt lever on the right tube
g('lever',tube(crp([(.0830,-.0115,.1180),(.0980,-.0120,.1180),(.1040,-.0130,.1080),(.1060,-.0140,.0880),(.1085,-.0150,.0780)],.006),.0013,bez=False,s=7),'steel',1); g('lever_tab',f'extrude2d(slot2d(.0190,.0090,segs=6),0,.0012) | rot(0,90,0) | rot(0,-12,0){mv(.1085,-.0152,.0700)}','brass',1); g('lever_clip',f'box(.0060,.0040,.0080,at=(.0905,-.0115,.1180))','tin',1)
# ---------- bail handle (moves): hooks through the ears
bz=.2040; pts=[(-.0990,0,bz)]+[(-.0992*c_(a),0,bz+.012+.150*s_(a)) for a in [math.radians(v) for v in range(4,177,8)]]+[(.0990,0,bz)]
g('bail_wire',tube(crp(pts,.012),.0017,bez=False,s=8),'steel',1); g('bail_hooks',[tube([(s*(.0940+.0052*c_(a)),0,bz+.0052*s_(a)) for a in [math.radians(v) for v in range(20,-200,-22)]],.0016,bez=False,s=7) for s in(-1,1)],'steel',1)
g('bail_grip',f'sweep(circle2d(.0085,segs=18),{P([(x,0,bz+.012+.150*math.sqrt(max(0,1-(x/.0992)**2))) for x in [-.036+i*.006 for i in range(13)]])},scales=[.72,.92,1,1.04,1,.92,.72])','wood'); g('bail_caps',[cyl(.0066,.0030,(0,0,-.0015),n=16)+rt(0,s*68,0)+mv(s*.0372,0,bz+.012+.150*math.sqrt(1-(.0372/.0992)**2)) for s in(-1,1)],'brass',1)
# ---------- paper tag on a string, tied to the left tube
g('tag_string',[tube(crp([(-.0905,-.0105,.1790),(-.1000,-.0100,.1780),(-.1010,.0060,.1785),(-.0905,.0110,.1790),(-.0800,.0050,.1795),(-.0800,-.0070,.1792),(-.0905,-.0112,.1788)],.006),.0008,bez=False,s=5),tube(crp([(-.0920,-.0118,.1785),(-.0945,-.0150,.1700),(-.0950,-.0155,.1600)],.006),.0007,bez=False,s=5)],'string')
tg=f' | rot(90,0,0) | rot(0,7,-14){mv(-.0955,-.0165,.1390)}'
g('tag_card',f'extrude2d({P([(-.0130,-.0240),(.0130,-.0240),(.0130,.0160),(.0070,.0240),(-.0070,.0240),(-.0130,.0160)])},0,.0006,holes=[circle2d(.0020,at=(0,.0190),segs=12)])'+tg,'tag'); g('tag_eyelet',rv([(.0019,-.0004),(.0040,-.0004),(.0040,.0010),(.0019,.0010),(.0019,-.0004)],(0,.0190,0),n=16)+tg,'brass',1)
g.write()
