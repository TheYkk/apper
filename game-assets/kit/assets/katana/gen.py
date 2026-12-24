"""Katana with its lacquered scabbard. mm. Blade along +X, cutting edge down (-Z), curve rises to the tip. Scabbard lies 105 mm below."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); from sg import *
METAL|={'blade','habaki','iron','shakudo','gold','copper','silver','brass'}
K=66/730**2; LB=726; DZ=-108
def cz(x): return K*x*x if x>=0 else .35*K*x*x
def sl(x): return 2*K*x if x>=0 else .7*K*x
def lx(secs): return 'loft(['+','.join(f'({f(x)},{pts(p)})' for x,p in secs)+']) | rot(90,0,0) | rot(0,0,90)'
# ---- blade : shinogi-zukuri with a groove (bo-hi) ------------------------------------------
XY=690                                       # yokote
def blade(x):
    u=min(x/XY,1); w=30.5-8.0*u**1.15; t=3.55-1.0*u; zm=cz(x)+w*.5; ze=zm-w; zr=zm-w*.345; tm=t*.72; g=1.05*min(max((x-0)/6,0),1)*min(max((648-x)/12,0),1)
    if x>XY:
        v=(x-XY)/(LB-XY); k=1-v; ze=zm-w*(1-v**1.9)*.985-.35; zr=zm-(zm-zr)*(1-v**1.6)*.98-.2; zr=max(zr,ze+.12*k+.02); t=t*(k**.62)*.97+.10; tm=tm*(k**.62)*.9+.08
    h=zm-zr; c=zr+(ze-zr)*.52
    s=[(t*.565,c),(t,zr),(t*.985,zr+h*.16),(t*.95-g,zr+h*.27),(t*.93-g,zr+h*.52),(t*.90,zr+h*.63),(tm,zm-min(1.1,h*.14))]
    return [(0,ze)]+s+[(0,zm)]+[(-a,b) for a,b in s[::-1]]
bx=[4,10,18,30]+list(np.arange(55,640,26))+[636,642,648,654,672,684,690,693,697,701,705,709,713,717,720,723,725,726]
bx=sorted(set(float(b) for b in bx)); m=[b for b in bx if b<=367]
part('blade_a',lx([(x,blade(x)) for x in bx if x<=m[-1]]),'blade'); part('blade_b',lx([(x,blade(x)) for x in bx if x>=m[-1]]),'blade')
def grow(p,o):
    q=np.array(p); c=q.mean(0); out_=[]
    for a,b in q: out_.append((a+math.copysign(o,a) if abs(a)>.01 else a,b+math.copysign(o,b-c[1])*(1 if abs(b-c[1])>9 else (abs(b-c[1])/9))))
    return out_
hb=lambda x,o:grow([p for i,p in enumerate(blade(20))],o)
def hab(x,o): d=cz(x)-cz(20); return [(a,b+d) for a,b in [(0,cz(20)-15.6-o*.7),(2.2+o,cz(20)-7),(3.5+o,cz(20)+4.6),(3.4+o,cz(20)+13.2),(1.6+o,cz(20)+15.4+o),(0,cz(20)+15.9+o),(-1.6-o,cz(20)+15.4+o),(-3.4-o,cz(20)+13.2),(-3.5-o,cz(20)+4.6),(-2.2-o,cz(20)-7)]]
part('habaki',lx([(1.5,hab(1.5,1.9)),(24,hab(24,1.25)),(28.5,hab(28.5,1.0)),(29.2,hab(29.2,.55))]),'habaki')
# ---- guard and spacers -----------------------------------------------------------------------
ov=lambda a,b,e=2.3,n=48:sel(0,0,a,b,n,e)
part('seppa_f',f'exxb({pts(ov(11.6,20.4))}, 0.2, 1.7, 0.4, 1) | cut([exx(circle2d(.55,at=(12.0*cos(i*pi/18),20.8*sin(i*pi/18)),segs=6), -2, 4) for i in range(36)])','gold')
part('seppa_b',f'exxb({pts(ov(11.6,20.4))}, -7.7, -6.2, 0.4, 1)','gold')
moko=[((37.5+2.3*math.cos(4*a))*math.cos(a)*.97,(37.5+2.3*math.cos(4*a))*math.sin(a)*1.03) for a in np.linspace(0,2*math.pi,72,endpoint=False)]
def blossom(x,y,R,ph=0,n=40): return [(x+R*(.50+.50*abs(math.cos(2.5*(a)))**.55*(1-.16*max(0,math.cos(5*a))**12))*math.cos(a+ph),y+R*(.50+.50*abs(math.cos(2.5*(a)))**.55*(1-.16*max(0,math.cos(5*a))**12))*math.sin(a+ph)) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
hit=lambda s:spl([(s*15.2,-9),(s*20.5,-7.5),(s*23.2,-3.6),(s*21.2,0),(s*23.2,3.6),(s*20.5,7.5),(s*15.2,9),(s*14.2,0)],32,True)
ho=[hit(1),hit(-1),blossom(17.5,23,6.4,.3),blossom(-19,-22,6.8,1.1),blossom(-13,28.5,3.7,.8),blossom(11.5,-29,4.0,.2)]
part('tsuba',f'exxb({pts(moko)}, -5.9, -0.1, 0.8, 2) | cut(['+', '.join(f'exx({pts(p)}, -12, 6)' for p in ho)+'])','iron')
part('tsuba_rim',f'sweep(circle2d(3.35,segs=12), {pts([(-3.0,y*.987,z*.987) for y,z in moko])}, closed=true)','iron')
part('tsuba_petals','union(['+', '.join(f'sphere(1.25,segs=10,rings=6) | scale(.8,1,1) | move({x},{f(y)},{f(z)})' for x in(-.1,-5.9) for y,z in [(24.5,16.0),(8.0,31.5),(-26.8,-13.5),(-6.5,-33.0),(27.5,-14),(-27,15),(21.5,-23)])+'])','gold')
# ---- hilt --------------------------------------------------------------------------------------
TS=[(-268,12.0,17.4),(-240,11.6,17.0),(-190,11.0,16.4),(-130,10.8,16.4),(-70,11.4,17.4),(-22,12.2,18.6),(-7,12.3,18.8)]
def ts(x,o=0,e=2.35,n=36): a,b=sitp(x,TS); c=cz(x); return [(p,q+c) for p,q in sel(0,0,a+o,b+o,n,e)]
part('same',lx([(x,ts(x,-.6)) for x in np.linspace(-262,-22,26)]),'rayskin')
part('fuchi',lx([(-22.6,ts(-22.6,.9)),(-22.0,ts(-22,1.5)),(-9.2,ts(-9.2,1.6)),(-7.7,ts(-7.7,1.0))]),'shakudo'); part('fuchi_rim',lx([(-24.6,ts(-24.6,1.0)),(-23.9,ts(-23.9,1.9)),(-22.3,ts(-22.3,1.9)),(-21.6,ts(-21.6,1.0))]),'gold')
part('kashira',lx([(-275.5,ts(-268,-7)),(-275,ts(-268,-4)),(-273.2,ts(-268,-1.2)),(-270,ts(-268,.9)),(-265,ts(-265,1.6)),(-259.5,ts(-259.5,1.6)),(-258.8,ts(-258.8,1.0))]),'shakudo'); part('kashira_rim',lx([(-260.4,ts(-260.4,1.2)),(-259.8,ts(-259.8,2.1)),(-258.2,ts(-258.2,2.1)),(-257.6,ts(-257.6,1.2))]),'gold')
part('kashira_eyes',f'union([cy(2.9,-14.6,-12.2,-266,{f(cz(-266))},20), cy(2.9,12.2,14.6,-266,{f(cz(-266))},20)]) | bevel(all,.5)','gold')
# silk wrap : two opposed ribbons, crossing on the faces, pinched there
P_=19.3; N=12; x0=-256.5
def ribbon(sgn,i0,i1,per=28):
    rows=[]
    for i in range(i0,i1+1):
        th=2*math.pi*i/per; x=x0+3.6+P_*i/per; fa=abs(math.cos(th)); w=P_*(.60-.25*fa**3); co=math.cos(th); row=[]
        rise=1.15+.75*math.cos(th)*sgn+.30*fa**4
        for k in(-1,-.6,0,.6,1):
            xx=x+k*w*.5; a,b=sitp(xx,TS); c=cz(xx); th2=th; e=2.35; cr=(1-abs(k)**2.4)*.55*(1+1.2*fa**4); o=rise+cr+.30*k; p=lambda v,R:R*math.copysign(abs(v)**(2/e),v); s_=math.sin(th2)*sgn; row.append((xx,p(co,a+o),p(s_,b+o)+c))
        rows.append(row)
    return rows
tot=N*28
for n,sg_ in(('a',1),('b',-1)):
    for j in range(3): i0=j*tot//3; i1=(j+1)*tot//3; part(f'ito_{n}{j}','sheet(['+','.join(pts(r) for r in ribbon(sg_,i0,i1))+'],t=0.9)','silk')
# closing bands and the tied end knot (both faces)
KPATH={}
def silk(name,path,w,th,up,closed=False): KPATH[name]=np.asarray(list(path)+([path[0]] if closed else [])); part(name,f'sweep(rect2d({f(th)},{f(w)},r={f(th*.42)},segs=3), {pts(path)}, up={up}'+(', closed=true)' if closed else ')'),'silk')
for j,(xb,ob,tl) in enumerate(((-255.2,1.35,.0),(-251.2,1.75,.018),(-247.3,1.55,-.02))): silk(f'ito_knot_band{j}',[(xb+tl*(q-cz(xb)),y,q) for y,q in ts(xb,ob,n=44)],4.5,1.5,'(1,0,0)',True)
for n_,s_ in(('f',-1),('b',1)):
    def kp(x,z,o): b=sitp(x,TS)[1]; a=sitp(x,TS)[0]; return (x,s_*((a+1.6)*(1-min(abs(z)/(b+1.6),.98)**2.35)**(1/2.35)+o),z+cz(x))
    arch=lambda A,B,h,n=12,m=.2: [kp(A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t+m*math.sin(2*math.pi*t),h*math.sin(math.pi*t)**.6-.5) for t in np.linspace(0,1,n)]
    silk(f'ito_knot_{n_}1',arch((-257.0,-7.5),(-246.4,6.5),2.2),4.4,1.25,'(14,0,-10.6)'); silk(f'ito_knot_{n_}2',arch((-246.2,-6.8),(-257.0,6.9),3.3),4.4,1.25,'(13.7,0,10.8)')
    silk(f'ito_knot_{n_}3',arch((-251.9,-4.2),(-251.3,4.0),4.5,12,0),4.8,1.3,'(1,0,0)')
    silk(f'ito_knot_{n_}4',[kp(x,z,o) for x,z,o in spl([(-249.6,-1.0,2.7),(-246.0,-3.4,2.9),(-242.6,-6.2,2.7),(-239.8,-9.6,2.2)],10)],3.6,1.1,'(6,0,7)')
# menuki ornaments under the wrap and bamboo pegs
def menuki(x,s): 
    c=cz(x); return 'union(['+', '.join(f'sphere({r},segs=16,rings=10) | scale({sx},.42,{sz}) | move({f(x+dx)},{f(s*(11.6+dy))},{f(c+dz)})' for dx,dz,r,sx,sz,dy in [(-15,1.2,3.4,1.5,.8,0),(-8,-1.0,4.2,1.4,.9,.5),(0,.8,4.8,1.4,.85,.9),(8,-.6,4.2,1.4,.9,.5),(14.5,1.6,3.5,1.3,1.0,.1),(19.5,.4,2.6,1.5,.8,-.3)])+'])'
part('menuki_r',menuki(-92,-1),'gold'); part('menuki_l',menuki(-178,1),'gold')
part('mekugi',f'union([cy(2.7,-12.6,12.6,-58,{f(cz(-58)+1)},18), cy(2.7,-12.4,12.4,-222,{f(cz(-222))},18)])','bamboo')
# ---- scabbard ------------------------------------------------------------------------------------
SY=[(0,15.2,20.8),(30,15.0,20.4),(300,13.8,19.0),(600,12.6,17.4),(742,11.8,16.2)]
def sy(x,o=0,e=2.25,n=40): a,b=sitp(x,SY); c=cz(x)+DZ; return [(p,q+c) for p,q in sel(0,0,a+o,b+o,n,e)]
sx=[14,40]+list(np.linspace(75,722,24)); c1,c2=sx[9],sx[18]
for n,a,b in(('a',0,c1),('b',c1,c2),('c',c2,999)): part(f'saya_{n}',lx([(x,sy(x)) for x in sx if a<=x<=b]),'lacquer')
part('koiguchi',lx([(0,sy(0,-1.0)),(1,sy(1,.5)),(13,sy(13,.7)),(14.4,sy(14.4,.1))])+f' | cut({lx([(-3,[(a*1.28,(b-cz(20))*1.05+cz(20)+DZ) for a,b in hab(20,1.2)]),(12,[(a*1.2,(b-cz(20))*1.03+cz(20)+DZ) for a,b in hab(20,1.2)])])})','horn')
part('saya_void',f'box(1,8,30,at=(9,0,{DZ}))','void')
part('kojiri',lx([(718,sy(718,.1)),(719,sy(719,1.1)),(736,sy(736,1.2)),(742,sy(742,.2)),(744.6,sy(742,-3)),(745.2,sy(742,-6))]),'shakudo'); part('kojiri_rim',lx([(716.8,sy(716.8,.2)),(717.4,sy(717.4,1.7)),(719.6,sy(719.6,1.7)),(720.2,sy(720.2,.4))]),'gold')
part('semegane',lx([(505,sy(505,.1)),(506,sy(506,1.3)),(515,sy(515,1.3)),(516,sy(516,.1))]),'shakudo'); part('semegane_rims','union(['+', '.join(lx([(x-1.2,sy(x,.2)),(x-.7,sy(x,1.9)),(x+.7,sy(x,1.9)),(x+1.2,sy(x,.2))]) for x in(505.4,515.6))+'])','gold')
# cord knob (kurikata) on the near face
kz=cz(82)+DZ+3
part('kurikata',f'exzb({pts(spl([(60,kz-6),(66,kz-8.5),(82,kz-9.4),(98,kz-8.5),(104,kz-6),(104,kz+6),(98,kz+8.5),(82,kz+9.4),(66,kz+8.5),(60,kz+6)],40,True))}, -27, -11, 2.4, 3) | cut(rbox(17,9,40,2.4,82,-21,{f(kz)},2))','horn')
part('shitodome',f'union([rbox(19.6,11,1.8,.7,82,-21,{f(kz-8.4)},1), rbox(19.6,11,1.8,.7,82,-21,{f(kz+8.4)},1)]) | cut(rbox(15.4,7,60,1.6,82,-21,{f(kz)},1))','gold')
# sageo : flat braid, loops through the knob, winds the scabbard, ends in a bow
def coil(x0,x1,N,o,per=30,ph=0.):
    h=[]
    for i in range(int(N*per)+1):
        a=2*math.pi*i/per+ph; x=x0+(x1-x0)*i/(N*per); A,b=sitp(x,SY); e=2.25; p=lambda v,R:R*math.copysign(abs(v)**(2/e),v); h.append((x,p(math.cos(a),A+o),p(math.sin(a),b+o)+cz(x)+DZ))
    return h
PATH={}
def flat(name,path,w=6.6,th=2.4,up=None): PATH[name]=np.asarray(path); part(name,f'sweep(rect2d({th},{w},r={th*.42},segs=3), {pts(path)}'+(f', up={up}' if up else '')+')','sageo')
part('sageo_coil',f'sweep(rect2d(2.3,6.8,r=1.0,segs=3), {pts(coil(112,142,4.1,1.3,ph=math.pi))}, up=(1,0,0))','sageo')
flat('sageo_loop',spl([(112,-15.4,kz-6),(98,-20.5,kz-16),(84,-21.6,kz-15),(82,-21.2,kz-6),(82,-21.2,kz+8),(85,-21.6,kz+17),(99,-20.6,kz+16),(112,-17.6,kz+8),(124,-17.4,kz+2)],40),6.0,2.3,'(0,1,0)')
part('sageo_knot',f'rbox(13,7.6,12,3,128,-19.6,{f(kz+1)},3)','sageo')
bow=lambda s:spl([(128,-20.4,kz+1),(140+s*4,-23,kz+s*13+4),(158,-22.6,kz+s*20+3),(170,-20.6,kz+s*13+3),(160,-20.4,kz+s*5+3),(140,-21.2,kz+s*1.5+1),(129,-20.6,kz+1)],34)
flat('sageo_bow_a',bow(1),6.2,2.2,'(0,1,0)'); flat('sageo_bow_b',bow(-1),6.2,2.2,'(0,1,0)')
t1=spl([(129,-21,kz-1),(140,-22,kz-20),(158,-19.5,kz-31),(186,-15.5,kz-39),(214,-14.0,kz-36),(238,-13.8,kz-43)],30); t2=spl([(127,-21,kz-2),(130,-22,kz-22),(142,-19,kz-39),(166,-14.5,kz-50),(196,-13.8,kz-50),(216,-13.8,kz-58)],30)
flat('sageo_tail_a',t1,6.4,2.2,'(0,1,0)'); flat('sageo_tail_b',t2,6.4,2.2,'(0,1,0)')
part('sageo_ferrules',f'union([rbox(9,3.4,7.6,.9,0,0,0,1) | rot(0,18,0) | move(241,-13.8,{f(kz-44.2)}), rbox(9,3.4,7.6,.9,0,0,0,1) | rot(0,22,0) | move(219,-13.8,{f(kz-59.4)})])','gold')
part('tassels','union(['+', '.join(f'cyl(1.0,20,segs=7,axis="x",at=(10,0,0)) | rot(0,{f(20+(i-3)*5)},{f((i%3-1)*4)}) | move({x},-13.8,{f(z)})' for x,z in((244,kz-45),(222,kz-60.6)) for i in range(7))+'])','sageo')
out(os.path.dirname(os.path.abspath(__file__))+'/katana.sculta')
