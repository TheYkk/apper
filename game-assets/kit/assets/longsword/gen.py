"""Knightly longsword with its tooled scabbard and belt. mm. Blade along +X, cross guard at x=0, scabbard lies below."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'blade','gilt','steel','silver','iron'}
def lx(secs): return 'loft(['+','.join(f'({f(x)},{pts(p)})' for x,p in secs)+']) | rot(90,0,0) | rot(0,0,90)'
# ---- blade : two edges, long fuller, flattened diamond toward the point -------------------
LB=905
WT=[(-6,25.6),(0,25.6),(200,23.2),(450,20.0),(650,16.8),(780,13.6),(850,10.2),(885,5.8),(900,2.2),(905,.35)]
TT=[(-6,3.5),(300,3.1),(600,2.6),(800,2.3),(870,1.9),(900,.9),(905,.25)]
FE=600                                         # fuller end
def bw(x): return sitp(x,WT)[0]
def fw(x): return max(bw(x)*.36*min(1,max(0,(FE+34-x)/60))**.5,.02) if x<FE+34 else bw(x)*.30
def blade(x):
    w=bw(x); t=sitp(x,TT)[0]; g=min(1,max(0,(FE-x)/45)); k=max(fw(x),w*.12) if g>0 else w*.30
    yr=t*(g+(1-g)*.72); d=1.75*g; pr=[(0,-w),(t*.60,-w*.66),(yr,-k),(yr-d*.72 if g else t*.86,-k*.58),(t-d,0)]
    r=pr+[(a,-b) for a,b in pr[-2::-1]]; return r+[(-a,b) for a,b in r[-2:0:-1]]
xs=[-6,4,12]+list(np.arange(40,561,40))+[575,590,600,615,634,660,700,740,780,810,835,855,872,885,893,899,903,905]
for n,a,b in(('a',-9,160),('b',160,320),('c',320,480),('d',480,634),('e',634,780),('f',780,999)): part(f'blade_{n}',lx([(x,blade(x)) for x in xs if a<=x<=b]),'blade')
# ---- cross guard : quillons sweep toward the blade ----------------------------------------
GZ=[(0,9.5,12.5),(14,9.2,12.0),(24,6.4,8.2),(50,5.6,6.6),(80,6.0,6.6),(96,7.6,7.8),(104,8.6,8.6),(108,8.0,8.0)]
gx=lambda z:-7+24*(abs(z)/110)**2.1
octa=lambda a,b,cx=0,c=.45:[(cx+a,-b*c),(cx+a,b*c),(cx+a*c,b),(cx-a*c,b),(cx-a,b*c),(cx-a,-b*c),(cx-a*c,-b),(cx+a*c,-b)]
zs=[-108,-104,-96,-88,-80,-65,-50,-37,-24,-19,-14,-7,0,7,14,19,24,37,50,65,80,88,96,104,108]
part('guard','loft(['+','.join(f'({z},{pts(octa(*sitp(abs(z),GZ),gx(z)))})' for z in zs)+'])','steel')
ec=[(-17,-15),(-17,15),(2,17),(8,13),(16,10.5),(26,5.5),(36,0),(26,-5.5),(16,-10.5),(8,-13),(2,-17)]
part('ecusson',f'exzb({pts(ec)}, -13.4, 13.4, 1.6, 2) | cut(box(80,8.2,53,at=(45,0,0))) | cut(cy(5.6,-16,-12.7,-3.5,0,20)) | cut(cy(5.6,12.7,16,-3.5,0,20))','steel')
part('ecusson_frame','union(['+', '.join(f'sweep(circle2d(1.05,segs=8), {pts([(a*.86+.6,s*13.3,b*.84) for a,b in ec])}, closed=true)' for s in(-1,1))+'])','gilt')
part('guard_gems',f'union([sphere(5.0,segs=24,rings=12) | scale(1,.62,1) | move(-3.5,s*13.2,0) for s in [-1,1]])','garnet'); part('guard_gem_rims','union([torus(5.3,1.1,segs=28,rings=8) | rot(90,0,0) | move(-3.5,s*13.5,0) for s in [-1,1]])','gilt')
def rg(z,r,w): return f'torus({r},{w},segs=18,rings=6) | scale(1,1.02,1.1) | rot(0,{f(math.degrees(math.atan2(gx(z+1)-gx(z-1),2)))},0) | move({f(gx(z))},0,{z})'
part('guard_rings','union(['+', '.join(rg(s*z,r,w) for s in(-1,1) for z,r,w in((27,6.9,1.5),(31.4,6.4,1.1),(88,6.7,1.3),(92.2,7.1,1.1)))+'])','gilt')
for s,n in((-1,'lo'),(1,'hi')):
    cx=f(gx(109)+1.5); part(f'finial_{n}',f'union([sphere(6.6,segs=18,rings=12) | scale(1,.92,1) | move({cx}+dx,0,{s}*(115+dz)) for (dx,dz) in [(-7.4,0),(7.4,0),(0,7.6),(0,-3)]])','steel'); part(f'finial_boss_{n}',f'union([cy(4.2,-8.4,8.4,{cx},{s*117},20) | bevel(all,1.4,segs=2), sphere(2.7,segs=14,rings=8,at=({cx},0,{s*131})), sphere(2.0,segs=12,rings=8,at=({cx}-15,0,{s*115})), sphere(2.0,segs=12,rings=8,at=({cx}+15,0,{s*115}))])','gilt')
# ---- grip ---------------------------------------------------------------------------------
GT=[(-228,11.0,12.2),(-200,12.2,13.8),(-160,13.2,15.4),(-126,14.4,17.2),(-90,14.0,16.8),(-50,13.4,16.2),(-18,13.2,16.6)]
gs=lambda x,o=0:sel(0,0,sitp(x,GT)[0]+o,sitp(x,GT)[1]+o,28,2.2)
ris=[-24.5,-37,-52,-67,-82,-97,-112]; bump=lambda x:max([1.5*math.exp(-((x-r)/1.9)**2) for r in ris])
gxs=sorted(set([-18,-120]+[r+d for r in ris for d in(-3.6,-1.7,0,1.7,3.6)]+[(a+b)/2 for a,b in zip(ris[:-1],ris[1:])])); gxs=[x for x in gxs if -120<=x<=-18]
part('grip_leather',lx([(x,gs(x,.3+bump(x))) for x in gxs]),'leather')
def band(n,x,w,o,m,e=1.2,s=gs): part(n,lx([(x-w/2,s(x,o*.2)),(x-w/2+e*.35,s(x,o*.8)),(x-w/2+e,s(x,o)),(x+w/2-e,s(x,o)),(x+w/2-e*.35,s(x,o*.8)),(x+w/2,s(x,o*.2))]),m)
band('collar_top',-18.6,5,3.0,'gilt'); band('ring_mid',-126,7,4.6,'steel',2); band('ring_mid_a',-121,3,3.2,'gilt'); band('ring_mid_b',-131,3,3.2,'gilt'); band('collar_low',-226,7,3.0,'gilt')
part('ring_mid_beads','union(['+', '.join(f'sphere(1.55,segs=8,rings=5) | move(-126,{f(a)},{f(b)})' for a,b in sel(0,0,18.7,21.5,22,2.2))+'])','gilt')
part('grip_core',lx([(x,gs(x,-.9)) for x in np.linspace(-226,-128,9)]),'void')
WIRE=[]; N=26; per=16; x0,x1=-221.0,-134.8
for i in range(N*per+1): a=2*math.pi*i/per; x=x0+(x1-x0)*i/(N*per); A,b=sitp(x,GT); WIRE.append((x,(A+.75)*math.cos(a),(b+.75)*math.sin(a)))
k=len(WIRE)//4
for i in range(4): part(f'wire_{i}',f'sweep(circle2d(1.62,segs=6), {pts(WIRE[i*k:(i+1)*k+1 if i<3 else None])})','silver')
for n,x in(('a',-219.6),('b',-135.6)): band(f'turk_{n}',x,6.4,3.7,'silver',2.4)
# ---- wheel pommel ---------------------------------------------------------------------------
PX=-257
part('pommel',f'revolve([(0,-13.2),(15.6,-13.2),(16.2,-15.2),(18.8,-15.2),(20.2,-12.4),(25.6,-9.6),(29.0,-6.6),(30.0,-3.4),(30.0,3.4),(29.0,6.6),(25.6,9.6),(20.2,12.4),(18.8,15.2),(16.2,15.2),(15.6,13.2),(0,13.2)],segs=56) | rot(90,0,0) | move({PX},0,0)','steel')
part('pommel_neck',lx([(-236,sel(0,0,9.6,14,28,2.2)),(-231,sel(0,0,10.6,13.4,28,2.2)),(-227,sel(0,0,12,13.8,28,2.2))]),'steel')
part('pommel_enamel',f'union([cy(14.6,s*13.9-.9,s*13.9+.9,{PX},0,40) for s in [-1,1]])','enamel')
star=[(PX+(12.6 if i%2==0 else 5.2)*math.cos(i*math.pi/6+math.pi/2),(12.6 if i%2==0 else 5.2)*math.sin(i*math.pi/6+math.pi/2)) for i in range(12)]
part('pommel_star','union(['+', '.join(f'exzb({pts(star)}, {a}, {b}, 0.5, 1)' for a,b in((-15.7,-14),(14,15.7)))+'])','gilt'); part('pommel_star_gem',f'union([sphere(3.0,segs=18,rings=10) | scale(1,.7,1) | move({PX},s*15.8,0) for s in [-1,1]])','garnet')
part('pommel_beads','union(['+', '.join(f'sphere(1.7,segs=8,rings=5) | move({f(PX+23.1*math.cos(a))},{s*11.5},{f(23.1*math.sin(a))})' for s in(-1,1) for a in np.linspace(0,2*math.pi,20,endpoint=False))+'])','gilt')
part('pommel_rim',f'pipe(30.7,28.6,2.4,segs=56) | bevel(all,.5) | rot(90,0,0) | move({PX},0,0)','gilt')
part('pein_block',f'loft([(0,{pts(sel(0,0,8,7,16,3))}),(3,{pts(sel(0,0,8,7,16,3))}),(6.4,{pts(sel(0,0,4.6,4.2,16,2.4))}),(8.4,{pts(sel(0,0,1.6,1.6,16,2))})]) | rot(0,-90,0) | move({PX-29},0,0)','gilt')
# ---- scabbard --------------------------------------------------------------------------------
DZ=-118; SX=48; SC=[(0,9.2,31.6),(300,8.6,28.6),(600,7.6,24.0),(800,6.8,19.4),(905,6.0,13.6),(925,5.6,11)]
def sy(x,o=0,n=36): a,b=sitp(x,SC); return [(p,q+DZ) for p,q in sel(0,0,a+o,b+o,n,1.75)]
sl=lambda xs_,o:lx([(SX+x,sy(x,o if not callable(o) else o(x))) for x in xs_])
sx=[4,60,118,140,180,220,260,300,340,372,400,440,480,520,560,600,640,680,720,760,800,840,900]
for n,a,b in(('a',0,300),('b',300,600),('c',600,999)): part(f'scab_{n}',sl([x for x in sx if a<=x<=b],0),'scab_leather')
part('scab_void',f'box(3,9,46,at=({SX+.6},0,{DZ}))','void')
def scal(x0,x1,n,amp,W,dirn=1):
    "scalloped edge polyline from z=-W..W, returns cutter polygon"
    p=[]
    for i in range(n):
        for u in np.linspace(0,1,7,endpoint=False): z=-W+2*W*(i+u)/n; p.append((x0+dirn*amp*math.sin(math.pi*u)*(1.6 if abs(i-(n-1)/2)<.6 else 1),z))
    p.append((x0,W)); return p+[(x1,W),(x1,-W)]
def mount(n,a,b,o,edges,mat='steel',extra=''):
    e=f'{sl(list(np.linspace(a,b,6)),o)} | cut({sl([a-6,(a+b)/2,b+6],.02)})'
    for p in edges: e+=f' | cut(exz({pts([(SX+x,z+DZ) for x,z in p])},-40,40))'
    part(n,e+extra,mat)
mount('locket',0,96,1.7,[scal(82,120,5,9,36)]); band_=lambda n,x,w,o,m='gilt',e=1.0:part(n,sl([x-w/2,x-w/2+.01+e*.4,x-w/2+e,x+w/2-e,x+w/2-e*.4,x+w/2],lambda q,x=x,w=w:o*(.4 if abs(abs(q-x)-w/2)<.05 else (.85 if abs(q-x)>w/2-e*.7 else 1))),m)
band_('locket_lip',1.6,4.4,3.4); band_('locket_bead',14,3,3.2); band_('locket_bead2',46,3,3.2)
mount('mid_mount',268,344,1.7,[scal(280,200,5,-8,36,1),scal(332,400,5,8,36)]); band_('mid_bead',300,3,3.2); band_('mid_bead2',312,3,3.2)
raw('_op = ['+', '.join(f'exz({pts([(SX+x+dx,DZ+z) for dx,z in q])},-40,40)' for x,s in((800,1),(828,.86),(852,.74)) for q in [[(s*(11*math.cos(a)*(.62+.38*abs(math.cos(2*a)))),s*(11*math.sin(a)*(.62+.38*abs(math.cos(2*a))))) for a in np.linspace(0,2*math.pi,28,endpoint=False)]])+']')
mount('chape',770,918,1.8,[scal(784,700,5,-10,34)],extra=' | cut(_op)'); part('chape_back',sl([790,820,850,880,905],.35),'scab_leather')
band_('chape_bead',878,3.2,3.2); part('chape_tip',lx([(SX+912,sy(912,2.2)),(SX+918,sy(918,3.4)),(SX+924,sy(922,2.6)),(SX+930,sy(925,-1.4)),(SX+934,[(p*.5,(q-DZ)*.4+DZ) for p,q in sy(925,-1)])]),'gilt'); part('chape_ball',f'sphere(5.4,segs=20,rings=12,at=({SX+937},0,{DZ})) | add(sphere(2.6,segs=14,rings=8,at=({SX+943},0,{DZ})))','gilt')
gems=[(30,0,1.0),(306,16.5,.62),(306,-16.5,.62),(306,0,.62)]
for i,(x,z,s) in enumerate(gems):
    y=-(sitp(x,SC)[0]*(1-abs(z/sitp(x,SC)[1])**1.75)**(1/1.75)+1.4); part(f'scab_gem_{i}',f'sphere({6*s},segs=22,rings=12) | scale(1.2,.6,1) | move({SX+x},{f(y)},{DZ+z})','garnet' if i in(0,3) else 'lapis'); part(f'scab_gem_rim_{i}',f'torus({6.4*s},{1.5*s},segs=28,rings=8) | rot(90,0,0) | scale(1.18,1,1) | move({SX+x},{f(y)},{DZ+z})','gilt')
part('locket_studs',f'union([sphere(1.9,segs=12,rings=8) | move({SX}+x,-9.8,{DZ}+z) for x in [22,38] for z in [-11,11]] )','gilt'); part('chape_nails',f'union([sphere(1.5,segs=8,rings=5) | move({SX}+x,-8.4,{DZ}+z) for (x,z) in [(792,0),(814,6),(814,-6),(840,5),(840,-5),(866,0)]])','gilt')
# suspension lugs and rings (upper edge)
for i,x in enumerate((24,306)):
    top=DZ-sitp(x,SC)[1]; part(f'lug_{i}',f'rbox(13,6,9,1.6,{SX+x},0,{f(top-3)},2) | cut(cx(2.5,{SX+x-20},{SX+x+20},0,{f(top-3.6)},16))','gilt'); part(f'lug_ring_{i}',f'torus(8.4,1.7,segs=30,rings=10) | rot(0,90,0) | scale(1,.8,1) | rot(0,0,90) | rot(0,{-8+i*20},0) | move({SX+x},0,{f(top-10.5)})','steel')
# ---- belt ----------------------------------------------------------------------------------------
PATH={}
def strap(n,p,w=17,th=2.8,m='belt',N=40): q=spl(p,N); PATH[n]=q; part(n,f'sweep(rect2d({w},{th},r=.8,segs=2), {pts(q)}, up=(0,1,0))',m)
xa,xb=SX+24,SX+306; za=DZ-31.4-10.5; zb=DZ-28.5-10.5
strap('belt_a',[(xa,0,za-5),(xa+3,-3,za-22),(xa+22,-5,za-44),(xa+62,-3,za-58),(xa+110,0,za-62),(xa+158,-2,za-59),(xa+206,-4,za-46),(xb-32,-4,zb-32),(xb-8,-2,zb-18),(xb,0,zb-5)],18,2.8,'belt',44)
strap('belt_b',[(xa-4,0,za-5),(xa-10,3,za-24),(xa-2,4,za-54),(xa+36,3,za-84),(xa+100,2,za-98),(xa+170,2,za-99),(xa+250,3,za-92),(xa+330,2,za-72),(xa+400,0,za-58)],18,2.8,'belt',44)
part('belt_loops',f'union([rbox(18,7.4,12,1.6,{f(xa-1)},0,{f(za-8)},2) | rot(0,0,0), rbox(18,7.4,12,1.6,{f(xb-1)},0,{f(zb-8)},2)])','belt'); part('belt_rivets',f'union([cy(2.4,-5.0,5.0,x,z,14) | bevel(all,1.0,segs=2) for (x,z) in [({f(xa-6)},{f(za-8)}),({f(xa+4)},{f(za-8)}),({f(xb-6)},{f(zb-8)}),({f(xb+4)},{f(zb-8)})]])','gilt')
def on(n,u,side=-1,off=0):
    "point and in-plane angle on a strap at fraction u"
    p=PATH[n]; i=min(int(u*(len(p)-1)),len(p)-2); d=p[i+1]-p[i]; return p[i][0],p[i][1]+side*off,p[i][2],-math.degrees(math.atan2(d[2],d[0]))
x,y,z,a=on('belt_b',.955); T_=lambda e:f'({e}) | rot(0,{f(a)},0) | move({f(x)},{f(y)},{f(z)})'
part('buckle',T_('exzb(rect2d(30,32,r=7,segs=5) | cut2d(rect2d(20,21.6,at=(1.2,0),r=3.4,segs=4)), -3.4, 2.6, 1.2, 2) | move(15,0,0)'),'gilt'); part('buckle_pin',T_('union([cz_ for cz_ in []])' if 0 else 'cyl(2.0,27,segs=14,at=(4.6,0,0)) | add(rbox(26,3.2,4.0,1.2,16,-3.6,0,2))'),'steel')
part('buckle_plate',T_('exzb([(-26,-6),(-22,-9.6),(2,-9.6),(2,9.6),(-22,9.6),(-26,6),(-31,0)], -3.6, 3.2, .7, 1)'),'gilt'); part('buckle_rivets',T_('union([cy(1.9,-4.8,4.2,u,v,12) | bevel(all,.8) for (u,v) in [(-20,-5.4),(-20,5.4),(-4,-6),(-4,6),(-12,0)]])'),'steel')
sp=[(on('belt_a',u),r) for u,r in[(v,3.0) for v in(.10,.18,.26,.34,.42,.58,.66,.74,.82,.90)]]+[(on('belt_b',u),2.8) for u in np.linspace(.12,.80,12)]
part('belt_studs','union(['+', '.join(f'cy(3.6,{f(q[1]-2.6)},{f(q[1]-.6)},{f(q[0])},{f(q[2])},8) | bevel(all,.7), sphere({r-.6},segs=12,rings=6) | move({f(q[0])},{f(q[1]-2.6)},{f(q[2])})' for q,r in sp)+'])','gilt')
q=on('belt_a',.5); part('belt_plaque',f'exzb({pts(spl([(-15,0),(-9,9.5),(0,12.5),(9,9.5),(15,0),(9,-9.5),(0,-12.5),(-9,-9.5)],24,True))}, -4.4, 2.2, .8, 2) | move({f(q[0])},{f(q[1])},{f(q[2])})','gilt'); part('belt_plaque_gem',f'sphere(5,segs=20,rings=10) | scale(1.2,.55,1) | move({f(q[0])},{f(q[1]-4.6)},{f(q[2])})','lapis')
# belt tongue with strap end
strap('belt_tail',[(xb+4,0,zb-5),(xb+14,2,zb-24),(xb+44,3,zb-30),(xb+100,2,zb-24),(xb+170,1,zb-20),(xb+232,0,zb-26)],18,2.6,'belt',28)
x,y,z,a=on('belt_tail',.99); part('strap_end',f'exzb({pts([(-16,-9.8),(14,-9.8),(26,-7),(34,0),(26,7),(14,9.8),(-16,9.8),(-12,5),(-16,0),(-12,-5)])}, -2.8, 2.8, .7, 2) | rot(0,{f(a)},0) | move({f(x)},{f(y)},{f(z)})','gilt'); part('strap_end_rivets',f'(union([cy(1.7,-4.0,4.0,u,v,12) | bevel(all,.7) for (u,v) in [(-9,-6),(-9,6),(25,0)]])) | rot(0,{f(a)},0) | move({f(x)},{f(y)},{f(z)})','steel')
part('belt_eyelets','union(['+', '.join(f'(pipe(3.4,2.0,3.4,segs=18) | rot(90,0,0)) | move({f(q[0])},{f(q[1])},{f(q[2])})' for q in[on('belt_tail',u) for u in(.42,.54,.66,.78,.90)])+'])','steel')
if __name__=='__main__': out(os.path.dirname(os.path.abspath(__file__))+'/longsword.sculta')
