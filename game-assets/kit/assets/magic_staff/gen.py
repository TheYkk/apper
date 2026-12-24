"""Storm warden's staff: three twisted bog oak roots that open into a cage around a glowing crystal, gold rune rings, crystal growths, wrapped grip, hanging charms. mm. Staff along X, head at +X."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from wy import *
METAL|={'gold','iron','silver'}
rng=np.random.default_rng(12); XC=596                      # crystal centre
# ---- three twisted roots --------------------------------------------------------------
PATHS={}                                                  # name -> (points, radii), read by the texture
def root(n,P,R,m='wood',s=12): PATHS[n]=(np.asarray(P),np.asarray(R)); part(n,tubev(P,R,s),m)
off=lambda x:float(np.interp(x,[-900,-500,0,300,400],[8.2,9.2,9.6,10.4,14])); gp=lambda x:float(np.interp(x,[-120,-75,190,235],[1,0,0,1])); rad=lambda x:float(np.interp(x,[-900,-500,-120,-75,190,235,300,420],[10.4,11.6,12.0,11.0,11.0,12.4,12.8,13.4]))
def strand(i,x): a=2*math.pi*(x/430+i/3); w=(1.4*math.sin(x/47+i*2.1)+.9*math.sin(x/21+i))*gp(x); return (x,(off(x)+w)*math.cos(a),(off(x)+w)*math.sin(a))
XS=np.arange(-890,401,30.0); lump={i:1+.10*np.sin(XS/33+i*1.7)+.07*np.sin(XS/13.7+i*4) for i in range(3)}
cutx=[0,11,22,33,len(XS)-1]
for i in range(3):
    for j in range(4): a,b=cutx[j],cutx[j+1]; root(f'root_{i}{j}',[strand(i,x) for x in XS[a:b+1]],[rad(x)*(1+(l-1)*gp(x)) for x,l in zip(XS[a:b+1],lump[i][a:b+1])])
# thin vine that climbs the staff
V=[]
for x in np.arange(-560,-90,9.0): a=-2*math.pi*x/150; r=20.6+1.2*math.sin(x/17); V.append((x,r*math.cos(a),r*math.sin(a)))
k=len(V)//2; root('vine_a',V[:k+1],np.linspace(1.4,3.2,k+1),'vine',7); root('vine_b',V[k:],np.linspace(3.2,2.2,len(V)-k),'vine',7)
V2=[]
for x in np.arange(196,404,9.0): a=2*math.pi*x/170+1; r=23+1.2*math.sin(x/15)+max(0,x-330)*.07; V2.append((x,r*math.cos(a),r*math.sin(a)))
root('vine_c',V2,np.linspace(1.6,3.6,len(V2)),'vine',7)
# ---- cage : prongs that swell round the crystal and curl at the tips ------------------------
PR=[]
def prong(n,th,prof,r0,r1,tw=.5,N=26,seg=11):
    "prof: (x, radius) control points; tw: extra turn along the length"
    p=spl([(x,r) for x,r in prof],N); u=np.linspace(0,1,len(p)); P=[(x,r*math.cos(th+tw*v**1.3)+1.6*math.sin(v*17+th),r*math.sin(th+tw*v**1.3)+1.6*math.sin(v*13+th*2)) for (x,r),v in zip(p,u)]; R=(r0+(r1-r0)*u**.85)*(1+.10*np.sin(u*25+th*3)); root(n,P,R,'wood',seg); PR.append(P); return P,R
q0=[2*math.pi*(400/430+i/3) for i in range(3)]
A=prong('prong_0',q0[0],[(392,14),(430,32),(480,66),(545,88),(615,90),(680,70),(738,52),(790,56),(822,78),(812,100),(790,100),(784,86)],14,2.6,.35,34)
B=prong('prong_1',q0[1],[(392,14),(428,34),(476,68),(540,90),(606,92),(664,76),(712,62),(748,68),(762,86),(748,98),(734,92)],14,2.4,-.3,32)
C_=prong('prong_2',q0[2],[(392,14),(426,32),(474,66),(536,86),(604,88),(668,70),(724,46),(780,34),(836,40),(868,60),(862,80),(844,80)],14,2.4,.3,34)
prong('prong_3',q0[0]+math.pi*.36,[(384,12),(420,36),(466,70),(520,88),(568,92),(606,104),(616,122),(602,130),(592,120)],9,2.0,.2,24,9); prong('prong_4',q0[1]+math.pi*.34,[(384,12),(418,34),(462,66),(516,84),(574,86),(630,80),(664,92),(664,110),(648,112)],9,2.0,-.2,24,9); prong('prong_5',q0[2]+math.pi*.35,[(384,12),(414,34),(456,64),(500,84),(540,104),(546,124),(530,130),(522,120)],8.4,1.9,.1,20,9)
# twigs
def twig(n,src,u,d,L_,r): 
    P=PATHS[src][0]; i=int(u*(len(P)-1)); a=P[i]; d=np.array(d,float); d/=np.linalg.norm(d); s=rng.normal(size=3); q=[a,a+d*L_*.35+s*1.5,a+d*L_*.7+s*4+np.array([4,0,0]),a+d*L_+s*5+np.array([12,0,0])]; q=spl(q,8); root(n,q,np.linspace(r,.8,len(q)),'wood',6)
twig('twig_0','prong_0',.30,(.5,.0,PATHS['prong_0'][0][10][2]),46,4); twig('twig_1','prong_1',.36,(.8,PATHS['prong_1'][0][12][1],PATHS['prong_1'][0][12][2]*1),38,3.6); twig('twig_2','prong_2',.42,(1,*(PATHS['prong_2'][0][14][1:]*.02)),40,3.6); twig('twig_3','root_01',.5,(.6,-.8,.7),34,3.6); twig('twig_4','root_12',.4,(.6,.3,-1),30,3.4)
# knots where the roots join
part('burls',U([f'sphere({r},segs=14,rings=8) | scale(1.3,1,1) | move({x},{f(y)},{f(z)})' for x,y,z,r in[(396,10,14,13),(404,-14,4,12),(398,4,-16,12),(-420,-12,8,9.6),(-200,8,-12,9.6),(255,-12,5,11)]]),'wood')
# ---- crystal and shards -----------------------------------------------------------------------
def gem(c,L_,r,d=(1,0,0),n=6,seed=0,tip=.30,base=.26,m='crystal',name=None):
    "irregular faceted crystal: hexagonal body with offset tips"
    g=np.random.default_rng(seed); ph=g.random()*6; rr=r*(.88+.24*g.random(n)); an=[ph+2*math.pi*i/n+g.normal(0,.09) for i in range(n)]; e=g.normal(0,.10,(2,2))*r
    sec=lambda k,o:[(k*q*math.cos(a)+o[0],k*q*math.sin(a)+o[1]) for q,a in zip(rr,an)]
    h=L_/2; S=[(-h,sec(.05,e[0])),(-h+L_*base,sec(.86,(0,0))),(-h+L_*(base+.10),sec(1,(0,0))),(h-L_*(tip+.06),sec(.93,(0,0))),(h-L_*tip*.42,sec(.52,e[1]*.7)),(h,sec(.045,e[1]*1.4))]
    d=np.array(d,float); d/=np.linalg.norm(d); el=math.degrees(math.acos(max(-1,min(1,d[2])))); az=math.degrees(math.atan2(d[1],d[0])); return f'{lz(S)} | rot(0,{f(el)},0) | rot(0,0,{f(az)}) | move({f(c[0])},{f(c[1])},{f(c[2])})'
part('crystal',gem((XC,0,0),196,35,seed=3),'crystal')
SH=[((548,0,46),(.9,.1,.5),38,7),((560,-44,-14),(1,-.3,.1),34,6.4),((640,12,48),(1,.2,-.4),40,7),((652,-36,-26),(1,.2,.3),36,6.6),((566,38,-30),(1,.1,-.3),36,6.6),((644,44,4),(1,-.3,0),32,6)]
for i,(c,d,L_,r) in enumerate(SH): part(f'shard_{i}',gem(c,L_,r,d,5,20+i),'crystal')
# growths out of the wood
CL=[]
def cluster(n,x,a,k,sz,seed):
    g=np.random.default_rng(seed); r0=float(np.interp(x,[-900,380,430],[17,22,38])); o=np.array([x,r0*math.cos(a),r0*math.sin(a)]); nn=np.array([.25,math.cos(a),math.sin(a)]); l=[]
    for i in range(k):
        d=nn+g.normal(0,.42 if i else .1,3)*np.array([1.5,1,1]); d/=np.linalg.norm(d); L_=sz*(1 if i==0 else .42+.45*g.random()); p=o+g.normal(0,3.2 if i else .1,3)*np.array([1.7,1,1])+d*L_*.30; l.append(gem(p,L_,L_*.17,d,6,seed*10+i,.30,.2))
    part(n,U(l),'crystal'); CL.append(o)
for i,(x,a,k_,sz) in enumerate([(412,-1.9,7,46),(420,2.4,6,38),(372,.5,5,30),(300,-1.2,5,27),(262,2.0,4,22),(-150,-1.7,5,26),(-300,.9,4,24),(-470,-2.2,5,27),(-640,1.6,4,22),(-760,-1.4,4,20)]): cluster(f'growth_{i}',x,a,k_,sz,40+i)
# ---- gold : cup, rune rings with pivots, collars ---------------------------------------------------
part('cup',f'revolve([(0,436),(9,436),(12,440),(11,446),(15,452),(21,462),(24.5,476),(26,488),(23.4,488),(20,476),(14,466),(0,462)],segs=36) | rot(0,90,0)','gold')
part('cup_claws',U([tubev([(478,24.6*math.cos(a),24.6*math.sin(a)),(496,29.5*math.cos(a),29.5*math.sin(a)),(520,33.6*math.cos(a),33.6*math.sin(a)),(540,37*math.cos(a),37*math.sin(a)),(552,36*math.cos(a),36*math.sin(a))],[3.6,3.2,2.8,2.2,1.0],7) for a in np.linspace(.4,.4+2*math.pi,6,endpoint=False)]),'gold')
ringg=lambda R,w,t,rx,ry,rz:f'pipe({R},{R-t},{w},segs=72) | bevel(all,.7) | rot({rx},{ry},{rz}) | move({XC},0,0)'
RI=[(66,11,3.2,(0,68,-14)),(56,8,2.8,(74,-12,0))]
for i,(R,w,t,q) in enumerate(RI): part(f'ring_{i}',ringg(R,w,t,*q),'gold')
part('ring_studs',U([f'{ball(3.6,(66*math.cos(a),66*math.sin(a),0),12,6)} | rot(0,68,-14) | move({XC},0,0)' for a in(0,math.pi/2,math.pi,3*math.pi/2)]+[f'{ball(3.2,(56*math.cos(a),56*math.sin(a),0),12,6)} | rot(74,-12,0) | move({XC},0,0)' for a in(0,math.pi)]),'gold')
rs=lambda x,o=0,n=30:sel(0,0,21.4+o,21.4+o,n,2.0)
def bd(n,x,w,o,m='gold',e=1.4): band(n,rs,x,w,o,m,e)
bd('collar_a',344,18,4.4); bd('collar_a1',333,4,5.8); bd('collar_a2',355,4,5.8); bd('grip_top',188,14,4.0); bd('grip_top1',179,4,5.4); bd('grip_low',-74,14,3.4); bd('grip_low1',-65,4,4.8); bd('collar_b',-590,16,2.6); bd('collar_b1',-580,4,3.8); bd('collar_b2',-600,4,3.8)
part('collar_gems',U([ball(4.2,(344,25.6*math.cos(a),25.6*math.sin(a)),14,8,(1.3,1,1)) for a in np.linspace(math.pi/6,math.pi/6+2*math.pi,6,endpoint=False)]),'crystal'); part('collar_rims',U([f'torus(4.7,1.0,segs=16,rings=6) | scale(1.25,1,1) | rot(0,90,0) | rot(0,0,{f(math.degrees(a))}) | rot(0,0,0) | move(0,0,0) | rot(0,0,0) | move(0,0,0)' if 0 else f'torus(4.7,1.0,segs=16,rings=6) | scale(1.25,1,1) | move(0,0,25.4) | rot({f(math.degrees(a)-90)},0,0) | move(344,0,0)' for a in np.linspace(math.pi/6,math.pi/6+2*math.pi,6,endpoint=False)]),'gold')
# ---- grip : overlapping leather strip, cross cord, knots -------------------------------------------------
LE=hel(-70,184,15,lambda x:(21.4,21.4),1.0,16); k=len(LE)//3
for j in range(3): part(f'wrap_{j}',f'sweep(rect2d(2.4,16.3,r=.8,segs=2), {pts(LE[j*k:(j+1)*k+1 if j<2 else None])}, up=(1,0,0))','leather')
part('wrap_core',lx([(x,rs(x,-.8,20)) for x in(-70,-7,57,120,184)]),'leather_dark')
CO=[hel(-60,176,5,lambda x:(23.8,23.8),1.2,16,0,s) for s in(-1,1)]
for j,h in enumerate(CO): part(f'cord_{j}',tube(h,1.5,6),'cord')
# ---- charms on cords from the neck -------------------------------------------------------------------------------
part('charm_ring',f'sweep(circle2d(1.8,segs=7), {pts(hel(296,312,3,lambda x:(23.6,23.6),1.2,16))})','cord')
CH=[]
def cordline(n,P): q=spl(P,14); CH.append(q); part(n,tube(q,1.25,6),'cord'); return q
def T(e,c,a): return f'({e}) | rot(0,{f(a)},0) | move({f(c[0])},{f(c[1])},{f(c[2])})'
Z0=-24
q=cordline('charm_cord_0',[(300,-6,Z0),(296,-12,-40),(288,-14,-66),(284,-14,-92)]); part('beads_0',U([ball(4.0,(293.5,-13,-48),12,8),ball(3.2,(291,-13.6,-56),12,8),ball(4.4,(287.6,-14,-68),12,8)]),'turquoise')
def feather(L_,w): 
    e=[(0,0),(-w*.35,-L_*.10),(-w*.8,-L_*.24),(-w*.62,-L_*.30),(-w,-L_*.42),(-w*.96,-L_*.58),(-w*.70,-L_*.62),(-w*.86,-L_*.72),(-w*.5,-L_*.90),(0,-L_),(w*.45,-L_*.92),(w*.80,-L_*.76),(w*.62,-L_*.70),(w*.92,-L_*.60),(w*.9,-L_*.40),(w*.6,-L_*.34),(w*.72,-L_*.22),(w*.3,-L_*.08)]; return e
for i,(c,L_,w,a) in enumerate((((284,-15,-88),92,11,-6),((281,-12,-86),74,9.6,13))): part(f'feather_{i}',T(f'exz({pts(feather(L_,w))},-.45,.45) | add(cyl(1.0,{L_+10},segs=6,at=(0,0,{-L_/2+4})))',c,a),'feather')
part('feather_bind',f'cyl(3.0,11,segs=14,at=(283.4,-13.8,-86)) | bevel(all,1)','cord')
q=cordline('charm_cord_1',[(308,-8,Z0),(312,-14,-42),(318,-16,-62),(320,-16,-76)]); part('beads_1',U([ball(3.4,(314.4,-15,-49),12,8),ball(3.0,(316.6,-15.6,-57),12,8)]),'bone')
part('vial',f'revolve([(0,-122),(6.4,-122),(9.6,-119.6),(10.6,-115),(10.6,-98),(8.8,-92.6),(5.2,-89.4),(5.0,-84.6),(6.4,-83.6),(6.4,-81.6),(0,-81.6)],segs=24) | move(320.5,-16,0)','vial'); part('vial_cork','cyl(4.4,8,segs=16,at=(320.5,-16,-79.4)) | bevel(all,.7)','cork'); part('vial_wire',U([f'torus(5.9,.8,segs=18,rings=6) | move(320.5,-16,{z})' for z in(-86,-88)]+[f'torus(11,.9,segs=22,rings=6) | move(320.5,-16,{z})' for z in(-97,-116)]+[tube([(320.5+11.2*math.cos(a),-16+11.2*math.sin(a),z) for z in(-97,-106,-116)],.8,5) for a in(.3,1.87,3.44,5.0)]),'silver')
q=cordline('charm_cord_2',[(296,8,Z0),(270,0,-44),(258,-8,-64),(254,-10,-80)]); part('fang',tubev([(254,-10,-78),(253,-10,-90),(255,-10,-104),(261,-10,-117),(269,-10,-127)],[4.6,6.2,5.4,3.4,.7],10),'bone'); part('fang_cap',f'cyl(6.6,9,segs=18,at=(253.6,-10,-82)) | bevel(all,1.2,segs=2)','silver'); part('beads_2',U([ball(3.8,(262,-5,-56),12,8),ball(3.0,(258.4,-7.8,-64),10,6)]),'turquoise')
# rune coin
part('coin','cy(11,-1.3,1.3,262,-20,30)' if 0 else f'cy(12,-26.6,-24.2,140,-40,32) | bevel(all,.6) | cut(cy(3.2,-30,-20,140,-40,4))','gold'); part('coin_cord',U([tube([(152,-20,-12),(147,-24.4,-24),(141,-27.4,-34),(140,-27.6,-38)],1.0,6),tube([(152,-18,-14),(147,-20.6,-25),(141,-23.2,-34),(140,-23.4,-38)],1.0,6)]),'cord')
# ---- foot : claw ferrule with a crystal -----------------------------------------------------------------------------------
part('foot',f'revolve([(0,-862),(21,-862),(23.4,-865),(23.4,-870),(21.6,-873),(21.2,-896),(23,-899),(23,-903),(20,-906),(16,-918),(0,-918)],segs=36) | rot(0,90,0)','gold')
part('foot_claws',U([tubev([(-900,20*math.cos(a),20*math.sin(a)),(-920,21.4*math.cos(a),21.4*math.sin(a)),(-938,17.4*math.cos(a),17.4*math.sin(a)),(-952,11*math.cos(a),11*math.sin(a))],[4,3.6,2.8,1.2],7) for a in np.linspace(.3,.3+2*math.pi,5,endpoint=False)]),'gold'); part('foot_crystal',gem((-942,0,0),84,13.5,(-1,0,0),6,9),'crystal')
bd('foot_ring',-846,5,2.2); bd('foot_ring2',-838,3,1.4)
if __name__=='__main__': out(os.path.dirname(os.path.abspath(__file__))+'/magic_staff.sculta')
