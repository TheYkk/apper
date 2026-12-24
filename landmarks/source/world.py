from ottoman import *
from istanbul import ringwin
from istanbul2 import clock,tower_floors,pal_block
from europe import lattice
def giza(b):
    """Khufu at origin, Khafre and Menkaure to the south-west. y axis = north"""
    def pyr(cx,cy,base,h,cap=False,seed=0):
        n=[int(h/1.5),int(h/4),int(h/14)][b.lod]; rng=np.random.RandomState(seed); st=h/n
        hw=lambda z:base/2*(1-z/(h*1.045))
        R=[]
        for i in range(n):
            z0,z1=i*st,(i+1)*st; w=hw(z0)+(rng.uniform(-.25,.25) if b.lod==0 else 0)
            smooth_=cap and z0>h*.78
            k=8 if b.lod==0 else 1
            def ring(w,z,j=.0):
                p=[]
                for a in range(4):
                    c=[(-1,-1),(1,-1),(1,1),(-1,1)]; (x0,y0),(x1,y1)=c[a],c[(a+1)%4]
                    for q in range(k): t=q/k; e=1-(rng.uniform(0,j)/w if j else 0); p.append((cx+w*(x0+(x1-x0)*t)*e,cy+w*(y0+(y1-y0)*t)*e,z))
                return p
            if smooth_: R+=[ring(hw(z0)+.9,z0),ring(hw(z1)+.9,z1)] if False else [ring(hw(z0)+.9,z0)]
            else: R+=[ring(w,z0,.5),ring(w,z1,.5)]
        top=R[-1][0][2]; 
        if cap:
            iz=[i for i,r in enumerate(R) if r[0][2]>h*.78]; b.strip(R[:iz[0]],'pyramid',smooth=0); b.strip(R[iz[0]:]+[ring(.6,h)],'limestone',smooth=0,cap1=True); w=hw(h*.78)+1.6; b.strip([ring(hw(h*.77),h*.77),ring(w,h*.775),ring(w-.3,h*.785),ring(hw(h*.79),h*.79)],'limestone',smooth=0)
        else: b.strip(R,'pyramid',smooth=0,cap1=True)
        b.prism(rect(cx,cy,base+8,base+8),-6,.12,'pyramid')
    pyr(0,0,230.3,138.5,seed=1); pyr(-335,-353,215.3,136.4,True,2); pyr(-565,-740,103,62,seed=3)
    for i in range(3): pyr(143,-70-i*0+ -i*55+60,47,[20,22,30][i],seed=5+i)
    for i in range(3): pyr(-620+i*52,-830,36-4*(i>0),[21,18,20][i],seed=9+i)
    # entrance on the north face of Khufu
    b.box(-7,113.2-8,14,7,112,20,'blocks'); 
    for s in(-1,1): b.beam((s*3.4,112.4,19.5),(0,112.4,23),1.6,1.8,'blocks',up=(0,1,0))
    # mastaba fields
    rng=np.random.RandomState(8)
    def mast(): b.strip([[(x,y,0) for x,y in rect(0,0,12,24)],[(x,y,4.2) for x,y in rect(0,0,10.6,22.4)]],'pyramid',cap1=True,smooth=0)
    if b.lod<2: b.inst(mast,[T(-165-i*26,-60+j*36,0,0,rng.uniform(.75,1.05)) for i in range(6) for j in range(5)]+[T(195+i*24,-40+j*34,0,0,rng.uniform(.7,1)) for i in range(4) for j in range(4)])
    # Sphinx
    with b.at(330,-435,.2):
        m='sandstone'; b.box(-48,-19,-6,38,19,.1,'pyramid')
        sec=[(-36,3.2,3.0,6.4),(-33,5.2,5.0,7.6),(-24,6.4,5.6,7.6),(-12,6.0,5.0,7.0),(0,6.2,5.3,7.0),(8,7.4,6.6,7.4),(12,8.8,7.6,6.6),(15,9.2,5.8,4.6),(17,7.4,5.4,3.9),(18.2,5,4,3)]
        b.strip([[(x,w*math.cos(t),max(0,zc+h*math.sin(t))) for t in np.linspace(0,tau,20,endpoint=False)] for x,zc,h,w in sec],m,smooth=70,cap0=True,cap1=True)
        for s in(-1,1): 
            b.strip([[(x,s*4.6+w*math.cos(t),max(0,zc+h*math.sin(t))) for t in np.linspace(0,tau,12,endpoint=False)] for x,zc,h,w in((8,2.4,3,2.4),(20,2,2.2,1.9),(31,1.9,2,1.9),(35,1.8,1.9,2.1),(37,1.3,1.3,1.6))],m,smooth=70,cap0=True,cap1=True)
            b.strip([[(x,s*6.4+w*math.cos(t),max(0,zc+h*math.sin(t))) for t in np.linspace(0,tau,12,endpoint=False)] for x,zc,h,w in((-37,2,2,1.6),(-32,4.4,4.4,2.6),(-24,4,4,2.4),(-18,1.6,1.8,1.6))],m,smooth=70,cap0=True,cap1=True)
        b.lathe([(2.6,9),(2.5,13),(2.9,15),(3.1,17),(2.8,18.8),(1.6,20),(.01,20.3)],m,20,cx=12.5,smooth=70)
        for s in(-1,1): b.strip([[(11.0-d,s*(2.4+q*2.8*(1-(z-11)/14)),z) for d,q in((0,.3),(-1.2,1),(1.6,1.2),(2.4,.2))][::s] for z in(10.6,13,16,19)],m,smooth=40,cap1=True)
        b.box(15.2,-.5,15.6,15.9,.5,16.7,m,True)
def burj_khalifa(b):
    g='glass_silver'; s='alu'
    b.prism(ngon(6,104,pi/6),-4,.3,'limestone_grey',topmat='paving_grey')
    for i in range(3):
        a=pi/2+i*tau/3; b.lathe([(16,.3),(16,9),(16.6,9.3),(16.6,10),(0,10.2)],g,40,cx=66*math.cos(a+pi/3),cy=66*math.sin(a+pi/3)); b.lathe([(19,8.6),(19.4,8.8),(19.4,9.4),(19,9.6),(0,9.7)],s,40,cx=66*math.cos(a+pi/3),cy=66*math.sin(a+pi/3))
    b.inst(lambda:None,[])
    # each wing: lobes at growing distance; 26 setbacks spiral upward
    tiers=27; tops=np.linspace(70,585,tiers); k=0; H={}
    # wing slots from the outside in: 9 per wing
    for lv in range(9):
        for w in range(3): H[(w,8-lv)]=tops[lv*3+w]
    core=600
    def lobe(poly,z0,z1,fins):
        tower_floors(b,poly,z0,z1,3.9 if b.lod==0 else 8,g,s,1.35,0)
        b.prism(offset(poly,-.2),z1,z1+1.4,s)
        if b.lod==0:
            for x,y in fins: b.box(x-.14,y-.14,z0,x+.14,y+.14,z1+3,'steel')
    for w in range(3):
        rz=pi/2+w*tau/3
        with b.at(rz=rz):
            for d in range(9):
                r=9.2+d*6.1; hw=[11.6,11.3,10.9,10.5,10.1,9.6,9.0,8.2,7.0][d]; top=H[(w,d)]
                x0=5 if d==0 else r-6.8
                n=b.seg(12,4); nose=[(r+hw*.62*math.sin(t)-1.5,-hw*math.cos(t)) for t in np.linspace(0,pi,n+1)]
                p=[(x0,-hw)]+nose+[(x0,hw)]
                P=ccw([q for i,q in enumerate(p) if i==0 or math.dist(q,p[i-1])>.05])
                z0=.3 if d==8 else H[(w,d+1)]-.5
                # full height below is hidden by outer lobes, side walls still needed
                lobe(P,0.3,top,[(r+hw*.62*math.sin(t)-1.3,-hw*1.02*math.cos(t)) for t in np.linspace(.15,pi-.15,7)])
    for z in(150,270,390,500): 
        for w in range(3):
            with b.at(rz=pi/2+w*tau/3):
                ds=[d for d in range(9) if H[(w,d)]>z+8]
                if ds: 
                    d=ds[-1]; r=9.2+d*6.1; hw=[11.6,11.3,10.9,10.5,10.1,9.6,9.0,8.2,7.0][d]; b.prism(offset(ccw([(5,-hw)]+[(r+hw*.62*math.sin(t)-1.5,-hw*math.cos(t)) for t in np.linspace(0,pi,9)][1:-1]+[(5,hw)]),.35),z,z+7,'alu_dark',bottom=True)
    zz=.3; hexa=lambda r:ngon(12,r); tower_floors(b,hexa(14),.3,600,3.9 if b.lod==0 else 10,g,s,1.35,0)
    for r,z0,z1 in((9.6,600,640),(7.4,640,676),(5.2,676,712),(3.6,712,744)): tower_floors(b,ngon(12,r),z0,z1,4,g,'steel',1.4,0); b.prism(ngon(12,r+.4),z1,z1+1,'steel')
    b.lathe([(2.3,744),(2.1,770),(1.5,771),(1.3,796),(.7,797),(.5,820),(.12,828)],'steel',16)
def burj_al_arab(b):
    # island
    isl=ngon(3,95,-pi/2+pi/3*0); P=[(-52,-58),(52,-58),(66,-40),(12,62),(-12,62),(-66,-40)]
    b.strip([[(x*1.08,y*1.08,-8) for x,y in P],[(x,y,4) for x,y in P]],'rock',smooth=0); b.prism(P,3.9,5,'concrete_white',topmat='paving'); z0=5
    # V plan: two wings meeting at mast (rear, +y), sail toward -y
    apex=(0,40); L=78; ang=math.radians(29); H=202
    N=[44,18,8][b.lod]; fl=(H-z0)/N
    f=lambda z:max(.02,(1-((z-z0)/(H+8-z0))**2.3))   # sail profile: wing length vs height
    for s in(-1,1):
        d=np.array([s*math.sin(ang),-math.cos(ang)]); nrm=np.array([s*math.cos(ang),math.sin(ang)]); 
        for i in range(N):
            z,z1=z0+i*fl,z0+(i+1)*fl; l0,l1=L*f(z)+6,L*f(z1)+6; q=lambda t,o,zz:(apex[0]+d[0]*t+nrm[0]*o,apex[1]+d[1]*t+nrm[1]*o,zz)
            W=16
            ring=lambda l,zz,e=0:[q(0,-e,zz),q(l,-e,zz),q(l+1.5,W*.5,zz),q(l,W+e,zz),q(0,W+e,zz)][::(1 if s<0 else -1)]
            m=z0+0; mid=z+fl*.34; lm=l0+(l1-l0)*.34
            b.strip([ring(l0,z,.35),ring(lm,mid,.35)],'paint_white',smooth=0,cap0=True,cap1=True); b.strip([ring(lm-.3,mid),ring(l1-.3,z1)],'glass_blue',smooth=0)
        # exoskeleton: big curved outer truss leg + diagonals
        pts=[q(L*f(z)+10,W*.5,z) for z in np.linspace(z0,H,25)]; b.tube(pts,1.35,'paint_white',8)
        for off in(-1.5,W+1.5):
            for k in range(3):
                za,zb=z0+4+k*58,z0+4+(k+1)*58; zb=min(zb,H-6)
                b.beam(q(3,off,za),q(L*f(zb)+4,off,zb),2.0,2.0,'paint_white'); b.beam(q(L*f(za)+6,off,za),q(3,off,zb),2.0,2.0,'paint_white')
    # teflon sail between wing tips, bulging outwards
    M=[14,8,4][b.lod]; K=[28,14,6][b.lod]; R=[]
    for zz in np.linspace(z0+14,H-2,K+1):
        l=L*f(zz)+6; a=(-math.sin(ang)*l,apex[1]-math.cos(ang)*l); c=(-a[0],a[1]); r=[]
        for t in np.linspace(0,1,M+1): 
            bow=math.sin(pi*t)*(6+l*.20); r.append((a[0]+(c[0]-a[0])*t,a[1]-bow+ (0.9*math.cos(t*pi*M) if 0 else 0),zz))
        R.append(r)
    b.strip(R,'fabric_white',False,60)
    if b.lod<2:
        for i in range(2,len(R)-1,4): b.tube([(x,y-.15,z) for x,y,z in R[i]],.35,'paint_grey',5)
        for j in range(2,M-1,2): b.tube([(r[j][0],r[j][1]-.15,r[j][2]) for r in R],.25,'paint_grey',5)
    # entrance block under sail
    b.prism([(-30,-38),(30,-38),(14,20),(-14,20)],z0,z0+13,'glass_dark',topmat='paint_white')
    # mast and spire
    b.lathe([(4.2,z0),(4.2,H-4),(3.4,H+2),(2.4,H+20),(1.4,H+60),(.5,H+100),(.15,321)],'paint_white',20,cx=0,cy=apex[1]+9)
    for zz in np.arange(30,H,24): b.box(-3,apex[1]+2,zz,3,apex[1]+9,zz+2,'paint_white',True)
    # helipad + skyview restaurant
    b.lathe([(0,-1.6),(11.5,-.8),(12.2,0),(12.2,.6),(0,.6)],'paint_white',40,cx=0,cy=-6,z=212-1,smooth=20) ; b.lathe([(9.2,.62),(0,.62)],'paint_green',40,cy=-6,z=211); b.lathe([(9.8,.64),(9.2,.64)],'paint_yellow',40,cy=-6,z=211)
    for x in(-6,0,6): b.beam((x*.5,30,196),(x,-8,209.6),1.0,1.4,'paint_white'); b.beam((x*.3,34,205),(x*.6,-2,210.4),.7,.9,'paint_white')
    for u in(-1.6,1.6): b.box(u-.45,-9.5,211.63,u+.45,-2.5,211.7,'white')
    b.box(-1.6,-6.45,211.63,1.6,-5.55,211.7,'white')
    b.strip([[(38*math.cos(t),apex[1]-4+6*math.sin(t),196+1.2*math.sin(t)*0) for t in np.linspace(0,tau,40,endpoint=False)] ,[(41*math.cos(t),apex[1]-4+8*math.sin(t),199) for t in np.linspace(0,tau,40,endpoint=False)],[(40*math.cos(t),apex[1]-4+7.4*math.sin(t),203) for t in np.linspace(0,tau,40,endpoint=False)]],'glass_dark',cap0=True,cap1=True)
    b.strip([[(42*math.cos(t),apex[1]-4+8.6*math.sin(t),z) for t in np.linspace(0,tau,40,endpoint=False)] for z in(199,199.7)],'paint_white',cap0=True,cap1=True); b.strip([[(41.2*math.cos(t),apex[1]-4+8.2*math.sin(t),z) for t in np.linspace(0,tau,40,endpoint=False)] for z in(202.8,204)],'paint_white',cap0=True,cap1=True)
    b.box(-6,60,-4,6,150,4.6,'concrete_white')
def taj(b):
    m='marble'; g='marble_grey'
    b.prism(rect(0,0,300,112),-4,1.2,'sandstone_red',topmat='paving'); P=rect(0,0,95.5,95.5); b.prism(P,1.2,7.0,m,topmat='marble_grey'); b.cornice(P,6.2,.5,.8,m)
    b.bayring(offset(P,.08),1.3,4.8,4.8,[(0,.3,3.2,3.9,'pointed',g)],m,th=.4,reveal=.06); b.balus(P,7,1.0,m,True,pitch=1.2,post=6); b.stairs(0,-54.8,1.2,8,16,5.8/16,.44,m)
    z=7.0; h=28.4/1; W=57; c=12; O=[(-W/2+c,-W/2),(W/2-c,-W/2),(W/2,-W/2+c),(W/2,W/2-c),(W/2-c,W/2),(-W/2+c,W/2),(-W/2,W/2-c),(-W/2,-W/2+c)]
    def iwan(w,H,ow,oh,dp=5,pj=0):
        b.wall(w,H,dp,[(w/2,.02,ow,oh,'pointed',None)],m,reveal=dp,arc=20,back=False)
        # recessed niche: back wall with door + screen
        with b.at(0,dp-.05,0): b.wall(w,H-.2,.4,[(w/2,.02,ow*.32,oh*.36,'pointed','dark'),(w/2,oh*.46,ow*.32,oh*.3,'pointed','dark')],m,arc=10)
        with b.at(w/2,0,0): # black calligraphy band + inlay
            for s in(-1,1): b.box(min(s*(ow/2+.5),s*(ow/2+1.5)),-.08,.6,max(s*(ow/2+.5),s*(ow/2+1.5)),0,oh+2.2,g); b.box(min(s*(ow/2+.8),s*(ow/2+1.2)),-.11,.9,max(s*(ow/2+.8),s*(ow/2+1.2)),0,oh+1.9,'slate')
            b.box(-ow/2-1.5,-.08,oh+1.2,ow/2+1.5,0,oh+2.2,g,True); b.box(-ow/2-1.2,-.11,oh+1.5,ow/2+1.2,0,oh+1.9,'slate',True)
            if b.lod==0:
                for s in(-1,1): b.mesh([(s*ow*.12,-.05,oh+.7),(s*ow*.48,-.05,oh+.7),(s*ow*.48,-.05,oh*.72)],[(0,1,2)] if s<0 else [(0,2,1)],'sandstone_red') if False else None
    for i in range(8):
        p,q=O[i],O[(i+1)%8]; mm,L=edge(p,q,z)
        with b.at(m=mm):
            if i%2==0: # main face: central pishtaq + stacked side arches
                pw=19; sw=(L-pw)/2
                for x in(0,L-sw):
                    for lv in(0,1): 
                        with b.at(x,0,lv*10.6): iwan(sw,10.6,sw*.62,8.0,3.2)
                    b.cornice([(x,0),(x+sw,0)],20.4,.5,.8,m,closed=False); b.balus([(x,0),(x+sw,0)],21.2,1.4,m,pitch=.7)
                with b.at(sw,-1.6,0): iwan(pw,26.5,12.2,19.6,6.6); b.cornice([(0,0),(pw,0)],25.7,.5,.8,m,closed=False); b.box(0,0,26.4,pw,1.8,27.6,m); b.box(0,.01,0,.02,1.7,26.5,m); b.box(pw-.02,.01,0,pw,1.7,26.5,m); b.box(0,1.7,21,pw,2.6,27.6,m)
                for x in(sw,L-sw): b.lathe([(.55,0),(.45,28),(.8,28.3),(.8,28.7),(.45,29),(.35,31.5),(.8,31.8),(.6,32.8),(.05,34.4)],m,8,cx=x,cy=-1.6)
                if b.lod<2: b.inst(lambda:b.lathe([(.18,0),(.35,.4),(.05,1.2)],m,6),[T(sw+1+j*(pw-2)/10,-1.4,27.6) for j in range(11)])
            else:
                for lv in(0,1):
                    with b.at(0,0,lv*10.6): iwan(L,10.6,L*.42,8.0,3.2)
                b.cornice([(0,0),(L,0)],20.4,.5,.8,m,closed=False); b.balus([(0,0),(L,0)],21.2,1.4,m,pitch=.7)
            b.lathe([(.5,0),(.42,22),(.75,22.3),(.45,22.7),(.35,25),(.7,25.3),(.05,27.4)],m,8)
    b.prism(O,z+21,z+21.2,m)
    # drum + onion dome
    R=9.8; b.lathe([(R*1.05,28),(R*1.05,29.5),(R,30),(R,40.2),(R*1.05,40.5),(R*1.05,41.4)],m,64); b.lathe([(R*1.055,39),(R*1.075,39.2),(R*1.075,40.1),(R*1.055,40.3)],g,64); b.inst(lambda:b.box(R-.02,-.9,31.4,R+.08,.9,38,g),[T(rz=tau*i/16) for i in range(16)])
    t=[(0,.98),(.08,1.06),(.2,1.115),(.32,1.10),(.45,1.0),(.58,.84),(.7,.64),(.8,.44),(.88,.27),(.95,.13),(1,.05)]
    from scipy.interpolate import PchipInterpolator as PI
    f=PI([a for a,_ in t],[a for _,a in t]); b.lathe([(R*float(f(u)),41.4+u*20.6) for u in np.linspace(0,1,28)],m,72,smooth=60)
    b.lathe([(2.9,58.6),(3.2,59),(1.8,60.6),(1.0,62)],m,24,lobe=lambda th,q:1+.08*np.cos(12*th)); b.lathe([(.5,61.8),(.9,62.6),(.3,63.4),(.75,64.4),(.2,65.4),(.45,66.2),(.08,67.4),(.04,71)],'gold',12)
    for sx in(-1,1):
        for sy in(-1,1):
            x,y=sx*14.6,sy*14.6; b.lathe([(4.9,28),(4.9,29.4),(4.6,29.6)],m,8,pi/8,pi/8+tau,cx=x,cy=y,smooth=0); zz=29.6
            for i in range(8):
                p,q=ngon(8,4.3,pi/8,x,y)[i],ngon(8,4.3,pi/8,x,y)[(i+1)%8]; mm,L=edge(p,q,zz)
                with b.at(m=mm): b.wall(L,5.6,.5,[(L/2,.02,L*.74,4.4,'pointed',None)],m,back=True,arc=8)
            b.lathe([(4.6,35.1),(5.9,34.8),(5.9,35.1),(4.4,35.9)],m,8,pi/8,pi/8+tau,cx=x,cy=y,smooth=0); b.lathe([(4.2*float(f(u)),35.8+u*7.6) for u in np.linspace(0,1,16)],m,32,cx=x,cy=y,smooth=60); b.lathe([(.2,43),(.4,43.6),(.05,45.6)],'gold',8,cx=x,cy=y)
            # minarets
            x,y=sx*44.2,sy*44.2; b.lathe([(3.4,1.2),(3.4,8.4),(2.85,8.8)],m,8,cx=x,cy=y,smooth=0); rr=2.8; za=8.8
            for q,zb in enumerate((19.8,30.6,41)):
                r1=rr-.28; b.lathe([(rr,za),(r1,zb-1.2),(r1*1.55,zb),(r1*1.55,zb+.3),(r1,zb+.3)],m,28,cx=x,cy=y); b.lathe([(r1*1.5,zb+.3),(r1*1.5,zb+1.2),(r1*1.42,zb+1.2),(r1*1.42,zb+.3)],m,28,cx=x,cy=y); rr=r1; za=zb+.3
            b.inst(lambda:b.column(3.2,.32,'turkish',m,0,8),[T(x+1.75*math.cos(tau*i/8),y+1.75*math.sin(tau*i/8),41.3) for i in range(8)]); b.lathe([(1.9,44.5),(2.7,44.4),(2.7,44.6),(1.9,45)],m,24,cx=x,cy=y); b.lathe([(1.75*float(f(u)),45+u*3.4) for u in np.linspace(0,1,14)],m,24,cx=x,cy=y,smooth=60); b.lathe([(.12,48.2),(.25,48.6),(.03,49.8)],'gold',8,cx=x,cy=y)
    # flanking mosque and guest house
    for s in(-1,1):
        with b.at(s*118,0,1.2,-s*pi/2):
            r='sandstone_red'; P=rect(0,0,56,23); 
            with b.at(m=edge(P[0],P[1])[0]): b.wall(56,13,4,[(28,.02,9,10.6,'pointed',None),(11,.02,6.4,8.2,'pointed',None),(45,.02,6.4,8.2,'pointed',None)],r,reveal=4); b.box(18.5,-1,0,20.5,.2,17,r); b.box(35.5,-1,0,37.5,.2,17,r); b.box(20.5,-1,12.6,35.5,.2,17,r,True); b.box(0,3.9,0,56,4.2,12.8,'sandstone')
            for i in(1,2,3): b.bays(P[i],P[(i+1)%4],0,13,5 if i==2 else 2,[(0,1,3,6,'pointed',r)],r)
            b.prism(P,12.9,13,r); b.cornice(P,12.4,.5,.7,m)
            for x,rr in((-17.5,5.2),(0,6.4),(17.5,5.2)): b.lathe([(rr,13),(rr,16.4),(rr*1.05,16.8)],r,24,cx=x); b.lathe([(rr*float(f(u)),16.8+u*rr*1.75) for u in np.linspace(0,1,16)],m,32,cx=x,smooth=60); b.lathe([(.2,16.8+rr*1.72),(.3,17.4+rr*1.72),(.04,19+rr*1.72)],'gold',8,cx=x)
            for sx in(-1,1):
                for sy in(-1,1): b.lathe([(1.5,0),(1.5,14.4),(2,14.7),(1.2,15)],r,8,cx=sx*28,cy=sy*11.5,smooth=0); b.inst(lambda:b.box(-.15,-.15,0,.15,.15,2.4,r),[T(sx*28+1.2*math.cos(a),sy*11.5+1.2*math.sin(a),15) for a in np.linspace(0,tau,8,endpoint=False)]); b.lathe([(1.7,17.4),(1.5,17.8),(1.6,18.4),(.9,19.6),(.05,20.6)],m,16,cx=sx*28,cy=sy*11.5)
def petronas(b):
    s='alu'; g='glass_silver'; b.prism(rect(0,0,190,110),-4,.3,'limestone_grey',topmat='paving_grey')
    def star(r,k=None): # 8-point star with circular infill
        n=8; o=[]; 
        for i in range(n):
            a=tau*i/n; o.append((r*math.cos(a),r*math.sin(a))); h=a+tau/n/2; ci=r*.80; rr=r*.115
            o+=[(ci*math.cos(h)+rr*math.cos(h+t),ci*math.sin(h)+rr*math.sin(h+t)) for t in(-1.35,-.6,0,.6,1.35)]
        return o
    def tw(x):
        with b.at(x,0,0):
            for r,z0,z1 in((23.2,.3,250),(21.4,250,292),(18.8,292,326),(15.6,326,352),(12.4,352,372)):
                P=star(r); n=round((z1-z0)/(4.0 if b.lod==0 else 8)); fh=(z1-z0)/n
                b.prism(P,z0,z1,g,topmat=s,smooth=20)
                if b.lod<2: b.inst(lambda:(b.strip([[(u,v,q) for u,v in offset(P,o)] for o,q in((0,0),(.75,.25),(.8,.5),(.12,.55),(.12,2.3),(0,2.35))],s,smooth=0)),[T(0,0,z0+i*fh) for i in range(n)])
            b.inst(lambda:b.box(-.5,-.5,.3,.5,.5,250,s),[T(23.1*math.cos(tau*i/8),23.1*math.sin(tau*i/8),0,tau*i/8+pi/4) for i in range(8)])
            for i in range(9): r=12.2-i*1.18; b.lathe([(r,372+i*3.1),(r*.95,374.4+i*3.1),(r*1.03,374.5+i*3.1),(r*1.03,375.1+i*3.1)],g if i%2==0 else s,32)
            b.lathe([(2.4,399),(2.0,404)],s,16); 
            for i in range(14): b.lathe([(1.7-i*.09,404+i*2.4),(1.9-i*.1,404.4+i*2.4),(1.9-i*.1,405.6+i*2.4),(1.5-i*.09,406.4+i*2.4)],s,14)
            b.lathe([(.45,437),(.35,443),(1.5,443.8),(1.7,445),(1.4,446.2),(.3,447),(.08,451.9)],s,16)
            # bustle annex
            y=-26 if x>0 else -26; b.lathe([(11.6,.3),(11.6,178)],g,40,cy=y,cx=(12 if x<0 else -12)*-1*0+ (10 if x>0 else -10)); 
            if b.lod<2: b.inst(lambda:b.lathe([(11.6,0),(12.2,.2),(12.2,.6),(11.7,.7),(11.7,2.3),(11.6,2.35)],s,40,cy=y,cx=10 if x>0 else -10,smooth=0),[T(0,0,.3+i*4) for i in range(44)])
            b.lathe([(12,178),(12,180),(0,180.4)],s,40,cy=y,cx=10 if x>0 else -10)
    tw(-29); tw(29)
    for z in(170,174.2): b.box(-8,-2.6,z,8,2.6,z+.7,s,True); b.box(-8,-2.3,z+.7,8,2.3,z+3.6,g)
    b.box(-8,-2.8,178,8,2.8,178.8,s,True); 
    for d in(-1,1): 
        for sx in(-1,1): b.tube([(0,d*1.6,169.6),(sx*9.6,d*1.6,122)],.62,s,10)
    P=[(-88,-48),(88,-48),(88,-30),(-88,-30)]; tower_floors(b,[(-84,20),(84,20),(84,48),(-84,48)],.3,24,5.5,'glass_dark','limestone',1.6,3); 
def taipei(b):
    g='glass_teal'; s='alu'
    b.prism(rect(20,0,150,120),-4,.3,'limestone_grey',topmat='paving_grey')
    b.prism(rect(58,0,58,100),.3,26,'glass_teal',topmat='concrete'); b.strip([[(58-24*math.cos(a),y,26+7*math.sin(a)) for a in np.linspace(0,pi,25)] for y in(38,-38)],'alu',False,40); [b.mesh([(58,y,26)]+[(58-24*math.cos(a),y,26+7*math.sin(a)) for a in np.linspace(0,pi,25)],[((0,j+1,j+2) if y>0 else (0,j+2,j+1)) for j in range(24)],'glass_teal') for y in(38,-38)]; [b.prism(offset(rect(58,0,58,100),.6),z,z+.9,'alu',bottom=True) for z in(6,12,18,25.4)]
    f=lambda w,z,k=.12:[(x,y,z) for x,y in notch(w,k)]
    def notch(w,k): h=w/2; q=w*k; return [(-h+q,-h),(h-q,-h),(h-q,-h+q*.6),(h-q*.6,-h+q),(h,-h+q),(h,h-q),(h-q*.6,h-q),(h-q,h-q*.6),(h-q,h),(-h+q,h),(-h+q,h-q*.6),(-h+q*.6,h-q),(-h,h-q),(-h,-h+q),(-h+q*.6,-h+q),(-h+q,-h+q*.6)]
    def flo(w0,w1,z0,z1,fh=4.2):
        b.strip([f(w0,z0),f(w1,z1)],g,smooth=0,cap1=True); n=round((z1-z0)/fh)
        if b.lod<2:
            for i in range(n): t=i/n; w=w0+(w1-w0)*t; z=z0+(z1-z0)*t; b.strip([f(w,z),f(w+.35,z+.05),f(w+.35,z+.9),f(w,z+.95)],s,smooth=0)
        if b.lod==0:
            for r in range(4):
                with b.at(rz=r*pi/2):
                    for j in np.linspace(-.36,.36,13): b.beam((j*w0,-w0/2-.12,z0),(j*w1,-w1/2-.12,z1),.16,.28,s)
    flo(62,49,.3,112); z=112
    for i in range(8):
        flo(43,50.5,z,z+33.6); b.strip([f(50.5,z+33.6),f(52.4,z+33.7),f(52.6,z+34.6),f(51,z+34.7)],s,smooth=0,cap1=True)
        for r in range(4): # ruyi ornaments at mid faces and dragon scrolls at corners
            with b.at(rz=r*pi/2):
                with b.at(0,-25.4,z+31,rx=pi/2): b.lathe([(2.6,0),(2.6,.5),(1.8,.8),(1.8,.5),(0,.5)],'gold',20)
                for sx in(-1,1): b.box(sx*5-2.4,-26,z+30.2,sx*5+2.4,-25.2,z+31.6,s,True)
                with b.at(25.2*.82,-25.2*.82,z+31.2,pi/4): b.tube([(0,0,-3),(0,-1.6,-1.5),(0,-2.2,.8),(0,-1,2.2),(0,-.2,1.2)],.55,s,6)
        z+=33.8
    # coin emblems on 26th floor
    for r in range(4):
        with b.at(rz=r*pi/2):
            with b.at(0,-25.6,107,rx=pi/2): b.lathe([(5,0),(5,.9),(3.4,1.1),(3.4,.6),(0,.6)],'gold',28)
    flo(28,30,z,z+18); z+=18.0; b.strip([f(31,z),f(31,z+1)],s,cap0=True,cap1=True,smooth=0); flo(20,17,z+1,z+26); z+=26
    for i in range(6): w=14-i*1.8; b.lathe([(w*.5,z),(w*.62,z+2.4),(w*.62,z+2.9),(w*.44,z+3)],s,16); z+=3
    b.lathe([(1.7,z),(1.2,z+18),(.8,z+24),(.15,508)],s,14)
def marina_bay(b):
    g='glass_blue'; w='paint_white'; b.prism(rect(0,-8,360,110),-5,.4,'limestone_grey',topmat='paving_grey')
    H=191; N=[55,18,6][b.lod]
    for k,x in enumerate((-112,0,112)):
        L=62-k*2; sp=[24,20,16][k]
        for i in range(N):
            z0,z1=.4+(H-.4)*i/N,.4+(H-.4)*(i+1)/N
            def y(z): t=max(0,1-z/ (H*.42)); return -10-sp*t**1.7
            for leg in(0,1):
                f=(lambda z:(y(z)-8,y(z)+3.5)) if leg==0 else (lambda z:(1.5-0*z,13.5+1.5*math.sin(z/H*pi)))
                r=lambda z,e=0:[(x-L/2-e,f(z)[0]-e,z),(x+L/2+e,f(z)[0]-e,z),(x+L/2+e,f(z)[1]+e,z),(x-L/2-e,f(z)[1]+e,z)]
                zm=z0+(z1-z0)*.3; b.strip([r(z0,.25),r(zm,.25)],w,smooth=0,cap0=True,cap1=True); b.strip([r(zm),r(z1)],g,smooth=0)
            if z0>H*.42: b.box(x-L/2+1.5,-7,z0,x+L/2-1.5,2,z1+.01,'glass_dark')
        if b.lod==0:
            for j in np.arange(-L/2,L/2+.1,L/14): 
                pts=[(x+j,y(z)-8.35,z) for z in np.linspace(.4,H,18)]; [b.beam(p,q,.18,.4,w) for p,q in zip(pts[:-1],pts[1:])]; b.box(x+j-.1,13.6,.4,x+j+.1,15.2,H,w)
        b.box(x-L/2-.6,-19,H,x+L/2+.6,15.5,H+3,w,True)
    # SkyPark: 340 m curved boat hull
    U=np.linspace(-1,1,[61,31,13][b.lod]); hull=[]
    for u in U:
        X=u*170+30; c=-2-10*(1-u*u)+6; hw=max(1.2,19*math.sqrt(max(0,1-abs(u)**3.2))); d=6.5*math.sqrt(max(.03,1-abs(u)**3))
        hull.append([(X,c+hw*math.cos(t),H+9.0+ (d*math.sin(t) if t<=0 else 0)) for t in np.linspace(-pi,0,13)]+[(X,c+hw*.98,H+10.4),(X,c-hw*.98,H+10.4)])
    R=[r[::1] for r in hull]; b.strip(R,w,smooth=40,cap0=True,cap1=True); zt=H+10.45
    for i in range(len(U)-1):
        if abs(U[i])>.93 or abs(U[i+1])>.93: continue
        a,c=hull[i],hull[i+1]; b.mesh([(*a[-1][:2],zt),(*c[-1][:2],zt),(*c[-2][:2],zt),(*a[-2][:2],zt)],[(0,1,2),(0,2,3)],'wood')
        if i%2==0 and b.lod==0: 
            for q in(-1,-2): b.beam((a[q][0],a[q][1],zt),(a[q][0],a[q][1],zt+1.3),.1,.1,'steel')
    p=[(x,-8-10*(1-((x-30)/170)**2)+3-1.5,zt) for x in np.linspace(-85,70,24)]; 
    for a,c in zip(p[:-1],p[1:]): b.mesh([(a[0],a[1]-5,zt+.1),(c[0],c[1]-5,zt+.1),(c[0],c[1]+5,zt+.1),(a[0],a[1]+5,zt+.1)],[(0,1,2),(0,2,3)],'water')
    for x in(-112,0,112): b.prism(ngon(24,9,0,x,2,.7),zt,zt+6,g,topmat=w); b.prism(ngon(24,10.5,0,x,2,.7),zt+6,zt+6.7,w,bottom=True)
    rng=np.random.RandomState(4)
    if b.lod==0: b.inst(lambda:(b.lathe([(.16,0),(.12,3.6)],'wood',5),[b.strip([[(math.cos(a)*r-math.sin(a)*.25*r2,math.sin(a)*r+math.cos(a)*.25*r2,3.6+h) for r2 in(-1,1)] for r,h in((0,.1),(1,.55),(2,.1),(2.5,-.8))],'paint_green',False,60) for a in np.linspace(0,tau,7,endpoint=False)],[b.strip([[(math.cos(a)*r+math.sin(a)*.25*r2,math.sin(a)*r-math.cos(a)*.25*r2,3.59+h) for r2 in(-1,1)] for r,h in((0,.1),(1,.55),(2,.1),(2.5,-.8))],'paint_green',False,60) for a in np.linspace(0,tau,7,endpoint=False)]),[T(x,7-10*(1-((x-30)/170)**2)+3+rng.uniform(-3,2),zt,rng.uniform(0,6),rng.uniform(.8,1.3)) for x in np.linspace(-130,130,44)])
def opera(b):
    c='concrete'; t='sail_tile'; pd='granite_brown'
    P=[(-60,-92),(60,-92),(60,30),(48,78),(20,96),(-22,96),(-50,76),(-60,30)]; b.prism(P,-5,5,pd,topmat='paving'); Q=offset(P,-7); b.prism(Q,5,10.5,pd,topmat='paving'); b.stairs(0,-104,.2,90,28,10.3/28,.9,'paving')
    b.bays(P[1],P[2],5,5.4,22,[(0,1,3.6,2.6,'rect','glass_dark')],pd) if False else None
    R=75.2
    def shell(x,y,z,rz,h,half,length,tilt=0,rib=True):
        """pair of spherical triangles meeting at a ridge. mouth faces local -y; ridge rises from the back point to the mouth apex"""
        with b.at(x,y,z,rz):
            n=[16,9,5][b.lod]; m_=[14,8,4][b.lod]
            # ridge curve: arc from (0,length,0) up to (0,-ov,h)
            ov=length*.28; A=np.array([0,length,0.]); C=np.array([0,-ov,h])
            def arcpt(P0,P1,r,side,u):
                P0,P1=np.array(P0,float),np.array(P1,float); M=(P0+P1)/2; d=P1-P0; L=np.linalg.norm(d); nn=np.array(side,float); nn-=d*(nn@d)/L**2; nn/=np.linalg.norm(nn); a=math.asin(min(.999,L/2/r)); cc=M-nn*r*math.cos(a); th=-a+2*a*u; return cc+r*(math.cos(th)*nn+math.sin(th)*d/L)
            for s in(-1,1):
                foot=np.array([s*half,0+length*.02,0.]); rings=[]
                for i in range(n+1):
                    u=(i/n); ridge=arcpt(A,C,R*.62*h/40+length*.42,(0,.35,1),u) if False else arcpt(A,C,max(length*.85,h*.85),(0,-.2,1) if False else (0,.6,1),u)
                    # every rib fans out from the foot
                    row=[arcpt(foot,ridge,R*.75*max(h,25)/55+8,(s*1,.35,.35),v) for v in np.linspace(0,1,m_+1)]; rings.append(row)
                G=np.array(rings) # [ridge param][along rib]
                for w_,mat,o in((1,t,0),(0,c,-.9)):
                    H=G.copy()
                    if o: ctr=np.array([0,length*.3,0]); d=ctr-H; d/=np.linalg.norm(d,axis=2,keepdims=True); H=H+d*1.0
                    K=H if (s>0)==bool(w_) else H[::-1]
                    b.strip(K,mat,False,60,flat_uv=True)
                # thick rim at the mouth
                e=G[-1]; ctr=np.array([0,length*.3,0]); f=ctr-e; f/=np.linalg.norm(f,axis=1,keepdims=True); ee=e+f; r2=[e,ee] if s<0 else [ee,e]; b.strip(r2,c,False,40,flat_uv=True)
                if rib and b.lod==0:
                    for i in range(0,n+1,2): b.tube(G[i]+(G[i]-ctr)*.002,.16,'concrete_white',4,caps=False)
                # glass wall closing the mouth
                gl=[]; k=8
                for v in np.linspace(0,1,k+1): q=e[int(round(v*m_))]; gl.append([(q[0]*.97,q[1]+length*.14+ (1-v)*-length*.1,q[2]*.96),(0,q[1]+length*.14-(1-v)*length*.16,q[2]*.96)])
                g=np.array(gl); b.strip(g if s<0 else g[:,::-1],'glass_bronze',False,30,flat_uv=True)
                if b.lod==0:
                    for v in range(1,k): b.beam(gl[v][0],gl[v][1],.25,.4,'bronze')
            # low side shells closing the back
    def hall(x,rz,sc):
        with b.at(x,0,10.4,rz,sc):
            # tallest shells face north (+y); the entry foyer shell faces south
            shell(0,42,0,pi,30,17,34); shell(0,22,0,pi,46,23,42); shell(0,-6,0,pi,56.5,25,44) if False else None
            shell(0,16,0,pi,55,25.5,46); shell(0,-34,0,0,33,20,34)
            b.prism(offset([(-19,-40),(19,-40),(21,10),(14,60),(-14,60),(-21,10)],0),-5,5.5,pd,topmat='paving')
    hall(27,-.07,1.0); hall(-29,.10,.84)
    with b.at(-44,-66,10.4,.05,.42): shell(0,0,0,pi,30,17,30); shell(0,-8,0,0,26,16,28)
def empire(b):
    m='limestone'; g='glass_dark'
    b.prism(rect(0,0,145,72),-4,.2,'paving_grey')
    def blk(sx,sy,z0,z1,p=2.9,cx=0,cy=0,top=True):
        P=rect(cx,cy,sx,sy); b.prism(offset(P,-.45),z0,z1,g,topmat='concrete'); H=z1-z0; fh=3.75; n=max(1,round(H/fh))
        for i in range(4):
            mm,L=edge(P[i],P[(i+1)%4],z0); k=max(2,round(L/p))
            if b.lod==2: 
                with b.at(m=mm): b.inst(lambda:b.box(-1.5,-.0,0,1.5,.5,H,m),[T((j+.5)*L/max(2,k//3)) for j in range(max(2,k//3))])
                continue
            with b.at(m=mm):
                b.inst(lambda:b.box(-.72,0,0,.72,.6,H+.6,m),[T(j*L/k) for j in range(1,k)]); b.box(-.01,-.01,0,1.1,1.1,H+.9,m); b.box(L-1.1,0,0,L+.01,1.1,H+.9,m)
                b.inst(lambda:b.box(.9,.2,0,L-.9,.5,1.25,'alu_dark',True),[T(0,0,j*H/n) for j in range(n)]); 
                if b.lod==0: b.inst(lambda:b.box(-.09,.05,0,.09,.45,H,'alu'),[T((j+.5)*L/k) for j in range(k)])
                b.box(0,-.05,H-1.6,L,.6,H+.9,m,True)
        b.prism(P,z1-.1,z1+.02,'concrete')
    blk(129,57,.2,23); blk(112,48,23,78); blk(92,48,78,98); blk(78,46,98,113); blk(57,41,113,295); blk(66,30,113,270); blk(50,35,295,308); blk(44,31,308,320)
    b.cornice(rect(0,0,44,31),319.5,.4,1,m)
    # mooring mast
    b.prism(rect(0,0,18,18),320,331,m); b.prism(rect(0,0,13,13),331,336,m)
    b.lathe([(4.9,336),(4.7,366),(5.2,366.3),(5.2,368),(4.6,368.3),(4.6,372),(5,372.3),(3.6,376),(2.2,380),(1.2,381)],'glass_dark',24)
    for r in range(4):
        with b.at(rz=r*pi/2+pi/4): b.mesh([(4.2,-.8,331),(8.8,-.8,331),(5.4,-.8,366),(4.2,-.8,366),(4.2,.8,331),(8.8,.8,331),(5.4,.8,366),(4.2,.8,366)],[(0,1,2),(0,2,3),(4,6,5),(4,7,6),(1,5,6),(1,6,2),(2,6,7),(2,7,3)],'alu')
    if b.lod<2: 
        for z in np.arange(338,366,3.1): b.lathe([(4.9,z),(5.1,z+.1),(5.1,z+.7),(4.9,z+.8)],'alu',24)
    b.lathe([(1.3,381),(1.2,396),(.8,397),(.7,415),(.45,416),(.3,435),(.08,443.2)],'paint_grey',12)
    for z in np.arange(383,430,4): b.inst(lambda:b.box(.4,-.15,z,1.9-(z-383)*.02,.15,z+1.8,'paint_white',True),[T(rz=i*pi/2) for i in range(4)])
    with b.at(0,-28.6,.2): b.box(-6,-.6,0,6,.4,20,m); b.box(-3.6,-.8,.1,3.6,-.5,14,g); [b.box(x-.2,-.95,.1,x+.2,-.5,18,'alu') for x in(-3.6,-1.2,1.2,3.6)]
def capitol(b):
    m='marble'; g='marble_grey'; b.prism(rect(0,0,260,140),-4,.3,'limestone_grey',topmat='paving')
    F=[(5.4,1.6,2.6,'round'),(7.4,1.6,4.0,'rect'),(6,1.5,2.8,'rect')]
    def blk(x0,x1,y0,y1,fl=F,**k): return pal_block(b,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],.3,4.6,fl,m,m,roof='concrete_white',bp=1.0,**k)
    H=blk(-28,28,-26,34); 
    for s in(-1,1):
        a,c=sorted((s*28,s*54)); blk(a,c,-18,22); a,c=sorted((s*54,s*66)); blk(a,c,-10,14); a,c=sorted((s*66,s*110)); blk(a,c,-36,36)
        b.lathe([(8,H),(8,H+3.5),(8.4,H+3.8),(8.4,H+4.6)],m,32,cx=s*41,cy=2); b.dome(s*41,2,H+4.6,8,4.5,'concrete_white',40,24); b.lathe([(1.2,H+9),(1.2,H+11),(1.5,H+11.2),(.2,H+12.4)],m,12,cx=s*41,cy=2)
    def portico(x,y,w,n,d=6,rz=0):
        with b.at(x,y,.3,rz):
            b.box(-w/2,-d,0,w/2,1,5.4,m); b.stairs(0,-d-16*.36*1.0-4,0,w*.8,26,5.4/26,.38,g)
            for row in(0,1): b.inst(lambda:b.column(11.6,1.15,'corinthian',m,0,18),[T(q,-d+1+row*2.6,5.4) for q in np.linspace(-w/2+1.2,w/2-1.2,n)])
            b.box(-w/2,-d,17,w/2,1,19.4,m,True); P=[(-w/2,-d),(w/2,-d),(w/2,1),(-w/2,1)]; b.cornice(P,18.7,.8,1.1,m,dent=.6); b.gable(-w/2,-d,w/2,2.5,19.8,4.4,m,m,.8,.5)
            rng=np.random.RandomState(3)
            if b.lod==0: b.inst(lambda:b.lathe([(.4,0),(.45,.8),(.3,1.5),(.12,1.8),(.2,2.1),(.02,2.4)],m,8),[T(q,-d-.2,19.9,0,(1.2,.6,max(.35,1.45*(1-abs(q)/(w*.42))))) for q in np.linspace(-w*.36,w*.36,13)])
    portico(0,-26,48,12); portico(-88,-36,42,10); portico(88,-36,42,10)
    # great dome
    z=H; O=rect(0,4,42,42); b.prism(O,z,z+4,m); b.cornice(O,z+3.2,.6,.8,m); cy=4
    with b.at(0,cy,0):
        b.lathe([(20.6,z+4),(20.6,z+8.6),(21.4,z+9),(21.4,z+9.8),(16.8,z+10)],m,72); za=z+10
        b.inst(lambda:b.column(8.6,.95,'corinthian',m,0,16),[T(19.0*math.cos(tau*(i+.5)/36),19.0*math.sin(tau*(i+.5)/36),za) for i in range(36)])
        P=ngon(36,16.2); b.bayring(P,za,9.4,99,[(0,.8,1.4,6.2,'round')],m,th=.5,frame=g if b.lod==0 else None,mull=(2,4)); b.lathe([(16.2,za+8.5),(19.9,za+8.6),(20,za+9.8),(20.8,za+10.2),(20.8,za+10.8),(16.4,za+11)],m,72,smooth=20)
        C=ngon(72,20.0); b.balus(C,za+10.8,1.3,m,True,pitch=.6,post=2); zb=za+11
        P=ngon(36,15.6); b.bayring(P,zb,7.2,99,[(0,1.2,1.3,4.6,'round')],m,th=.5,frame=g if b.lod==0 else None,mull=(2,3)); b.inst(lambda:b.box(15.5,-.4,zb,16.3,.4,zb+6.6,m),[T(rz=tau*i/36) for i in range(36)]); b.lathe([(15.7,zb+6.4),(17,zb+6.8),(17,zb+7.6),(15.4,zb+8)],m,72,smooth=20); zc=zb+8
        P=ngon(36,14.9); b.prism(P,zc,zc+2.6,m); R=14.7
        pr=[(R*math.cos(t)*.985+.22,zc+2.6+R*1.12*math.sin(t)) for t in np.linspace(0,1.29,16)]; b.lathe(pr,m,72,smooth=50)
        b.inst(lambda:b.tube([(r+.1,0,q) for r,q in pr],.34,m,6),[T(rz=tau*i/36) for i in range(36)])
        if b.lod==0:
            for j,(k,sz) in enumerate(((2,1.0),(5,.85),(8,.65))):
                r,q=pr[k]; b.inst(lambda:(b.lathe([(sz*.62,-.1),(sz*.62,.22),(sz*.42,.22),(sz*.42,.1),(0,.1)],m,10,smooth=0),b.lathe([(sz*.42,.12),(0,.12)],'glass_dark',10)),[T(rz=tau*(i+.5)/36)@T(r*math.cos(pi/36),0,q)@T(ry=pi/2-(k/15*1.29)) for i in range(36)])
        r,q=pr[-1]; b.lathe([(5,q-.4),(5.4,q),(5.4,q+.7),(3,q+.8)],m,32); b.balus(ngon(16,5.1),q+.7,.9,m,True,pitch=.6,post=3); b.inst(lambda:b.column(6.4,.5,'corinthian',m,0,12),[T(3.0*math.cos(tau*i/12),3.0*math.sin(tau*i/12),q+.8) for i in range(12)]); b.cyl(0,0,q+.8,q+7,2.2,'glass_dark',12)
        b.lathe([(3,q+7.2),(3.6,q+7.4),(3.6,q+8),(2.6,q+8.3),(2.2,q+9.8),(1.2,q+11),(1.1,q+12.4),(1.4,q+12.8)],m,24); zz=q+12.8; k=6.0/6
        b.lathe([(.95,0),(1.0,.4),(.75,1.4),(.85,2.6),(1.0,3.6),(.9,4.3),(.3,4.75),(.42,5.1),(.42,5.5),(.62,5.75),(.35,6.1),(.1,6.5)],'bronze',14,z=zz,smooth=70)
def space_needle(b):
    w='paint_white'; b.prism(ngon(48,32),-3,.3,'limestone_grey',topmat='paving_grey')
    b.lathe([(18,.3),(18,6),(20,6.4),(20,7),(0,7.2)],'glass_dark',48); b.lathe([(21,6.2),(21.4,6.5),(21.4,7.2),(18,7.5)],w,48)
    pr=lambda z:np.interp(z,[0,20,60,100,114,130,148],[17.5,13.2,7.2,4.6,4.3,5.6,11.5])
    for i in range(3):
        with b.at(rz=pi/2+i*tau/3):
            for s in(-1,1):
                Z=np.linspace(0,150,26 if b.lod==0 else 12); P=[(float(pr(z)),s*float(np.interp(z,[0,110,150],[2.4,1.1,3.4])),z) for z in Z]; 
                for p,q in zip(P[:-1],P[1:]): b.beam(p,q,.75,1.5,w,up=(1,0,0))
            for z in np.linspace(8,140,18): y=float(np.interp(z,[0,110,150],[2.4,1.1,3.4])); b.beam((float(pr(z)),-y,z),(float(pr(z)),y,z),.5,.5,w)
    b.cyl(0,0,0,150,2.6,'concrete_white',6); 
    for z in(30,60,90,118): b.lathe([(2.4,z),(float(pr(z))+.4,z),(float(pr(z))+.4,z+.6),(2.4,z+.6)],w,6,pi/2,pi/2+tau,smooth=0)
    b.lathe([(6,30.6),(8.6,31),(8.6,34.2),(6,34.4)],'glass_dark',24)
    # saucer
    b.lathe([(3,146),(11.5,149.5),(17.5,151.6),(20.6,152.6),(21,153.2),(20.8,153.8),(17,154.2)],w,72,smooth=40)
    b.lathe([(17,154.1),(17.8,157.2)],'glass_dark',72); b.inst(lambda:b.beam((17.1,0,154),(17.9,0,157.3),.2,.3,w),[T(rz=tau*i/48) for i in range(48)])
    b.lathe([(17.4,157.2),(20.9,157.6),(21.1,158.1),(20.8,158.5),(12,158.9)],w,72,smooth=30); b.inst(lambda:b.beam((20.7,0,153.4),(20.9,0,157.8),.14,.3,w),[T(rz=tau*i/24) for i in range(24)])
    b.lathe([(20.5,158.5),(21.4,160.9)],'glass_blue',72); b.lathe([(11.2,158.8),(11.2,162)],'glass_dark',48)
    b.lathe([(12.6,161.9),(12.8,162.3),(9.5,163.8),(5.2,166),(3.4,168.6),(3.2,170.5)],'paint_yellow' if False else w,48,smooth=40); b.inst(lambda:b.tube([(12.7,0,162.4),(9.5,0,163.95),(5.2,0,166.15),(3.4,0,168.8)],.18,w,4),[T(rz=tau*i/24) for i in range(24)])
    b.lathe([(2.4,170.5),(2.2,173),(1.0,174),(.8,180),(.4,181),(.1,184.4)],w,12)
def cn_tower(b):
    c='concrete'; b.prism(ngon(48,48),-3,.3,'limestone_grey',topmat='paving_grey')
    Z=[0,20,60,120,200,280,330,340]; W=[31,24,17,12,8.6,6.6,6.2,6.2]; T_=[3.6,3.4,3.1,2.8,2.5,2.4,2.4,2.4]
    def ring(z):
        w=np.interp(z,Z,W); t=np.interp(z,Z,T_); r=max(5.6,t*1.95); o=[]
        for i in range(3):
            a=pi/2+i*tau/3; ca,sa=math.cos(a),math.sin(a); 
            for l,s in((r,-t*1.5),(w,-t),(w,t),(r,t*1.5)): o.append((ca*l-sa*s,sa*l+ca*s,z))
        return o
    b.strip([ring(z) for z in np.linspace(0,335,24)],c,smooth=0)
    for i in range(3): 
        with b.at(rz=-pi/6+i*tau/3+pi/3*0): b.box(4.4,-1.6,8,5.9,1.6,334,'glass_dark')
    # main pod
    b.lathe([(6.5,328),(9,331),(15.5,333.5),(20.5,335.5),(22,338),(21.6,341),(19.4,342.2)],'paint_white',72,smooth=50)
    b.lathe([(19.2,342),(19.6,345.4)],'glass_dark',72); b.lathe([(19.4,345.4),(20.4,345.6),(20.4,346.4),(19.2,346.6)],'alu',72); b.lathe([(18.8,346.6),(19.0,350)],'glass_dark',72); b.lathe([(19,350),(19.8,350.2),(19.8,351),(17,351.3)],'alu',72); b.lathe([(16,351.3),(16.2,355.2)],'glass_dark',72); b.lathe([(16.2,355.2),(16.8,355.5),(16.6,356.5),(8,358.5),(7,363),(5,363.2)],'alu',72,smooth=30)
    if b.lod<2:
        for r,z0,z1 in((19.35,342,345.4),(18.95,346.6,350),(16.15,351.3,355.2)): b.inst(lambda:b.box(r-.15,-.09,z0,r+.22,.09,z1,'alu'),[T(rz=tau*i/72) for i in range(72)])
    b.lathe([(4.6,360),(3.8,444)],c,6,smooth=0); b.lathe([(4,441),(6.6,444),(7,445.4),(7,449),(6.2,451),(3.2,453)],'alu',40,smooth=30); b.lathe([(7.03,445.8),(7.06,448.4)],'glass_dark',40)
    zz=453
    for r,h,q in((2.4,18,0),(2.0,16,1),(1.7,16,0),(1.3,14,1),(1.0,13,0),(.7,11,1),(.35,8,0),(.12,4.33,1)): b.lathe([(r,zz),(r,zz+h),(0,zz+h)],'paint_white' if q==0 else 'paint_red',12); zz+=h
    P=ngon(24,30); b.lathe([(26,.3),(26,8),(27,8.4),(27,9),(0,9.3)],'glass_dark',48)
def tokyo_tower(b):
    r,w='paint_red','paint_white'; q=[1,.6,.35][b.lod]
    hw=lambda z:float(np.interp(z,[0,30,60,100,145,200,250],[42,29,20.5,13.4,8.4,4.6,2.4])); lg=lambda z:float(np.interp(z,[0,40,90,145],[4.6,3.4,2.4,1.9]))
    col=lambda z:r if z<118 or 128<z<150 and False else (r if int((z-118)//22)%2 else w)
    Z=np.linspace(0,145,int(15*q)+1)
    for sx in(-1,1):
        for sy in(-1,1): b.prism(rect(sx*40,sy*40,14,14),-3,1.5,'concrete')
    for z0,z1 in zip(Z[:-1],Z[1:]):
        for sx in(-1,1):
            for sy in(-1,1): 
                c0,c1=hw(z0)-lg(z0),hw(z1)-lg(z1); lattice(b,(sx*c0,sy*c0,z0+.5),(sx*c1,sy*c1,z1+.5),lg(z0),lg(z1),2 if b.lod==0 else 1,.75,.36,col(z0))
        if z0>36:
            for f in range(4):
                with b.at(rz=f*pi/2):
                    y0,y1=-hw(z0),-hw(z1); a,c=hw(z0),hw(z1); b.beam((-a,y0,z0),(a,y0,z0),.6,.6,col(z0)); b.beam((-a,y0,z0),(c,y1,z1),.45,.45,col(z0)); b.beam((a,y0,z0),(-c,y1,z1),.45,.45,col(z0))
    for f in range(4): # arch between legs
        with b.at(rz=f*pi/2): 
            P=[(30*math.cos(t),-hw(8+26*math.sin(t))-.1,8+26*math.sin(t)) for t in np.linspace(.05,pi-.05,17)]; [b.beam(p,s,.9,.6,r) for p,s in zip(P[:-1],P[1:])]
    b.prism(rect(0,0,66,44),0,18,'concrete_white',topmat='concrete'); b.bayring(offset(rect(0,0,66,44),.08),.2,17,4.4,[(0,1.2+i*4.2,3.4,2.4,'rect','glass_dark') for i in range(4)],'concrete_white',th=.4,reveal=.06)
    P=rect(0,0,25,25)
    b.strip([[(x,y,142) for x,y in rect(0,0,17,17)],[(x,y,145) for x,y in P]],w,smooth=0); 
    for z in(145,150.5): b.prism(P,z,z+1.6,w); b.prism(offset(P,-.2),z+1.6,z+4.6,'glass_dark'); b.prism(offset(P,.4),z+4.6,z+5.5,w,bottom=True)
    b.prism(rect(0,0,16,16),156,160,w)
    z=157; 
    while z<249: z1=min(250,z+max(3.4,hw(z)*1.2)/q**.7); lattice(b,(0,0,z),(0,0,z1),hw(z),hw(z1),1,.6,.3,col(z)); z=z1
    b.box(-1,-1,150,1,1,249,w)
    b.lathe([(2.6,223),(6.2,225),(6.4,226)],w,32); b.lathe([(6.2,226),(6.2,229.2)],'glass_dark',32); b.lathe([(6.5,229.2),(6.5,230.2),(3,231)],w,32)
    zz=250
    for r_,h,c in((1.7,18,r),(1.5,16,w),(1.2,16,r),(.9,14,w),(.6,12,r),(.25,6.9,w)): b.lathe([(r_,zz),(r_,zz+h),(0,zz+h)],c,10); zz+=h
def chichen(b):
    m='stone_grey'; B0=55.3; b.prism(rect(0,0,80,80),-3,.1,'grass'); H=24; n=9; h=H/n
    for i in range(n):
        w=B0-(B0-20.5)*i/(n-.0)*1.0; z=i*h; f=lambda e,zz,k=2.2:[(x,y,zz) for x,y in cham(w-e,k)]
        def cham(w,k): h2=w/2; o=[]; 
        def cham(w,k):
            h2=w/2; o=[]
            for cx,cy,a0 in((h2-k,-h2+k,-pi/2),(h2-k,h2-k,0),(-h2+k,h2-k,pi/2),(-h2+k,-h2+k,pi)): o+=[(cx+k*math.cos(a0+t),cy+k*math.sin(a0+t)) for t in np.linspace(0,pi/2,b.seg(6,2)+1)]
            return o
        b.strip([f(0,z-(3 if i==0 else 0)),f(1.1,z+h)],m,smooth=30,cap1=True)
        if b.lod<2: # recessed panels -> raised frames on each face
            for r in range(4):
                with b.at(rz=r*pi/2):
                    for s in(-1,1):
                        L0=6.2; L1=w/2-2.6; k=3; 
                        for j in range(k): a=L0+(L1-L0)*j/k+.35; c=L0+(L1-L0)*(j+1)/k-.35; (c>a+.4) and b.box(min(s*a,s*c),-w/2+.12,z+.55,max(s*a,s*c),-w/2+.9,z+h*(.92 if j%2 else .6),'stone_grey',True)
                    b.box(-w/2+2.4,-w/2+.35,z+h-.35,w/2-2.4,-w/2+1.5,z+h+.03,m,True)
    run=(B0/2-10.0)
    for r in range(4):
        with b.at(rz=r*pi/2):
            b.stairs(0,-B0/2-3.4,0,8.8,45,24/45,(run+3.4-1.0)/45,'stone_grey')
            for s in(-1,1):
                x=s*5.1; y0,y1=-B0/2-4.0,-10.6; pr=[(y0,0),(y1,0),(y1,24.6),(y1-1.2,24.6),(y0,.9)]; v,t,rg=tri2d(pr)
                for X,fl in((x-.65,0),(x+.65,1)): a=np.c_[np.full(len(v),X),v]; b.mesh(a,t if fl else t[:,::-1],m)
                b.strip([np.c_[np.full(len(rg[0]),X),rg[0]] for X in(x-.65,x+.65)],m,smooth=0,flat_uv=True)
                if r==0: b.strip([[(x+w_*math.cos(t),y,zc+hh*math.sin(t)) for t in np.linspace(0,tau,10,endpoint=False)] for y,zc,hh,w_ in((y0+.8,.9,.8,.75),(y0-.8,1.0,1.0,.95),(y0-1.8,.95,.75,.8),(y0-2.6,.7,.35,.5))],m,smooth=60,cap0=True,cap1=True)
    T_=rect(0,0,13.4,16.4); z=24; b.prism(offset(T_,.8),z-.1,z+.4,m); 
    p=T_
    with b.at(m=edge(p[0],p[1],z+.4)[0]): b.wall(13.4,5.6,1.2,[(6.7+x,.02,1.7,2.8,'rect','dark') for x in(-2.6,0,2.6)],m); [b.cyl(6.7+x,-.1,0,2.8,.42,'stone_grey',12) for x in(-1.3,1.3)]
    for i in(1,2,3): b.bays(p[i],p[(i+1)%4],z+.4,5.6,1,[(0,.02,1.5,2.7,'rect','dark')],m,th=1)
    b.prism(T_,z+5.9,z+6.0,m); b.mould(T_,z+3.7,[(0,0),(.4,.15),(.4,.5),(.1,.6),(.1,1.6),(.45,1.8),(.45,2.2),(0,2.3)],m)
    if b.lod==0: b.merlons(offset(T_,-.1),z+6,.9,.9,.4,m,gap=1.0)
def gateway(b):
    s='steel'; b.prism(rect(0,0,230,60),-3,.1,'grass'); 
    A=20.9602;C=3.0022;L=91.2; fc=190.5
    N=[96,44,18][b.lod]; R=[]
    for u in np.linspace(-1,1,N+1):
        x=L*u; k=C*u; y=fc-A*(math.cosh(k)-1); q=(125.14-(125.14-1.28*0)*0)  # centroid curve
        area_=1262.6651-(1262.6651-125.1406)*(y/fc); side=math.sqrt(area_*.092903*4/math.sqrt(3))   # ft2 -> m2
        d=np.array([1,0,-A*C/L*math.sinh(k)]); d/=np.linalg.norm(d); n=np.array([-d[2],0,d[0]]); # outward normal in plane
        if n[2]<0 and abs(u)<.5: n=-n
        h=side*math.sqrt(3)/2; P=np.array([x,0,y]); out=n if (n@np.array([x,0,y-60]))>0 else -n
        R.append([P+out*h/3+np.array([0,-side/2,0]),P-out*h*2/3,P+out*h/3+np.array([0,side/2,0])])
    b.strip([r[::1] for r in R],s,smooth=30,flat_uv=True)
    if b.lod==0: # panel seams
        for r in R[2:-2:2]:
            c=np.mean(r,0); b.tube([c+(p-c)*1.004 for p in r],.05,'alu_dark',4,closed=True)
    for sx in(-1,1): b.prism(rect(sx*92,0,24,24),-3,.35,'concrete')
    b.inst(lambda:b.box(-.35,-3.2,0,.35,-3.0,.3,'glass_dark'),[T(x*1.1,0,190.2-abs(x)*.06) for x in range(-8,9)])
ALL=dict(pyramids_of_giza=giza,burj_khalifa=burj_khalifa,burj_al_arab=burj_al_arab,taj_mahal=taj,petronas_towers=petronas,taipei_101=taipei,marina_bay_sands=marina_bay,sydney_opera_house=opera,empire_state_building=empire,us_capitol=capitol,space_needle=space_needle,cn_tower=cn_tower,tokyo_tower=tokyo_tower,chichen_itza=chichen,gateway_arch=gateway)
