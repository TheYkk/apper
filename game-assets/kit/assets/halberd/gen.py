"""Palace guard halberd: pierced crescent axe, rear beak, long reinforced spike, langets, wool tassel, studded velvet grip on an octagonal ash pole. mm. Pole along X, head at +X, axe edge up (+Z)."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from wy import *
METAL|={'steel','brass','iron'}
H=640; X0=-1000                                  # head centre, butt end
oc=lambda a,b,c=.45:[(a,-b*c),(a,b*c),(a*c,b),(-a*c,b),(-a,b*c),(-a,-b*c),(-a*c,-b),(a*c,-b)]
PS=[(X0,16.5,17.5),(-700,15.6,16.6),(0,15.2,16.2),(400,14.8,15.8),(H+60,13.2,14.2)]
ps=lambda x,o=0:oc(sitp(x,PS)[0]+o,sitp(x,PS)[1]+o)
px=[X0,-760,-520,-300,-100,100,300,440,560]
for i,(a,b) in enumerate(zip(px[:-1],px[1:])): part(f'pole_{i}',lx([(x,ps(x)) for x in np.linspace(a,b,4)]),'ash')
# ---- axe : thick at the socket, thin at the edge, curved bevel; trimmed by a drawn outline ----
def lens(cx,cz,R,prof,seg=128): return f'(revolve({pts([(r,-y) for r,y in prof]+[(r,y) for r,y in prof[::-1]])},segs={seg}) | rot(90,0,0) | move({cx},0,{cz}))'
C1=(H+4,-34); R1=206; P1=[(0,11.4),(56,10.6),(72,7.4),(84,4.4),(178,3.8),(183,3.2),(202,1.0),(206,.2)]
top=spl([(H+46,14),(H+45,36),(H+52,58),(H+70,82),(H+98,104),(H+128,120)],26); bot=spl([(H-44,14),(H-43,36),(H-52,60),(H-72,84),(H-102,104),(H-138,114)],28)
a0=math.atan2(120-C1[1],H+128-C1[0]); a1=math.atan2(114-C1[1],H-138-C1[0]); arc=[(C1[0]+(R1+4)*math.cos(a),C1[1]+(R1+4)*math.sin(a)) for a in np.linspace(a0,a1,30)]
o1=list(map(tuple,top))+arc+list(map(tuple,bot[::-1]))
def cross(x,z,r,w=.36):
    "flared cross"
    q=[]
    for k in range(4):
        for u,v in((r,-r*w),(r*1.14,0),(r,r*w),(r*.20,r*.20)): a=k*math.pi/2; q.append((x+u*math.cos(a)-v*math.sin(a),z+u*math.sin(a)+v*math.cos(a)))
    return q
def heart(x,z,r,a=0):
    q=[]
    for t in np.linspace(0,2*math.pi,24,endpoint=False): u=.0625*16*math.sin(t)**3; v=.0625*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)); q.append((x+r*(u*math.cos(a)-v*math.sin(a)),z+r*(u*math.sin(a)+v*math.cos(a))))
    return q
dsk=lambda x,z,r,n=16:[(x+r*math.cos(t),z+r*math.sin(t)) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
CR=[(H+4,94,13.5),(H-42,99,8.5),(H+50,99,8.5)]; HE=[(H-76,112.5,7.0,.42),(H+84,112.5,7.0,-.42)]; DK=[(H+4,62,4.0),(H-19,69,3.0),(H+27,69,3.0),(H-20,122,3.0),(H+28,122,3.0),(H-104,120,3.0),(H+112,120,2.6)]
CUT=[cross(*q) for q in CR]+[heart(*q) for q in HE]+[dsk(*q) for q in DK]
part('axe',f'{lens(*C1,R1,P1)} | intersect(exz({pts(o1)},-30,30)) | cut([{", ".join(f"exz({pts(c)},-30,30)" for c in CUT)}])','steel')
# ---- beak : hooked fluke at the back, diamond section, two spurs ----
BK=[(12,0,30,9.6),(26,0,27,8.2),(42,-1,22,7.0),(62,-5,17.5,6.2),(84,-13,13.6,5.2),(104,-24,9.8,4.2),(122,-37,6.2,3.0),(136,-50,3,1.8),(145,-60,.4,.3)]
def bsec(z,cx,w,t): return [(H+cx-w,0),(H+cx-w*.42,-t),(H+cx+w*.42,-t),(H+cx+w,0),(H+cx+w*.42,t),(H+cx-w*.42,t)]
T_=np.array(BK); bz=np.linspace(12,145,17); part('beak',lz(sorted([(-z,bsec(z,*sitp(z,BK))) for z in bz],key=lambda q:q[0]))+f' | cut([exz({pts(cross(H-2,-48,8.4))},-30,30), exz({pts(dsk(H-10,-73,3.2))},-30,30), exz({pts(dsk(H+3,-29,3.0))},-30,30)])','steel')
for n,s in(('a',1),('b',-1)):
    P=spl([(H+s*20,-26),(H+s*32,-34),(H+s*42,-46),(H+s*45,-60)],8); part(f'beak_spur_{n}',tubev([(a,0,b) for a,b in P],np.linspace(4.2,.5,len(P)),8),'steel')
# ---- socket and spike ----
sk=lambda x,o=0:oc(18.4+o,20.4+o)
part('socket',lx([(H-86,sk(0,-3.4)),(H-82,sk(0,-.6)),(H-60,sk(0,0)),(H+60,sk(0,0)),(H+74,oc(17.6,19)),(H+80,oc(15.4,16.4))]),'steel')
def sb(n,x,w,o,m,e=1.4,s=sk): band(n,s,x,w,o,m,e)
sb('sock_ring_a',H-79,8,3.2,'brass'); sb('sock_ring_b',H-70,3.4,2.0,'brass',1); sb('sock_ring_c',H+58,3.4,2.0,'brass',1); sb('sock_ring_d',H+66,7,3.0,'brass')
dm=lambda a,b,k=.34:[(a,0),(a*k,b*k),(0,b),(-a*k,b*k),(-a,0),(-a*k,-b*k),(0,-b),(a*k,-b*k)]
part('spike_neck',f'revolve([(0,{H+76}),(15.6,{H+76}),(16.4,{H+79}),(13.4,{H+84}),(11.6,{H+90}),(13.6,{H+96}),(17.6,{H+100}),(17.6,{H+104}),(13.4,{H+108}),(10.8,{H+114}),(0,{H+114})],segs=32) | rot(0,90,0)','steel'); part('spike_beads',U([ball(2.5,(H+102,17.4*math.cos(a),17.4*math.sin(a)),8,6) for a in np.linspace(0,2*math.pi,14,endpoint=False)]),'brass')
SP=[(108,9.6,10.4),(122,9.4,14),(140,9.0,19),(156,8.6,20.4),(180,8.2,18.6),(240,7.2,14.6),(310,5.6,10.2),(360,4.0,6.4),(386,2.4,3.2),(398,.3,.3)]
sx=np.array([108,115,122,131,140,148,156,168,180,210,240,275]); part('spike_a',lx([(H+x,dm(*sitp(x,SP),.40)) for x in sx]),'steel'); part('spike_b',lx([(H+x,dm(*sitp(x,SP),.40)) for x in(275,310,336,360,374,386,394,398)]),'steel')
part('boss',U([f'revolve([(0,0),(15,0),(15.4,1.4),(13.4,3),(11.6,2.4),(10,3.2),(7,5.6),(0,6.6)],segs=36) | rot({s*90},0,0) | move({H},{-s*17.9},0)' for s in(-1,1)]),'brass')
part('sock_rivets',U([ball(3.1,(H+dx,s*18.0,dz),12,6,(1,.7,1)) for s in(-1,1) for dx in(-44,44) for dz in(-4,)]),'brass'); part('axe_rivets',U([ball(2.7,(H+4+dx,s*10.9,27),10,6,(1,.7,1)) for s in(-1,1) for dx in(-32,-11,11,32)]),'brass')
# ---- langets : long straps with fishtail ends, both broad sides plus short top and bottom ones ----
def lang(L_,w): o=[(H-84,w)]+[(H-84-L_*u,w*(1-.18*u)) for u in(.3,.6,.9)]+[(H-84-L_*.925,w*.55),(H-84-L_*.95,w*.95),(H-84-L_*.985,w*.70),(H-84-L_,0)]; o=[(float(a),float(b)) for a,b in o]; return o+[(x,-y) for x,y in o[-2::-1]]
raw('_riv = sphere(3.4,segs=14,rings=8) | scale(1,1,0.68) | add(cyl(4.8,0.9,segs=18,z0=-0.4) | bevel(top_rim,0.3)) | mat("brass", metallic=1)')
raw('_nail = sphere(2.5,segs=10,rings=6) | scale(1,1,0.75) | mat("brass", metallic=1)')
LR=[528,478,428,378,328,284]
for s,n in((-1,'r'),(1,'l')):
    y0,y1=(-17.4,-13.6) if s<0 else (13.6,17.4); part(f'langet_{n}',f'{"exzf" if s<0 else "exzk"}({pts(lang(300,8.2))}, {y0}, {y1}, .8, 1)','steel'); inst('_riv',f'langet_riv_{n}',[(x,s*17.2,0) for x in LR],[(-90*s,0,0)]*len(LR))
for s,n in((1,'t'),(-1,'b')):
    o=lang(170,7.6); z0,z1=(14.6,18.2) if s>0 else (-18.2,-14.6); part(f'langet_{n}',f'extrude2d({pts(o)}, {z0}, {z1}) | bevel({"top_rim" if s>0 else "bottom_rim"},.8)','steel'); inst('_riv',f'langet_riv_{n}',[(x,0,s*18.0) for x in(520,470,420)],[(0 if s>0 else 180,0,0)]*3)
# ---- tassel : woven collar, netted heads, two tiers of wool ----
TX=520; cs=lambda x,o=0:sel(0,0,18.6+o,19.8+o,32,2.1)
band('tassel_collar',cs,TX,16,5.2,'wool_red',3,.3); band('tassel_cord_a',cs,TX+10,5,5.4,'wool_gold',2); band('tassel_cord_b',cs,TX-10,5,5.4,'wool_gold',2)
rng=np.random.default_rng(4); WO=[]
def fringe(n,N,x0,L_,r0,r1,rc,m,ph,seg=5,k=6):
    out_=[]
    for i in range(N):
        a=2*math.pi*(i+ph)/N+rng.normal(0,.05); w=rng.random(3); P=[]
        for u in np.linspace(0,1,k):
            R=r0+(r1-r0)*math.sin(u*math.pi*.5)**.8+(2.6*math.sin(w[0]*6+u*5))*u; aa=a+.15*math.sin(w[1]*6.3+u*4)*u; sag=-9*u*u; P.append((x0-L_*(.92+.13*w[2])*u,R*math.cos(aa)*(.92),R*1.02*math.sin(aa)+sag))
        out_.append(P)
    h=max(1,N//3)
    for j in range(3): part(f'{n}_{j}',U([tubev(p,np.interp(np.linspace(0,1,k),[0,.2,.8,1],[rc*.8,rc,rc,rc*.35]),seg) for p in out_[j*h:(j+1)*h if j<2 else None]]),m)
    WO.extend(out_)
fringe('wool_in',46,TX-9,108,21,32,2.2,'wool_white',.5,5); fringe('wool_mid',50,TX-9,96,23,36.5,2.2,'wool_red',.2,5); fringe('wool_out',54,TX-8,84,25,40,2.2,'wool_red',0,5); fringe('wool_top',46,TX-7,48,27,42,1.9,'wool_gold',.3,5)
part('tassel_net',U([tube([(TX-12-26*u,(26+13*u)*math.cos(a+s*u*.40),(26+13*u)*math.sin(a+s*u*.40)-1.0*u) for u in(0,.33,.66,1)],1.0,5) for s in(-1,1) for a in np.linspace(0,2*math.pi,14,endpoint=False)]),'wool_dark')
# ---- velvet grip with brass nails and tape ----
GA,GB=-330,60; vx=np.linspace(GA,GB,9)
for i in range(2): part(f'velvet_{i}',lx([(x,ps(x,1.7)) for x in vx[i*4:i*4+5]]),'velvet')
for n,x in(('a',GA),('b',GB)): band(f'grip_band_{n}',ps,x,13,4.0,'brass',1.6); band(f'grip_rib_{n}',ps,x,4,5.4,'steel',1.2)
nl=[]; nr=[]
for i in range(15):
    x=GA+24+i*(GB-GA-48)/14
    for q,(ny,nz,rx) in enumerate(((-1,0,90),(1,0,-90),(0,1,0),(0,-1,180))):
        A,B=sitp(x,PS); nl.append((x+(0 if q<2 else 12.2),ny*(A+1.8),nz*(B+1.8))); nr.append((rx,0,0))
for j in range(0,len(nl),30): inst('_nail',f'grip_nails_{j//30}',nl[j:j+30],nr[j:j+30])
TAPE=[]
for s in(-1,1):
    h=[]
    for i in range(8*12+1): x=GA+8+(GB-GA-16)*i/96; a=s*2*math.pi*i/12*.75+math.pi/8*0; A,B=sitp(x,PS); c=math.cos(a); d=math.sin(a); k=1/max(abs(c),abs(d),(abs(c)+abs(d))/1.45); lift=.6*(1 if s>0 else .0); h.append((x,(A+2.3+lift)*c*k*1.0,(B+2.3+lift)*d*k))
    TAPE.append(h)
    for q in range(2): part(f'tape_{"ab"[(s+1)//2]}{q}',f'sweep(rect2d(1.5,7,r=.5,segs=2), {pts(h[q*48:q*48+49])}, up=(1,0,0))','braid')
# ---- plain bands, guild plate, butt ----
band('band_a',ps,220,12,3.4,'steel',1.4); band('band_a1',ps,212,3,4.2,'brass',1); band('band_a2',ps,228,3,4.2,'brass',1); band('band_b',ps,-560,12,3.4,'steel',1.4); band('band_b1',ps,-568,3,4.2,'brass',1); band('band_b2',ps,-552,3,4.2,'brass',1)
part('plate',f'exzf({pts([(110,-6.4),(118,-7.4),(162,-7.4),(170,-6.4),(174,0),(170,6.4),(162,7.4),(118,7.4),(110,6.4),(106,0)])}, -17.2, -14.4, .5, 1)','brass'); part('plate_nails',U([ball(1.5,(x,-17.3,0),10,6,(1,.7,1)) for x in(111,169)]),'steel')
bs=lambda x,o=0:oc(sitp(x,[(X0-66,15.5,16.5),(X0+70,18.6,19.6)])[0]+o,sitp(x,[(X0-66,15.5,16.5),(X0+70,18.6,19.6)])[1]+o)
part('butt',lx([(X0-52,oc(6,6.4)),(X0-46,oc(12,12.8)),(X0-36,oc(17.6,18.6)),(X0-10,oc(19,20)),(X0+56,oc(18.4,19.4)),(X0+62,oc(17,18))]),'steel'); band('butt_ring_a',lambda x,o=0:oc(18.6+o,19.6+o),X0+54,8,2.6,'brass',1.4); band('butt_ring_b',lambda x,o=0:oc(18.8+o,19.8+o),X0-8,5,2.2,'brass',1.2)
part('butt_spike',lx([(X0-128,dm(.4,.4)),(X0-120,dm(3,3)),(X0-96,dm(7.4,7.4)),(X0-72,dm(10.6,10.6)),(X0-58,dm(11.6,11.6)),(X0-48,dm(11.6,11.6))]),'steel'); part('butt_collar',f'revolve([(0,{X0-60}),(11.4,{X0-60}),(13.6,{X0-58}),(13.6,{X0-54}),(11,{X0-51}),(0,{X0-51})],segs=28) | rot(0,90,0)','brass'); part('butt_rivets',U([ball(3.0,(X0+24,s*18.8,0),12,6,(1,.7,1)) for s in(-1,1)]),'brass')
if __name__=='__main__': out(os.path.dirname(os.path.abspath(__file__))+'/halberd.sculta')
