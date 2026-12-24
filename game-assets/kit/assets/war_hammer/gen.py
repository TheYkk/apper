"""Two-handed war hammer: waffle-faced octagonal hammer, hooked beak, top spike, riveted langets, leather grip. mm. Haft along X, head at +X, hammer face up (+Z)."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'steel_forged','iron','brass','steel','gold'}
H=345                                        # head centre on the haft
def octa(a,b,c=.41): return [(a,-b*c),(a,b*c),(a*c,b),(-a*c,b),(-a,b*c),(-a,-b*c),(-a*c,-b),(a*c,-b)]
def lx(secs): return 'loft(['+','.join(f'({f(x)},{pts(p)})' for x,p in secs)+']) | rot(90,0,0) | rot(0,0,90)'      # section (y,z) along X
# haft
hs=[(-470,14.5,17),(-420,15.5,18.5),(-330,14.6,17.4),(-200,14.4,17.2),(-60,14.2,17),(120,14.8,17.6),(280,16,19),(392,15,18)]
hx=[-470,-440,-420,-390,-360,-330,-300,-260,-220,-180,-140,-100,-60,-20,20,60,100,140,180,220,260,300,340,392]
def hh(x,o=0): a,b=sitp(x,hs); return octa(a+o,b+o,.46)
part('haft_a',lx([(x,hh(x)) for x in hx if x<=-60]),'oak'); part('haft_b',lx([(x,hh(x)) for x in hx if x>=-60]),'oak')
# ---- head -------------------------------------------------------------------------
def lz(secs): return 'loft(['+','.join(f'({f(z)},{pts(p)})' for z,p in secs)+f']) | move({H},0,0)'            # section (x,y) along Z
part('head_block',f'box(78,56,66) | bevel(all,6,segs=1) | move({H},0,0) | cut(box(120,30,36,at=({H},0,0)))','steel_forged')
part('head_core',f'box(76,34,40,at=({H},0,0))','oak')
part('head_rims',f'union([box(8,62,72) | bevel(all,2.4,segs=2) | move({H}+s*36,0,0) for s in [-1,1]]) | cut(box(120,29,35,at=({H},0,0)))','steel_forged')
part('head_beads',f'union([box(3.4,60,70) | bevel(all,1.4,segs=2) | move({H}+s*27.6,0,0) for s in [-1,1]]) | cut(box(120,50,60,at=({H},0,0)))','brass')
part('side_rosettes',f'union([revolve([(0,0),(15,0),(15,2),(12.6,3.2),(11,2.4),(8.6,2.6),(6,7),(0,10)],segs=8) | rot(s*90,0,0) | rot(0,22.5,0) | move({H},-s*27.6,0) for s in [-1,1]])','steel_forged')
part('rosette_rings',f'union([torus(12.8,1.3,segs=32,rings=8) | rot(90,0,0) | move({H},s*30.4,0) for s in [-1,1]])','brass')
# hammer side
part('neck',lz([(28,octa(24,20)),(38,octa(22,19)),(46,octa(18.5,16.5)),(54,octa(18,16)),(62,octa(21,19)),(68,octa(27,25))]),'steel_forged')
part('neck_rings',f'union([torus(18.4,2.6,segs=32,rings=8) | scale(1,.91,1) | move({H},0,50), torus(22.2,2.2,segs=32,rings=8) | scale(1,.90,1) | move({H},0,37.5)])','brass')
part('hammer',lz([(65,octa(28,26)),(70,octa(33.5,31.5)),(76,octa(35,33)),(98,octa(35,33)),(102,octa(33.4,31.4)),(106,octa(33.4,31.4)),(110,octa(35.4,33.4)),(120,octa(35.4,33.4)),(123,octa(33,31))]),'steel_forged')
# waffle face : pyramids
py='extrude2d(rect2d(13.4,12.6),0,1)'
cells=[(i,j) for i in range(-2,3) for j in range(-2,3) if abs(i)+abs(j)<4]
part('waffle','union(['+', '.join(f'loft([(0,{pts([(-5.9,-5.5),(5.9,-5.5),(5.9,5.5),(-5.9,5.5)])}),({7.6-(.9 if (i*3+j*5)%7==0 else 0)+.3*((i+2*j)%3)},{pts([(-1.7,-1.6),(1.7,-1.6),(1.7,1.6),(-1.7,1.6)])})]) | move({H+i*12.6},{j*11.8},122.4)' for i,j in cells)+'])','steel_forged')
# fluting on the eight flats of the hammer block
part('hammer_studs','union(['+', '.join(f'sphere(3.1,segs=14,rings=8) | move({f(H+35.0*math.cos(a)*(1 if k%2==0 else .985))},{f(33.0*math.sin(a)*(1 if k%2==0 else .985))},87)' for k,a in enumerate(np.linspace(0,2*math.pi,8,endpoint=False)))+'])','brass')
# beak : hooked, diamond section with a raised spine
bp=spl([(0,-28),(0,-45),(-1,-62),(-5,-86),(-13,-112),(-26,-138),(-44,-160),(-60,-172)],22)
bw=[(0,21,18),(.12,17.5,15.5),(.25,18.5,14.5),(.4,17,13),(.6,13.4,10.2),(.8,8.6,6.6),(.93,4.4,3.6),(1,1.2,1.0)]
sec=[]
for i,(x,z) in enumerate(bp):
    u=i/(len(bp)-1); a,b=sitp(u,bw); sec.append((z,[(x+px,py_) for px,py_ in [(a,-b*.10),(a,b*.10),(a*.36,b*.60),(a*.10,b),(-a*.10,b),(-a*.40,b*.60),(-a*.95,b*.12),(-a*.95,-b*.12),(-a*.40,-b*.60),(-a*.10,-b),(a*.10,-b),(a*.36,-b*.60)]]))
part('beak',lz(sec[::-1]),'steel_forged')
part('beak_collar',f'box(47,40,7) | bevel(all,2.4,segs=2) | move({H},0,-37) | add(box(43,36,4.4) | bevel(all,1.6,segs=2) | move({H-.4},0,-43.6))','steel_forged'); part('beak_ring',f'box(41.6,34.6,2.6) | bevel(all,1.1,segs=2) | move({H-.4},0,-47.4)','brass')
# top spike
part('spike_base',f'box(12,46,52) | bevel(all,3,segs=2) | move({H+44},0,0) | add(box(9,34,38) | bevel(all,2.4,segs=2) | move({H+53},0,0))','steel_forged'); part('spike_ring',f'cx(16.4,{H+56},{H+61},0,0,40) | bevel(all,1.6,segs=2)','brass')
dm=lambda a,b:[(a,0),(a*.42,b*.42),(0,b),(-a*.42,b*.42),(-a,0),(-a*.42,-b*.42),(0,-b),(a*.42,-b*.42)]
part('spike',lx([(H+58,dm(13,13)),(H+66,dm(14.6,14.6)),(H+80,dm(13.6,13.6)),(H+110,dm(10.6,10.6)),(H+140,dm(7.0,7.0)),(H+165,dm(3.4,3.4)),(H+176,dm(.7,.7))]),'steel_forged')
# langets on four sides, wavy outline
def lang(L_,w):
    o=[(H-34,w)]+[(H-34-L_*u,w*(1-.30*u)+1.3*math.sin(u*math.pi*5)) for u in np.linspace(.08,.90,22)]+[(H-34-L_*.955,w*.95),(H-34-L_,0)]; return o+[(x,-y) for x,y in o[-2::-1]]
raw('_riv = sphere(3.5,segs=16,rings=8) | scale(1,1,0.62) | add(cyl(4.8,0.9,segs=20,z0=-0.4) | bevel(top_rim,0.3)) | mat("steel", metallic=1)')
for s,n in((-1,'r'),(1,'l')):
    y0,y1=(-19.4,-13.4) if s<0 else (13.4,19.4); part(f'langet_{n}',f'{"exzf" if s<0 else "exzk"}({pts(lang(265,12.4))}, {y0}, {y1}, 1.0, 1)','steel_forged')
    inst('_riv',f'langet_riv_{n}',[(x,s*19.2,0) for x in(288,238,184,128,72)],[(-90*s,0,0)]*5)
part('langet_t',f'extrude2d({pts(lang(170,9.4))}, 15, 22) | bevel(top_rim,1.0)','steel_forged'); part('langet_b',f'extrude2d({pts(lang(170,9.4))}, -22, -15) | bevel(bottom_rim,1.0)','steel_forged')
inst('_riv','langet_riv_t',[(x,0,21.8) for x in(290,232,176)]); inst('_riv','langet_riv_b',[(x,0,-21.8) for x in(290,232,176)],[(180,0,0)]*3)
# bands
def band(n,x,w,o,m='iron',e=1.6): part(n,lx([(x-w/2,hh(x,.2)),(x-w/2+e,hh(x,o)),(x+w/2-e,hh(x,o)),(x+w/2,hh(x,.2))]),m)
band('band_head',300,12,6.6,'steel_forged',2); band('band_a',24,20,3.4); band('band_a1',11,5,4.6,'brass'); band('band_a2',37,5,4.6,'brass'); band('band_b',-104,16,3.2); band('band_b1',-114,4.6,4.2,'brass'); band('band_b2',-94,4.6,4.2,'brass')
part('band_studs','union([sphere(2.6,segs=12,rings=6,at=(x,s*y,z)) for s in [-1,1] for (x,y,z) in [(24,17.6,0),(-104,17.2,0)]]) | add([sphere(2.6,segs=12,rings=6,at=(x,0,s*z)) for s in [-1,1] for (x,z) in [(24,20.4),(-104,20.0)]])','steel')
# rondel guard and grip
part('rondel','revolve([(0,-5),(16,-5),(30,-3.4),(42,-1.2),(44.5,0),(42,1.6),(30,4.2),(24,6.4),(18,6.8),(0,6.8)],segs=12) | rot(0,90,0) | move(-158,0,0) | cut([cx(3.6,-180,-140,33*cos(i*pi/6+pi/12),33*sin(i*pi/6+pi/12),14) for i in range(12)])','steel_forged')
part('rondel_ring','torus(20.6,2.0,segs=36,rings=8) | rot(0,90,0) | move(-151.6,0,0)','brass')
# grip : hide strip wound at an angle with raised overlap, end cords
def hel(x0,x1,N,o,per=28):
    h=[]
    for i in range(int(N*per)+1): a=2*math.pi*i/per; x=x0+(x1-x0)*i/(N*per); A,b=sitp(x,hs); h.append((x,(A+o)*math.cos(a),(b+o)*math.sin(a)))
    return h
part('grip_core',lx([(x,sel(0,0,sitp(x,hs)[0]+2.2+.9*math.sin((x+170)*.03)**2,sitp(x,hs)[1]+2.2+.9*math.sin((x+170)*.03)**2,28,2.3)) for x in np.linspace(-432,-168,34)]),'leather')
hc=hel(-430,-170,13,3.0); k=len(hc)//3
for i in range(3): part(f'grip_cord_{i}',f'sweep(circle2d(1.9,segs=7), {pts(hc[i*k:(i+1)*k+1 if i<2 else None])})','cord_dark')
for n,x in(('grip_end_a',-173),('grip_end_b',-429)): part(n,f'sweep(circle2d(1.9,segs=7), {pts(hel(x-8,x+5,4,3.4))})','cord_linen')
band('ferrule',-441,14,3.6,'iron')
# pommel
part('pommel','revolve([(0,0),(15,0),(17,-3),(15.6,-6),(19,-9),(27,-18),(28.6,-26),(26,-35),(18,-43),(11,-46.6),(0,-46.6)],segs=8) | rot(0,90,0) | move(-447,0,0)','steel_forged')
part('pommel_ring','torus(17.0,2.0,segs=32,rings=8) | rot(0,90,0) | move(-450.4,0,0)','brass'); part('pommel_cap','revolve([(0,0),(9.4,0),(9.4,-2.4),(6.6,-5.4),(3.6,-6.2),(3.0,-9.6),(0,-10.6)],segs=24) | rot(0,90,0) | move(-493,0,0)','brass')
part('pommel_studs','union(['+', '.join(f'sphere(2.7,segs=12,rings=6) | move(-473,{f(26.6*math.cos(a))},{f(26.6*math.sin(a))})' for a in np.linspace(0,2*math.pi,8,endpoint=False)+math.pi/8)+'])','brass')
# thong with beads at the head, and a wrist loop at the pommel
part('thong_wrap',f'sweep(circle2d(1.7,segs=7), {pts(hel(50,64,4,1.7))})','leather_dark'); part('thong_knot','sphere(5,segs=14,rings=8) | scale(1.1,.8,1) | move(57,-18.4,-4)','leather_dark')
t1=spl([(57,-19,-6),(52,-21,-26),(56,-20,-48),(51,-19,-74)],16); t2=spl([(59,-19,-6),(66,-21,-24),(64,-20,-42),(69,-19,-60)],14)
part('thong_a',f'sweep(circle2d(1.5,segs=7), {pts(t1)})','leather_dark'); part('thong_b',f'sweep(circle2d(1.5,segs=7), {pts(t2)})','leather_dark')
part('beads_bone','union([cyl(4.0,9,segs=14,at=(54.4,-20.4,-40)) | bevel(all,1.4), cyl(3.7,8,segs=14,at=(65.2,-20.2,-44)) | bevel(all,1.3)])','bone'); part('beads_brass','union([sphere(3.9,segs=14,rings=8,at=(55.4,-20.2,-49)), sphere(3.7,segs=14,rings=8,at=(66,-19.7,-51.4))])','brass')
part('claw','loft([(-116,'+pts(ring(10,.5))+'),(-108,'+pts([(x+3.0,y) for x,y in ring(10,2.2)])+'),(-96,'+pts([(x+5.2,y) for x,y in ring(10,4.0)])+'),(-82,'+pts([(x+4.4,y) for x,y in ring(10,5.0)])+'),(-73,'+pts([(x+2.6,y) for x,y in ring(10,4.2)])+')]) | move(48.4,-18.8,0)','bone')
part('fang','loft([(-96,'+pts(ring(10,.5))+'),(-88,'+pts([(x-2.6,y) for x,y in ring(10,2.0)])+'),(-77,'+pts([(x-4.2,y) for x,y in ring(10,3.7)])+'),(-66,'+pts([(x-3.0,y) for x,y in ring(10,4.4)])+'),(-59,'+pts([(x-1.4,y) for x,y in ring(10,3.6)])+')]) | move(70.8,-18.8,0)','bone')
lp=spl([(-455,-12,-14),(-478,-20,-34),(-520,-24,-60),(-556,-18,-66),(-572,-6,-52),(-560,2,-34),(-524,4,-20),(-484,0,-16),(-456,4,-16)],44)
part('wrist_loop',f'sweep(rect2d(2.2,7,r=.6,segs=2), {pts(lp)}, up=(0,1,0))','leather_dark'); q=spl(lp,44)[10]; part('loop_slider',f'rbox(13,7.4,11,2.6,{f(q[0])},{f(q[1])},{f(q[2])},2)','bone')
out(os.path.dirname(os.path.abspath(__file__))+'/war_hammer.sculta')
