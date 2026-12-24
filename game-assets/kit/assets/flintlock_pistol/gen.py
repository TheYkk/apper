"""Officer's flintlock holster pistol: swamped octagon to round barrel, walnut stock, brass furniture with a sunburst butt cap, working-looking lock at half cock, horn tipped ramrod, belt hook. mm. Bore along +X at z=40, lock on the right (-Y)."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from wy import *
METAL|={'barrel','lock','brass','steel','silver','gold','lead'}
B=40
# ---- barrel ------------------------------------------------------------------------
def ngon(r,n=8,ph=math.pi/8,c=(0,B)): k=r/math.cos(math.pi/n); return [(c[0]+k*math.cos(2*math.pi*i/n+ph),c[1]+k*math.sin(2*math.pi*i/n+ph)) for i in range(n)]
def rnd(r,n=40): return [(r*math.cos(2*math.pi*i/n),B+r*math.sin(2*math.pi*i/n)) for i in range(n)]
part('barrel_breech',lx([(-4,ngon(12.6)),(10,ngon(12.5)),(50,ngon(11.9)),(92,ngon(11.2))])+f' | cut(cx(6.4,40,100,0,{B},28))','barrel')
part('barrel_rings',f'revolve([(6.3,90),(11.6,90),(12.4,91.4),(12.4,93),(11.3,94.4),(11.3,96.6),(12,97.6),(12,99),(10.9,100.4),(6.3,100.4),(6.3,90)],segs=44) | rot(0,90,0) | move(0,0,{B})','barrel')
part('barrel',f'revolve([(6.3,99),(10.9,99),(10.5,130),(9.6,190),(8.9,240),(8.9,252),(9.6,254),(10.2,257),(10.2,261),(9.4,264),(8.2,265),(6.3,263.6),(6.3,99)],segs=44) | rot(0,90,0) | move(0,0,{B})','barrel')
part('bore',f'cx(6.35,150,156,0,{B},28)','void'); part('muzzle_band',f'pipe(9.6,8.4,2.4,segs=44,axis="x",at=(247,0,{B})) | bevel(all,.4)','gold'); part('breech_band',f'{lx([(3,ngon(12.9)),(3.8,ngon(13.1)),(6.2,ngon(13.1)),(7,ngon(12.9))])}','gold')
part('front_sight',f'exzb([(236,{B+8.4}),(248,{B+8.4}),(246,{B+12}),(242.6,{B+12.8}),(238,{B+10.4})],-1.0,1.0,.3,1) | add(rbox(14,4.6,1.6,.4,242,0,{B+9.2},1))','silver'); part('rear_sight',f'rbox(6,11,4.6,.8,16,0,{B+14},1) | cut(exx([(-1.3,{B+18}),(1.3,{B+18}),(0,{B+14.2})],0,40)) | add(rbox(16,8,1.6,.5,20,0,{B+12.6},1))','steel')
part('touch_hole',f'cy(2.6,-13.4,-11.6,20,{B+1},20) | cut(cy(1.0,-20,-10,20,{B+1},12))','gold')
# ---- stock : one sweep from nose to butt ----------------------------------------------------
SP=[(252,32.4,12.4),(200,32.6,12.8),(140,31.8,13.6),(80,29.2,15.6),(40,26.4,17.6),(5,25.6,18.8),(-25,23,18.0),(-52,15.5,15.4),(-78,3.5,14.0),(-100,-13,14.4),(-117,-33,16.6),(-127,-53,19.0),(-131,-66,19.4)]
c_=spl([(a,b,c) for a,b,c in SP],44); SC=c_[:,[0,1]]; SR=c_[:,2]
part('stock',f'sweep({pts(sel(0,0,1,1,40,2.25))}, {pts([(a,0,b) for a,b in SC])}, scales=[{",".join(f(float(r)) for r in SR)}], up=(0,1,0)) | cut(box(300,60,40,at=(147,0,{B+20.6}))) | cut({lx([(-6,ngon(12.65)),(94,ngon(11.3))])}) | cut(cx(11.7,88,104,0,{B},40)) | cut(cx(10.6,100,300,0,{B},40)) | cut(cx(3.7,92,300,0,19.7,20)) | cut([box(110,10,28,at=(14,s*21.3,29)) for s in [-1,1]])','walnut')
part('breech_plug',lx([(-15,ngon(8.4,c=(0,36.5))),(-9,ngon(11.2,c=(0,38.8))),(-3.6,ngon(12.5))]),'barrel')
def sc(x): # centre z and radius of the stock at x (upper part of the sweep)
    i=np.argsort(SC[:,0]); return float(np.interp(x,SC[i,0],SC[i,1])),float(np.interp(x,SC[i,0],SR[i]))
# nose cap, pipes and rod
part('nose_cap',lx([(x,[(p,min(q,B+1)) for p,q in sel(0,32.5,r,r,36,2.25)]) for x,r in((234,13.0),(234.8,13.6),(248,13.5),(252,12.9),(254,11.0))])+f' | cut(cx(9.3,200,300,0,{B},40)) | cut(cx(3.7,200,300,0,19.7,20)) | cut(box(80,60,20,at=(250,0,{B+11})))','brass')
part('ramrod',f'cx(3.1,96,262,0,19.5,18)','ramwood'); part('ramrod_tip',f'revolve([(0,258),(3.4,258),(3.8,260),(3.2,262),(3.4,266),(4.8,272),(5.0,275),(4.2,276.4),(0,276.4)],segs=22) | rot(0,90,0) | move(0,0,19.5)','horn'); part('ramrod_ferrule','cx(3.7,252,258.4,0,19.5,20) | bevel(all,.4)','brass')
for i,(x,w) in enumerate(((206,13),(150,13))): part(f'pipe_{i}',f'revolve([(3.3,{-w/2}),(5.2,{-w/2}),(5.6,{-w/2+1}),(4.6,{-w/2+2.4}),(4.9,-1.2),(5.7,0),(4.9,1.2),(4.6,{w/2-2.4}),(5.6,{w/2-1}),(5.2,{w/2}),(3.3,{w/2})],segs=24) | rot(0,90,0) | move({x},0,19.5)','brass')
part('pipe_entry',f'revolve([(3.3,86),(5.4,86),(5.8,87.4),(5.8,88.6),(5.2,90),(5.4,100),(6.0,101.4),(6.0,103),(5.4,104),(3.3,104)],segs=24) | rot(0,90,0) | move(0,0,19.5) | add(loft([(-86,{pts(sel(0,0,5.4,4.6,20,2))}),(-74,{pts(sel(1.2,0,3.6,4.0,20,2))}),(-62,{pts(sel(1.8,0,1.4,2.0,20,2))}),(-54,{pts(sel(2.0,0,.3,.3,20,2))})]) | rot(0,-90,0) | move(0,0,16.1))','brass')
for i,x in enumerate((196,128)):
    z,r=sc(x); part(f'key_{i}',f'union([exzb({pts(sel(x,z+4,8.4,3.6,24,2.6))}, s*{f(r-.6)}-.9, s*{f(r-.6)}+.9, .4, 1) for s in [-1,1]])','brass'); part(f'key_pin_{i}',f'rbox(8.4,{f(2*r+1.6)},2.0,.4,{x},0,{f(z+4)},1)','steel')
# tang, thumb plate
def topz(x,o=0): z,r=sc(x); return z+r+o
tg=[(x,0,(topz(x,.7) if x<-14 else float(np.interp(x,[-14,-4],[topz(-14,.7),B+11.4])))) for x in(-4,-9,-14,-22,-30,-38,-46)]
part('tang',f'sweep(rect2d(3.2,11,r=.8,segs=2), {pts(tg)}, up=(0,1,0), scales=[1.05,1,1,.98,.95,.85,.55])','barrel')
def onwrist(x,off=0):
    "point on top of the wrist and pitch angle"
    a=math.degrees(math.atan2(topz(x+3)-topz(x-3),6)); z,r=sc(x); n=(-math.sin(math.radians(a)),math.cos(math.radians(a))); i=int(np.argmin(abs(SC[:,0]-x))); d=SC[i+1]-SC[i-1]; d/=np.linalg.norm(d); nn=np.array([d[1],-d[0]]); nn*=np.sign(nn[1]); p=SC[i]+nn*(SR[i]+off); return p[0],p[1],-math.degrees(math.atan2(-nn[0],nn[1]))
x_,z_,a_=onwrist(-22,1.2); part('tang_screw',f'cyl(3.2,1.8,segs=20) | bevel(top_rim,.5) | cut(box(8,.9,1.2,at=(0,0,1))) | rot(0,{f(a_)},0) | move({f(x_)},0,{f(z_)})','steel')
x_,z_,a_=onwrist(-68,-.9); part('thumb_plate',f'extrude2d({pts([(13*math.cos(t)*(1+.12*math.cos(4*t)),8.0*math.sin(t)*(1+.12*math.cos(4*t))) for t in np.linspace(0,2*math.pi,40,endpoint=False)])},-1,1.6) | bevel(top_rim,.5) | rot(0,{f(a_)},0) | move({f(x_)},0,{f(z_)})','silver')
# ---- lock --------------------------------------------------------------------------------------
LY=-16.3
lp=spl([(66,37),(66,30),(56,24),(40,20.5),(20,18),(0,15.5),(-16,13.6),(-28,12),(-41,10.6),(-56,11.6),(-46,20.5),(-31,31),(-15,39),(4,41),(8,40.6),(12,39.6),(30,39.8),(50,39.8)],72,True)
part('lock_plate',f'exzf({pts(lp)}, {LY-3.2}, {LY+3}, 1.0, 2)','lock')
part('pan',f'loft([({B-10},{pts(sel(21,-22,4,4.4,24,2.2))}),({B-7},{pts(sel(21,-21,8.4,8,24,2.4))}),({B-3},{pts(sel(21,-20.6,10.6,9.4,24,2.6))}),({B+.4},{pts(sel(21,-20.6,11,9.8,24,2.6))})]) | cut(sphere(7,segs=22,rings=12) | scale(1.1,1,.7) | move(21,-22,{B+2.2}))','brass'); part('powder',f'sphere(5.8,segs=18,rings=8) | scale(1.1,1,.3) | move(21,-22,{B-1.4})','powder')
part('pan_fence',f'exzb([(9,{B-6}),(13,{B-6}),(13,{B+3}),(11,{B+7}),(8.6,{B+4})],-28,-15,.7,1)','brass')
# frizzen : curved striking face with a tail, open pan cover, pivot screw, roller spring
fz=spl([(31,B+1),(33.4,B+8),(32.6,B+17),(29.4,B+25),(25.8,B+31.5),(29.6,B+32),(34.4,B+25.4),(37.6,B+17),(38.6,B+8),(38,B+2)],44,True); part('frizzen',f'exzb({pts(fz)}, -30.4, -15.8, .7, 1)','lock'); part('frizzen_pan',f'rbox(24,14.4,3.6,1.0,24,-23,{B+2.4},1) | rot(0,0,0)','lock')
part('frizzen_foot',f'exzb({pts(spl([(30,B+3.6),(40,B+5),(47,B+.4),(53,B-5.4),(50.6,B-8),(44,B-5.4),(38,B-4.6),(33,B-2)],36,True))}, -25.6, -20.0, .8, 1)','lock'); part('frizzen_screw',f'cy(3.0,-27.4,-19,41,{B-1},20) | bevel(all,.5) | cut(box(7,1.2,1.0,at=(41,-27.4,{B-1})))','steel')
fs=spl([(56,0,B-15.6),(61.6,0,B-13.4),(62,0,B-9.6),(57,0,B-8.6),(50,0,B-9.6),(42,0,B-11.4),(34,0,B-13.4)],20); part('frizzen_spring',f'sweep(rect2d(2.0,5.2,r=.5,segs=2), {pts([(a,-22.8,c) for a,b,c in fs])}, up=(0,1,0))','lock'); part('frizzen_spring_low',f'exzb({pts(spl([(58,B-17.2),(44,B-18.8),(30,B-20.2),(24,B-18.6),(20,B-19.6),(23,B-16.4),(30,B-17),(44,B-15.6),(58,B-14.2)],34,True))}, -24.8, -19.4, .6, 1)','lock'); part('spring_screw',f'cy(2.6,-26.2,-19,52,{B-15.9},18) | bevel(all,.5) | cut(box(6,1.2,.9,at=(52,-26.2,{B-15.9})))','steel')
# cock : ringed neck, jaws, screw with a pierced knob, flint in leather
PV=(-14,27.5)
ck=spl([(-23.5,29),(-21.5,20.8),(-14,18),(-6.6,21),(-4.6,28),(-8,34.5),(-12.6,39),(-15,45),(-13.6,51),(-8,54.6),(0,56),(7,58.4),(7.4,61.4),(0,61.6),(-10,61.8),(-16,63.6),(-18,69),(-20,75),(-23.6,75.6),(-24.6,69),(-24.4,61),(-26,53),(-27.4,45),(-26,36)],96,True)
hl=spl([(-20,56.8),(-17.6,53),(-18.6,47),(-21.6,44.6),(-22.8,49),(-22,54)],24,True)
part('cock',f'exzb({pts(ck)}, -27.2, -20.2, 1.1, 2) | cut(exz({pts(hl)},-40,0))','lock'); part('cock_jaw_low',f'rbox(17,16,4.2,1.2,-1.5,-23.6,58.8,2)','lock'); part('cock_boss',f'cy(7.0,-28.4,-19.4,{PV[0]},{PV[1]},32) | bevel(all,.8,segs=2)','lock'); part('cock_screw',f'cy(4.4,-30.6,-27.6,{PV[0]},{PV[1]},26) | bevel(all,.8,segs=2) | cut(box(10,1.4,1.2,at=({PV[0]},-30.6,{PV[1]})) | rot(0,0,0))','steel')
part('jaw_top',f'rbox(20,15.4,4.4,1.4,-3.4,-23.6,72.2,2) | cut(box(5,6,10,at=(-14,-23.6,72.2)))','lock'); part('jaw_screw',f'cyl(2.3,34,segs=14,at=(-5.6,-23.6,69)) | add(cyl(4.6,3.0,segs=24,at=(-5.6,-23.6,76.4)) | bevel(all,.7))','steel'); part('jaw_ring',f'torus(4.2,1.6,segs=24,rings=8) | rot(90,0,0) | move(-5.6,-23.6,83)','steel')
part('flint',f'loft([(-32,[(-4,62.4),(8,63),(17.5,65),(18.4,66),(10,69),(-4,69.6)]),(-24,[(-4,62.2),(9,62.6),(19,65.2),(19.8,66.2),(11,69.4),(-4,69.8)]),(-15.6,[(-4,62.6),(8,63.2),(17,65.4),(17.8,66.2),(9,68.8),(-4,69.6)])]) | rot(0,0,0) | rot(90,0,0) | scale(1,-1,1) | move(0,0,0)' if 0 else f'exz([(-4,62.6),(8,63),(17.6,65),(19.6,66.2),(10.4,69.2),(-4,69.6)],-31.6,-15.8) | bevel(all,.9)','flint'); part('flint_leather',f'exzb([(-10,60.9),(5.6,60.9),(5.6,63.0),(-7.4,63.0),(-7.4,69.0),(5.0,69.0),(5.0,70.6),(-10,70.6)],-30.8,-16.4,.5,1)','leather')
part('plate_screws',f'union([cy(2.4,{LY-4.0},{LY-2},x,z,18) | bevel(all,.4) | cut(box(6,1.2,.8,at=(x,{LY-4.0},z))) for (x,z) in [(-39,18),(8,24)]])','steel')
# ---- left side : serpentine side plate, screws, belt hook ------------------------------------------
SY=16.3
sdp=spl([(58,36),(62,31),(54,26.6),(44,29),(34,31),(22,27),(8,20),(-6,17),(-18,17),(-30,17),(-42,11),(-57,10.6),(-47,18),(-38,25.4),(-26,28),(-14,26.6),(-4,26.6),(6,29),(18,35.4),(32,38.6),(46,38)],84,True); part('side_plate',f'exzk({pts(sdp)}, {SY-3}, {SY+2.0}, .7, 1)','brass')
part('side_screws',f'union([cy(3.6,{SY+1},{SY+3.8},x,z,22) | bevel(all,.6) | cut(box(9,1.4,1.0,at=(x,{SY+3.8},z))) for (x,z) in [(50,32.4),(-34,20.6)]])','steel')
part('belt_hook',f'sweep(rect2d(2.0,8.4,r=.6,segs=2), {pts([(x,y,z) for x,y,z in spl([(-42,20.4,18.5),(-24,22.2,21.4),(20,25.4,25),(70,27,26),(110,26.0,25.6),(128,23.4,25.8),(136,26,26)],26)])}, up=(0,0,1), scales=[{",".join(f(float(v)) for v in np.interp(np.linspace(0,1,27),[0,.1,.6,.95,1],[1.3,1.25,1,.72,.6]))}])','steel') 
def under(x,off=0):
    "point on the underside of the wrist"
    i=int(np.argmin(abs(SC[:,0]-x))); d=SC[i+1]-SC[i-1]; d=d/np.linalg.norm(d); nn=np.array([d[1],-d[0]]); nn=nn*np.sign(nn[1]); return SC[i]-nn*(SR[i]+off)
# ---- trigger, guard, plate ------------------------------------------------------------------------------
part('trigger_plate',f'sweep(rect2d(1.8,8.4,r=.5,segs=2), {pts([(x,0,sc(x)[0]-sc(x)[1]+.3) for x in(34,22,10,-2,-14,-26)])}, up=(0,1,0))','brass')
tr=spl([(3,9),(-5,9),(-6,2),(-4.4,-4),(.6,-9.6),(5.4,-12),(7,-10.8),(3.6,-7),(1.6,-1.6),(2.0,4)],40,True); part('trigger',f'exzb({pts(tr)}, -2.7, 2.7, .9, 2)','steel'); part('trigger_curl',f'cy(2.3,-2.9,2.9,6.8,-11.6,16) | bevel(all,.5)','steel')
G=spl([(62,0,topz(62)-2*sc(62)[1]-.6),(48,0,topz(48)-2*sc(48)[1]-1.4),(38,0,4.6),(31,0,-3),(24,0,-13),(10,0,-19.4),(-8,0,-19),(-22,0,-11.6),(-30,0,-1.4),*[(p[0],0,p[1]) for p in(under(x,.5) for x in(-40,-52,-64))]],48)
part('guard',f'sweep(rect2d(2.6,9.4,r=.9,segs=2), {pts(G)}, up=(0,1,0), scales=[{",".join(f(float(v)) for v in np.interp(np.linspace(0,1,len(G)),[0,.18,.3,.45,.62,.8,1],[.7,.95,.9,1.35,1.1,.9,.6]))}])','brass')
z0=topz(70)-2*sc(70)[1]; part('guard_finial',f'extrude2d({pts([(60,-3),(66,-4.4),(70,-2.4),(76,-6),(83,-5),(86,-1.6),(94,0),(86,1.6),(83,5),(76,6),(70,2.4),(66,4.4),(60,3)])},{f(z0-1.4)},{f(z0+2.6)}) | bevel(bottom_rim,.7) | rot(0,0,0)','brass'); part('guard_screw',f'cyl(2.2,1.6,segs=16,at=(-62,0,0)) | bevel(top_rim,.4) | rot(0,0,0) | move(0,0,0) | move(62,0,0) | rot(180,0,0) | rot(0,{f(-35)},0) | move({f(under(-54,2.2)[0])},0,{f(under(-54,2.2)[1])})','steel')
# ---- butt cap : dome with petals, long side straps ---------------------------------------------------------
d=SC[-1]-SC[-3]; d/=np.linalg.norm(d); E=SC[-1]; tilt=math.degrees(math.atan2(-d[0],-d[1])); PT=lambda e:f'({e}) | rot(0,{f(tilt)},0) | move({f(E[0])},0,{f(E[1])})'
part('butt_cap',PT('revolve([(0,4),(19.6,4),(21,2.6),(21.4,.6),(20.6,-1.2),(21.2,-3.4),(20.8,-8),(18.6,-13),(14.4,-16.6),(11,-17.6),(10.2,-16.8),(0,-16.8)],segs=48)'),'brass'); part('butt_petals',PT(U([f'sphere(4.4,segs=12,rings=6) | scale(.62,1.5,.5) | move(0,15.2,0) | rot(-38,0,0) | rot(0,0,{i*30}) | move(0,0,-7.8)' if 0 else f'sphere(3.0,segs=10,rings=6) | scale(1.75,1.15,.6) | rot(0,-53,0) | move(17.5,0,-12.8) | rot(0,0,{i*30})' for i in range(12)])),'brass'); part('butt_boss',PT('revolve([(0,-16),(9.6,-16),(10,-17.4),(8.6,-18.8),(7,-18.4),(5.6,-20.6),(0,-21.8)],segs=32)'),'silver'); part('butt_beads',PT(U([f'sphere(1.3,segs=8,rings=5) | move({f(21.3*math.cos(a))},{f(21.3*math.sin(a))},-.9)' for a in np.linspace(0,2*math.pi,32,endpoint=False)])),'brass')
i0=len(SC)
for s,n in((-1,'r'),(1,'l')):
    P=[]; W=[]
    for u in np.linspace(0,1,12):
        j=i0-1-u*13; a=int(j); fr=j-a; c=SC[a]*(1-fr)+SC[min(a+1,i0-1)]*fr; r=float(np.interp(j,range(i0),SR)); P.append((c[0],s*(r+.1),c[1])); W.append(float(np.interp(u,[0,.15,.5,.82,.9,1],[1.5,1.2,.72,.5,.85,.12])))
    part('cap_strap_'+n,f'sweep(rect2d(1.6,11,r=.5,segs=2), {pts(P)}, up=(1,0,0), scales=[{",".join(f(w) for w in W)}])' if 0 else f'sweep(rect2d(11,1.8,r=.5,segs=2), {pts(P)}, up=(0,{s},0), scales=[{",".join(f(w) for w in W)}])','brass')
x_,z_=E-d*0; part('lanyard_ring',PT('torus(5.6,1.2,segs=26,rings=8) | rot(90,0,0) | move(0,0,-27)'),'steel'); part('lanyard_eye',PT('cyl(1.9,4.6,segs=16,at=(0,0,-22.6)) | add(sphere(2.6,segs=16,rings=8,at=(0,0,-24)))'),'steel')
if __name__=='__main__': out(os.path.dirname(os.path.abspath(__file__))+'/flintlock_pistol.sculta')
