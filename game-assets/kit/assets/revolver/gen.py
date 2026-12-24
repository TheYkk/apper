"""Heavy double-action revolver, .44 class, 6 in vent-rib barrel. mm. Bore along +X, right side faces -Y."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'blued','casehard','steel','brass','lead','gold','sightblack'}
ZB=118; ZC=104.5; RC=22; CL=44
# ---- barrel ------------------------------------------------------------------
raw(f'_bs = circle2d(10.6, at=(0,{ZB}), segs=40) | union2d(rect2d(8.6, 14, at=(0,{ZB+9.2}), r=0.8, segs=2)) | union2d(rect2d(14.6, 24, at=(0,{ZB-9}), r=5.4, segs=6))')
raw(f'_vent = union([exz(slot2d(17, 3.6, at=(x,{ZB+12.4}), segs=12), -20, 20) for x in [84,108,132,156,180]])')
raw(f'_ejslot = exz(slot2d(76, 9.6, at=(102.5,{ZB-13.6}), segs=16), -20, 20)')
raw(f'_rifl = cx(5.4, 120, 230, 0, {ZB}, 36) | add([box(110,1.9,1.0) | move(172,0,5.45) | rot(i*60,0,0) | move(0,0,{ZB}) for i in range(6)])')
raw(f'_crown = cone(5.2, 8.6, 1.8, segs=36) | rot(0,90,0) | move(211.6,0,{ZB})')
raw(f'_slant = exz([(196,{ZB-24}),(214,{ZB-24}),(214,{ZB-9.6}),(207,{ZB-10.6})], -20, 20)')
part('barrel',f'exxb(_bs, 62.4, 212, 1.0, 2) | cut(_vent) | cut(_ejslot) | cut(_slant) | cut(_rifl) | cut(_crown)','blued')
part('barrel_collar',f'cx(11.6, 62.2, 66.4, 0, {ZB}, 40) | bevel(all, 0.6)','blued')
part('muzzle_ring',f'pipe(11.3, 10.2, 3, segs=40, axis="x", at=(205.5,0,{ZB})) | bevel(all, 0.35)','gold')
part('lug_studs',f'union([cy(1.3, -7.6, 7.6, x, {ZB-18.2}, 12) for x in [150,190]])','steel')
# front sight
part('sight_ramp',f'exzb([(168,{ZB+15.4}),(206,{ZB+15.4}),(206,{ZB+18}),(203,{ZB+18.6}),(200.5,{ZB+24.5}),(196,{ZB+24.5}),(172,{ZB+17.4})], -2.1, 2.1, 0.3, 1) | cut(exz([(181,{ZB+21.0}),(196.2,{ZB+25.6}),(196.2,{ZB+30}),(181,{ZB+30})],-3,3))','sightblack')
part('sight_insert',f'exzb([(182,{ZB+19.4}),(196,{ZB+21}),(196,{ZB+24.9}),(182.4,{ZB+20.9})], -1.75, 1.75, 0.2, 1)','insert_red')
part('sight_pins',f'union([cy(0.9, -2.45, 2.45, x, {ZB+17.6}, 10) for x in [178,199]])','steel')
# ejector rod
part('ejector_rod',f'cx(2.5, 60, 132, 0, {ZB-13.6}, 20)','steel')
part('ejector_tip',f'cx(3.5, 124, 137.2, 0, {ZB-13.6}, 24) | bevel(all, 0.7) | cut([box(9,0.6,1.2) | move(0,0,3.6) | rot(i*30,0,0) | move(130,0,{ZB-13.6}) for i in range(12)])','steel')
part('ejector_collar',f'cx(4.2, 63, 68, 0, {ZB-13.6}, 24) | bevel(all, 0.5)','blued')
part('front_latch',f'rbox(7,4.4,4.6,0.7,141.6,0,{ZB-13.6},1) | add(cx(1.4,136,140,0,{ZB-13.6},12))','steel')
# ---- frame --------------------------------------------------------------------
top=[(63,134.4),(4,134.4),(-14,134.4),(-20,132.4),(-23.2,127.5),(-25,121.5),(-31,117.6),(-38,113.6),(-42.6,108),(-43,102.5),(-40.4,97.5)]
diag=[(-32,89.5),(-23,85.6),(-17.5,80),(-14.5,72.6)]
bot=[(-6,71.2),(20,70.8),(33,71.2),(42,73.2),(49.5,77),(55.5,82.4),(60,89),(62.4,95),(63,100)]
fr=top+diag+bot
raw(f'_frame2 = {pts(fr)} | fillet2d(1.6, segs=3)')
raw(f'_win = box(47.6, 60, 45.8) | bevel(all, 1.6, segs=2) | move(22.4, 0, 104.6)')
raw(f'_hslot = box(26, 8.2, 40, at=(-30,0,131)) | add(box(12,8.2,22,at=(-20,0,121)))')
part('frame',f'exzb(_frame2, -9.6, 9.6, 1.7, 3) | cut(_win) | cut(_hslot) | cut(cx(5.7,40,70,0,{ZB},32)) | cut(box(4.2,30,3.4,at=(-13.2,0,72.4)))','casehard')
part('frame_ring',f'cx(12.6, 47, 62.6, 0, {ZB}, 40) | bevel(all, 0.9, segs=2) | cut(cx(5.7,40,70,0,{ZB},32)) | cut(box(30,40,12,at=(55,0,{ZB+22.2})))','casehard')
part('recoil_shield',f'revolve([(0,0),({RC+.2},0),({RC+.8},-.6),({RC+.8},-4),({RC-.2},-8),({RC-3},-11.5),({RC-8},-14),(0,-15)],segs=64) | scale(1,1,1) | rot(0,90,0) | move(-1.6,0,{ZC}) | cut(box(40,18,60,at=(-7,0,{ZC}))) | cut(box(40,60,20,at=(-7,0,{ZC-24}))) | cut(cx(8.5,-20,0,-19.5,{ZC+10},24))','casehard')
part('crane',f'cx(10.4, 48.2, 64.2, 0, {ZC}, 40) | bevel(all, 0.8, segs=2) | cut(box(30,40,20,at=(55,0,{ZB+3.6})))','casehard')
part('crane_neck',f'cx(6.8, 43, 50, 0, {ZC}, 28)','steel')
part('crane_screw','cy(2.8, -10.4, -8, 43.5, 78.2, 20) | bevel(all,0.4) | cut(box(4.4,1.6,0.9,at=(43.5,-10.5,78.2)))','steel')
part('top_strap_flute',f'exxb(slot2d(6.4,1.6,at=(0,134.6),segs=8), 2, 60, 0.4, 1)','blued')
# side plate (right) with seam reveal
sp=spl([(-39,104),(-34,111.5),(-26.5,115.5),(-18,117),(-14.6,112),(-14.6,95),(-13.2,86),(-4,79.6),(8,78.4),(8.5,74.4),(-4,74),(-12,75.2),(-17,83),(-22.6,88),(-31.5,91.8),(-37,97)],48,True)
part('side_plate',f'exzk({pts(sp)}, -10.25, -9.2, 0.35, 1)' .replace('exzk','exzf'),'casehard')
raw('_scr = cyl(2.9, 1.9, segs=24, z0=-0.9) | bevel(top_rim, 0.45, segs=2) | cut(box(6.4, 0.75, 0.9, at=(0,0,1.0))) | mat("steel", metallic=1)')
for i,(x,z,a) in enumerate([(-33.5,105.5,20),(-20,111,75),(-6.5,77,130)]): inst('_scr',f'plate_screw_{i}',[(x,-10.25,z)],[(90,a,0)])
for i,(x,z,a) in enumerate([(-20,107,40),(14,75.6,10)]): inst('_scr',f'left_screw_{i}',[(x,9.6,z)],[(-90,a,0)])
part('frame_pins','union([cy(1.35, -10.55, 10.1, x, z, 14) for (x,z) in [(-26.5,97.5),(-3.5,84.6)]])','steel')
part('cyl_stop',f'rbox(5,3.2,4,0.5,12,0,82.2,1)','steel')
# cylinder release latch on the left
part('latch',f'exzk({pts(spl([(-31,108.5),(-24,112.5),(-17.5,110),(-17,104.5),(-22,101.8),(-29.5,102.4)],24,True))}, 9.4, 12.6, 0.9, 2) | cut([box(0.55,2,14,at=(-29+i*1.25,12.7,107)) for i in range(5)])','blued')
part('latch_nut','cy(1.9, 12, 13.4, -20.4, 107, 16) | bevel(all,0.35) | cut(box(4,1,0.6,at=(-20.4,13.5,107)))','steel')
# ---- cylinder ------------------------------------------------------------------
ch=[(13.5*math.cos(math.pi/2+i*math.pi/3),ZC+13.5*math.sin(math.pi/2+i*math.pi/3)) for i in range(6)]
fl=[(26.4*math.cos(i*math.pi/3),ZC+26.4*math.sin(i*math.pi/3)) for i in range(6)]
raw('_flute = cyl(7.6, 40, segs=28, axis="x", at=(6.5,0,0)) | add(sphere(7.6, segs=28, rings=14) | scale(1.25,1,1) | move(-13.4,0,0))')
raw(f'_chb = union([cx(5.9, -5, 50, y, z, 24) for (y,z) in {pts(ch)}])')
def notch(a): return f'box(5.4,3.2,2.0) | move(8.2,0,{RC-.2}) | rot({a},0,0) | move(0,0,{ZC})'
raw('_nt = ['+', '.join(notch(i*60+4) for i in range(6))+']')
part('cylinder',f'cx({RC}, 0, {CL}, 0, {ZC}, 72) | bevel(all, 1.2, segs=3) | cut([_flute | move(34,y,z) for (y,z) in {pts(fl)}]) | cut(_chb) | cut(_nt)','blued')
part('cyl_groove_ring',f'pipe({RC+.12}, {RC-1}, 1.0, segs=72, axis="x", at=(3.4,0,{ZC}))','gold')
part('ratchet',f'cx(8.6,-1.3,0.6,0,{ZC},24) | cut([box(6,1.4,4) | move(0,0,8.4) | rot(i*60+30,0,0) | move(0,0,{ZC}) for i in range(6)])','steel')
for i,(y,z) in enumerate(ch):
    part(f'case_{i}',f'cx(6.7,-1.25,0.25,{f(y)},{f(z)},28) | bevel(all,0.25) | cut(cx(2.7,-2,-0.95,{f(y)},{f(z)},20)) | add(cx(5.85,0,36,{f(y)},{f(z)},24))','brass')
    part(f'primer_{i}',f'cx(2.45,-1.12,-0.4,{f(y)},{f(z)},18)','steel')
    part(f'bullet_{i}',f'revolve([(0,28),(5.5,28),(5.5,35.6),(5.2,38),(4.4,40.2),(3.1,41.2),(0,41.2)],segs=24) | rot(0,90,0) | move(0,{f(y)},{f(z)})','lead')
# ---- rear sight ------------------------------------------------------------------
part('rear_leaf','rbox(34,7.2,1.8,0.5,4,0,135.2,1) | add(rbox(9,9.6,3.0,0.5,-13,0,135.8,1))','sightblack')
part('rear_blade','exxb([(-7.6,134.6),(7.6,134.6),(7.6,140.6),(6.6,141.6),(1.7,141.6),(1.7,138.6),(-1.7,138.6),(-1.7,141.6),(-6.6,141.6),(-7.6,140.6)], -16.6, -13.6, 0.3, 1)','sightblack')
part('rear_outline','exx([(-3.1,136.2),(3.1,136.2),(3.1,141.0),(2.2,141.0),(2.2,137.3),(-2.2,137.3),(-2.2,141.0),(-3.1,141.0)], -16.85, -16.4)','white_paint')
part('elev_screw','cyl(2.2,1.2,segs=20,at=(-6.2,0,136.4)) | bevel(top_rim,0.3) | cut(box(3.8,0.7,0.8,at=(-6.2,0,137)))','steel')
part('wind_screw','cy(1.9,-6.4,6.4,-11,136.6,18) | bevel(all,0.3) | cut(box(3.4,1,0.6,at=(-11,-6.5,136.6))) | cut(box(3.4,1,0.6,at=(-11,6.5,136.6)))','steel')
part('leaf_screw','cyl(1.9,1.0,segs=20,at=(16.5,0,136.2)) | bevel(top_rim,0.3) | cut(box(3.4,0.6,0.8,at=(16.5,0,136.7)))','steel')
# ---- hammer and trigger --------------------------------------------------------
ham=spl([(-17.6,128.4),(-17.8,121),(-19,112),(-24,107),(-31,108),(-32,114),(-31,120),(-33.5,125),(-39,127.2),(-42,128.6),(-44,130.4),(-42,131.8),(-38,132.4),(-32,132.6),(-25,132.6),(-20,131.4)],64,True)
part('hammer',f'exzb({pts(ham)}, -3.7, 3.7, 0.6, 1)','steel')
spur=spl([(-28,130.4),(-36,128.6),(-43,128.8),(-49,131.2),(-52.6,134.8),(-51.4,136.4),(-46.5,134.0),(-40,132.6),(-33,133.2),(-28,133.6)],48,True)
part('hammer_spur',f'exzb({pts(spur)}, -5.3, 5.3, 0.9, 2) | cut([box(0.55,14,1.3) | rot(0,{{}},0) | move(-50.6+i*1.3,0,135.75-i*0.34) for i in range(8)])'.format(22),'steel')
part('hammer_pin','cy(1.7,-3.95,3.95,-25.5,124,14)','sightblack')
part('firing_pin',f'cx(1.0,-18,-14.6,0,{ZB},10)','steel')
tr=spl([(3.5,80),(-5.5,80),(-4.4,73),(-1.6,66),(3.2,61.2),(6.6,59.6),(7.6,60.8),(4.6,64.6),(3.0,69.5),(3.0,75)],48,True)
part('trigger',f'exzb({pts(tr)}, -3.9, 3.9, 1.0, 2)','steel')
part('trigger_ribs','union([sweep(circle2d(0.42,segs=6),'+pts([(0,0,0)]).replace('(0,0,0)','(3.4,y,75),(3.1,y,70),(4.5,y,65),(6.7,y,61.2)')+') for y in [-2.4,-1.2,0,1.2,2.4]])','steel')
gp=spl([(-13.6,73.5),(-14.6,66),(-11.5,57.5),(-3,52),(9,50.4),(21,52.2),(30.5,58),(36,66),(40.5,73)],36)
part('trigger_guard',f'sweep(rect2d(3.4,9.2,r=1.3,segs=3), {pts([(a,0,b) for a,b in gp])}, up=(0,1,0))','casehard')
# ---- grip ------------------------------------------------------------------------
G=[(2,-68.5,-33.5,14.2),(8,-69.8,-31.2,15.8),(20,-65.6,-30.2,15.9),(36,-58.6,-28.0,15.4),(52,-52.2,-23.6,15.6),(66,-47.5,-18.6,15.0),(78,-43.5,-15.4,14.2),(90,-41,-14.6,12.8),(102,-42,-14.6,11.4)]
zs=[2,2.8,4.4,7,11,16,22,28,34,40,46,52,58,64,70,75,80,85,90,96,102]
def sec(z,o=0):
    b,fr_,w=sitp(z,G); s=1-max(0,(4.4-z)/2.4)**2*.14; c=(b+fr_)/2; return sel(c,0,(fr_-b)/2*s+o,w*s+o,40,2.35)
raw('_grip = loft(['+','.join(f'({z},{pts(sec(z))})' for z in zs)+'])')
topcut=[(-50,103),(-41.4,97.1)]+[(x-.35,z-.45) for x,z in diag]+[(-13,60),(0,60),(0,120),(-50,120)]
raw(f'_topc = exz({pts(topcut)}, -40, 40)')
part('grip_r','_grip | cut(box(120,60,240,at=(-40,24.2,60))) | cut(_topc) | cut(cy(4.6,-30,-12.6,-39.8,46,28)) | cut(cy(6.4,-30,-10.8,-29.6,77.2,32))','walnut')
part('grip_l','_grip | cut(box(120,60,240,at=(-40,-24.2,60))) | cut(_topc) | cut(cy(4.6,12.6,30,-39.8,46,28)) | cut(cy(6.4,10.8,30,-29.6,77.2,32))','walnut')
back=[(sitp(z,G)[0]-.35,z) for z in [1.2,8,16,24,32,40,48,56,64,72,80,88,96]]; frn=[(sitp(z,G)[1]+.35,z) for z in [78,70,62,54,46,38,30,22,14,8,1.2]]
part('grip_strap',f'exzb({pts(frn+back)}, -5.7, 5.7, 0.8, 2)','casehard')
part('butt_plate','loft([(0,'+pts(sec(2,-1.8))+'),(1.0,'+pts(sec(2,-.4))+'),(2.0,'+pts(sec(2,-.4))+')])','blued')
part('butt_screws','union([cyl(2.4,1,segs=20,at=(x,0,0.2)) | cut(box(4.2,0.6,0.7,at=(x,0,-0.2))) for x in [-60,-42]])','steel')
part('escutcheon_r','pipe(4.5,2.5,1.6,segs=28,axis="y",at=(-39.8,-13.6,46)) | bevel(all,0.3)','brass')
part('escutcheon_l','pipe(4.5,2.5,1.6,segs=28,axis="y",at=(-39.8,13.6,46)) | bevel(all,0.3)','brass')
part('grip_screw','cy(2.45,-14.2,14.2,-39.8,46,20) | bevel(all,0.3) | cut(box(4.6,1.4,0.7,at=(-39.8,-14.3,46))) | cut(box(4.6,1.4,0.7,at=(-39.8,14.3,46)))','steel')
part('medallion_r','cy(6.3,-13.0,-10,-29.6,77.2,40) | bevel(all,0.5,segs=2)','gold')
part('medallion_l','cy(6.3,10,13.0,-29.6,77.2,40) | bevel(all,0.5,segs=2)','gold')
part('strain_screw','cx(1.9,-28.5,-25,0,34,18) | bevel(all,0.3)','steel')
# lanyard ring
part('lanyard_stud','cyl(2.6,3.4,segs=20,at=(-51,0,-1)) | bevel(bottom_rim,0.5) | add(sphere(2.5,segs=18,rings=10,at=(-51,0,-3.4)))','steel')
part('lanyard_ring','torus(6.2,1.05,segs=36,rings=10) | rot(90,0,0) | rot(0,0,35) | move(-51,0,-9)','steel')
out(os.path.dirname(os.path.abspath(__file__))+'/revolver.sculta')
