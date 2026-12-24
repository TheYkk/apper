from ottoman import *
from istanbul import court,sidegal,ringwin
from istanbul2 import clock
def selimiye(b):
    m='stone_tan'; r_='sandstone_red'; S=(30,22.5)
    b.prism(rect(0,-20,84,128),-4,.4,'limestone_grey',topmat='paving')
    with b.at(0,12,.4):
        P=rect(0,0,60,45); hall(b,P,0,14,5,[(1.4,1.7,3.2,'rect'),(7.4,1.5,3.4,'pointed')],m)
        Q=rect(0,0,44,40); hall(b,Q,14,8.5,5,[(1.3,1.5,2.8,'round'),(4.9,1.1,1.8,'round')],m,frame=None)
        R=15.6; O=ngon(8,R+3.0,pi/8); b.bayring(O,22.5,6.4,3.6,[(0,1,1.5,3.6,'round')],m,frame=None,th=.6); b.cornice(O,28.2,.7,.8,m); b.prism(O,28.8,29,'lead')
        for i in range(8):
            a=tau*(i+.5)/8; x,y=(R+3.1)*math.cos(a),(R+3.1)*math.sin(a); turret(b,x,y,22.5,1.55,12.2,m,fin=1.6)
        for i in range(4): # diagonal exedrae
            a=pi/4+i*pi/2; cx,cy=(R+1.2)*math.cos(a),(R+1.2)*math.sin(a); b.drum(cx,cy,14.1,7.0,6.6,9,1.2,3.2,m,a0=a-pi/2,a1=a+pi/2); b.dome(cx,cy,20.7,7,5.6,'lead',40,16,0,a-pi/2,a+pi/2)
        b.drum(0,24,0,6,18,7,1.6,3,m,a0=0,a1=pi,oz=13); b.dome(0,24,18,6,5,'lead',32,12,0,0,pi)
        maindome(b,29,R+.2,12.6,40,5,m,48,4,ow=1.25,oh=3,butt=1.1)
        for s in(-1,1): sidegal(b,s*30,-20,20,0,9.5,8,4,s,m)
        portico(b,(-30,-31),(30,-31),0,13,5,8.6,m,'marble_grey')
        for sx in(-1,1):
            for sy in(-1,1): b.minaret(sx*25.5,sy*24.5,0,70.9,1.9,(.42,.56,.70),m,16,base=20)
    court(b,-30,30,-64,-19,10,7,5,8,m,'marble_grey',.4,gh=1.5)
def ulu_cami(b):
    m='limestone'; W,D=68,56; b.prism(rect(0,0,86,78),-4,.4,'limestone_grey',topmat='paving_grey')
    P=rect(0,0,W,D); 
    for i,n in((0,5),(1,4),(2,5),(3,4)):
        mm,L=edge(P[i],P[(i+1)%4],.4); w=L/n
        with b.at(m=mm):
            def bay():
                if b.lod<2:
                    a=arch(w*.8,11.6,'pointed',14); q=[(x+w/2,z) for x,z in a]; v,t,_=tri2d([(0,0),(w,0),(w,13.6),(0,13.6)],[[(x,z+.02) for x,z in q]]); b.mesh(np.c_[v[:,0],np.zeros(len(v)),v[:,1]],t,m); q2=np.array(q); b.strip([np.c_[q2[:,0],np.full(len(q),y),q2[:,1]] for y in(0,.7)],m,smooth=30,flat_uv=True)
                with b.at(0,.7,0): b.wall(w,13.6,.7,[(w/2+s*w*.18,1.6,1.7,3.2,'rect') for s in(-1,1)]+[(w/2+s*w*.18,6.6,1.6,3.2,'pointed') for s in(-1,1)],m,frame='marble_grey')
            b.inst(bay,[T(i_*w) for i_ in range(n)])
    b.cornice(P,13.4,.6,.8,m); b.prism(P,14.05,14.2,'lead'); b.merlons(P,14.2,1.0,1.1,.4,m,gap=.7,pointed=True)
    for i in range(5):
        for j in range(4):
            x=(i-2)*12.4; y=(j-1.5)*12.6; hh=[2.6,3.4,3.4,2.6][j]+(1.0 if i==2 else 0); gl=(i==2 and j==2)
            P8=ngon(8,5.7,pi/8,x,y); b.bayring(P8,14.1,hh,99,[(0,.8,1.0,hh-1.2,'round')],m,th=.4); b.cornice(P8,14.1+hh-.4,.35,.4,m); b.dome(x,y,14.1+hh,5.35,4.6,'glass_blue' if gl else 'lead',40,20,1.8)
    gatehouse(b,0,-D/2-2.2,9.5,17,3.4,0,'marble_grey',3.4,8); gatehouse(b,W/2+1.4,2,8,15,2.6,pi/2,'marble_grey',3,7); gatehouse(b,-W/2-1.4,2,8,15,2.6,-pi/2,'marble_grey',3,7)
    for s in(-1,1): b.minaret(s*(W/2-1),-D/2-1.5,.4,46,2.3,(.62,),'brick_tan',0,base=13,al=2.2,conef=.22)
def canakkale(b):
    # piers of rough grey ashlar that lean slightly inwards, dark cap (photos)
    m='ashlar_grey'; w='limestone_grey'
    b.steps(rect(0,0,42,42),1.6,8,.2,.5,w); b.prism(rect(0,0,42,42),1.4,1.62,w,topmat='paving')
    c=8.75; H=41.7
    def pier():
        P=rect(0,0,7.5,7.5); b.prism(offset(P,.5),0,1.3,w); b.prism(P,1.3,35.4,m)
        for i in range(4):
            mm,L=edge(P[i],P[(i+1)%4])
            with b.at(m=mm):
                for x in(-.02,L-1.1): b.box(x,-.22,1.3,x+1.12,0,35.4,m)
                b.box(1.1,-.12,9.2,L-1.1,0,9.7,w,True)
                if b.lod<2: # bas relief: soldiers
                    b.box(1.2,-.06,2,L-1.2,0,9,w,True)
                    rng=np.random.RandomState(i)
                    for k in range(6):
                        x=1.8+k*.78; h=5.0+rng.uniform(-.5,.8); le=rng.uniform(-.25,.35)
                        b.strip([[(x+le*t+wd*math.cos(a),-.08-dp*max(0,math.sin(a)),2.2+h*t) for a in np.linspace(0,pi,7)][::-1] for t,wd,dp in((0,.22,.15),(.25,.26,.2),(.5,.24,.22),(.62,.36,.28),(.8,.34,.25),(.85,.12,.15),(.9,.19,.24),(.97,.2,.24),(1,.05,.1))],w,False,60)
                    b.beam((1.6,-.35,5.2),(4.4,-.35,8.6),.12,.12,w)
    b.inst(pier,[T(sx*c,sy*c,1.6) for sx in(-1,1) for sy in(-1,1)])
    A=rect(0,0,25,25); b.prism(A,36.9,H-.3,m,bottom=True); b.cornice(A,H-1.0,.35,.8,w); b.mould(A,37.0,[(0,0),(.25,0),(.25,.5),(0,.5)],w); b.prism(A,H-.35,H,m)
    b.prism(rect(0,0,24,24),36.2,37,w,bottom=True)
    # mosaic flag on the soffit
    def soff(z,pts,mat): v,t,_=tri2d(pts); b.mesh(np.c_[v,np.full(len(v),z)],t[:,::-1],mat)
    soff(36.17,rect(0,0,15,10),'flag_red'); a=[(-2.2+2.5*math.cos(t),2.5*math.sin(t)) for t in np.linspace(.5,tau-.5,24)]+[(-1.55+2.0*math.cos(t),2.0*math.sin(t)) for t in np.linspace(tau-.62,.62,24)]; soff(36.14,a,'white'); soff(36.14,[(1.2+(1.25 if k%2==0 else .5)*math.cos(pi+k*pi/5),(1.25 if k%2==0 else .5)*math.sin(pi+k*pi/5)) for k in range(10)],'white')
    b.cbox(0,0,1.6,5,3,1,w); b.cbox(0,0,2.6,3.4,1.6,.9,'marble')
    b.box(-3,-70,-3,3,-25,.12,'paving'); b.cyl(0,-60,0,35,.2,'paint_white',12,.08); turkish_flag(b,.1,-60,29,5.3)
def celsus(b):
    m='stone_cream'; w='marble_warm'
    b.prism([(-14,-9),(14,-9),(14,14),(-14,14)],-3,.1,'limestone_grey',topmat='paving'); b.stairs(0,-6.6,.1,21,9,.21,.42,w)
    z=2.0; b.box(-10.9,-2.85,-1,10.9,11,z,m)
    X=[-9.2,-6.6,-3.9,-1.3,1.3,3.9,6.6,9.2]
    with b.at(-10.6,1.0,z): b.wall(21.2,8.0,1.0,[(10.6,.05,2.7,5.4,'rect',None),(10.6-5.25,.05,2.1,4.6,'rect',None),(10.6+5.25,.05,2.1,4.6,'rect',None)]+[(10.6+x,1.0,1.4,3.4,'rect','dark') for x in(-7.9,-2.6,2.6,7.9)]+[(10.6+x,5.8,1.5,1.5,'rect',None) for x in(-5.25,0,5.25)],m,frame=w,back=True,mull=None,reveal=.9)
    with b.at(-10.6,1.0,z+8.0): b.wall(21.2,7.4,1.0,[(10.6+x,1.6,1.8,3.0,'rect',None) for x in(-5.25,0,5.25)],m,frame=w,back=True,mull=None,reveal=.9)
    # lower order: 4 pairs forming aediculae over niches
    for i in range(0,8,2):
        a,c=X[i],X[i+1]
        for x in(a,c): b.cbox(x,-1.5,z,1.2,1.2,.9,w); 
        b.inst(lambda:b.column(5.6,.74,'composite',w,0,20),[T(x,-1.5,z+.9) for x in(a,c)])
        P=[(a-.6,-2.2),(c+.6,-2.2),(c+.6,1),(a-.6,1)]; b.prism(P,z+6.5,z+7.6,w,bottom=True); b.cornice(P,z+7.2,.55,.75,w,dent=.32); b.prism(P,z+7.6,z+8,w)
        b.lathe([(.32,0),(.36,.8),(.42,1.5),(.22,1.9),(.2,2.05),(.24,2.3),(.001,2.6)],w,12,cx=(a+c)/2,cy=.85,z=z+1.05)
    # upper order offset, triangular + segmental pediments
    for (a,c),tp in(((X[1],X[2]),'s'),((X[3],X[4]),'t'),((X[5],X[6]),'s')):
        for x in(a,c): b.cbox(x,-1.5,z+8,1.05,1.05,.8,w)
        b.inst(lambda:b.column(4.6,.6,'corinthian',w,0,18),[T(x,-1.5,z+8.8) for x in(a,c)])
        P=[(a-.5,-2.1),(c+.5,-2.1),(c+.5,1),(a-.5,1)]; b.prism(P,z+13.4,z+14.2,w,bottom=True); b.cornice(P,z+13.9,.45,.6,w,dent=.3); b.prism(P,z+14.2,z+14.5,w)
        if tp=='t': b.gable(a-.5,-2.1,c+.5,1,z+14.5,1.2,w,w,.45,.3)
        else:
            cx=(a+c)/2; hw=(c-a)/2+.95; 
            for q,yy0,yy1 in((1,-2.55,1),(0.8,-2.2,1)):
                pr=[(cx+hw*q*math.cos(t),z+14.5+1.5*q*math.sin(t)) for t in np.linspace(0,pi,17)]; v,t,r=tri2d(pr)
                if q==1: b.strip([np.c_[r[0][:,0],np.full(len(r[0]),y),r[0][:,1]] for y in(yy1,yy0)],w,smooth=30,flat_uv=True)
                b.mesh(np.c_[v[:,0],np.full(len(v),yy0 if q==1 else yy0-.36),v[:,1]],t,w)
    for x in(X[0],X[7]):
        b.cbox(x,-1.5,z+8,1.05,1.05,.8,w); 
        with b.at(x,-1.5,z+8.8): b.column(4.6,.6,'corinthian',w,0,18)
        P=rect(x,-.5,1.2,3.0); b.prism(P,z+13.4,z+14.2,w,bottom=True); b.cornice(P,z+13.9,.45,.6,w); b.prism(P,z+14.2,z+14.5,w)
    # ruined hall walls behind
    b.box(-10.7,2,0,-9.4,10.9,z+4.5,'rubble'); b.box(9.4,2,0,10.7,10.9,z+3.2,'rubble'); b.box(-10.6,10,0,10.6,11.2,z+3.8,'rubble')
def izmir_clock(b):
    m='marble_warm'; g='limestone'
    b.steps(ngon(8,6.8,pi/8),1.1,4,.27,.42,g); b.prism(ngon(8,6.8,pi/8),.9,1.12,g)
    z=1.1; P=ngon(8,3.1,pi/8); b.bayring(P,z,6.6,99,[(0,.9,1.25,4.4,'horseshoe','dark')],m,frame=g,th=.4,mull=None); b.cornice(P,z+6,.7,.6,m,dent=.25)
    for i in range(4): # four fountain kiosks
        a=pi/4+i*pi/2; x,y=4.1*math.cos(a),4.1*math.sin(a)
        with b.at(x,y,z,a+pi/2):
            b.lathe([(1.0,0),(1.05,.3),(.6,.5),(.55,.9),(.95,1.15),(1.0,1.3),(0,1.3)],m,16)
            b.inst(lambda:b.column(3.1,.2,'turkish',m,0,10),[T(1.0*math.cos(t),1.0*math.sin(t),1.3) for t in np.linspace(0,tau,6,endpoint=False)])
            for t in np.linspace(0,tau,6,endpoint=False):
                p0=(1.12*math.cos(t),1.12*math.sin(t)); p1=(1.12*math.cos(t+tau/6),1.12*math.sin(t+tau/6)); mm,L=edge(p0,p1,3.6)
                with b.at(m=mm): b.wall(L,1.5,.22,[(L/2,.02,L*.74,.95,'horseshoe',None)],m,back=True)
            b.lathe([(1.15,5.0),(1.45,5.15),(1.45,5.35),(1.1,5.45)],m,24); b.dome(0,0,5.45,1.12,1.25,'marble',24,12,.8)
    z=7.7; b.balus(offset(ngon(8,3.1,pi/8),.5),z,1.0,m,True,pitch=.28,post=2.6)
    Q=ngon(8,2.25,pi/8); b.bayring(Q,z,6.4,99,[(0,1.6,.8,3.6,'horseshoe','dark')],m,frame=g,th=.3,mull=None); b.cornice(Q,z+5.9,.6,.5,m,dent=.22)
    z=14.1; S=rect(0,0,3.6,3.6); b.prism(S,z,z+4.3,m); b.cornice(S,z+3.9,.7,.6,m,dent=.22); b.prism(S,z+4.3,z+4.5,m)
    for i in range(4):
        with b.at(rz=i*pi/2): clock(b,0,-1.82,z+2.1,1.02)
        with b.at(rz=i*pi/2): b.cbox(-1.65,-1.65,z,.5,.5,4,m); b.lathe([(.24,0),(.3,.3),(.12,.9),(.02,1.5)],m,10,cx=-1.9,cy=-1.9,z=z+4.5)
    z=18.6; R=ngon(8,1.45,pi/8); b.balus(offset(S,.35),z,.7,m,True,pitch=.25,post=2)
    b.inst(lambda:b.column(2.9,.24,'turkish',m,0,10),[T(1.35*math.cos(t),1.35*math.sin(t),z) for t in np.linspace(0,tau,8,endpoint=False)]); b.cyl(0,0,z,z+2.9,.75,'dark',12)
    b.lathe([(1.45,z+2.9),(1.85,z+3.1),(1.85,z+3.35),(1.5,z+3.45)],m,24); b.dome(0,0,z+3.4,1.5,1.7,'marble',32,16,0,point=.5); b.crescent(0,0,z+5.0,1.6)
def aspendos(b):
    m='stone_brown'; w='stone_cream'; R=47.5; 
    b.box(-55,-14,-4,55,0,.2,'limestone_grey')
    # cavea: 20 + 21 rows
    ro,rows=16.5,41; z=1.2; r=ro; pr=[(ro-.01,0),(ro,1.2)]
    a0,a1=0,pi; k=0
    n=rows if b.lod==0 else 14 if b.lod==1 else 5; sr=(R-6.5-ro-3)/n; H=22.0; sh=(H-1.2)/n
    for i in range(n):
        if i==int(n*.49): pr+=[(r+3,z)]; r+=3
        pr+=[(r,z+sh),(r+sr,z+sh)]; z+=sh; r+=sr
    b.lathe([p for p in pr][::-1],m,96,a0,a1,smooth=20)
    # radial stairs
    if b.lod<2:
        for t in np.linspace(.04,pi-.04,10): b.beam((ro*math.cos(t),ro*math.sin(t),1.5),(r*math.cos(t),r*math.sin(t),z+.12),.9,.35,w)
    b.lathe([(R,-4),(R,z+.2)],m,96,a0,a1); b.lathe([(R,z+.2),(r,z+.2),(r,z-.2)],m,96,a0,a1)
    ep=[(ro,-4)]+[p for p in pr[1:]]+[(R-5.4,z+.2),(R-5.4,z+5.6),(R,z+5.6),(R,-4)]
    v,tt,_=tri2d(ep); b.mesh(np.c_[v[:,0],np.zeros(len(v)),v[:,1]],tt,m); b.mesh(np.c_[-v[:,0],np.zeros(len(v)),v[:,1]],tt[:,::-1],m)
    # arcaded gallery on top
    N=59 if b.lod==0 else 30; 
    for i in range(N):
        t0,t1=pi*i/N,pi*(i+1)/N; q=R-5.4; p0=(q*math.cos(t1),q*math.sin(t1)); p1=(q*math.cos(t0),q*math.sin(t0)); mm,L=edge(p0,p1,z)
        with b.at(m=mm): b.wall(L,5.2,.9,[(L/2,.02,L*.68,4.3,'round',None)],m,back=True,arc=10)
    b.lathe([(R,z),(R,z+5.6)],m,96,a0,a1); b.lathe([(R-5.5,z+5.2),(R-5.5,z+5.6)][::-1],m,96,a0,a1); b.lathe([(R,z+5.6),(R-5.5,z+5.6)],w,96,a0,a1); b.lathe([(R-1,z+5.2),(R-1,z)],m,96,a0,a1)
    ringw=[pi*(i+.5)/24 for i in range(24)]
    for t in ringw:
        with b.at(R*math.cos(t),R*math.sin(t),0,t+pi/2): b.box(-.3,-.5,z-3.4,.3,.3,z-2.6,w)
    # central entrance tower added in front of the stage building
    with b.at(-5.2,-18.6,0): b.wall(10.4,13.6,1.4,[(5.2,.05,4.0,9.2,'round',None)],m,back=True,reveal=1.4,arc=14)
    for sx in(-1,1): b.box(sx*4.6-.6,-17.3,0,sx*4.6+.6,-12.9,13.6,m)
    b.box(-5.2,-18.6,13.6,5.2,-12.9,14.5,m,True); b.box(-4,-13.4,0,4,-13.05,13.6,m)
    # orchestra
    b.prism([(ro*math.cos(t),ro*math.sin(t)) for t in np.linspace(0,pi,40)]+[(-ro,-4),(ro,-4)],-1,.22,'paving')
    # stage building: outside facade faces -y
    L=64; y0=-13; 
    with b.at(-L/2,y0,0): 
        b.wall(L,24.5,1.8,[(L/2,.05,3.2,5.2,'rect','dark')]+[(L/2+s*x,.05,2.1,3.6,'rect','dark') for s in(-1,1) for x in(9,18,27)]+[(L/2+x,8.2,1.3,1.6,'rect','dark') for x in np.linspace(-27,27,9)]+[(L/2+x,12.6,2.4,4.6,'round','dark') for x in np.linspace(-28.8,28.8,17)]+[(L/2+x,19.6,1.6,1.8,'rect','dark') for x in np.linspace(-28,28,17)],m,back=True,arc=10)
    for zz in(7,11.6,18.4,23.6): b.cornice([(-L/2,y0),(L/2,y0)],zz,.4,.5,w,closed=False)
    b.inst(lambda:b.box(-.3,-.9,0,.3,0,.9,w,True),[T(x,y0,zz) for zz in(20.6,22.6) for x in np.linspace(-30,30,18)])
    with b.at(m=T(L/2,-5.4,0,pi)): b.wall(L,24.5,1.6,[(L/2+x,1.6,1.9,3.4,'rect','dark') for x in(-20,-10,0,10,20)],w)
    for zz,h in((2.2,6),(10.2,5.2)):
        for x in np.linspace(-26,26,10):
            for d in(-1.1,1.1): b.cbox(x+d,-4.4,zz-.8,.9,.9,.8,w)
            b.inst(lambda:b.column(h,.6,'ionic' if zz<5 else 'corinthian','marble',0,12),[T(x+d,-4.4,zz) for d in(-1.1,1.1)]); P=rect(x,-4.7,3.4,1.6); b.prism(P,zz+h,zz+h+.9,'marble',bottom=True); b.cornice(P,zz+h+.5,.3,.45,'marble')
    b.gable(-3.6,-5.3,3.6,-3.9,17.2,2.2,'marble','marble',.4,.3)
    b.box(-L/2+3,-5.4,0,L/2-3,-1,1.4,'wood')
    for s in(-1,1):
        P=rect(s*36,-9.2,9,10.5); b.bayring(P,0,25.5,4.5,[(0,3,1.1,2.4,'rect','dark'),(0,12.6,1.6,3.4,'round','dark')],m,th=.8); b.cornice(P,24.9,.4,.6,w); b.prism(P,25.4,25.5,m); b.box(s*36-4.5,-4,0,s*36+4.5,3,15,m)
def hadrian(b):
    m='marble_warm'; g='limestone'; w=4.15; H=7.6
    b.prism(rect(0,0,34,16),-3,.05,'limestone_grey',topmat='paving'); W=14.6
    with b.at(-W/2,-2,.05): b.wall(W,H,4,[(W/2+x,.02,w-.05,6.2,'round',None) for x in(-4.75,0,4.75)],m,back=True,reveal=4,arc=20)
    P=rect(0,0,W,4); b.cornice(P,6.6,.6,1.05,m,dent=.35); b.prism(P,7.6,7.7,m)
    for y in(-1,1):
        for x in(-7,-2.4,2.4,7):
            b.cbox(x,y*2.9,0,1.25,1.25,1.5,m); 
            with b.at(x,y*2.9,1.5): b.column(5.0,.62,'composite',m,16,20)
            Q=rect(x,y*2.55,1.1,1.5); b.prism(Q,6.5,7.6,m,bottom=True); b.cornice(Q,7.0,.3,.65,m); b.prism(Q,7.6,7.7,m)
        for x in(-4.75,0,4.75):
            for a,c in((2.12,2.55),): b.strip([[(x+r*math.cos(t),y*2.12*1,4.15+r*math.sin(t)) for t in np.linspace(0,pi,19)] for r in((c,a) if y<0 else (a,c))],m,False,flat_uv=True)
    if b.lod==0: # coffered vaults
        for x in(-4.75,0,4.75):
            for i in range(9):
                t=pi*(i+.5)/9
                for j in range(4): 
                    with b.at(x+2.05*math.cos(t),-1.5+j,4.12+2.05*math.sin(t),ry=pi/2-t): b.cbox(0,0,-.09,.45,.6,.1,m,True)
    b.box(-6.8,-1.5,7.6,6.8,1.5,8.5,m)
    # flanking towers: south Roman, north Seljuk rebuilt
    for s,h in((-1,14.5),(1,16.5)):
        P=rect(s*11.2,.5,7.2,8); b.prism(P,-3,h,g); b.mould(P,5.2,[(0,0),(.25,.1),(.25,.4),(0,.5)],m); b.cornice(P,h-.7,.35,.6,g); b.merlons(P,h,1.1,1.2,.6,g,gap=.9)
        b.bayring(offset(P,.08),7,4,3.6,[(0,.6,.7,2.2,'round','dark')],g,th=.4,reveal=.06)
    for s in(-1,1): b.box(s*19-4.2,-1,-3,s*19+4.2,2,8.5,'rubble'); b.merlons([(s*19-4.2,-1),(s*19+4.2,-1)],8.5,1,1.1,.6,'rubble',closed=False)
def red_tower(b):
    m='brick_tan'; g='blocks'; R=14.9; n=8; P=ngon(n,R,pi/8)
    b.prism(ngon(8,21,pi/8),-4,.3,'limestone_grey',topmat='paving'); b.prism(offset(P,.6),-3,1.6,g)
    b.prism(P,1.6,14,g,top=False); 
    b.bayring(offset(P,.01),14,15,5.6,[(0,2.4,.5,2.2,'rect','dark'),(0,8.2,.5,2.2,'rect','dark')],m,th=.8)
    b.bayring(offset(P,.08),1.6,12.4,5.6,[(0,7.5,.45,2.0,'rect','dark')],g,th=.6,reveal=.05)
    b.mould(P,28.4,[(0,0),(.35,.35),(.35,.7),(0,.9)],g); b.prism(P,28.9,29,m,holes=[ngon(8,5,pi/8)],topmat='paving'); b.merlons(P,29,1.9,2.6,.8,m,gap=1.1,pointed=False)
    for i in range(8):
        mm,L=edge(P[i],P[(i+1)%8],26)
        with b.at(m=mm): b.inst(lambda:(b.box(-.8,-1.1,0,.8,0,2.6,g,True),b.box(-.6,-.8,-.8,-.3,0,0,g,True),b.box(.3,-.8,-.8,.6,0,0,g,True)),[T(L/2)])
    Q=ngon(8,9.2,pi/8); b.prism(Q,29,33,m,holes=[ngon(8,4.6,pi/8)],topmat='paving'); b.merlons(Q,33,1.6,1.9,.7,m,gap=1.1,pointed=False); b.lathe([(4.7,20),(4.7,33)][::-1],m,8,pi/8,pi/8+tau,smooth=0); b.prism(ngon(8,5,pi/8),19,20,'dark')
    with b.at(0,-R*math.cos(pi/8)-.1,1.6): b.box(-1.4,-.5,0,1.4,.2,4.2,g); b.box(-.8,-.55,.02,.8,-.4,2.8,'wood')
    b.stairs(0,-18.4,.3,3,8,.16,.4,g)
def mevlana(b):
    m='limestone'; g='tile_turq'; b.prism(rect(0,0,74,84),-4,.3,'limestone_grey',topmat='marble_grey')
    # main block 45 x 44 m (OpenStreetMap): semahane and mescid domes on the north side, tomb and green dome on the south side
    w='limestone_grey'; P=rect(0,16,45,42); b.bayring(P,.3,8.4,5.2,[(0,1.2,1.5,2.6,'rect'),(0,4.9,1.2,2.0,'pointed')],m,frame='marble_grey'); b.cornice(P,8.1,.6,.6,m); b.prism(P,8.6,8.75,'lead')
    for dx,dy,r,h in((-12.5,27,8.2,13.4),(-12.5,6.5,7.4,12.6)):
        O=ngon(8,r*1.12,pi/8,dx,dy); b.bayring(O,8.7,h-8.7,99,[(0,1.0,1.1,1.9,'round')],m,frame=None,th=.5); b.cornice(O,h-.5,.4,.5,m); b.dome(dx,dy,h,r*1.02,r*.62,'lead',44,20,1.8)
    for dx,dy,r in((1.5,30,3.9),(1.5,20.5,3.9),(1.5,11,3.6),(1.5,1.5,3.4),(11,3,3.8),(11,30.5,4.3),(19,30,3.0),(19,3,3.0)): b.drum(dx,dy,8.7,r,1.5,10,.6,.7,m); b.dome(dx,dy,10.2,r,r*.62,'lead',32,14,1.2)
    # green dome: 16-lobed cylinder and cone, clad in dark turquoise tile
    x,y=12.5,17; S=rect(x,y,12,12); b.prism(S,8.6,11.2,m); b.cornice(S,10.8,.35,.5,m); L=lambda th,t:1+.07*np.abs(np.cos(8*th)); g='tile_teal'
    b.lathe([(5.7,11.2),(4.9,12.6)],'lead',64,cx=x,cy=y); b.lathe([(4.6,12.4),(4.6,20.2)],g,128,lobe=L,cx=x,cy=y,smooth=50); b.lathe([(4.65,20.1),(4.95,20.4),(4.95,21.0),(4.7,21.2)],'paint_blue',128,lobe=L,cx=x,cy=y,smooth=30); b.lathe([(5.2,21.2),(5.0,21.4),(2.5,26.4),(.1,30.6)],g,128,lobe=L,cx=x,cy=y,smooth=50); b.crescent(x,y,30.4,2.2)
    b.minaret(-2.2,-3.6,.3,34,1.3,(.68,),w,0,al=1.8)
    # dervish cells round the courtyard
    U=[(-33.02,38),(-33.02,-37.6),(33,-38),(33,38)]
    for i,n in((0,17),(1,15)):
        p,q2=U[i],(U[i+1] if i==0 else (33,-38)); p=(-33,-38) if i==1 else p; mm,Ln=edge(p,q2,.3); w=Ln/n
        with b.at(m=mm):
            b.wall(Ln,4.4,.5,[((k+.5)*w,1.2,1.1,1.8,'rect') for k in range(n)],m,frame=None); b.box(0,.5,0,Ln,5.6,4.4,m); b.cornice([(0,0),(Ln,0)],4.1,.4,.4,m,closed=False)
            with b.at(m=T(Ln,5.6,0,pi)): b.wall(Ln,4.4,.45,[((k+.5)*w,.05,1.0,2.4,'round','wood') for k in range(n)],m,frame='marble_grey',mull=None)
            for k in range(n): b.dome((k+.5)*w,2.9,4.4,w*.42,w*.32,'lead',20); b.cbox((k+.5)*w+w*.45,1.0,4.4,.7,.7,2.8,m); b.hip(rect((k+.5)*w+w*.45,1.0,.7,.7),7.2,.7,'lead',.1)
    gatehouse(b,-10,-38.6,7,7.5,3,0,m,2.4,4.6); b.lathe([(3.4,.3),(3.4,1.2),(3.2,1.3)],'marble',8,cy=-16,cx=4,smooth=0); b.inst(lambda:b.column(3.2,.3,'turkish','marble',0,12),[T(4+3.6*math.cos(tau*i/8),-16+3.6*math.sin(tau*i/8),.3) for i in range(8)]); b.lathe([(5,3.5),(5.2,3.9),(4.9,4.1),(.1,6.4)],'lead',8,cx=4,cy=-16,smooth=0)
def cifte(b):
    m='basalt'; g='sandstone'; k='brick_tan'; W,D=35,48
    b.prism(rect(0,6,54,76),-4,.2,'limestone_grey',topmat='paving_grey')
    P=[(-W/2,-14),(W/2,-14),(W/2,-14+D),(-W/2,-14+D)]; 
    for i,n in((1,8),(2,6),(3,8)): b.bays(P[i],P[(i+1)%4],.2,9.5,n,[(0,3.4,.7,1.7,'rect','dark')],m,th=1); 
    b.prism(P,9.6,9.7,'lead',holes=[rect(0,10,12,28)],bottom=True); b.cornice(P,9.2,.4,.5,m)
    b.lathe([(6,9.7),(6,9.7)],'lead',8) if False else None
    H=rect(0,10,12,28)[::-1]
    for i in range(4): 
        mm,L=edge(H[i],H[(i+1)%4],.2); n=round(L/4)
        with b.at(m=mm): b.inst(lambda:(b.wall(L/n,5,.7,[(L/n/2,.02,L/n*.72,4.2,'pointed',None)],g,back=True,arc=10),),[T(j*L/n) for j in range(n)]); b.box(0,.7,4.8,L,1,5,g,True); b.inst(lambda:b.wall(L/n,4.6,.7,[(L/n/2,.3,L/n*.7,3.7,'pointed','dark')],g,arc=10),[T(j*L/n,0,5) for j in range(n)])
    b.prism(rect(0,10,12,28),.1,.22,'paving')
    # facade: monumental portal between twin minarets
    for s in(-1,1):
        with b.at(-W/2 if s<0 else 7.5,-14.2,.2): b.wall(W/2-7.5,9.8,1,[((W/2-7.5)/2,2.2,2.2,4.4,'pointed','dark')],g,frame=m,mull=None,reveal=.5)
        P=rect(s*(W/2-1),-13,4,4); 
        b.lathe([(2.6,-2),(2.6,9.8),(2.3,10.6),(.1,13)],g,20,cx=s*(W/2-.6),cy=-13)
    b.box(-7.5,-15.4,-2,7.5,-9,.2,g)
    with b.at(-3.6,-16,.2): b.wall(7.2,14,3,[(3.6,.02,4.4,11,'pointed','dark')],g,back=True,reveal=2.4,arc=20)
    for i in range(7 if b.lod<2 else 1): # muqarnas hood
        z=6.2+i*.68; w_=2.15*(1-i/7.5); b.box(-w_,-13.8-i*.2,z,w_,-13.4,z+.7,g,True)
    for q in range(3): 
        e=3.6-q*.42; 
        for s in(-1,1): b.box(min(s*e,s*(e-.2)),-16.18-.05*(2-q),.2,max(s*e,s*(e-.2)),-15.9,13.6-q*.4,m)
        b.box(-e,-16.18-.05*(2-q),13.4-q*.4,e,-15.9,13.6-q*.4,m,True)
    for s in(-1,1):
        b.prism(rect(s*5.6,-13.6,4,4.4),0,12.6,g); b.cornice(rect(s*5.6,-13.6,4,4.4),12,.3,.6,m); b.box(s*5.6-1.2,-15.95,4,s*5.6+1.2,-15.7,9.6,m,True)
        b.lathe([(1.9,12.6),(1.75,13.6),(1.7,24.6),(1.9,25),(1.6,25.5),(0.01,25.6)],k,128,lobe=lambda th,t:1+.1*np.abs(np.cos(8*th)),cx=s*5.6,cy=-13.6,smooth=50)
        for z in np.arange(14.5,24.5,1.25): b.lathe([(1.86,z),(1.9,z+.06),(1.9,z+.22),(1.86,z+.28)],g if int(z*4)%2 else 'tile_turq',64,lobe=lambda th,t:1+.09*np.abs(np.cos(8*th)),cx=s*5.6,cy=-13.6)
    # kumbet at rear
    b.prism(ngon(12,7.6,0,0,41),-1,11,g); b.cornice(ngon(12,7.6,0,0,41),10.4,.4,.6,m); 
    for i in range(12):
        mm,L=edge(*[ngon(12,7.62,0,0,41)[(i+j)%12] for j in(0,1)],.2)
        with b.at(m=mm): b.wall(L,9.6,.3,[(L/2,.8,L*.66,7.6,'round',g)],g,arc=10)
    b.lathe([(6.9,11),(6.9,14.2),(7.4,14.5),(7.4,14.9)],g,24,cy=41); b.lathe([(7.5,14.9),(.05,22.5)],'lead',24,cy=41,smooth=30)
def ishak_pasha(b):
    m='sandstone'; g='blocks'
    T0=[(-58,-27),(-20,-31),(30,-30),(58,-22),(60,24),(20,28),(-30,27),(-58,22)]
    b.strip([[(x*1.12,y*1.3,-16) for x,y in T0],[(x*1.05,y*1.1,-7) for x,y in T0],[(x,y,0) for x,y in T0]],'rock',smooth=15); b.prism(T0,-1,0,'rock',topmat='paving')
    for i in range(8): 
        mm,L=edge(T0[i],T0[(i+1)%8],-6); n=max(1,int(L/6))
        with b.at(m=mm): b.box(0,-.4,0,L,1,6.4,g); b.inst(lambda:b.box(-.7,-1.1,0,.7,0,5.4,g),[T((j+.5)*L/n) for j in range(n)])
    def blk(x0,x1,y0,y1,H,p=4.2,rows=((0,1.6,.8,1.8,'rect'),(0,5,.9,2,'round'))):
        P=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; b.bayring(P,0,H,p,[r for r in rows if r[1]+r[3]<H-.6],m,frame='sandstone_red',th=.6,mull=(2,2)); b.cornice(P,H-.5,.35,.5,m); b.prism(P,H-.05,H+.02,m,topmat='paving')
    # outer court (east = +x) with portal
    blk(27,56,-23.9,-17,6.5); blk(27,56,17,22.9,6.5); blk(20,27,-24,23,8.5); 
    b.box(54,-17,0,56,-5,6.5,m); b.box(54,5,0,56,17,6.5,m)
    def portal(x,y,rz,h=11,w=9):
        with b.at(x,y,0,rz):
            b.box(-w/2,.05,0,w/2,2.4,.02,m)
            with b.at(-w/2,0,0): b.wall(w,h,2.4,[(w/2,.02,w*.42,h*.66,'pointed','dark')],m,back=True,reveal=1.8,arc=16)
            for q in range(3): 
                e=w/2-.3-q*.55
                for s in(-1,1): b.box(min(s*e,s*(e-.28)),-.22+q*.05,0,max(s*e,s*(e-.28)),0,h-.5-q*.5,'sandstone_red')
                b.box(-e,-.22+q*.05,h-.8-q*.5,e,0,h-.5-q*.5,'sandstone_red',True)
            for s in(-1,1): b.lathe([(.5,0),(.5,h),(.65,h+.2),(.4,h+.7),(.05,h+1.8)],m,16,cx=s*w/2)
            b.cornice(rect(0,1.2,w,2.4),h-.5,.4,.5,m)
    portal(57,0,pi/2); portal(27.6,0,pi/2,12,9.5)
    # second court, harem and hall
    blk(-20,20,-25,-15,10.5); blk(-54,-20,-24,-14,9); blk(-54,-46,-14,21,9); blk(-46,-20,13,21,9); blk(-34,-22,-14,13,8)
    portal(-19.6,-4,pi/2,11,8)
    # mosque
    P=rect(4,10,17,15); b.bayring(P,0,12.5,4,[(0,2,1,2.2,'rect'),(0,7.4,1.1,2.6,'round')],m,frame='sandstone_red',th=.7); b.cornice(P,11.9,.5,.6,m); b.prism(P,12.4,12.5,m)
    b.drum(4,10,12.5,6.4,4.6,16,1.0,2.8,m,butt=.35); b.dome(4,10,17.1,6.3,6.0,m,48,0,2.2)
    x,y=-6.5,17; b.lathe([(1.9,0),(1.9,13)],m,8,cx=x,cy=y,smooth=0)
    for i in range(14): b.lathe([(1.45,13+i),(1.45,14+i)],m if i%2 else 'sandstone_red',24,cx=x,cy=y)
    b.muq(x,y,25.5,1.45,2.3,1.6,m,12); b.lathe([(2.4,27.1),(2.4,28.2),(2.2,28.2),(2.2,27.2),(0,27.2)],m,24,cx=x,cy=y); b.lathe([(1.2,27.2),(1.2,31),(1.45,31.2),(.05,35)],m,24,cx=x,cy=y); b.crescent(x,y,34.8,1.4)
    # tomb
    b.lathe([(2.6,0),(2.6,5),(2.9,5.3),(2.9,5.6),(.05,9)],m,8,cx=14,cy=-6,smooth=0); b.merlons([(-54,-24),(-20,-24)],9,.8,.9,.4,m,closed=False)
ALL=dict(selimiye_mosque=selimiye,bursa_ulu_cami=ulu_cami,canakkale_martyrs_memorial=canakkale,library_of_celsus=celsus,izmir_clock_tower=izmir_clock,aspendos_theatre=aspendos,hadrians_gate=hadrian,alanya_red_tower=red_tower,mevlana_museum=mevlana,cifte_minareli_medrese=cifte,ishak_pasha_palace=ishak_pasha)
