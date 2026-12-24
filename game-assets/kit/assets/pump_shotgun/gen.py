"""12 gauge pump shotgun: heat shield, wood furniture, side saddle. mm. Muzzle +X, ejection port faces -Y."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'blued','park','steel','brass','alu','bolt'}
B=160; T=130.5
# ---- receiver ------------------------------------------------------------------
raw(f'_rs = rect2d(34, 68, at=(0,140), r=5, segs=4) | union2d(circle2d(17, at=(0,{B-3}), segs=48))| intersect2d(rect2d(34,68.5,at=(0,140.25)))')
raw(f'_port = box(74,30,21) | bevel(all,3,segs=2) | move(150,-21,{B})')
raw(f'_load = box(92,21,24) | bevel(vertical,5,segs=3) | move(136,0,106)')
raw(f'_bev = exz([(-10,150),(4,150),(9,160),(20,168),(34,173.2),(40,180),(-10,180)],-30,30)')
part('receiver',f'exxb(_rs, 0, 206, 1.2, 2) | cut(_bev) | cut(_port) | cut(_load) | cut(cx(14.6,70,210,0,{B},40)) | cut(cx(11.6,120,210,0,{T},32))','park')
part('receiver_nose',f'exxb(rect2d(35.4,69,at=(0,140),r=6,segs=5) | union2d(circle2d(17.8,at=(0,{B-3}),segs=48)), 200, 209, 1.2, 2) | cut(cx(11.2,190,215,0,{B},36)) | cut(cx(11.2,190,215,0,{T},32))','park')
part('port_lip',f'exz(rect2d(79,25.6,at=(150,{B}),r=4,segs=4) | cut2d(rect2d(74.4,21.2,at=(150,{B}),r=3,segs=4)), -17.45, -15.6)','park')
part('bolt',f'cx(13.8, 96, 188, 0, {B}, 40) | bevel(all,0.8) | cut(box(50,4,3,at=(150,-13.4,{B+5}))) | cut([box(1.4,8,14,at=(120+i*3.4,-13.8,{B-3})) for i in range(6)])','bolt')
part('extractor',f'rbox(38,3.4,6,0.8,166,-12.6,{B-1.5},1) | add(rbox(5,3.0,7.4,0.8,186,-12.8,{B-1.5},1))','steel')
part('ejector_pin',f'cy(1.6,-14.6,-10,152,{B-1.5},12)','steel')
part('chamber',f'pipe(13.9,9.6,10,segs=36,axis="x",at=(192,0,{B}))','blued')
part('chamber_core',f'cx(10,189,196,0,{B},24)','void')
# loading port : lifter, follower
part('lifter','rbox(80,17,2.6,1.0,134,0,115,2) | cut(slot2d(34,7,at=(134,0),segs=12) | extrude2d(100,130)) | add(rbox(12,17,6,1.2,98,0,117,1))','steel')
part('follower',f'cx(10.4,176,186,0,{T-10},28) | bevel(all,1.2,segs=2)','follower_orange')
part('port_wall','box(88,22,1.5,at=(136,0,124))','void')
# rail and sights
part('rail',f'exxb([(-10.4,173.5),(10.4,173.5),(10.4,177.2),(8,178.6),(10.6,181.2),(10.6,182.6),(8.6,184),(-8.6,184),(-10.6,182.6),(-10.6,181.2),(-8,178.6),(-10.4,177.2)], 46, 196, 0.6, 1) | cut([box(5.2,30,4.4,at=(56+i*10,0,183.2)) for i in range(14)])','alu')
raw('_hex = cyl(3.3,2.4,segs=24,z0=-0.6) | bevel(top_rim,0.5) | cut(cyl(1.7,3,segs=6,z0=0.4)) | mat("steel", metallic=1)')
raw('_slot = cyl(3.6,2.2,segs=24,z0=-1) | bevel(top_rim,0.6,segs=2) | cut(box(8,0.95,1.0,at=(0,0,1.2))) | mat("steel", metallic=1)')
inst('_hex','rail_screw',[(x,0,181.0) for x in (66,116,166)])
part('ghost_base',f'exzb([(50,184),(82,184),(82,187),(74,189),(70,193),(56,193),(50,189)], -9, 9, 0.8, 1)','sightblack')
part('ghost_ring',f'pipe(8.2,4.2,4.4,segs=36,axis="x",at=(63,0,200)) | bevel(all,0.5)','sightblack')
part('ghost_ears',f'union([rbox(12,2.6,17,0.9,63,s*11,195.4,1) for s in [-1,1]]) | add(rbox(12,24,4,0.9,63,0,189,1))','sightblack')
part('ghost_knob',f'cy(4.4,-17.4,-12,63,191,24) | bevel(all,0.6) | cut([box(1,8,1.4) | move(0,0,4.5) | rot(0,i*30,0) | move(63,-15,191) for i in range(12)])','steel')
part('ghost_elev','cyl(3.2,2.6,segs=20,at=(76,0,188.6)) | bevel(top_rim,0.4) | cut(box(7,0.9,1.4,at=(76,0,190)))','steel')
# pins, screws on both sides
for n,y,ry in(('r',-17.1,(90,0,0)),('l',17.1,(-90,0,0))):
    inst('_slot','rcv_screw_'+n,[(22,y,124),(196,y,116)],[ry]*2)
part('trigger_pins','union([cy(2.7,-17.8,17.8,x,z,20) for (x,z) in [(30,114.5),(88,113)]]) | bevel(all,0.4)','steel')
# ---- trigger group ---------------------------------------------------------------
part('trigger_plate','rbox(100,19,8,1.4,48,0,105.5,2)','alu')
g=spl([(-2,104),(-1,94),(6,82),(20,76.5),(36,77),(50,82.5),(58,92),(66,101),(80,104)],40)
part('trigger_guard',f'sweep(rect2d(4.0,15,r=1.6,segs=3), {pts([(a,0,b) for a,b in g])}, up=(0,1,0))','alu')
tr=spl([(20,106),(31,106),(31,99),(29.5,92),(32,85.5),(36,81.6),(33.5,80.4),(27.5,84),(23.6,91),(22,98)],40,True)
part('trigger',f'exzb({pts(tr)}, -4.2, 4.2, 1.0, 2)','steel')
part('safety','cy(4.0,-12.2,12.2,8,101.5,26) | bevel(all,0.6)','steel'); part('safety_ring','pipe(4.15,3.4,1.2,segs=26,axis="y",at=(8,11.2,101.5))','red_paint')
part('slide_release','rbox(22,4,4.6,1.2,76,11.4,101,2) | cut([box(0.8,5,6,at=(69+i*2,13.4,101)) for i in range(7)])','steel')
# ---- barrel, magazine --------------------------------------------------------------
part('barrel',f'revolve([(9.3,0),(13.2,0),(13.2,26),(12.2,34),(11.6,90),(11.0,250),(10.9,455),(11.3,458),(11.3,466),(10.6,467.4),(9.3,466.6)],segs=48) | rot(0,90,0) | move(204,0,{B}) | cut(cx(9.3,480,700,0,{B},36))','blued')
part('bore',f'pipe(9.6,8.9,200,segs=36,axis="x",at=(569,0,{B}))','bolt'); part('bore_plug',f'cx(9.5,470,474,0,{B},24)','void')
part('mag_tube',f'cx(12.4,204,612,0,{T},40)','blued')
part('mag_cap',f'cx(14.4,606,634,0,{T},44) | bevel(all,2,segs=3) | cut([box(17,1.1,1.4) | move(0,0,14.7) | rot(i*15,0,0) | move(618,0,{T}) for i in range(24)]) | cut(cx(5.4,630,640,0,{T},24))','steel')
part('mag_cap_ring',f'pipe(14.7,12,2.6,segs=44,axis="x",at=(607,0,{T})) | bevel(all,0.5)','steel'); part('mag_cap_detent',f'cx(4.6,628,632.4,0,{T},24) | bevel(all,0.8)','brass')
# clamp
part('clamp',f'exxb(circle2d(15.4,at=(0,{B}),segs=40) | union2d(circle2d(17,at=(0,{T}),segs=40)) | union2d(rect2d(15,30,at=(0,145),r=1)), 572, 592, 1.2, 2) | cut(cx(11.1,560,600,0,{B},36)) | cut(cx(12.6,560,600,0,{T},36)) | cut(box(30,1.6,20,at=(582,0,145)))','park')
inst('_hex','clamp_screw_r',[(577.5,-7.6,145.4),(586.5,-7.6,145.4)],[(90,0,0)]*2); part('clamp_nuts','union([cyl(3.4,2.6,segs=6,axis="y",at=(x,8.3,145.4)) for x in [577.5,586.5]])','steel')
part('swivel_stud',f'cyl(3.6,9,segs=20,at=(582,0,{T-20})) | bevel(all,0.6)','steel')
sw=[(582,-13*math.cos(a),T-24-17*math.sin(a)) for a in np.linspace(0,math.pi,13)]
part('swivel_loop',f'sweep(circle2d(1.9,segs=10), {pts([(582,0,T-23),(582,-10,T-23)]+sw+[(582,10,T-23),(582,0,T-23)])})','steel')
# heat shield : perforated half pipe with louvre slots
ang=[-60,-20,20,60]
def slot(x,a): return f'(slot2d(17,6.4,segs=10) | extrude2d(8,26) | rot({a},0,0) | move({x},0,{B}))'
raw('_hs = ['+', '.join(slot(252+i*26,a) for i in range(12) for a in(-52,0,52))+', '+', '.join(slot(265+i*26,a) for i in range(11) for a in(-26,26))+']')
part('heat_shield',f'pipe(17.2,15.7,330,segs=56,axis="x",at=(395,0,{B})) | cut(box(400,60,40,at=(395,0,{B-29}))) | cut(_hs)','park')
part('shield_ends',f'union([pipe(17.9,15.4,5,segs=56,axis="x",at=(x,0,{B})) | cut(box(20,60,40,at=(x,0,{B-29}))) for x in [233,557]]) | bevel(all,0.4)','park')
part('shield_bands',f'union([pipe(16.0,11.3,9,segs=44,axis="x",at=(x,0,{B})) | bevel(all,0.5) for x in [243,547]])','steel')
inst('_hex','shield_screw_r',[(x,-17.2,B-4.4) for x in(243,547)],[(90,0,0)]*2); inst('_hex','shield_screw_l',[(x,17.2,B-4.4) for x in(243,547)],[(-90,0,0)]*2)
# front sight
part('front_band',f'pipe(13.6,10.8,17,segs=40,axis="x",at=(654,0,{B})) | bevel(all,0.8)','park')
part('front_ramp',f'exzb([(642,{B+12}),(666,{B+12}),(666,{B+16}),(664,{B+33}),(657,{B+33}),(646,{B+17})], -3, 3, 0.6, 1) | cut(cx(1.9,640,672,0,{B+29.4},16))','sightblack')
part('fiber',f'cx(1.75,656.6,664.8,0,{B+29.4},16)','fiber'); part('front_ears',f'union([exzb([(645,{B+10}),(665,{B+10}),(665,{B+30}),(658,{B+36}),(652,{B+30})], s*8.6-1.2, s*8.6+1.2, 0.5, 1) for s in [-1,1]])','sightblack')
part('front_pin',f'cy(1.5,-14,14,654,{B-2},12)','steel')
# ---- pump --------------------------------------------------------------------------
n=9; prof=[(13.2,0),(20,0),(22.6,2),(23.4,7),(23.2,12)]
for i in range(n):
    x=16+i*13.2; prof+=[(23.4,x),(24.6,x+2.4),(24.6,x+7.2),(23.4,x+9.4),(21.0,x+10.4),(21.0,x+12.2)]
prof+=[(23.4,137),(23.2,143),(21.8,149),(19,151),(13.2,151)]
part('forend',f'revolve({pts(prof)},segs=56) | scale(1,1,1) | rot(0,90,0) | move(306,0,{T}) | cut(box(400,60,40,at=(380,0,{T+35.0})))','walnut')
part('forend_tube',f'cx(14.6,298,464,0,{T},36) | cut(cx(12.5,290,470,0,{T},32)) | cut(box(400,60,40,at=(380,0,{T+34.8})))','park')
part('forend_nut',f'cx(17.8,457,466,0,{T},36) | bevel(all,1.0,segs=2) | cut([box(12,2.6,3,at=(461,0,17.6)) | rot(i*45,0,0) | move(0,0,{T}) for i in range(8)]) | cut(cx(12.6,450,470,0,{T},32)) | cut(box(20,60,40,at=(461,0,{T+34.8})))','steel')
part('action_bars',f'union([rbox(186,2.6,9,0.7,212,s*13.6,{T+5.4},1) for s in [-1,1]])','steel')
part('action_ring',f'pipe(16.6,12.6,7,segs=40,axis="x",at=(301,0,{T})) | bevel(all,0.6)','steel')
# ---- stock --------------------------------------------------------------------------
S=[(-346,142,7,20.2),(-320,142.6,14.5,21),(-280,143.4,27,21.2),(-230,144.8,43,20.8),(-190,146.4,55.5,20),(-160,147.6,62,19),(-136,147.6,62.6,18.2),(-118,146.0,64.5,17.4),(-102,144.4,73,16.6),(-86,144.4,84,15.8),(-66,145.4,93.6,15.4),(-44,146.6,100,15.8),(-22,148.4,103,16.6),(-8,150,104.4,17),(-0.4,150.6,105,17.2)]
xs=[-346,-330,-310,-290,-270,-250,-230,-212,-196,-182,-170,-158,-147,-137,-127,-118,-110,-102,-94,-86,-77,-66,-55,-44,-33,-22,-13,-6,-0.4]
def ss(x,o=0): a,b,w=sitp(x,S); return sel(0,(a+b)/2,w+o,(a-b)/2+o,44,2.55)
part('stock','loft(['+','.join(f'({x},{pts(ss(x))})' for x in xs)+']) | rot(90,0,0) | rot(0,0,90)','walnut')
part('stock_bolt_cap','rbox(3,20,30,1,-0.2,0,128,1)','park')
def ext(name,x0,x1,o,mat,cut='',e=1.2):
    a,b,w=sitp(-346,S); q=lambda k:[(y,z) for y,z in sel(0,(a+b)/2,w+k,(a-b)/2+k,44,2.55)]
    part(name,f'loft([({x0},{pts(q(o-e))}),({x0+e},{pts(q(o))}),({x1},{pts(q(o))})]) | rot(90,0,0) | rot(0,0,90)'+cut,mat)
ext('spacer',-348.6,-345.8,.15,'white_plastic','',.1); ext('pad_plate',-352,-348.4,.1,'black_plastic','',.1)
ext('recoil_pad',-374,-351.8,.5,'rubber',' | cut([slot2d(27,5.4,segs=8) | extrude2d(-14.5,14.5) | rot(0,0,0) | rot(0,90,0) | rot(90,0,0) | move(-362.5,0,z) for z in []])'.replace(' | cut([slot2d(27,5.4,segs=8) | extrude2d(-14.5,14.5) | rot(0,0,0) | rot(0,90,0) | rot(90,0,0) | move(-362.5,0,z) for z in []])',' | cut([rbox(8.6,60,9.4,1.6,-361.6,0,22+i*13.4,2) for i in range(9)])'),3)
part('pad_web','loft([(-368,'+pts(sel(0,74.5,13.4,60,36,2.55))+'),(-353,'+pts(sel(0,74.5,13.4,60,36,2.55))+')]) | rot(90,0,0) | rot(0,0,90)','rubber')
part('pad_screws','union([cx(4.2,-375.0,-372.2,0,z,20) | cut(box(2,1.2,6,at=(-375,0,z))) for z in [34,116]])','steel')
part('stock_stud','cyl(5.4,2.4,segs=24,at=(-300,0,21.4)) | bevel(all,0.5) | add(cyl(3.4,8,segs=18,at=(-300,0,17)))','steel')
sw=[(-300,-13*math.cos(a),14-16*math.sin(a)) for a in np.linspace(0,math.pi,13)]
part('stock_loop',f'sweep(circle2d(1.9,segs=10), {pts([(-300,0,15),(-300,-10,15)]+sw+[(-300,10,15),(-300,0,15)])})','steel')
# paracord wrap on the wrist (each turn follows the stock section)
h=[]; N=13; per=30
for i in range(N*per+1):
    u=i/per; x=-98+u*4.15; a=2*math.pi*u; A,b,w=sitp(x,S); cz=(A+b)/2; hh=(A-b)/2+1.4; ww=w+1.4; c,s_=math.cos(a),math.sin(a); k=lambda v,R:R*math.copysign(abs(v)**(2/2.55),v); h.append((x,k(c,ww),cz+k(s_,hh)))
hh=len(h)//3
for i in range(3): part(f'cord_{i}',f'sweep(circle2d(2.05,segs=8), {pts(h[i*hh:(i+1)*hh+1 if i<2 else None])})','cord')
part('cord_knot','union([sphere(4.4,segs=14,rings=8) | scale(1.2,0.8,1) | move(-46,-18.4,128), torus(3.4,1.9,segs=16,rings=8) | rot(80,20,0) | move(-48,-19.2,124)])','cord')
part('cord_tails','union([sweep(circle2d(2.0,segs=8), '+pts(spl([(-47,-19.5,124),(-50,-20.6,114),(-46,-20,102),(-49,-19,88),(-47,-18.5,78)],14))+'), sweep(circle2d(2.0,segs=8), '+pts(spl([(-44,-19.5,124),(-40,-20.4,113),(-41,-20.4,104),(-38,-19.4,95)],12))+')])','cord')
part('cord_tips','union([sphere(2.5,segs=10,rings=6,at=(-47,-18.5,77.4)), sphere(2.5,segs=10,rings=6,at=(-38,-19.4,94.4))])','black_plastic')
# ---- side saddle (left) ----------------------------------------------------------------
part('saddle_plate','exzb([(20,122),(26,116),(176,116),(182,122),(182,160),(176,166),(26,166),(20,160)], 17, 20, 0.5, 1)','alu')
xsh=[38+i*25 for i in range(6)]
part('saddle_body',f'rbox(158,10,26,1.6,100.5,24.4,141,2) | add([cyl(12.9,26,segs=28,at=(x,31,141)) for x in {xsh}]) | cut([cyl(10.6,80,segs=28,at=(x,31,141)) for x in {xsh}]) | cut(box(200,8,60,at=(100,16,141))) | cut([box(9,20,60,at=(x,44,141)) for x in {xsh}])','elastomer')
inst('_hex','saddle_screw',[(24.5,20.2,122.5),(24.5,20.2,159.5),(177.5,20.2,122.5),(177.5,20.2,159.5)],[(-90,0,0)]*4)
for i,x in enumerate(xsh):
    z=108+[0,2,0,1,3,0][i]
    if i==4: continue
    part(f'shell_hull_{i}',f'cyl(10.35,56,segs=32,at=({x},31,{z+36})) | bevel(top_rim,1.6,segs=2) | cut(cone(3,8.4,2.2,segs=6) | move({x},31,{z+63.5}))','hull_red' if i!=2 else 'hull_blue')
    part(f'shell_brass_{i}',f'revolve([(0,0),(11.3,0),(11.3,1.5),(10.6,2.2),(10.6,18),(10.36,19),(0,19)],segs=32) | move({x},31,{z}) | cut(cyl(3.5,1.0,segs=20,at=({x},31,{z})))','brass'); part(f'shell_primer_{i}',f'cyl(3.3,1.4,segs=18,at=({x},31,{z+.9}))','steel')
out(os.path.dirname(os.path.abspath(__file__))+'/pump_shotgun.sculta')
