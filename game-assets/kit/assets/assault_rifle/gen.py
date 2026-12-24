"""Modern assault rifle (fictional HARROWGATE HR-7): coated receivers, slotted handguard, prism optic, light, angled foregrip, curved magazine, folding-style stock. mm. Bore along +X, ejection port on the right (-Y)."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'coat_tan','coat_dark','steel','barrel','brass','copper','alu','black_steel','chrome'}
B=158; TOP=182                                    # bore height, deck height
def P(p): return pts([(float(a),float(b)) for a,b in p])
raw('_hex = cyl(3.2,2.2,segs=24,z0=-.6) | bevel(top_rim,.45,segs=2) | cut(cyl(1.7,2,segs=6,z0=.5)) | mat("steel", metallic=1)')
raw('_tx = cyl(2.5,1.7,segs=20,z0=-.5) | bevel(top_rim,.4) | cut(cyl(1.35,2,segs=6,z0=.45)) | mat("black_steel", metallic=1)')
R_=(90,0,0); L_=(-90,0,0)
def both(proto,n,xz,y): inst(proto,n+'_r',[(x,-y,z) for x,z in xz],[R_]*len(xz)); inst(proto,n+'_l',[(x,y,z) for x,z in xz],[L_]*len(xz))
# ---- upper receiver ---------------------------------------------------------------------
us=[(-15,136),(15,136),(17.6,141),(17.6,164),(13,173),(10.6,TOP-6),(-10.6,TOP-6),(-13,173),(-17.6,164),(-17.6,141)]
part('upper',f'exxb({P(us)}, -92, 132, 1.4, 2) | cut(cx(13.4,-100,140,0,{B},40)) | cut(rbox(74,24,20.6,2.6,38,-20,{B-1},2)) | cut([exz({P([(-84,166.6),(-6,166.6),(-2,170.4),(-84,170.4)])},a,b) for (a,b) in [(-30,-14.6),(14.6,30)]]) | cut([exz(slot2d(40,5,at=(-52,148),segs=10),a,b) for (a,b) in [(-30,-16.4),(16.4,30)]]) | cut(exz(rect2d(84,14,at=(36,154),r=4,segs=3),16.2,30)) | cut(exz(slot2d(70,4.4,at=(94,140.6),segs=8),-30,-16.6))','coat_tan')
part('port_frame',f'exz(rect2d(80,27,at=(38,{B-1}),r=4,segs=4) | cut2d(rect2d(73,20.6,at=(38,{B-1}),r=2.6,segs=3)), -18.8, -16.6)','coat_tan')
part('bolt_carrier',f'cx(13.0,-40,74,0,{B},40) | bevel(all,.8) | cut([box(2,8,12,at=(-1+i*4.6,-13.4,{B-2})) for i in range(6)]) | cut(box(26,4,5,at=(56,-13.2,{B+5}))) | cut(cx(8.6,66,80,0,{B},28))','chrome'); part('bolt_head',f'cx(8.4,62,80,0,{B},32) | cut([box(6,2.4,5) | move(0,0,8) | rot(i*45,0,0) | move(78,0,{B}) for i in range(8)])','steel'); part('gas_key',f'rbox(48,7,7,1.2,6,0,{B+14.6},1)','steel')
part('extractor',f'rbox(18,2.6,5,.7,70,-12.0,{B+1},1)','steel'); part('port_round',f'cx(5.4,74,96,-3,{B-3},20)','brass')
part('dust_cover',f'exzb(rect2d(72,18,at=(38,133.6),r=2.4,segs=3), -21.6, -19.4, .5, 1) | cut(exz(slot2d(56,8,at=(38,133.6),segs=10),-30,-21.0)) | add(cx(2.0,2,74,-19.4,{B-14.8},14)) | add(rbox(9,3.4,5,.8,38,-21.4,126.6,1))','black_steel'); part('dust_spring',"sweep(circle2d(.55,segs=5), "+pts([(8+12*i/(6*10),-19.4+2.9*math.cos(2*math.pi*i/10),B-14.8+2.9*math.sin(2*math.pi*i/10)) for i in range(61)])+")",'steel')
part('deflector',f'exzb({P([(78,147),(92,150),(94,164),(80,168)])}, -23.4, -16, 1.6, 2)','coat_tan')
# forward assist and charging handle
part('fwd_assist',f'cyl(6.2,20,segs=28) | bevel(top_rim,1.2,segs=2) | cut([box(1.0,3,14,at=(0,6.6,14)) | rot(0,0,i*30) for i in range(12)]) | rot(62,0,0) | rot(0,0,-30) | move(-58,-13,157)','black_steel')
part('charging',f'rbox(26,13,8,1.4,-97,0,176,2) | add(rbox(11,46,8.4,1.8,-103,0,176,2)) | cut([box(14,1.0,12,at=(-103,s*(14+i*2.2),181)) for i in range(4) for s in [-1,1]])','black_steel'); part('charging_latch','rbox(16,5,6.4,1.4,-97,22.4,176,2)','alu')
# continuous top rail
rl=f'exxb([(-10.4,{TOP-6}),(10.4,{TOP-6}),(10.4,{TOP-2.4}),(7.8,{TOP-.8}),(10.6,{TOP+2}),(10.6,{TOP+3.6}),(8.4,{TOP+5}),(-8.4,{TOP+5}),(-10.6,{TOP+3.6}),(-10.6,{TOP+2}),(-7.8,{TOP-.8}),(-10.4,{TOP-2.4})]'
part('rail_a',f'{rl}, -88, 131, .6, 1) | cut([box(5.3,30,4.4,at=(-82+i*10,0,{TOP+4.2})) for i in range(22)])','coat_tan'); part('rail_b',f'{rl}, 133, 398, .6, 1) | cut([box(5.3,30,4.4,at=(138+i*10,0,{TOP+4.2})) for i in range(26)])','coat_dark')
# ---- lower receiver ----------------------------------------------------------------------------
lo=[(-96,137),(-96,127),(-86,121),(-74,112),(-44,104),(-14,104),(8,105),(44,105),(46,94),(48,82),(112,74),(117,92),(121,112),(130,122),(130,137)]
part('lower',f'exzb({P(lo[::-1])}, -15.4, 15.4, 1.6, 3) | cut(box(200,17,12,at=(10,0,140))) | cut(exz({P([(56,118),(114,118),(108,86),(56,92)])},-30,-14.4)) | cut(exz({P([(56,118),(114,118),(108,86),(56,92)])},14.4,30)) | cut(exz(slot2d(30,4.6,at=(-20,131),segs=10),-30,-14.4))','coat_tan')
part('magwell_ribs','union([exzb('+'[(60+i*9,114),(63+i*9,114),(61.6+i*8.4,92),(58.6+i*8.4,92)]'+', s*15.0-.9, s*15.0+.9, .4, 1) for i in range(6) for s in [-1,1]])','coat_tan'); part('magwell_lip',f'loft([(72.5,{P(sel(80,0,38.8,18.0,48,9))}),(78,{P(sel(80,0,38.0,17.8,48,9))}),(84,{P(sel(80,0,36.8,16.5,48,9))})]) | rot(0,0,0) | cut(loft([(70,{P(sel(80,0,34.6,13.6,28,4.4))}),(90,{P(sel(80,0,32.6,12.0,28,4.4))})])) | move(-80,0,-78) | rot(0,7.1,0) | move(80,0,79)','black_steel')
part('pins','union([cy(r,-16.4,16.4,x,z,20) | bevel(all,.5) for (x,z,r) in [(-22,121,2.6),(6,118,2.6),(-84,130,3.6),(122,130,3.6)]])','black_steel')
both('_tx','rcv_screw',[(-60,124),(34,128)],15.4)
# selector, bolt catch, mag release on both sides
for s,n in((-1,'r'),(1,'l')):
    y=lambda a,b:f'{min(s*a,s*b)}, {max(s*a,s*b)}'
    part(f'selector_{n}',f'cy(6.6,{y(14.6,18.4)},-44,120,28) | bevel(all,.7) | add(exzb({P([(-46,117),(-22,113.4),(-20,117),(-23,121.6),(-44,124)])}, {y(16.6,20.2)}, .7, 2)) | cut([box(.9,3,10,at=(-34+i*2.4,{s*20.8},118)) for i in range(5)])','black_steel')
part('mag_button','rbox(11,4.6,8.4,1.4,38,-17,121,2) | cut([box(12,2,.8,at=(38,-19.6,118.6+i*1.6)) for i in range(4)])','black_steel'); part('mag_fence',f'exzb({P([(26,112),(48,112),(50,127),(44,131),(26,127)])}, -17.6, -14.8, .7, 1) | cut(exz(rect2d(14,11,at=(38,121),r=2,segs=3),-30,0))','coat_tan')
part('bolt_catch',f'exzb({P([(30,136),(48,136),(48,124),(42,112),(35,112),(33,124)])}, 15.0, 18.6, .9, 2) | cut([box(20,2,.9,at=(39,19.2,127+i*2)) for i in range(4)])','black_steel'); part('bolt_catch_pin','cx(1.4,29,50,17,123,12)','steel')
# trigger guard and trigger
tg=spl([(48,86),(42,75),(28,69),(6,68),(-10,71.5),(-18,80),(-22,92)],30)
part('trigger_guard',f'sweep(rect2d(4.2,14,r=1.6,segs=3), {pts([(a,0,b) for a,b in tg])}, up=(0,1,0))','coat_tan')
part('trigger',f'exzb({P(spl([(2,106),(12,106),(12,99),(10,92),(12.4,84),(15.6,78.4),(13,77.2),(6.6,82),(3,90),(1.6,98)],40,True))}, -4.4, 4.4, 1.1, 2)','red_alu')
# ---- pistol grip --------------------------------------------------------------------------------
GR=[(8,-83,44,15.6),(11,-82.6,45.6,16.4),(24,-77,43,16.2),(40,-70.5,40,16),(56,-64.5,39,15.8),(72,-58,40,15.6),(86,-52,44,15.2),(100,-46,52,14.6),(107,-43,56,14.2)]
gs=lambda z,o=0:(lambda q:sel(q[0]+0,0,q[1]/2+o,q[2]+o,36,2.6))(sitp(z,GR))
gz=[8,9.4,12]+list(np.arange(18,107,7.4))+[107]
part('grip','loft(['+','.join(f'({f(z)},{pts(gs(z,-1.6 if z<9 else (-.5 if z<11 else 0)))})' for z in gz)+'])','polymer')
part('grip_ribs','union(['+', '.join(f'loft([({z},{pts(gs(z,.15))}),({z+.8},{pts(gs(z+.8,1.0))}),({z+3.2},{pts(gs(z+3.2,1.0))}),({z+4},{pts(gs(z+4,.15))})]) | intersect(box(26,60,200,at=({f(sitp(z,GR)[0]+(27 if z<96 else 60))},0,50)))' for z in(22,31,40,49,58,67,76))+'])','rubber')
part('grip_cap',f'loft([(4.6,{pts(gs(8,-3.4))}),(5.8,{pts(gs(8,-1.6))}),(8.4,{pts(gs(8.4,-1.0))})])','black_steel'); both('_hex','grip_screw',[(-62,94)],14.2)
# ---- magazine : three curved segments with ribs, window and base ----------------------------------------
mc=lambda z:80+ (80-z)*.02+ .00115*(80-z)**2; ma=lambda z:math.atan(-(.02+.0023*(80-z)))
def ms(z,o=0,w=0): 
    c=mc(z); return sel(c,0,(30.6+o),11.8+o+w,36,5)
mzs=[96,84]+list(np.arange(76,-46,-9))+[-46]
part('mag_a','loft(['+','.join(f'({f(z)},{pts(ms(z))})' for z in sorted(q for q in mzs if q>=13))+'])','polymer_tan'); part('mag_b','loft(['+','.join(f'({f(z)},{pts(ms(z))})' for z in sorted(q for q in mzs if q<=13))+'])','polymer_tan')
rib=lambda z,o,h:f'loft([({f(z)},{pts(ms(z,.1))}),({f(z+.8)},{pts(ms(z+.8,o))}),({f(z+h-.8)},{pts(ms(z+h-.8,o))}),({f(z+h)},{pts(ms(z+h,.1))})])'
part('mag_ribs','union(['+', '.join(rib(z,1.1,3.6) for z in(-36,-26.5,-17,-7.5,2,58))+'])','polymer_tan')
part('mag_spine','union(['+', '.join('sweep(rect2d(2.2,4.6,r=.8,segs=2), '+pts([(mc(z)+dx,s*12.0,z) for z in np.arange(-42,60,11)])+', up=(0,1,0))' for s in(-1,1) for dx in(-20,20))+'])','polymer_tan')
wn=[(mc(z)+dx,z) for dx,z in[(-12,52),(-4,52)]+[(-4,z) for z in(40,28,16,14)]+[(-12,14)]+[(-12,z) for z in(28,40)]]
part('mag_window','union(['+', '.join(f'exzb({P(wn)}, {a}, {b}, .4, 1)' for a,b in((-12.7,-11.2),(11.2,12.7)))+'])','smoke_window'); part('mag_rounds','union(['+', '.join(f'cx(4.6,{f(mc(z)-24)},{f(mc(z)+4)},{s*6.6},{z},16)' for z in(18.6,27.8,37,46.2) for s in(-1,1))+'])','brass')
part('mag_base',f'loft([(-57,{pts(ms(-46,-1.6))}),(-55.4,{pts(ms(-46,1.8))}),(-49,{pts(ms(-46,3.2))}),(-46,{pts(ms(-46,2.6))}),(-44.6,{pts(ms(-45,1.0))})]) | cut([box(90,1.6,30,at=({f(mc(-46))},s*4,-61)) for s in [-1,1]])','polymer'); part('mag_pull',f'sweep(rect2d(2.6,13,r=.9,segs=2), {pts([(mc(-46)+x,0,z) for x,z in spl([(-20,-54),(-19,-66),(-8,-74),(8,-74),(19,-66),(20,-54)],24)])}, up=(0,1,0))','rubber')
# ---- handguard ------------------------------------------------------------------------------------------------
HX0,HX1=133,398
hg=[(-13,TOP-6),(-18.6,170),(-19.4,160),(-19.4,143),(-15,131.6),(-9,128),(9,128),(15,131.6),(19.4,143),(19.4,160),(18.6,170),(13,TOP-6)]
sl=lambda x,a,L:f'(slot2d({L},7.2,segs=12) | extrude2d(13,34) | rot({a},0,0) | move({x},0,{B-6}))'
part('handguard',f'exxb({P(hg)}, {HX0}, {HX1}, 1.6, 2) | cut(cx(15.4,{HX0-5},{HX1+5},0,{B-4},44)) | cut(['+', '.join(sl(x,a,32) for x in(168,212,256,300,344) for a in(90,-90))+']) | cut(['+', '.join(sl(x,a,24) for x in(190,234,278,322,366) for a in(42,-42))+']) | cut(['+', '.join(sl(x,180,32) for x in(160,212,360))+f']) | cut(exz({P([(384,126),(400,126),(400,140)])},-30,30))','coat_dark')
part('barrel_nut',f'pipe(18.0,14.2,9,segs=48,axis="x",at=(129,0,{B-3})) | cut([box(12,2.6,3,at=(129,0,18)) | move(0,0,0) | rot(i*20,0,0) | move(0,0,{B-3}) for i in range(18)])','steel'); both('_hex','hg_screw',[(142,150),(142,138)],19.4)
# barrel, gas block, muzzle brake
part('barrel_a',f'cx(10.6,120,262,0,{B},36)','barrel'); part('barrel_b',f'cx(9.4,262,420,0,{B},36) | cut([box(120,3.4,6) | move(330,0,10.4) | rot(i*60+30,0,0) | move(0,0,{B}) for i in range(6)])','barrel'); part('barrel_c',f'cx(8.6,420,476,0,{B},36) | cut(cx(4,470,480,0,{B},20))','barrel')
part('gas_block',f'cx(13.6,300,328,0,{B},40) | add(rbox(28,13,16,2,314,0,{B+12},2)) | bevel(vertical,.3) | cut(cx(9.2,290,340,0,{B},36))','black_steel'); part('gas_tube',f'cx(3.2,120,304,0,{B+15},16)','steel'); part('gas_screws',f'union([cyl(2.4,2,segs=16,at=(x,0,{B-13.4})) | cut(cyl(1.3,3,segs=6,at=(x,0,{B-14.4}))) for x in [307,321]])','steel')
part('brake',f'cx(11.6,470,538,0,{B},44) | bevel(all,1.2,segs=2) | cut(cx(5.4,460,545,0,{B},28)) | cut([box(5.4,30,14.6) | rot(0,-14,0) | move(490+i*13,0,{B}) for i in range(4)]) | cut([box(4,5,8,at=(488+i*13,0,{B+13})) for i in range(4)]) | cut([box(9,30,3,at=(476,0,{B}+s*11.4)) for s in [-1,1]])','black_steel'); part('brake_washer',f'pipe(11.0,8,3,segs=36,axis="x",at=(468,0,{B})) | bevel(all,.5)','steel'); part('bore_dark',f'cx(5.2,470,474,0,{B},24)','void')
part('brake_teeth',f'pipe(10.8,7.2,7,segs=36,axis="x",at=(539,0,{B})) | cut([box(8,3.6,8) | move(3,0,9.4) | rot(i*60,0,0) | move(539,0,{B}) for i in range(6)])','black_steel')
# ---- stock -------------------------------------------------------------------------------------------------------
part('buffer_tube',f'cx(14.2,-262,-90,0,{B-6},40) | bevel(all,.8) | cut([cyl(3.4,8,segs=16,at=(-120-i*22,0,{B-21})) for i in range(6)])','black_steel'); part('castle_nut',f'pipe(17.4,13.6,7,segs=44,axis="x",at=(-100,0,{B-6})) | cut([box(9,4,3.4) | move(0,0,17.2) | rot(i*45,0,0) | move(-102.6,0,{B-6}) for i in range(8)])','steel'); part('end_plate',f'exxb({P([(-15,134),(15,134),(18,142),(18,162),(13,172),(-13,172),(-18,162),(-18,142)])}, -96.4, -92, .8, 1)','black_steel')
st=[(-150,170),(-160,173),(-300,173),(-318,171),(-326,166),(-330,62),(-322,57),(-306,60),(-292,78),(-262,104),(-214,121),(-172,128),(-150,134)]
part('stock',f'exzb({P(st[::-1])}, -17.0, 17.0, 3.2, 3) | cut(cx(14.8,-240,-140,0,{B-6},40)) | cut(exz({P(spl([(-300,92),(-296,122),(-276,132),(-232,134),(-250,122),(-276,104),(-292,86)],36,True))},-40,40)) | cut([exz(slot2d(52,6,at=(-232,151),segs=10),a,b) for (a,b) in [(-40,-15.6),(15.6,40)]]) | cut([exz({P([(-318,160-i*9),(-306,160-i*9),(-306,156-i*9),(-318,156-i*9)])},a,b) for i in range(3) for (a,b) in [(-40,-15.8),(15.8,40)]])'.replace("{P([(-318,160-i*9),(-306,160-i*9),(-306,156-i*9),(-318,156-i*9)])}","[(-318,160-i*9)]") if 0 else f'exzb({P(st[::-1])}, -17.0, 17.0, 3.2, 3) | cut(cx(14.8,-240,-140,0,{B-6},40)) | cut(exz({P(spl([(-300,92),(-296,122),(-276,132),(-232,134),(-250,122),(-276,104),(-292,86)],36,True))},-40,40)) | cut([exz(slot2d(52,6,at=(-232,151),segs=10),a,b) for (a,b) in [(-40,-15.6),(15.6,40)]]) | cut([box(14,8,4,at=(-306,s*19.4,162-i*9)) for i in range(4) for s in [-1,1]])','polymer')
part('stock_cheek',f'exxb({P([(-15,166),(-17.8,158),(-20,160),(-19,171),(-11,179),(0,181),(11,179),(19,171),(20,160),(17.8,158),(15,166)][::-1])}, -300, -176, 2.4, 3) | cut([box(3,60,3,at=(-290+i*12,0,182.4)) for i in range(10)])','rubber')
part('butt_pad',f'loft([({-342},{pts(sel(0,115,14.8,54,36,3))}),(-339,{pts(sel(0,115,17.4,57,36,3))}),(-327,{pts(sel(0,115.4,17.6,57.4,36,3.2))})]) | rot(90,0,0) | rot(0,0,90) | cut([box(5,60,4.4,at=(-343,0,68+i*10.4)) for i in range(10)])','rubber')
part('stock_lever',f'exzb({P([(-214,122),(-166,128),(-160,122),(-168,116),(-210,110),(-218,114)])}, -6, 6, 1.2, 2) | cut([box(2,20,3,at=(-206+i*5,0,110.6+i*.9)) for i in range(7)])','black_steel'); part('stock_pins','union([cy(2.8,-17.8,17.8,x,z,18) | bevel(all,.5) for (x,z) in [(-170,136),(-312,72)]])','steel')
def qd(n,x,z,y): part(n,f'union([pipe(7.4,4.6,3.4,segs=28,axis="y",at=({x},s*{y},{z})) | bevel(all,.6) for s in [-1,1]])','steel'); part(n+'_in',f'union([cy(4.7,s*{y}-1.0,s*{y}-.2,{x},{z},20) for s in [-1,1]])','void')
qd('qd_stock',-316,124,17.0); qd('qd_hand',384,152,19.0)
# ---- optic : prism sight with mount, caps and turrets ------------------------------------------------------------------
OZ=214
part('optic_tube',f'revolve([(15.2,0),(18.6,0),(19.4,2),(19.4,16),(17.6,19),(15.6,22),(15.6,66),(18.4,72),(21.4,78),(21.4,98),(20.4,100),(17.6,100),(17.6,96),(15.2,94)],segs=48) | rot(0,90,0) | move(4,0,{OZ})','alu'); part('optic_body',f'rbox(40,33,33,4,44,0,{OZ},3) | cut([box(1.6,60,34,at=(30+i*4.6,0,{OZ+16})) | cut(box(9,29,60,at=(30+i*4.6,0,{OZ}))) for i in range(7)])','alu')
part('optic_rings',f'union([pipe(20.0,18,w,segs=48,axis="x",at=(x,0,{OZ})) | bevel(all,.4) for (x,w) in [(9.6,3.4),(16.4,2.0)]]) | add([box(16,1.1,1.6) | move(12,0,19.8) | rot(i*20,0,0) | move(0,0,{OZ}) for i in range(18)])','alu'); part('optic_front',f'cx(17.7,97.2,98.6,0,{OZ},40)','lens'); part('optic_rear',f'cx(15.4,6.4,7.8,0,{OZ},40)','lens')
part('optic_inner',f'cx(14.6,9,95,0,{OZ},24)','void')
part('turret_top',f'cyl(9.6,9,segs=36,at=(46,0,{OZ+20})) | bevel(top_rim,1.0,segs=2) | cut([box(1.2,3,12) | move(0,9.8,0) | rot(0,0,i*18) | move(46,0,{OZ+20}) for i in range(20)]) | cut(box(12,1.6,1.8,at=(46,0,{OZ+24.6})))','black_steel'); part('turret_side',f'cy(9.6,-25.4,-16,46,{OZ},36) | bevel(all,1.0,segs=2) | cut([box(1.2,12,3) | move(0,0,9.8) | rot(0,i*18,0) | move(46,-22,{OZ}) for i in range(20)]) | cut(box(12,1.8,1.6,at=(46,-25.4,{OZ})))','black_steel'); part('optic_battery',f'cy(10.4,16,24.6,46,{OZ},36) | bevel(all,1.2,segs=2) | cut(box(14,2,2,at=(46,24.8,{OZ}))) | add([rbox(4,6,3,.7,46+11*cos(i*pi/3),20,{OZ}+11*sin(i*pi/3),1) for i in range(6)])','black_steel')
part('mount',f'exzb({P([(14,TOP+4),(84,TOP+4),(84,TOP+10),(76,TOP+14),(72,OZ-14),(18,OZ-14),(20,TOP+14),(14,TOP+10)])}, -11.4, 11.4, 1.2, 2) | cut(exz(slot2d(34,9,at=(47,{TOP+12.6}),segs=12),-30,30))','alu'); part('mount_clamp',f'union([exzb({P([(16,TOP-.6),(82,TOP-.6),(82,TOP+8),(16,TOP+8)])}, s*13.0-2.0, s*13.0+2.0, .8, 1) for s in [-1,1]])','alu'); part('mount_nuts',f'union([cyl(5,4,segs=6,axis="y",at=(x,-16.6,{TOP+3.4})) | bevel(all,.5) for x in [28,68]]) | add([cy(2.6,-20.4,-18,x,{TOP+3.4},16) for x in [28,68]])','steel'); part('mount_caps',f'union([cx(17.6,{{a}},{{b}},0,0,8) for q in []])' if 0 else f'union([pipe(23.4,19.4,3.4,segs=44,axis="x",at=(x,0,{OZ})) | bevel(all,.8) for x in [92]])','rubber')
part('flip_cap',f'cyl(21,3.4,segs=40) | bevel(all,.9,segs=2) | rot(0,108,0) | move(102,0,{OZ+46})','rubber'); part('flip_hinge',f'rbox(8,12,6,1.4,94,0,{OZ+23.6},1)','rubber')
# folded iron sights
for n,x,s in(('rear',-70,1),('front',378,-1)):
    part(f'iron_{n}_base',f'rbox(26,24,6,1.4,{x},0,{TOP+6},2) | add(cy(3.6,-13.4,13.4,{x-s*8},{TOP+10},20))','black_steel'); part(f'iron_{n}_leaf',f'rbox(32,15,5,1.2,{x+s*10},0,{TOP+11.4},2) | cut(rbox(13,8,12,1,{x+s*16},0,{TOP+11.4},1))','black_steel'); part(f'iron_{n}_knob',f'cy(4.0,-16.4,-12.6,{x+s*6},{TOP+6},22) | bevel(all,.6) | cut(box(9,1.2,1.2,at=({x+s*6},-16.6,{TOP+6})))','steel')
# ---- foregrip, light, laser box -----------------------------------------------------------------------------------------
part('foregrip',f'exzb({P(spl([(262,127),(326,127),(330,120),(322,110),(302,97),(282,84),(270,78),(260,80),(257,92),(256,112)],50,True))}, -12.6, 12.6, 3.4, 3) | cut([box(1.6,40,60) | rot(0,-52,0) | move(268+i*8,0,{{z}}) | cut(box(200,21.6,200,at=(290,0,100))) for i in range(6)])'.replace('{z}','92+i*5'),'polymer_tan'); part('foregrip_mount','rbox(58,17,5,1.2,294,0,127.4,1)','black_steel')
LY=-32; LZ=150
_g=[(0,318),(11.4,318),(12.4,319)]
for q in range(8): _g+=[(12.4,324+q*3.6),(11.2,324.3+q*3.6),(11.2,325.9+q*3.6),(12.4,326.2+q*3.6)]
_g+=[(12.4,391),(11.4,392),(0,392)]
part('light_body',f'revolve({P(_g)},segs=36) | rot(0,90,0) | move(0,{LY},{LZ})','alu'); part('light_head',f'revolve([(10,0),(13,0),(15.8,8),(15.8,17),(14.6,18.4),(16.4,20),(16.4,25),(13.4,25),(13.4,21),(10,20)],segs=44) | rot(0,90,0) | move(390,{LY},{LZ})','alu'); part('light_reflect',f'revolve([(0,1),(3,1),(13,14),(13.6,14),(13.6,0),(0,0)],segs=36) | rot(0,90,0) | move(394,{LY},{LZ})','chrome'); part('light_lens',f'cx(13.5,409.4,410.8,{LY},{LZ},40)','lens'); part('light_led',f'rbox(1.8,4.4,4.4,.4,396,{LY},{LZ},1)','led_white')
part('light_tail',f'cx(11.6,306,319,{LY},{LZ},36) | bevel(all,1.4,segs=2) | cut([box(16,1.2,1.6) | move(312,0,11.8) | rot(i*20,0,0) | move(0,{LY},{LZ}) for i in range(18)])','alu'); part('light_button',f'cx(7.4,302.6,307,{LY},{LZ},28) | bevel(all,1.4,segs=2)','rubber'); part('light_mount',f'rbox(34,14,15,2,342,-20.6,{LZ},2) | add(pipe(14.8,12.2,11,segs=40,axis="x",at=(342,{LY},{LZ})))','black_steel'); part('light_mount_screw',f'cyl(3,4,segs=20,at=(342,{LY},{LZ+15.6})) | bevel(top_rim,.5) | cut(cyl(1.6,4,segs=6,at=(342,{LY},{LZ+17.4})))','steel')
part('laser_box',f'rbox(58,25,20,3,346,0,{TOP+15},2) | cut(cx(4.6,370,380,-6,{TOP+16},20)) | cut(cx(4.6,370,380,6,{TOP+16},20)) | cut([box(1.4,40,30,at=(326+i*3.4,0,{TOP+24})) | cut(box(5,21,30,at=(326+i*3.4,0,{TOP+16}))) for i in range(7)])','coat_tan'); part('laser_lens',f'union([cx(4.5,372,373.4,s*6,{TOP+16},20) for s in [-1,1]])','lens'); part('laser_btn',f'cyl(5.6,2.6,segs=26,at=(357,0,{TOP+25.4})) | bevel(top_rim,.9,segs=2)','red_rubber'); part('laser_knobs',f'union([cyl(2.6,2.4,segs=18,at=(368,0,{TOP+25})) | cut(box(5,.9,2,at=(368,0,{TOP+26.4}))), cy(2.6,-14,-12,364,{TOP+16},18)])','steel'); part('laser_foot',f'rbox(40,22,7,1.4,346,0,{TOP+4.6},1)','black_steel')
cb=spl([(320,3,TOP+16),(306,4,TOP+13),(292,9,TOP+9),(276,14,TOP+4),(262,16.6,TOP-3),(244,17.0,TOP-5),(226,16.6,TOP-3)],26); CABLE=cb; part('cable',f'sweep(circle2d(2.0,segs=8), {pts(cb)})','rubber'); part('tape_switch',f'rbox(46,7.4,12,1.8,206,20.8,{TOP-13},2) | cut([box(1.4,3,9,at=(190+i*5,24.8,{TOP-13})) for i in range(7)])','rubber')
# rail covers on the left and lower slots
part('rail_covers',f'union([rbox(76,5,17,1.8,x,21.0,{B-6},2) | cut([box(3,3,30,at=(x-32+i*8,24.0,{B-6})) for i in range(9)]) for x in [256,340]])','polymer')
# hand stop cord : wrist loop of paracord on the rear swivel
lp=spl([(-316,-21,124),(-324,-24,108),(-334,-24,84),(-326,-24,62),(-312,-24,60),(-304,-24,76),(-308,-24,104),(-315,-21,122)],40); CORD=lp; part('cord',f'sweep(circle2d(2.1,segs=8), {pts(lp)})','cord'); part('cord_knot','union([sphere(4.4,segs=14,rings=8) | scale(1,.8,1.2) | move(-315,-23,117), torus(3.6,1.9,segs=16,rings=8) | rot(20,0,0) | move(-315.6,-24,110)])','cord'); part('cord_bead','cyl(5,11,segs=20,at=(-318.4,-24,99)) | bevel(all,1.6,segs=2)','brass')
if __name__=='__main__': out(os.path.dirname(os.path.abspath(__file__))+'/assault_rifle.sculta')
