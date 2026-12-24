"""Two-handed battle axe: great pierced crescent, smaller rear blade, top spear, copper spiral on an ash haft. mm. Haft along X, head at +X, main edge up (+Z)."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'axe_steel','iron','bronze','silver','steel','copper'}
H=352
def lx(secs): return 'loft(['+','.join(f'({f(x)},{pts(p)})' for x,p in secs)+']) | rot(90,0,0) | rot(0,0,90)'
def lz(secs): return 'loft(['+','.join(f'({f(z)},{pts(p)})' for z,p in secs)+'])'
# ---- haft : oval, swells at the grip and at the butt -------------------------------------------
HS=[(-470,16.5,20.5),(-440,15.2,18.8),(-380,13.6,16.8),(-300,13.8,17.4),(-180,14.2,18.0),(0,14.0,17.6),(200,14.6,18.6),(300,15.4,19.6),(400,15.0,19.0)]
hs=lambda x,o=0,n=28:sel(0,0,sitp(x,HS)[0]+o,sitp(x,HS)[1]+o,n,2.15)
hx=[-470,-440,-410,-380,-340,-300,-260,-220,-180,-140,-100,-60,-20,20,60,100,140,180,220,260,300,340,400]
for n_,a_,b_ in(('a',-470,-410),('b',-140,-20),('c',-20,100),('d',100,220),('e',220,400)): part('haft_'+n_,lx([(x,hs(x)) for x in hx if a_<=x<=b_]),'ash')
def band(n,x,w,o,m='iron',e=1.4): part(n,lx([(x-w/2,hs(x,.1)),(x-w/2+e*.35,hs(x,o*.75)),(x-w/2+e,hs(x,o)),(x+w/2-e,hs(x,o)),(x+w/2-e*.35,hs(x,o*.75)),(x+w/2,hs(x,.1))]),m)
# ---- blades : a lens turned about Y (gives a true curved bevel) trimmed by a drawn outline ------
def lens(cx,cz,R,prof,seg=128): return f'(revolve({pts([(r,-y) for r,y in prof]+[(r,y) for r,y in prof[::-1]])},segs={seg}) | rot(90,0,0) | move({cx},0,{cz}))'
C1=(H-6,-18); R1=196
P1=[(0,13.5),(62,12.4),(78,8.6),(86,5.0),(166,5.0),(171,4.0),(192,1.15),(196,.22)]
o1=[(H-26,16),(H-27,44),(H-36,64),(H-56,84),(H-84,98),(H-112,104),(H-134,102),(H-160,120),(H-130,215),(H,230),(H+120,215),(H+138,132),(H+116,128),(H+88,112),(H+60,88),(H+38,62),(H+28,44),(H+26,16)]
def sm(p,keep):                                        # spline the concave flanks, keep the far corners
    return p
top=spl([(H+26,16),(H+27,42),(H+37,66),(H+60,94),(H+92,118),(H+124,130)],26); bot=spl([(H-26,16),(H-27,42),(H-38,64),(H-60,86),(H-92,99),(H-126,100),(H-158,90)],30)
tz=lambda a:(C1[0]+(R1+4)*math.cos(a),C1[1]+(R1+4)*math.sin(a))
a0=math.atan2(130-C1[1],H+124-C1[0]); a1=math.atan2(90-C1[1],H-158-C1[0]); arc=[tz(a) for a in np.linspace(a0,a1,26)]
o1=list(map(tuple,bot[::-1]))[:0]+list(map(tuple,top))+arc+list(map(tuple,bot[::-1]))
# openwork : three lancet rays and four small quatrefoils
def tear(r0,r1,a,w):
    pc=[(r0,0),(r0+(r1-r0)*.18,w*.55),(r0+(r1-r0)*.55,w),(r0+(r1-r0)*.85,w*.5),(r1,0)]; q=pc+[(r,-s) for r,s in pc[-2:0:-1]]; s_=spl(q,32,True); ca,sa=math.cos(a),math.sin(a); return [(C1[0]+r*ca-s*sa,C1[1]+r*sa+s*ca) for r,s in s_]
foil=lambda x,z,r:[(x+r*(.60+.40*abs(math.cos(2*a)))*math.cos(a),z+r*(.60+.40*abs(math.cos(2*a)))*math.sin(a)) for a in np.linspace(0,2*math.pi,32,endpoint=False)]
D=math.radians; TEAR=[(92,146,D(90),7.2),(98,146,D(71),6.0),(98,146,D(109),6.0)]
FO=[(C1[0]+r*math.cos(D(a)),C1[1]+r*math.sin(D(a)),s) for r,a,s in((108,80.5,5.0),(108,99.5,5.0),(136,62.5,4.6),(136,117,4.6))]
cuts=', '.join([f'exz({pts(tear(*q))},-30,30)' for q in TEAR]+[f'exz({pts(foil(*q))},-30,30)' for q in FO])
part('axe_blade',f'{lens(*C1,R1,P1)} | intersect(exz({pts(o1)},-30,30)) | cut([{cuts}])','axe_steel')
C2=(H-2,10); R2=128; P2=[(0,13),(52,11.8),(60,8.0),(66,4.6),(104,4.6),(108,3.8),(124,1.0),(128,.22)]
t2=spl([(H+24,-16),(H+24,-38),(H+34,-58),(H+56,-76),(H+82,-84)],22); b2=spl([(H-24,-16),(H-24,-38),(H-34,-58),(H-58,-74),(H-90,-76)],22)
a0=math.atan2(-84-C2[1],H+82-C2[0]); a1=math.atan2(-76-C2[1],H-90-C2[0]); arc=[(C2[0]+(R2+4)*math.cos(a),C2[1]+(R2+4)*math.sin(a)) for a in np.linspace(a0,a1,20)]
o2=list(map(tuple,t2))+arc+list(map(tuple,b2[::-1]))
hole=[foil(H-2,-72,7.4),foil(H+24,-77,4.2),foil(H-28,-76,4.2)]
part('rear_blade',f'{lens(*C2,R2,P2,96)} | intersect(exz({pts(o2)},-30,30)) | cut([{", ".join(f"exz({pts(h)},-30,30)" for h in hole)}])','axe_steel')
# ---- socket ---------------------------------------------------------------------------------------
oc=lambda a,b,c=.5:[(a,-b*c),(a,b*c),(a*c,b),(-a*c,b),(-a,b*c),(-a,-b*c),(-a*c,-b),(a*c,-b)]
sk=lambda x,o:oc(20.5+o,27+o)
def sb(n,x,w,o,m,e=1.6): part(n,lx([(H+x-w/2,sk(0,o-e)),(H+x-w/2+e,sk(0,o)),(H+x+w/2-e,sk(0,o)),(H+x+w/2,sk(0,o-e))]),m)
part('socket',lx([(H-52,sk(0,-3.2)),(H-48,sk(0,-.4)),(H-30,sk(0,0)),(H+30,sk(0,0)),(H+42,sk(0,-.4)),(H+46,sk(0,-3.2))]),'axe_steel')
sb('socket_ring_a',-44,8,2.4,'bronze'); sb('socket_ring_b',-35,4,1.4,'silver',1); sb('socket_ring_c',38,8,2.4,'bronze'); sb('socket_ring_d',30,4,1.4,'silver',1)
part('boss',f'union([revolve([(0,0),(19.4,0),(19.4,2.4),(17.4,4.0),(15.8,3.2),(14.6,3.6),(0,3.6)],segs=48) | rot(s*90,0,0) | move({H-2},-s*19.8,0) for s in [-1,1]])','axe_steel'); part('boss_ring',f'union([torus(17.4,1.5,segs=48,rings=8) | rot(90,0,0) | move({H-2},s*23.6,0) for s in [-1,1]])','bronze')
part('boss_studs','union(['+', '.join(f'sphere(1.9,segs=10,rings=6) | move({f(H-2+24.2*math.cos(a))},{s*20.4},{f(24.2*math.sin(a)*.98)})' for s in(-1,1) for a in[D(q) for q in(0,180)])+'])','bronze')
# rows of rivets where blades meet the socket
part('blade_rivets','union(['+', '.join(f'sphere(2.7,segs=10,rings=6) | scale(1,.7,1) | move({f(H+dx)},{s*(13.4 if z>0 else 12.8)},{z})' for s in(-1,1) for z in(33,-31) for dx in(-15,0,15))+'])','bronze')
# spear on top
dm=lambda a,b:[(a,0),(a*.36,b*.36),(0,b),(-a*.36,b*.36),(-a,0),(-a*.36,-b*.36),(0,-b),(a*.36,-b*.36)]
part('spear_base',lx([(H+45,oc(17,22)),(H+48,oc(18.6,24)),(H+54,oc(18.6,24)),(H+58,oc(13,16)),(H+66,oc(10.5,12)),(H+72,oc(11,12.6))]),'axe_steel'); part('spear_ring',lx([(H+60,oc(13.2,15.2)),(H+61.4,oc(15,17.2)),(H+64.6,oc(15,17.2)),(H+66,oc(13.2,15.2))]),'bronze')
part('spear',lx([(H+70,dm(8.4,9)),(H+78,dm(8.6,13)),(H+90,dm(8.4,21)),(H+100,dm(7.8,23)),(H+118,dm(6.6,19)),(H+142,dm(5.0,12.6)),(H+164,dm(3.2,6.4)),(H+178,dm(1.3,1.9)),(H+182,dm(.25,.3))]),'axe_steel')
# ---- langets ------------------------------------------------------------------------------------------
def lang(L_,w):
    o=[(H-46,w)]+[(H-46-L_*u,w*(1-.32*u)+1.5*abs(math.sin(u*math.pi*4))*(1-u)) for u in np.linspace(.06,.88,24)]+[(H-46-L_*.90,w*.98),(H-46-L_*.955,w*.72),(H-46-L_,0)]; o=[(float(a),float(b)) for a,b in o]; return o+[(x,-y) for x,y in o[-2::-1]]
raw('_riv = sphere(3.6,segs=16,rings=8) | scale(1,1,0.66) | add(cyl(5.0,0.9,segs=20,z0=-0.4) | bevel(top_rim,0.3)) | mat("bronze", metallic=1)')
for s,n in((-1,'r'),(1,'l')):
    y0,y1=(-18.0,-12.6) if s<0 else (12.6,18.0); part(f'langet_{n}',f'{"exzf" if s<0 else "exzk"}({pts(lang(210,12.4))}, {y0}, {y1}, 1.0, 1)','axe_steel'); inst('_riv',f'langet_riv_{n}',[(x,s*17.8,0) for x in(288,236,184,132)],[(-90*s,0,0)]*4)
band('band_a',300,9,4.8,'bronze'); band('band_b',118,13,5.0,'iron'); band('band_b1',109.5,3.6,5.6,'bronze',1); band('band_b2',126.5,3.6,5.6,'bronze',1)
# rawhide lashing below the langets
def hel(x0,x1,N,o,per=24,ph=0,sg_=1):
    h=[]
    for i in range(int(N*per)+1): a=sg_*2*math.pi*i/per+ph; x=x0+(x1-x0)*i/(N*per); A,b=sitp(x,HS); e=2.15; p=lambda v,R:R*math.copysign(abs(v)**(2/e),v); h.append((x,p(math.cos(a),A+o),p(math.sin(a),b+o)))
    return h
LASH=hel(74,102,8,1.5); part('lashing',f'sweep(circle2d(1.8,segs=7), {pts(LASH)})','rawhide')
LK=[spl([(88,-16.6,-6),(80,-19.4,-14),(84,-19,-30),(78,-16,-46)],14),spl([(90,-16.6,-6),(96,-19.6,-12),(94,-19,-28),(99,-16,-42)],14)]
part('lash_knot','union([sphere(4.4,segs=14,rings=8) | scale(1.4,.8,1) | move(88,-17.6,-4), torus(3.2,1.7,segs=16,rings=8) | rot(70,20,0) | move(90,-19.4,-6)])','rawhide'); part('lash_tails','union(['+', '.join(f'sweep(circle2d(1.6,segs=7), {pts(q)})' for q in LK)+'])','rawhide')
# copper spiral inlaid along the middle of the haft, with nails
def ribbon(n,x0,x1,N,w,o,th,m,ph=0,sg_=1,pc=1):
    h=hel(x0,x1,N,o,26,ph,sg_); k=(len(h)-1)//pc
    for j in range(pc): part(f'{n}{j}' if pc>1 else n,f'sweep(rect2d({w},{th},r={th*.4},segs=2), {pts(h[j*k:(j+1)*k+1 if j<pc-1 else None])}, up=(1,0,0))',m)
    return h
SPI=hel(-118,66,5.0,.5,26); SW=9
part('spiral_a',f'sweep(rect2d(1.8,{SW},r=.6,segs=2), {pts(SPI[:66])}, up=(1,0,0))','copper'); part('spiral_b',f'sweep(rect2d(1.8,{SW},r=.6,segs=2), {pts(SPI[65:])}, up=(1,0,0))','copper')
nl=[SPI[i] for i in range(6,len(SPI)-3,8)]; part('spiral_nails','union(['+', '.join(f'sphere(1.9,segs=10,rings=6) | move({f(x)},{f(y*1.07)},{f(z*1.06)})' for x,y,z in nl)+'])','iron')
band('band_c',72,6,3.8,'iron'); band('band_d',-126,10,4.4,'iron'); band('band_d1',-133,3.4,5.2,'bronze',1); band('band_d2',-119,3.4,5.2,'bronze',1)
# ---- grip : hide sleeve with crossed lacing ----------------------------------------------------------------
gx_=np.linspace(-412,-136,31)
for q in range(2): part(f'grip_{q}',lx([(x,hs(x,2.4+.5*math.sin(x*.05))) for x in gx_[q*15:q*15+16]]),'leather')
LA=[hel(-402,-146,8,3.6,24,0,1),hel(-402,-146,8,3.6,24,0,-1)]
for j,h in enumerate(LA):
    h=[(x,y*(1+(.07 if (j==0)==(math.sin(2*i*math.pi/24*1.0+.0)>=0) else 0)),z*(1+(.07 if (j==0)==(math.sin(2*i*math.pi/24)>=0) else 0))) for i,(x,y,z) in enumerate(h)]; LA[j]=h
    for q in range(2): m_=len(h)//2; part(f'lace_{"ab"[j]}{q}',f'sweep(rect2d(1.9,5.4,r=.7,segs=2), {pts(h[q*m_:(q+1)*m_+1 if q<1 else None])}, up=(1,0,0))','leather_dark')
for n,x in(('a',-140),('b',-408)): part(f'grip_end_{n}',f'sweep(circle2d(1.9,segs=7), {pts(hel(x-7,x+7,5,3.6))})','cord_linen')
# ---- butt : flared cap, ring, chain and token -----------------------------------------------------------------
band('ferrule',-446,16,3.2,'iron'); band('ferrule_a',-436.6,3.6,4.4,'bronze',1); band('ferrule_b',-455.6,3.6,4.4,'bronze',1)
part('butt_cap',lx([(-503,oc(5,6)),(-499,oc(9,11)),(-492,oc(17,21)),(-482,oc(21,25.4)),(-472,oc(20.4,25)),(-462,oc(18.6,23.4)),(-457,oc(18,22.4))]),'axe_steel'); part('butt_spike',lx([(-548,dm(.4,.4)),(-540,dm(2.6,2.6)),(-520,dm(6,6)),(-507,dm(7.4,7.4)),(-500,dm(7.8,7.8))]),'axe_steel'); part('butt_ring',lx([(-509,oc(8.6,8.6)),(-507.4,oc(10.6,10.6)),(-503.6,oc(10.6,10.6)),(-502,oc(8.6,8.6))]),'bronze')
part('butt_studs','union(['+', '.join(f'sphere(2.4,segs=12,rings=6) | move(-480,{f(p)},{f(q)})' for p,q in((21,0),(-21,0),(0,25.6),(0,-25.6)))+'])','bronze')
part('chain_eye','torus(6.4,1.9,segs=24,rings=8) | rot(90,0,0) | move(-481,0,-31.5)','iron')
CH=[(-481,-42),(-479,-54.5),(-475.4,-66.6),(-470,-78),(-463,-88.6)]
lk=[]
for i,(x,z) in enumerate(CH):
    a=[0,-8,-17,-25,-33][i]; lk.append(f'(torus(5.4,1.45,segs=20,rings=8) | rot(90,0,0) | scale(.78,1,1.36) | rot(0,0,{90 if i%2==0 else 0}) | rot(0,{a},0) | move({x},0,{z}))')
part('chain','union(['+', '.join(lk[::2])+'])','iron'); part('chain_b','union(['+', '.join(lk[1::2])+'])','iron')
part('token','cy(16,-1.7,1.7,-452.4,-108.6,48) | bevel(all,.7,segs=2) | cut(cy(2.5,-5,5,-458.6,-97.6,16))','bronze'); part('token_rim','union([torus(14.6,.9,segs=48,rings=6) | rot(90,0,0) | move(-452.4,s*1.8,-108.6) for s in [-1,1]])','bronze')
part('token_loop','torus(4.6,1.2,segs=20,rings=8) | rot(0,90,0) | rot(0,-32,0) | move(-459.4,0,-94.6)','iron')
if __name__=='__main__': out(os.path.dirname(os.path.abspath(__file__))+'/battle_axe.sculta')
