"""Heavy hunting crossbow, cocked and loaded: walnut tiller, bone inlay, forged steel prod. mm. Shoots along +X, prod spans Y."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'iron','prod_steel','steel','brass'}
S=[(-430,93,24,23),(-405,95,28,23),(-370,97,40,21.5),(-300,100,55,20),(-220,103,62,19.5),(-150,105,64,20),(-90,107,62,23.5),(-50,108,60,26),(50,108,60,26),(95,108,62,23.5),(150,108,64,22),(215,108,63,22.5),(255,108,60,26.5),(290,108,58,28),(330,108,60,27)]
xs=[-430,-424,-414,-400,-384,-365,-340,-310,-280,-250,-220,-190,-160,-135,-110,-90,-70,-50,-20,20,50,72,95,120,150,185,215,235,255,275,290,310,324,330]
E_=3.1
def ss(x,o=0): a,b,w=sitp(x,S); return sel(0,(a+b)/2,w+o,(a-b)/2+o,40,E_)
def tl(xl,o=0): return 'loft(['+','.join(f'({f(x)},{pts(ss(x,oo))})' for x,oo in [(x,o(x) if callable(o) else o) for x in xl])+']) | rot(90,0,0) | rot(0,0,90)'
raw(f'_groove = cx(5.9, 14, 340, 0, 110.2, 20)')
raw(f'_nutwell = cy(19, -11.6, 11.6, -4, 103, 40)')
raw('_prodslot = box(26,80,38,at=(300,0,83.5))')
part('tiller',tl(xs,lambda x:-2.2 if x in(-430,330) else 0)+' | cut(_groove) | cut(_nutwell) | cut(_prodslot) | cut(cy(11,-40,40,250,83,24)) | cut(rbox(98,10,20,2,166,-24.5,86,1)) | cut(rbox(98,10,20,2,166,24.5,86,1)) | cut(rbox(150,13,10,2,-20,0,58,1))','walnut')
# ---- prod ---------------------------------------------------------------------------
P=[(0,303,84,11.5,35),(40,302.5,84.3,11.3,35),(90,298,85.4,10.6,33),(150,286,88.5,9.8,30),(210,265,93,9,26.5),(260,240,98,8.2,23),(300,213,103,7.4,19.5),(328,194,106.6,6.8,16.5),(346,186,109,6.4,14.5),(360,184,110.6,5.6,12)]
def ps(y):
    a=abs(y); X,Z,t,h=sitp(a,P); X2=sitp(min(a+1,360),P)[0]; X1=sitp(max(a-1,0),P)[0]; sl=(X2-X1)/2 if 0<a<360 else 0; k=math.sqrt(1+sl*sl); t=t*k/2; h/=2; c=.36
    return [(X+t*.95,Z-h*.35),(X+t*1.12,Z),(X+t*.95,Z+h*.35),(X+t*c,Z+h*.92),(X,Z+h),(X-t*c,Z+h*.92),(X-t,Z+h*.55),(X-t,Z-h*.55),(X-t*c,Z-h*.92),(X,Z-h),(X+t*c,Z-h*.92)]
ys=[-360,-354,-346,-337,-328,-316,-303,-290,-275,-258,-240,-220,-200,-178,-155,-130,-105,-80,-55,-28]; ys=ys+[0]+[-y for y in ys[::-1]]
nk='cyl(4.2,40,segs=16) | move(%s,%s,0)'
for s,n in((-1,'l'),(1,'r')):
    yy=[y for y in ys if y*s>=0]; part(f'prod_{n}','loft(['+','.join(f'({y},{pts(ps(-y))})' for y in yy)+f']) | rot(90,0,0) | cut(box(7,7.4,40) | rot(0,0,{-s*30}) | move(181.5,{-s*345},109))','prod_steel')
part('prod_wedge','rbox(9,52,33,1,291.5,0,84,1)','iron')
part('prod_shim','rbox(5,46,30,1,315.2,0,84,1)','leather_dark')
# lashings : five strands each side through the tiller hole and round the prod
def lash(s,k):
    y=s*(33+k*5.0); yb=s*(14+k*3.6); r=[(250+k*1.1,yb+s*13,83),(268,y*.93,101.6),(292,y,105.4),(309,y+s*1.5,103.0),(314.4,y+s*2,92),(314.4,y+s*2,76),(309,y+s*1.5,65),(292,y,62.6),(268,y*.93,66.0)]
    return spl(r,45,True)
for s,n in((-1,'r'),(1,'l')): part(f'lashing_{n}','union(['+', '.join(f'sweep(circle2d(2.35,segs=8), {pts(lash(s,k))}, closed=true)' for k in range(5))+'])','cord_linen')
def helix(x0,pitch,N,r,per=30,o=0.):
    h=[]
    for i in range(N*per+1):
        u=i/per; x=x0+u*pitch; a=2*math.pi*u; A,b,w=sitp(x,S); k=lambda v,R:R*math.copysign(abs(v)**(2/E_),v); h.append((x,k(math.cos(a),w+r*.75+o),(A+b)/2+k(math.sin(a),(A-b)/2+r*.75+o)))
    return h
for i,(x0,N) in enumerate([(222,5),(270,4)] if False else [(222,5)]): part(f'whip_{i}',f'sweep(circle2d(2.0,segs=7), {pts(helix(x0,3.95,N,2.0))})','cord_linen')
part('whip_rear',f'sweep(circle2d(1.7,segs=7), {pts(helix(-366,3.35,6,1.7))})','cord_linen')
# ---- string -----------------------------------------------------------------------------
nx,nz=-9.5,113.2
for s,n in((-1,'r'),(1,'l')):
    part(f'string_{n}',f'sweep(circle2d(3.5,segs=12), {pts([(nx+16,s*26,nz-.2),(95,s*186.5,111.6),(183.5,s*347,109.4)])})','string')
    part(f'string_whip_{n}',f'sweep(circle2d(4.5,segs=12), {pts([(6.5+177*.80,s*(26+321*.80),110.5),(6.5+177*.95,s*(26+321*.95),109.9)])})','serving')
    part(f'string_loop_{n}',f'torus(8.6,3.2,segs=24,rings=10) | scale(1,1,1.15) | rot(90,0,0) | rot(0,0,{s*24}) | move(184,{s*345.5},109.4)','serving')
part('serving',f'sweep(circle2d(4.7,segs=14), {pts([(nx+17,-27,nz-.2),(nx+6,-14,nz),(nx,-5,nz),(nx,5,nz),(nx+6,14,nz),(nx+17,27,nz-.2)])})','serving')
# ---- lock ------------------------------------------------------------------------------
part('nut',f'cy(17.6,-10.8,10.8,-4,103,48) | bevel(all,0.8) | cut(box(26,7.4,22,at=(4,0,118))) | cut(exz([(-15,108.4),(-2.5,108.4),(-2.5,117),(2,126),(-15,126)],-20,20)) | cut(rbox(12,8,9,1,-2,0,86,1))','bone')
part('nut_pin','cy(3.4,-32.2,32.2,-4,103,20) | bevel(all,0.6)','steel')
lp=spl([(-74,100),(-60,103.2),(-20,103.6),(30,103.6),(62,100),(74,92),(84,84),(72,78),(62,70),(36,65.6),(-20,64.6),(-58,66),(-72,74),(-82,84),(-78,93)],60,True)
part('lock_plate_r',f'exzf({pts(lp)}, -29.2, -23, 0.7, 1)','iron'); part('lock_plate_l',f'exzk({pts(lp)}, 23, 29.2, 0.7, 1)','iron')
raw('_rivet = sphere(3.0, segs=16, rings=8) | scale(1,1,0.6) | mat("steel", metallic=1)'); raw('_nail = cyl(4.6,1.8,segs=8,z0=-0.4) | bevel(top_rim,0.8) | mat("iron", metallic=1)')
rv=[(-64,95),(-66,74.5),(68,74.8),(56,97),(28,70),(-28,69.6)]
inst('_rivet','lock_rivet_r',[(x,-29.0,z) for x,z in rv],[(90,0,0)]*6); inst('_rivet','lock_rivet_l',[(x,29.0,z) for x,z in rv],[(-90,0,0)]*6)
part('nut_washers','union([pipe(8.4,3.2,2.2,segs=28,axis="y",at=(-4,s*29.8,103)) | bevel(all,0.5) for s in [-1,1]])','brass')
part('span_pins','cy(5.6,-54,54,-46,86,22) | bevel(all,1.0,segs=2) | cut([pipe(9,4.6,2.4,segs=22,axis="y",at=(-46,y,86)) for y in [-46,46]])','steel'); part('span_collars','union([pipe(10,5.4,4,segs=26,axis="y",at=(-46,s*31,86)) | bevel(all,0.8) for s in [-1,1]])','iron')
tk=spl([(24,0,63),(4,0,55),(-22,0,47),(-60,0,45),(-110,0,44),(-160,0,36),(-205,0,29),(-240,0,30),(-256,0,39)],44)
part('tickler',f'sweep(rect2d(6.4,12.5,r=2.0,segs=3), {pts(tk)}, up=(0,1,0), scales=[1.25,1.25,1.2,1.1,1.0,0.95,0.92,0.95,1.0,0.8])','iron')
part('tickler_ball','sphere(6.2,segs=20,rings=12,at=(-257.5,0,42))','iron'); part('tickler_wrap',f'sweep(rect2d(10.6,16.8,r=3.6,segs=3), {pts(tk[24:35])}, up=(0,1,0))','leather')
part('tickler_box','rbox(66,17,12,1.6,2,0,58.6,2)','iron'); part('tickler_pin','cy(2.7,-11.6,11.6,14,57.6,16) | bevel(all,0.5)','steel')
# ---- inlays, plates --------------------------------------------------------------------
for s,n in((-1,'r'),(1,'l')):
    part(f'inlay_{n}',f'rbox(96.6,4,18.6,0.8,166,{s*20.6},86,1)','bone')
    part(f'inlay_frame_{n}',f'exz(rect2d(102,24,at=(166,86),r=3,segs=3) | cut2d(rect2d(97,19,at=(166,86),r=1.6,segs=3)), {-23.3 if s<0 else 19.5}, {-19.5 if s<0 else 23.3})','brass')
    part(f'cheek_{n}',f'exzb([(262,58),(330,58),(334,64),(334,103),(328,108),(322,103.6),(318,103.4),(318,62.4),(282,62.4),(282,103.4),(276,103.4),(262,100),(254,92),(252,83),(254,74)], {-31 if s<0 else 26.4}, {-26.4 if s<0 else 31}, 0.6, 1)','iron')
    inst('_nail',f'cheek_nail_{n}',[(272,s*30.9,97),(270,s*30.9,66),(326,s*30.9,66),(326,s*30.9,98)],[(-90*s*-1 if False else (90 if s<0 else -90),0,0)]*4)
part('track_l','rbox(200,6.6,2.4,0.5,130,9.6,108.6,1)','bone'); part('track_r','rbox(200,6.6,2.4,0.5,130,-9.6,108.6,1)','bone')
part('track_pins','union([cyl(1.5,1.2,segs=12,at=(x,s*9.6,109.6)) for x in [40,85,130,175,220] for s in [-1,1]])','brass')
part('front_plate','loft([(329,'+pts(ss(330,.6))+'),(334.4,'+pts(ss(330,.6))+'),(336,'+pts(ss(330,-1.2))+')]) | rot(90,0,0) | rot(0,0,90) | cut(cx(6.6,320,345,0,110.2,20))','iron')
for i,(x,z) in enumerate([(336,72),(336,97)]): inst('_rivet',f'front_rivet_{i}',[(x-.4,-15,z),(x-.4,15,z)],[(0,90,0)]*2)
part('butt_plate','loft([(-437,'+pts(ss(-430,-4))+'),(-434.5,'+pts(ss(-430,-.4))+'),(-429,'+pts(ss(-430,.2))+')]) | rot(90,0,0) | rot(0,0,90)','iron')
inst('_rivet','butt_rivet',[(-436.6,0,z) for z in(38,58,78)],[(0,-90,0)]*3)
part('butt_band',tl([-426,-420,-412,-406],lambda x:.4 if x in(-426,-406) else 1.7),'brass')
part('band_mid',tl([96,99,107,110],lambda x:.2 if x in(96,110) else 1.8)+' | cut(_groove) | cut(box(30,13,12,at=(103,0,113)))','brass')
# stirrup
st=[(338,0+18,72),(346,30,72),(352,46,72),(366,54,72),(392,55,72),(412,47,72),(421,28,72),(423.5,0,72)]; st=st+[(x,-y,z) for x,y,z in st[-2::-1]]
part('stirrup',f'sweep(rect2d(6.5,13,r=2.6,segs=3), {pts(spl(st,54))}, up=(0,0,1))','iron'); part('stirrup_tread','rbox(8,62,19,2.4,424,0,72,2) | cut([box(3,1.6,30,at=(428.4,-26+i*5.2,72)) for i in range(11)])','iron')
part('stirrup_bar','rbox(12,44,17,2,339.5,0,72,2)','iron'); part('stirrup_bolts','union([cx(4.0,340,347.4,y,72,6) | bevel(all,0.6) for y in [-10,10]])','steel')
# rear sight and bolt clip
part('sight_base','rbox(30,30,5,1.2,-86,0,107.6,2)','iron'); part('sight_hinge','cy(3.4,-13,13,-92,112,18)','steel')
part('sight_leaf','exxb([(-10,110),(10,110),(10,140),(7,150),(3,154),(-3,154),(-7,150),(-10,140)], -94, -90.4, 0.6, 1) | cut([cx(1.9,-100,-80,0,z,16) for z in [120,129,138]]) | cut(exx([(-1.5,146),(1.5,146),(2.4,160),(-2.4,160)],-100,-80))','iron')
cl=spl([(-70,0,109.5),(-60,0,121),(-30,0,125.6),(0,0,122.6),(20,0,117.4),(28,0,117.9)],26)
part('clip',f'sweep(rect2d(1.9,10,r=0.6,segs=2), {pts(cl)}, up=(0,1,0))','steel'); part('clip_base','rbox(18,16,3.4,0.9,-67,0,109.4,1)','iron'); part('clip_screw','cyl(3.2,2,segs=18,at=(-71.6,0,111.8)) | bevel(top_rim,0.4) | cut(box(7,0.9,1.4,at=(-71.6,0,112.8)))','steel')
# leather sleeve
part('sleeve',tl([-222,-219,-200,-180,-160,-140,-121,-118],lambda x:.3 if x in(-222,-118) else 2.3),'leather')
part('sleeve_bands','union(['+tl([-216,-206],3.1)+', '+tl([-134,-124],3.1)+'])','leather_dark')
part('sleeve_buckles','union([pipe2 for pipe2 in []])' if False else 'union([rbox(15,2.4,15,1.0,x,24.6+d,86,1) | cut(box(8.6,8,8.6,at=(x,24.6+d,86))) | add(cx(1.1,x-6,x+6,25+d,86,10)) for (x,d) in [(-211,-0.6),(-129,1.4)]])','brass')
# ---- bolts -----------------------------------------------------------------------------------
def bolt(n,x0,y,z,L_=330,roll=0,fl=(90,210,330)):
    T=lambda e:f'{e} | rot({roll},0,0) | move({x0},{y},{z})'
    part(f'{n}_shaft',T(f'revolve([(0,0),(4.2,0),(4.9,3),(4.9,{L_-34}),(4.2,{L_-8}),(0,{L_-8})],segs=18) | rot(0,90,0)'),'ash')
    part(f'{n}_head',T(f'loft([({L_-22},{pts(ring(12,5.7))}),({L_-4},{pts(ring(12,5.2))}),({L_+2},{pts(sel(0,0,4.6,4.6,12,2))}),({L_+12},{pts([(9.5*c/max(abs(c),abs(s))*.72,9.5*s/max(abs(c),abs(s))*.72) for c,s in ring(12,1)])}),({L_+44},{pts([(.5*c,.5*s) for c,s in ring(12,1)])})]) | rot(0,90,0)'),'iron')
    vp=[(9,4.4),(17,17),(66,13.6),(88,4.4)]
    part(f'{n}_fletch',T('union(['+', '.join(f'exz({pts(vp)}, -0.45, 0.45) | cut([box(1.2,4,5) | rot(0,-24,0) | move({30+i*17},0,{15.4-i*1.3}) for i in range(3)]) | rot({a},0,0)' for a in fl)+'])'),'feather')
    part(f'{n}_binding',T('union([cx(5.2,4,10,0,0,16), cx(5.2,86,96,0,0,16), cx(5.4,'+f(L_-34)+','+f(L_-24)+',0,0,16)])'),'cord_linen')
bolt('loaded',6,0,111.4,336,0,(0,115,245))
for i,(y,z,r) in enumerate([(-34.5,64,20),(-36.5,77.5,-15),(-34,91,8)]): bolt(f'spare{i}',-372+i*5,y+1.0,z,262,r,(90,205,335))
part('quiver_block','rbox(16,14,44,2.4,-296,-29.5,77.5,2) | cut([cx(4.7,-320,-270,y,z,16) for (y,z) in [(-33.5,64),(-35.5,77.5),(-33,91)]])','leather_dark')
part('quiver_block2','rbox(14,11,44,2.4,-150,-31.6,77.5,2) | cut([cx(4.7,-180,-120,y,z,16) for (y,z) in [(-33.5,64),(-35.5,77.5),(-33,91)]])','leather_dark')
part('quiver_straps','union(['+tl([-300,-292],1.6)+', '+tl([-153,-147],3.4)+'])','leather')
part('sling_ring','torus(11,2.1,segs=32,rings=10) | rot(90,0,0) | rot(0,0,30) | move(-392,0,18)','iron'); part('sling_stud','cyl(3.4,12,segs=16,at=(-392,0,30)) | add(sphere(4.6,segs=16,rings=8,at=(-392,0,27)))','iron')
out(os.path.dirname(os.path.abspath(__file__))+'/crossbow.sculta')
