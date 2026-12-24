"""Crescent dagger: curved pattern welded blade with a rib, carved jade hilt set with rubies in gold, shagreen sheath with openwork mounts, silk cord and tassels. mm. Blade along +X, sheath below."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from wy import *
METAL|={'blade','gold','silver','steel'}
# ---- blade -------------------------------------------------------------------------------
MID=[(-6,0),(0,0),(40,-5),(90,-7.5),(135,-2),(175,11),(205,28),(228,47),(240,60)]
HWT=[(-6,25),(0,24.6),(30,20.4),(90,18.4),(135,16.8),(175,13.6),(205,9.2),(228,4.2),(240,.35)]
bc=lambda x:sitp(x,MID)[0]; bw=lambda x:sitp(x,HWT)[0]; bt=lambda x:sitp(x,[(-6,4.6),(0,4.6),(90,4.1),(175,3.2),(228,1.6),(240,.25)])[0]
def blade(x):
    w=bw(x); c=bc(x); t=bt(x); r=min(2.7,w*.2); p=[(0,-w),(t*.42,-w*.74),(t*.50,-w*.50),(t*.40,-r*1.45),(t*.62,-r),(t*.92,-r*.5),(t,0)]
    q=p+[(a,-b) for a,b in p[-2::-1]]; q=q+[(-a,b) for a,b in q[-2:0:-1]]; return [(a,b+c) for a,b in q]
xs=[-6,3]+list(np.arange(14,206,12))+[212,219,225,230,234,237,239,240]
for n,a,b in(('a',-9,999),): part('blade_'+n,lx([(x,blade(x)) for x in xs if a<=x<=b]),'blade')
# ---- hilt : jade, waisted, flared at both ends -----------------------------------------------
HT=[(-124,5,13),(-121,8.4,25),(-116,10.6,31),(-108,11.6,32),(-99,11.2,25),(-89,10.6,17.5),(-78,11,14.4),(-66,12.6,15.6),(-56,13.2,16.4),(-46,12.4,15.2),(-34,11.2,14.2),(-24,10.8,16.4),(-15,11,21.5),(-8,11.4,26)]
hs=lambda x,o=0,n=34:sel(0,0,sitp(x,HT)[0]+o,sitp(x,HT)[1]+o,n,2.25); hab=lambda x:sitp(x,HT)
hx=[-124,-122.6,-121,-118.6,-116,-112,-108,-104,-99,-94,-89,-84,-78,-72,-66,-61,-56,-51,-46,-40,-34,-29,-24,-19.5,-15,-11,-8]
part('hilt_a',lx([(x,hs(x)) for x in hx if x<=-61]),'jade'); part('hilt_b',lx([(x,hs(x)) for x in hx if x>=-61]),'jade')
# collar with lotus petals that lap onto the blade
gc=[(-9,26.6,12.4),(-6,28,13.4),(-1,28,13.2),(3,26.4,11.4),(5,24.6,8.8)]
part('collar',lx([(x,sel(0,0,b,a,40,2.6)) for x,a,b in gc]),'gold')
pet=lambda L_,w:[(0,-w),(L_*.35,-w*1.02),(L_*.7,-w*.62),(L_,0),(L_*.7,w*.62),(L_*.35,w*1.02),(0,w)]
for s,n in((-1,'r'),(1,'l')):
    part('petals_'+n,U([f'exzb({pts([(3+a,z+b) for a,b in pet(L_,w)])}, {min(s*y0,s*y1)}, {max(s*y0,s*y1)}, .7, 2)' for z,L_,w,y0,y1 in((-15,15,5.6,2.4,5.6),(15,15,5.6,2.4,5.6),(0,27,7.6,3.2,6.6),(-7.6,20,5.4,2.2,5.0),(7.6,20,5.4,2.2,5.0))]),'gold')
part('collar_beads',U([ball(1.45,(-8.6,a,b),6,4) for a,b in sel(0,0,13.2,28.2,30,2.6)]),'gold')
part('collar_ruby',U([ball(3.5,(9.4,s*6.5,0),16,8,(1.5,.55,1)) for s in(-1,1)]+[ball(2.0,(-2.5,s*13.2,z),10,5,(1,.6,1)) for s in(-1,1) for z in(-20,-10,0,10,20)]),'ruby')
part('collar_bezel',U([torusat(2.5,.65,(-2.5,s*13.2,z),'y',12,3) for s in(-1,1) for z in(-20,-10,0,10,20)]+[torusat(3.9,.75,(9.4,s*6.6,0),'y',20,6,' | scale(1.45,1,1)') for s in(-1,1)]),'gold')
band('waist_low',hs,-34,4.6,1.6,'gold'); band('waist_up',hs,-78,4.6,1.6,'gold')
WR=hel(-75.4,-36.8,17,hab,.35,16,e=2.25); part('grip_wire_a',tube(WR[:137],.92,5),'silver'); part('grip_wire_b',tube(WR[136:],.92,5),'silver')
for i,x in enumerate((-35.6,-32.4,-79.6,-76.4)): pass
# pommel : gold cap strip along the flared end, ruby flowers on both sides
CAP=[(x,z) for x,z in[(-108,32.3),(-116,31.3),(-121,25.4),(-124.4,13),(-125,0),(-124.4,-13),(-121,-25.4),(-116,-31.3),(-108,-32.3)]]
part('pommel_strap',flatr([(a,0,b) for a,b in spl(CAP,34)],1.8,8.6,r=.6),'gold'); part('pommel_beads',U([ball(1.25,(a*1.0-(.9 if abs(b)<28 else 0),s*3.0,b+(.8*np.sign(b) if abs(b)>28 else 0)),7,4) for s in(-1,1) for a,b in spl(CAP,20)]),'gold')
part('pommel_button',f'revolve([(0,0),(6.4,0),(6.8,1),(5.2,2.4),(3.4,3),(3.0,4.4),(4.4,6),(3.6,8.4),(0,9.6)],segs=24) | rot(0,-90,0) | move(-125.4,0,0)','gold'); part('pommel_button_ruby',ball(2.7,(-135,0,0),14,8),'ruby')
FL=[(-110,0,1.0),(-109.5,19.5,.62),(-109.5,-19.5,.62)]
g1,g2,g3=[],[],[]
for s in(-1,1):
    for cx_,cz_,k in FL:
        y=sitp(cx_,HT)[0]*(1-(abs(cz_)/sitp(cx_,HT)[1])**2.25)**(1/2.25); g1.append(ball(2.7*k,(cx_,s*(y+.4),cz_),14,8,(1,.7,1))); g3.append(torusat(3.1*k,.6,(cx_,s*(y+.35),cz_),'y',16,5))
        for i in range(6): a=i*math.pi/3+(math.pi/6); q=6.0*k; px_=cx_+q*math.cos(a); pz_=cz_+q*math.sin(a); yp=sitp(px_,HT)[0]*(1-min(.97,abs(pz_)/sitp(px_,HT)[1])**2.25)**(1/2.25); g2.append(f'sphere({f(2.4*k)},segs=10,rings=5) | scale(1.35,.6,.8) | rot(0,{f(-math.degrees(a))},0) | move({f(cx_+q*math.cos(a))},{f(s*(yp+.15))},{f(cz_+q*math.sin(a))})'); g3.append(f'torus({f(2.5*k)},{f(.55*k**.5)},segs=11,rings=3) | rot(90,0,0) | scale(1.32,1,.85) | rot(0,{f(-math.degrees(a))},0) | move({f(cx_+q*math.cos(a))},{f(s*(yp+.05))},{f(cz_+q*math.sin(a))})')
part('flower_hearts',U(g1),'emerald'); part('flower_petals',U(g2),'ruby'); part('flower_bezels',U(g3),'gold')
# gold stems inlaid between waist and pommel
for s,n in((-1,'r'),(1,'l')):
    st=[]
    for sg_ in(-1,1):
        P=[]
        for x,z in spl([(-81,0),(-86,3*sg_),(-91,8*sg_),(-97,11*sg_),(-102,14.5*sg_)],24): A,b=sitp(x,HT); y=A*(1-min(.98,abs(z)/b)**2.25)**(1/2.25); P.append((x,s*(y-.15),z))
        st.append(tube(P,.62,6))
    part('stems_'+n,U(st),'gold')
# ---- sheath ------------------------------------------------------------------------------------------
SX=8; SZ=-92; SWT=[(0,26.6,9.6),(30,23.4,9.2),(90,21,8.6),(135,19.2,7.8),(175,15.8,6.8),(205,11.8,5.8),(228,8.4,5.0),(246,6.2,4.6),(262,5.4,4.4)]
SM=[(0,0),(40,-5),(90,-7.5),(135,-2),(175,11),(205,28),(228,46),(246,64),(262,83)]
sc_=lambda x:sitp(x,SM)[0]
def sy(x,o=0,n=30):
    h,t=sitp(x,SWT); sl=(sc_(min(x+1,262))-sc_(max(x-1,0)))/2; k=math.sqrt(1+sl*sl)**.8; return sel(0,sc_(x)+SZ,t+o,h*(k if x>150 else 1)+o,n,1.95)
sl_=lambda xs_,o:lx([(SX+x,sy(x,o(x) if callable(o) else o)) for x in xs_])
sx=[2,14,28,44,60,78,96,112,128,144,160,174,188,202,216,228]
part('sheath_a',sl_([x for x in sx if x<=128],0),'shagreen'); part('sheath_b',sl_([x for x in sx if x>=128],0),'shagreen'); part('sheath_void',f'box(3,9.6,40,at=({SX+.7},0,{SZ}))','void')
def bnd(n,x,w,o,m='gold',e=1.0): part(n,sl_([x-w/2,x-w/2+e*.4,x-w/2+e,x+w/2-e,x+w/2-e*.4,x+w/2],lambda q:o*(.3 if abs(abs(q-x)-w/2)<.05 else (.85 if abs(q-x)>w/2-e*.7 else 1))),m)
def cusp(x0,x1,n,amp,W,dr):
    "ogee arched edge"
    p=[]
    for i in range(n):
        for u in np.linspace(0,1,10,endpoint=False): v=1-abs(2*u-1); p.append((x0+dr*amp*(v**1.6*.65+.35*math.sin(math.pi*u))*(1.5 if i==(n-1)//2 else 1),-W+2*W*(i+u)/n))
    return p+[(x0,W),(x1,W),(x1,-W)]
def mount(n,a,b,o,ed,extra=''):
    e=f'{sl_(list(np.linspace(a,b,max(5,int((b-a)/8)))),o)} | cut({sl_([a-3 if a>4 else a-3]+list(np.linspace(a,b,5))+[b+3],.02)})'.replace('(-','(-')
    for x0,p in ed: e+=f' | cut(exz({pts([(SX+x,z+SZ+sc_(max(0,min(262,x0)))) for x,z in p])},-40,40))'
    part(n,e+extra,'gold')
def leafcut(cx_,cz_,r,a):
    q=[(r*1.6*math.cos(t),r*.72*math.sin(t)*(1.15-.5*math.cos(t))) for t in np.linspace(0,2*math.pi,16,endpoint=False)]; return f'exz({pts([(SX+cx_+u*math.cos(a)-v*math.sin(a),SZ+sc_(cx_)+cz_+u*math.sin(a)+v*math.cos(a)) for u,v in q])},-40,40)'
op=[leafcut(33+6.4*math.cos(a),dz+6.4*math.sin(a),2.7,a) for dz in(-11.5,11.5) for a in[i*math.pi/3 for i in range(6)]]
mount('throat',0.2,60,1.7,[(44,cusp(44,90,3,10,27.5,1))],' | cut(['+', '.join(op)+'])')
op2=[leafcut(x,z,s_,a) for x,z,s_,a in[(178,0,3.0,.45),(188,4.4,2.5,1.4),(188.5,-4.4,2.5,-.2),(199,0,2.7,.65),(209,2.6,2.1,1.6),(209,-2.6,2.1,0),(218,0,2.0,.78)]]
mount('chape',146,232,1.7,[(166,cusp(166,120,5,-9,36,1))],' | cut(['+', '.join(op2)+'])')
bnd('throat_lip',1.8,5,3.6); bnd('throat_bead',15,3,3.0)
TP=[(SX+x,sc_(x)+SZ) for x in(226,234,242,250,258,264)]+[(SX+270,SZ+96),(SX+270,SZ+108),(SX+262,SZ+115),(SX+254,SZ+112),(SX+253,SZ+105)]; tp=spl(TP,26)
part('chape_curl',tubev([(a,0,b) for a,b in tp],np.interp(np.linspace(0,1,len(tp)),[0,.1,.45,.8,1],[7.6,7.0,5.4,3.8,3.0]),14),'gold'); d=tp[2]-tp[1]; part('curl_collar',f'revolve([(0,-3.4),(9.2,-3.4),(10.6,-2.4),(10.6,-1.2),(9.4,-.4),(9.4,.4),(10.2,1.2),(10.2,2.2),(8.6,3.4),(0,3.4)],segs=32) | scale(1,.78,1) | rot(0,90,0) | rot(0,{f(-math.degrees(math.atan2(d[1],d[0])))},0) | move({f(tp[1][0])},0,{f(tp[1][1])})','gold'); part('curl_ball',ball(5.0,(tp[-1][0],0,tp[-1][1]-3),18,10),'gold')
for i,u in enumerate((.18,.42,.62)):
    j=int(u*(len(tp)-1)); d=tp[j+1]-tp[j]; part(f'curl_ring_{i}',f'torus({[7.4,6.2,5.2][i]},1.2,segs=20,rings=8) | rot(0,90,0) | rot(0,{f(-math.degrees(math.atan2(d[1],d[0])))},0) | move({f(tp[j][0])},0,{f(tp[j][1])})','silver')
# central bosses with stones
def sface(x,z,o): h,t=sitp(x,SWT); return t*(1-min(.97,abs(z)/h)**1.95)**(1/1.95)+o
gm,em_,bz,sil=[],[],[],[]
for s in(-1,1):
    for dz in(-11.5,11.5): y=sface(33,dz,1.9); em_.append(ball(3.0,(SX+33,s*y,SZ+sc_(33)+dz),16,8,(1,.62,1))); bz.append(torusat(3.4,.8,(SX+33,s*y,SZ+sc_(33)+dz),'y',16,4))
    y=sface(51,0,1.6); gm.append(ball(3.4,(SX+49,s*y,SZ+sc_(49)),16,8,(1.35,.62,1))); bz.append(torusat(3.8,.85,(SX+49,s*y,SZ+sc_(49)),'y',20,6,' | scale(1.33,1,1)'))
    y=sface(100,0,.4); X0=SX+100; Z0=SZ+sc_(100); em_.append(ball(5.4,(X0,s*(y+1.2),Z0),18,8,(1.25,.6,1))); bz.append(torusat(6.0,1.1,(X0,s*(y+1.0),Z0),'y',24,5,' | scale(1.22,1,1)'))
    for i in range(10): a=i*math.pi/5; X1=X0+13.2*math.cos(a); Z1=Z0+10.8*math.sin(a); yy=sface(100+13.2*math.cos(a),10.8*math.sin(a),1.4); (gm if i%2==0 else sil).append(ball(1.9 if i%2==0 else 1.4,(X1,s*yy,Z1),10,5,(1,.7,1))); bz.append(torusat(2.3 if i%2==0 else 1.8,.55,(X1,s*yy,Z1),'y',11,3))
part('sheath_emeralds',U(em_),'emerald'); part('sheath_rubies',U(gm),'ruby'); part('sheath_pearls',U(sil),'pearl'); part('sheath_bezels',U(bz),'gold')
for s,n in((-1,'r'),(1,'l')):
    o=[(17.6*math.cos(a)*(1+.10*abs(math.cos(5*a))),14.4*math.sin(a)*(1+.10*abs(math.cos(5*a)))) for a in np.linspace(0,2*math.pi,60,endpoint=False)]
    part('medallion_'+n,f'exz({pts([(SX+100+a,Z0+b) for a,b in o])}, {min(0,s*30)}, {max(0,s*30)}) | intersect({sl_([76,84,92,100,108,116,124],1.3)}) | cut({sl_([70,84,92,100,108,116,130],.02)})','gold')
# suspension : two lugs with rings on the upper edge, twisted cord, slide knot, tassels
LG=[]
for i,x in enumerate((9,72)):
    z=SZ+sc_(x)-sitp(x,SWT)[0]; part(f'lug_{i}',f'rbox(11,6,8,1.6,{SX+x},0,{f(z-2.2)},2) | cut(cx(2.4,{SX+x-20},{SX+x+20},0,{f(z-3.2)},16))','gold'); part(f'lug_ring_{i}',f'torus(6.4,1.35,segs=26,rings=8) | rot(0,90,0) | rot(0,0,70) | move({SX+x},0,{f(z-9)})','silver'); LG.append((SX+x,z-14.4))
if 1: bnd('lug_band',72,9,1.7,'gold',1.4); bnd('lug_bead',72,2.6,2.8,'silver')
A,B_=LG; KN=(-36,A[1]-26)
C1=spl([(B_[0],0,B_[1]+1.5),(B_[0]-3,-3,B_[1]-11),(B_[0]-24,-2,B_[1]-24),(B_[0]-56,0,B_[1]-31),(A[0]-24,-1,KN[1]-3),(KN[0]+4,0,KN[1])],40); C2=spl([(A[0],0,A[1]+1.5),(A[0]-3,-3,A[1]-9),(A[0]-18,-2,A[1]-18),(KN[0]+4,0,KN[1]+3)],22)
part('cord_a',tube(C1,2.1,6),'silk'); part('cord_b',tube(C2,2.1,6),'silk')
part('cord_loops',U([torusat(3.2,1.7,(p[0],0,p[1]-1.0),'y',16,8) for p in LG]+[torusat(3.0,1.7,(p[0]-1.6,-2.4,p[1]-9),'z',14,8) for p in LG]),'silk')
part('knot',U([f'torus(6.2,2.3,segs=18,rings=6) | rot({a},{b},0) | move({KN[0]},0,{f(KN[1])})' for a,b in((90,0),(20,0),(0,75),(45,45))]+[ball(5.4,(KN[0],0,KN[1]),14,10)]),'silk')
CORDS=[C1,C2]
for i,(x,z,L_) in enumerate(((KN[0]-30,KN[1]-14,44),(KN[0]-20,KN[1]-34,44))):
    q=spl([(KN[0]-4,0,KN[1]-1),((KN[0]+x)/2-2,-1.5,(KN[1]+z)/2+(5 if i==0 else -1)),(x,0,z)],10); CORDS.append(q); part(f'tail_{i}',tube(q,1.9,6),'silk'); d=np.array([-.8,0,-.6]) if i==0 else np.array([-.42,0,-.91]); d/=np.linalg.norm(d); an=f(math.degrees(math.atan2(-d[0],-d[2])))
    part(f'tassel_cap_{i}',f'revolve([(0,3),(2.8,3),(3.4,1.6),(3.0,.4),(4.8,-1.6),(6.6,-5),(7,-9),(6.2,-10.4),(0,-10.4)],segs=24) | rot(0,{an},0) | move({f(x)},0,{f(z)})','gold'); part(f'tassel_bead_{i}',f'sphere(3.6,segs=16,rings=8) | move(0,0,5) | rot(0,{an},0) | move({f(x)},0,{f(z)})','emerald')
    P=tassel(f'tassel_{i}',np.array([x,0,z])+d*9,L_,4.6,10.5,34,1.2,'silk',11+i,d,.6,4,1.2,5); CORDS+=P
if __name__=='__main__': out(os.path.dirname(os.path.abspath(__file__))+'/dagger.sculta')
