"""Full size service pistol with slide windows, compact red dot, weapon light, a spare magazine and loose rounds. mm. Bore along +X, right side faces -Y."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'coat_slide','coat_frame','steel','barrel','brass','copper','alu','black_steel'}
ZB=128                                           # bore height
def cut_(*a): return ''.join(f' | cut({x})' for x in a)
# ---- slide ---------------------------------------------------------------------
S0,S1=-52,146; ST=ZB+13.5; SB=ZB-13.2
raw(f'_sp = {pts([(-12.6,SB),(12.6,SB),(12.6,ZB+4.2),(9.4,ST),(-9.4,ST),(-12.6,ZB+4.2)])} | fillet2d(1.0,segs=2)')
ser=lambda x0,n,p,w,sl,z0,z1:'['+', '.join(f'exz([({f(x0+i*p)},{z0}),({f(x0+i*p+w)},{z0}),({f(x0+i*p+w+sl)},{z1}),({f(x0+i*p+sl)},{z1})],{a},{b})' for i in range(n) for a,b in((-20,-11.7),(11.7,20)))+']'
win=lambda x0,x1,z0,z1,s:f'exzb({pts([(x0,z0),(x1,z0),(x1+s,z1),(x0+s,z1)])}, -30, 30, .01, 1)'
raw(f'_nose = exz([({S1-16},{SB-5}),({S1+6},{SB-5}),({S1+6},{SB+10})], -30, 30)')
part('slide',f'exxb(_sp, {S0}, {S1}, 1.1, 2) | cut(cx(8.4,-60,160,0,{ZB},36)) | cut(box(170,15.6,14,at=(60,0,{SB+5}))) | cut(exzb([(20,{ZB-2.8}),(58,{ZB-2.8}),(58,{ST+6}),(20,{ST+6})],-30,8.6,.01,1)) | cut({ser(-47,8,4.2,1.7,3.4,SB+2.5,ZB+5.4)}) | cut({ser(66,5,4.2,1.7,3.4,SB+2.5,ZB+5.4)})'+f' | cut([exz([(92+i*14,{ZB-4}),(100+i*14,{ZB-4}),(103.6+i*14,{ZB+4.2}),(95.6+i*14,{ZB+4.2})],-30,30) for i in range(3)]) | cut([rbox(9,11,8,2,(96+i*14),0,{ST+2.6},2) for i in range(3)]) | cut(rbox(44,19.4,6,1.2,-22,0,{ST+1.6},1)) | cut(_nose) | cut(cx(5.6,-60,-40,0,{ZB+0},20))','coat_slide')
part('slide_rails',f'union([box(150,1.8,3.2,at=(20,s*9.2,{SB+1.6})) for s in [-1,1]])','steel')
part('ejector_port_inner',f'exzb([(21,{ZB-9}),(57,{ZB-9}),(57,{ZB+2}),(21,{ZB+2})], 8.0, 10.2, .3, 1)','black_steel')
part('barrel_hood',f'cx(8.0,18,62,0,{ZB},40) | add(rbox(38,15.4,11.4,1.4,39.4,0,{ZB+6.0},2))','barrel')
part('barrel',f'cx(7.2,60,151,0,{ZB},40) | cut(cx(4.6,60,170,0,{ZB},28)) ','barrel'); part('muzzle_threads','union(['+', '.join(f'torus(6.7,.55,segs=32,rings=6) | rot(0,90,0) | move({f(150.6+i*1.1)},0,{ZB})' for i in range(2))+'])','barrel')
part('thread_cap',f'pipe(8.6,5.1,12,segs=40,axis="x",at=(158,0,{ZB})) | bevel(all,.7) | cut([box(8,1.0,1.4) | move(0,0,8.8) | rot(i*18,0,0) | move(158,0,{ZB}) for i in range(20)])','steel'); part('bore_dark',f'cx(4.7,140,143,0,{ZB},24)','void')
part('rifling',f'pipe(4.75,4.2,18,segs=28,axis="x",at=(152,0,{ZB})) | cut([box(20,1.5,1.4) | move(0,0,4.6) | rot(i*60,0,0) | move(152,0,{ZB}) for i in range(6)])','barrel')
part('guide_rod',f'cx(3.6,60,147.4,0,{SB+3.6},24) | bevel(all,.6) | cut(cx(1.6,146,150,0,{SB+3.6},6))','steel')
part('recoil_spring','sweep(circle2d(.8,segs=5), '+pts([(88+44*i/(11*12),5.2*math.cos(2*math.pi*i/12),SB+3.6+5.2*math.sin(2*math.pi*i/12)) for i in range(11*12+1)])+')','steel')
part('extractor',f'rbox(24,2.0,5.0,.7,8,-12.3,{ZB+.6},1) | add(rbox(4,2.6,6.4,.6,19,-12.2,{ZB+.4},1))','steel'); part('extractor_pin',f'cyl(1.1,7,segs=12,at=(1,-10.4,{ZB+4.4}))','steel')
part('chambered',f'cx(4.9,20,28,-.6,{ZB},24) | bevel(all,.3)','brass')
part('striker_plate',f'exxb([(-6.4,{SB+4}),(6.4,{SB+4}),(6.4,{ZB+7}),(4.4,{ZB+9}),(-4.4,{ZB+9}),(-6.4,{ZB+7})], {S0-1.2}, {S0+1}, .5, 1) | cut(cx(2.2,{S0-3},{S0},0,{ZB},20))','black_steel'); part('striker_tip',f'cx(1.7,{S0-1.0},{S0+1},0,{ZB},16)','red_paint')
# sights
part('front_sight',f'exzb([(131,{ST-.4}),(141,{ST-.4}),(141,{ST+5.2}),(135,{ST+5.2})], -1.9, 1.9, .3, 1) | add(rbox(12,6,1.4,.4,136,0,{ST+.2},1)) | cut(cx(1.0,120,150,0,{ST+3.4},14))','black_steel'); part('front_fiber',f'cx(.95,134,141.2,0,{ST+3.4},14)','fiber')
part('rear_sight',f'exxb([(-9.6,{ST-1}),(9.6,{ST-1}),(8.4,{ST+5.4}),(1.9,{ST+5.4}),(1.9,{ST+2.4}),(-1.9,{ST+2.4}),(-1.9,{ST+5.4}),(-8.4,{ST+5.4})], -50, -43.6, .5, 1)','black_steel'); part('rear_dots',f'union([cx(1.0,-50.4,-49.6,s*5,{ST+3.2},16) for s in [-1,1]])','paint_white')
# compact red dot
OZ=ST-1.4
part('optic_base',f'exxb([(-11.4,{OZ}),(11.4,{OZ}),(12.6,{OZ+3}),(12.6,{OZ+9}),(10.6,{OZ+10.6}),(-10.6,{OZ+10.6}),(-12.6,{OZ+9}),(-12.6,{OZ+3})], -42.5, -1.5, 1.0, 2) | cut(rbox(24,17,10,1.6,-18,0,{OZ+11},2))','alu')
part('optic_hood',f'exxb([(-12.8,{OZ+5}),(12.8,{OZ+5}),(12.8,{OZ+20}),(9.4,{OZ+25}),(-9.4,{OZ+25}),(-12.8,{OZ+20})], -14, -3, 1.0, 2) | cut(exxb([(-10.4,{OZ+8}),(10.4,{OZ+8}),(10.4,{OZ+19.2}),(8.2,{OZ+22.6}),(-8.2,{OZ+22.6}),(-10.4,{OZ+19.2})], -30, 10, .01, 1))','alu')
part('optic_wings',f'union([exzb([(-40,{OZ+8}),(-12,{OZ+8}),(-12,{OZ+17}),(-20,{OZ+13.4}),(-36,{OZ+11.6})], s*11.7-1.1, s*11.7+.8, .4, 1) for s in [-1,1]])','alu')
part('optic_lens',f'exx([(-10.6,{OZ+7.8}),(10.6,{OZ+7.8}),(10.6,{OZ+19.4}),(8.3,{OZ+22.8}),(-8.3,{OZ+22.8}),(-10.6,{OZ+19.4})], -8.6, -7.2)','lens')
part('optic_emitter',f'rbox(6,6,2.4,.6,-33,0,{OZ+6.8},1)','black_steel'); part('optic_diode',f'sphere(1.1,segs=12,rings=8,at=(-32,0,{OZ+8.2}))','led_red'); part('optic_btn',f'union([cy(2.6,s*12.9-.7,s*12.9+.7,x,{OZ+6},16) | bevel(all,.4) for s in [-1,1] for x in [-32,-24]])','rubber')
part('optic_screws',f'union([cyl(2.3,1.6,segs=18,at=(-27,s*9.6,{OZ+10.8})) | bevel(top_rim,.3) | cut(cyl(1.2,1.4,segs=6,at=(-27,s*9.6,{OZ+11.6}))) for s in [-1,1]])','steel'); part('optic_adjust',f'cy(2.2,-13.5,-12,-9,{OZ+16},18) | bevel(all,.3) | cut(box(3.6,1.2,.7,at=(-9,-13.6,{OZ+16})))','steel')
# ---- frame ---------------------------------------------------------------------------
FT=SB+1.2
g=lambda z:-.30*(z-96)                              # grip rake
gx=lambda x,z:x+(-(96-z)*.30)
fr=[(-55,FT),(138,FT),(138,FT-13),(134,FT-15),(72,FT-15),(66,FT-18)]
back=[(-46,60),(-47,75),(-46.4,86),(-49,96),(-57,104.5),(-66,109.6),(-67,113),(-61,FT-1)]
# lower grip outline (raked)
gf=spl([(16,92),(9.5,86),(6.4,76),(3.0,62),(-1.4,46),(-6.2,30),(-9.6,18),(-10.6,9)],26); gb=spl([(-57.4,6),(-57.6,18),(-55.6,32),(-52,48),(-48.4,62),(-46.6,76),(-48,88),(-54,98),(-62,105),(-68,109.4),(-67.6,112.6),(-60,FT-.6)],34)
outl=[(138,FT-13),(138,FT),(-50,FT)]+[tuple(p) for p in gb[::-1]]+[tuple(p) for p in gf[::-1]]+[(24,95),(66,95.6),(72,FT-15),(134,FT-15)]
part('frame',f'exzb({pts(outl)}, -12.2, 12.2, 1.6, 3) | cut(box(150,14,20,at=(20,0,{FT}))) | cut([box(3.4,30,4.6,at=(82+i*10,0,{FT-14.2})) for i in range(6)]) | cut([exz([(74,{FT-10.4}),(140,{FT-10.4}),(140,{FT-7.4}),(74,{FT-7.4})],a,b) for (a,b) in [(-20,-10.4),(10.4,20)]]) | cut(exz(slot2d(26,6,at=(103,{FT-4}),segs=10),-20,-11.2)) | cut(exz(slot2d(26,6,at=(103,{FT-4}),segs=10),11.2,20))','coat_frame')
part('frame_dust_pins',f'union([cy(1.9,-12.7,12.7,x,z,16) | bevel(all,.4) for (x,z) in [(60,103.4),(-34,103),(16,102)]])','steel')
part('grip_swell','loft(['+','.join(f'({f(z)},{pts(sel(sx,0,l,w,36,2.7))})' for z,sx,l,w in[(z,(np.interp(z,gf[::-1,1],gf[::-1,0])+np.interp(z,gb[:,1],gb[:,0]))/2,(np.interp(z,gf[::-1,1],gf[::-1,0])-np.interp(z,gb[:,1],gb[:,0]))/2-1.2,w) for z,w in((10,13.6),(20,14.0),(34,14.2),(48,14.6),(62,15.0),(74,14.6),(84,13.4),(91,12.0))])+'])','polymer')
gr=[(gx(-26+k,z),z) for k,z in()]
gp=spl([(-3.5,82),(-9.4,56),(-16.6,28),(-19.4,16),(-34,14.5),(-49.6,16.5),(-47,34),(-41.6,58),(-39.6,76),(-33,85),(-20,88)],52,True)
for s,n in((-1,'r'),(1,'l')): part(f'grip_panel_{n}',f'exzb({pts(gp)}, {-17.4 if s<0 else 13.2}, {-13.2 if s<0 else 17.4}, 1.5, 3)','g10')
raw('_hex = cyl(3.1,2.0,segs=24,z0=-1) | bevel(top_rim,.45,segs=2) | cut(cyl(1.6,2,segs=6,z0=.1)) | mat("steel", metallic=1)')
inst('_hex','grip_screw_r',[(-20,-17.6,76),(-36,-17.6,24)],[(90,0,0)]*2); inst('_hex','grip_screw_l',[(-20,17.6,76),(-36,17.6,24)],[(-90,0,0)]*2)
part('grip_medal_r','cy(6.4,-18.0,-16.4,-27.6,55,36) | bevel(all,.5,segs=2)','brass'); part('grip_medal_l','cy(6.4,16.4,18.0,-27.6,55,36) | bevel(all,.5,segs=2)','brass')
part('magwell',f'loft([(-1,{pts(sel(-34.4,0,28.4,17.6,36,3.2))}),(2,{pts(sel(-34.2,0,28.8,18.0,36,3.2))}),(12,{pts(sel(-33.4,0,26.6,16.2,36,3.0))}),(14,{pts(sel(-33.2,0,25.4,15.0,36,3.0))})]) | cut(loft([(-3,{pts(sel(-34.4,0,24.0,13.6,28,3.4))}),(8,{pts(sel(-33.6,0,20.0,10.4,28,3.4))}),(16,{pts(sel(-33.4,0,19.6,10.2,28,3.4))})]))','alu'); part('magwell_pin','cy(1.8,-17.0,17.0,-52.6,7.4,14) | bevel(all,.4)','steel')
# trigger guard, trigger, controls
tg=spl([(68,97),(69,88),(67.4,79.5),(60,73.6),(46,71.6),(30,72.6),(18,77.6),(11,85),(6,92)],36)
part('trigger_guard',f'sweep(rect2d(4.4,11.6,r=1.5,segs=3), {pts([(a,0,b) for a,b in tg])}, up=(0,1,0))','coat_frame'); part('guard_hook','rbox(3.6,11.2,10,1.0,69.6,0,82,1) | cut([box(3,14,.9,at=(71.6,0,78.6+i*1.8)) for i in range(5)])','coat_frame')
part('trigger',f'exzb({pts(spl([(34,98),(43,98),(43,92),(41,86.5),(41.6,81),(43.4,77.4),(41,76.4),(36.6,79.6),(34.4,86),(33.6,92)],40,True))}, -4.6, 4.6, 1.1, 2) | cut([cy(1.5,-10,10,38.6,z,14) for z in [84,88.6,93]])','red_alu'); part('trigger_blade',f'exzb({pts(spl([(41,93),(43.6,92),(42.6,86.5),(43.0,81),(44.0,79),(41,80.6),(40,86)],20,True))}, -1.4, 1.4, .4, 1)','black_steel')
part('slide_stop',f'exzb({pts([(-6,108.6),(34,108.6),(40,106),(43,102.6),(40,99.8),(34,101.6),(30,104.6),(-1,104.6),(-7,106)])}, 12.0, 14.6, .5, 1) | add(rbox(13,4.6,4.4,.9,-1,14.4,108.0,1)) | cut([box(.8,3,8,at=(-5.6+i*1.9,17.2,108)) for i in range(6)])','black_steel'); part('slide_stop_pin','cy(2.8,-13.4,-11.6,38,103.6,20) | bevel(all,.5)','steel')
part('takedown',f'rbox(17,3.4,5.2,1.3,61,13.0,109,2) | cut([box(.8,3,8,at=(55.6+i*2.1,15.0,109)) for i in range(6)])','black_steel'); part('takedown_r','cy(3.2,-13.2,-11.6,61,109,22) | bevel(all,.5) | cut(box(5,1,.9,at=(61,-13.4,109)))','black_steel')
part('safety_l',f'exzb({pts([(-45,111.4),(-24,111.4),(-20,108.6),(-24,105.6),(-38,105.6),(-45,107.6)])}, 12.0, 16.2, .8, 2) | cut([box(.9,3,9,at=(-37.6+i*2.2,16.8,109)) for i in range(6)])','black_steel'); part('safety_r',f'exzb({pts([(-45,111.4),(-26,111.4),(-22,108.6),(-26,105.6),(-38,105.6),(-45,107.6)])}, -16.2, -12.0, .8, 2) | cut([box(.9,3,9,at=(-37.6+i*2.2,-16.8,109)) for i in range(5)])','black_steel'); part('safety_pivots','union([cy(3.0,s*14.0-2.6,s*14.0+2.6,-42,108.6,20) | bevel(all,.6) for s in [-1,1]])','steel')
part('safety_dot','cy(1.2,11.8,12.6,-17.4,109,14)','red_paint'); part('mag_release','cy(4.6,11.4,17.2,8.6,88.4,28) | bevel(all,.6)','black_steel'); part('mag_release_r','cy(3.2,-13.4,-11.6,8.6,88.4,20) | bevel(all,.5)','steel')
part('beaver_pad',f'exzb({pts([tuple(p) for p in gb[15:27]]+[tuple(p) for p in [(q[0]-1.6,q[1]-.3) for q in gb[15:27][::-1]]])}, -8.2, 8.2, .5, 1) | cut([])' if 0 else 'rbox(3.0,13.6,22,1.0,-46.0,0,70,2) | rot(0,0,0) | cut([box(3,20,.9,at=(-47.8,0,62+i*2.0)) for i in range(9)])','polymer')
part('serial_plate',f'rbox(21,1.0,4.6,.4,103,-11.5,{FT-4},1)','steel')
# magazine in the grip
part('mag_base',f'loft([(-9.5,{pts(sel(-36.4,0,25.0,13.0,32,3.4))}),(-8,{pts(sel(-36.2,0,26.2,14.2,32,3.4))}),(-3,{pts(sel(-35.0,0,26.2,14.2,32,3.4))}),(0,{pts(sel(-34.4,0,23.4,12.6,32,3.4))})]) | cut([box(60,.9,60,at=(-36,s*14.4,-5+0*s)) for s in []])'.replace(' | cut([box(60,.9,60,at=(-36,s*14.4,-5+0*s)) for s in []])',''),'polymer')
# ---- weapon light under the dust cover ---------------------------------------------------
LZ=84.5
part('light_body',f'exxb({pts(sel(0,LZ,11.6,10.2,32,3.2))}, 76, 122, 1.4, 2) | cut([box(1.6,40,40,at=(84+i*3.4,0,{LZ})) | cut(box(9,20.6,18,at=(84+i*3.4,0,{LZ}))) for i in range(6)])','alu'); part('light_clamp',f'exxb([(-9.6,{LZ+8}),(9.6,{LZ+8}),(12.6,{LZ+12}),(12.6,{LZ+17}),(10.2,{LZ+18.4}),(10.2,{LZ+13.6}),(-10.2,{LZ+13.6}),(-10.2,{LZ+18.4}),(-12.6,{LZ+17}),(-12.6,{LZ+12})], 84, 116, .6, 1)','alu')
part('light_bezel',f'revolve([(9.6,0),(12.2,0),(13.0,2),(13.0,8),(12.2,10),(13.2,11.4),(13.2,15),(12.4,16.4),(10.4,16.4),(10.4,13.4),(9.6,13)],segs=44) | rot(0,90,0) | move(120,0,{LZ}) | cut([box(7,5,4) | move(0,0,13.6) | rot(i*45,0,0) | move(136.8,0,{LZ}) for i in range(8)])','alu'); part('light_reflector',f'revolve([(0,2),(3.0,2),(10.2,12),(10.6,12),(10.6,1),(0,1)],segs=36) | rot(0,90,0) | move(120.6,0,{LZ})','chrome'); part('light_led',f'rbox(1.6,4,4,.4,123.4,0,{LZ},1)','led_white'); part('light_lens',f'cx(10.5,132.4,133.6,0,{LZ},36)','lens')
part('light_switch',f'union([rbox(9,9,13,1.6,73.4,s*6.2,{LZ+.5},2) | rot(0,0,0) for s in [-1,1]])','rubber'); part('light_screw',f'cy(4.4,-15.8,-11.4,100,{LZ+14.6},26) | bevel(all,.7) | cut(box(9,1.4,1.4,at=(100,-15.9,{LZ+14.6})))','steel'); part('light_nut',f'cyl(4.4,3.4,segs=6,axis="y",at=(100,13.6,{LZ+14.6})) | bevel(all,.4)','steel'); part('light_ring',f'pipe(12.6,10.6,2.2,segs=40,axis="x",at=(119.4,0,{LZ})) | bevel(all,.4)','red_alu')
# ---- spare magazine lying below, with rounds showing ------------------------------------
MZ=26; T9=lambda e:f'({e}) | rot(0,-4,0) | move(82,0,{MZ})'
mz=[(-58,11),(-56,15.4),(44,15.4),(50,13.6),(50,-10),(46,-15.4),(-56,-15.4),(-58,-11)]
part('mag2_body',T9(f'exzb({pts(mz)}, -10.4, 10.4, 2.2, 3) | cut(box(16,14,24,at=(50,0,2))) | cut([cy(2.6,-20,-9.4,-34+i*15,-8.4,20) for i in range(5)]) | cut([exz(slot2d(74,3.2,at=(-6,z),segs=8),a,b) for z in [3.6,9.0] for (a,b) in [(-20,-9.7),(9.7,20)]])'),'black_steel')
part('mag2_base',T9('rbox(9,24.4,36,2.4,-61,0,0,2) | cut([box(12,30,1.2,at=(-64,0,-12+i*6)) for i in range(5)])'),'polymer'); part('mag2_holes',T9('union([cy(2.55,-9.9,-8.4,-34+i*15,-8.4,16) for i in range(5)])'),'brass')
part('mag2_follower',T9('rbox(5,13.4,22,1.2,41,0,2,1)'),'red_alu')
def round9(n,T): part(f'{n}_case',T('revolve([(0,0),(4.95,0),(4.95,1.1),(4.35,1.5),(4.35,2.2),(4.95,2.9),(4.85,19.2),(0,19.2)],segs=26) | cut(cyl(2.25,.5,segs=18,z0=-.1)) '),'brass'); part(f'{n}_bullet',T('revolve([(0,18.5),(4.5,18.5),(4.5,22),(4.1,25),(3.0,28),(2.3,29.3),(1.5,29.7),(1.2,28.4),(0,28.2)],segs=26)'),'copper'); part(f'{n}_primer',T('cyl(2.15,.5,segs=16,z0=.12)'),'steel')
round9('top_round',lambda e:T9(f'({e}) | rot(0,0,0) | move(47.2,0,-11)'))
for i,(x,z,a) in enumerate(((96,60.0,86),(134,56.6,98),(176,12,24))): round9(f'round{i}',lambda e,x=x,z=z,a=a:f'({e}) | rot(0,{a},0) | move({x-14},6,{z})')
round9('round3',lambda e:f'({e}) | rot(0,-74,0) | move(188,6,50)')
if __name__=='__main__': out(os.path.dirname(os.path.abspath(__file__))+'/pistol.sculta')
