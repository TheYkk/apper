from ottoman import *
def anitkabir(b):
    with b.at(0,0,1.1): _anitkabir(b)
def _anitkabir(b):
    tv,tb='travertine','travertine_beige'
    PX,PY=64.5,42.1; z0=8.0  # plaza level 0; mausoleum terrace 8 m
    plaza=rect(-20,10,222,190)
    b.prism(plaza,-6,-.02,'travertine_beige',topmat='paving')
    # ceremonial floor: pale stone with dark grid lines and kilim diamonds, after photos
    b.box(-PX,-PY,-.03,PX,PY,.0,'travertine_beige'); nx,ny=8,5; w,h=2*PX/nx,2*PY/ny; z=.03
    def bar(x0,y0,x1,y1,t,mat,zz=z):
        d=np.array([x1-x0,y1-y0]); L=np.hypot(*d); n=np.array([-d[1],d[0]])/L*t/2; b.mesh([(x0-n[0],y0-n[1],zz),(x1-n[0],y1-n[1],zz),(x1+n[0],y1+n[1],zz),(x0+n[0],y0+n[1],zz)],[(0,1,2),(0,2,3)],mat)
    for i in range(nx+1): bar(-PX+i*w,-PY,-PX+i*w,PY,.9,'marble_black'); 
    for j in range(ny+1): bar(-PX,-PY+j*h,PX,-PY+j*h,.9,'marble_black',z+.03)
    for i in range(nx):
        for j in range(ny):
            cx,cy=-PX+(i+.5)*w,-PY+(j+.5)*h; a,c=w/2-1.1,h/2-1.1; Rr=lambda f,g=None:[(cx-a*f,cy),(cx,cy-c*f),(cx+a*f,cy),(cx,cy+c*f)]
            if b.lod<2:
                for f,t,mt in((1,.55,'marble_black'),(.82,.7,'marble_rose'),(.6,.45,'marble_black')):
                    q=Rr(f); [bar(*q[k],*q[(k+1)%4],t,mt,z+.05) for k in range(4)]
                for sx in(-1,1):
                    for sy in(-1,1): x,y=cx+sx*a,cy+sy*c; T3=[(x,y,z+.05),(x-sx*a*.42,y,z+.05),(x,y-sy*c*.42,z+.05)]; b.mesh(T3,[(0,1,2) if sx*sy>0 else (0,2,1)],'marble_rose')
            q=Rr(.36); b.mesh([(x,y,z+.05) for x,y in q],[(0,1,2),(0,2,3)],'marble_rose')
    cols=['paving','paving_red','paving_grey','travertine_beige']
    # mausoleum plinth
    MY=PY+26+12
    pl=rect(0,MY+14,52+8,72+8)
    b.prism(pl,-3,z0-.3,tv); b.mould(pl,z0-1.2,[(0,0),(.35,.15),(.35,.8),(.5,.9),(.5,1.2),(0,1.2)],tb); b.prism(pl,z0-.3,z0,tv,topmat='paving')
    yf=MY+14-40
    b.stairs(0,yf-42*.36,0,33,42,z0/42,.36,tb)
    for s in(-1,1):
        x=s*(33/2+4.2); b.box(x-4,yf-15.2,-2,x+4,yf,3.4,tv); b.cornice(rect(x,yf-7.6,8,15.2),3.0,.3,.4,tb)
        # relief panels on stair flanks
        for k in range(9): b.box(x-3.4+k*.76,yf-15.45,.5,x-2.95+k*.76,yf-15.15,2.4+.35*math.sin(k*2.1),tb,True)
    b.cbox(0,yf-8,3.6,2.2,1.4,1.5,'marble')
    # hall of honour + peristyle
    W,D=41.65,57.35; cy=MY+16; H=17; st=rect(0,cy,W+3,D+3)
    b.steps(st,z0+.6,3,.2,.4,tb,down=.2)
    zc=z0+.6; hc=14.4
    def col(): 
        b.cbox(0,0,0,1.5,1.5,.35,tb); b.cbox(0,0,.35,1.18,1.18,hc-.7,tv); b.cbox(0,0,hc-.35,1.45,1.45,.35,tb)
    xs=np.linspace(-W/2+.8,W/2-.8,8); ys=np.linspace(cy-D/2+.8,cy+D/2-.8,14)
    b.inst(col,[T(x,y,zc) for x in xs for y in(ys[0],ys[-1])]+[T(x,y,zc) for x in(xs[0],xs[-1]) for y in ys[1:-1]])
    ent=rect(0,cy,W,D); b.prism(ent,zc+hc,zc+H-.2,tv,holes=[rect(0,cy,W-3.2,D-3.2)],bottom=True)
    b.mould(ent,zc+hc,[(0,0),(.12,0),(.12,.5),(0,.55)],tb); b.cornice(ent,zc+H-1.0,.9,.9,tb,dent=.75)
    b.prism(ent,zc+H-.15,zc+H,'lead'); 
    inner=rect(0,cy,W-10,D-10)
    p=inner
    # front: plain stone with one tall doorway and deep recesses beside it (photos)
    mf,Lf=edge(p[0],p[1],zc)
    with b.at(m=mf): b.wall(Lf,hc+.2,1.6,[(Lf/2,.05,4.2,10.4,'rect','bronze'),(Lf/2-6.2,.05,3.4,12.6,'rect','dark'),(Lf/2+6.2,.05,3.4,12.6,'rect','dark')],tv,frame=tb,mull=(4,8))
    for i,n in((1,9),(2,5),(3,9)): b.bays(p[i],p[(i+1)%4],zc,hc+.2,n,[(0,2,2.4,8.6,'rect','bronze')],tv,frame=tb,mull=(4,7),th=1.2)
    # golden inscriptions: youth address / nutuk
    for sx in(-1,1):
        for k in range(16): b.box(sx*12.2-2.4+(k%2)*.1,cy-D/2+4.86,zc+4+k*.42,sx*10.6+2.4-(k*7%5)*.2,cy-D/2+4.95,zc+4.2+k*.42,'gold',True)
    b.prism(rect(0,cy,W-3,D-3),zc+hc-.1,zc+hc+.05,'marble',bottom=True)
    at=rect(0,cy,W-8.5,D-8.5); b.prism(at,zc+H-.1,zc+H+1.0,tv,topmat='lead'); b.hip(at,zc+H+1.0,.8,'lead',.3)
    # towers
    def tower():
        w,d=10.85,8.8; R=rect(0,0,w,d)
        b.prism(rect(0,0,w+1,d+1),-2,.35,tb); 
        b.bays(R[0],R[1],.35,7.2,1,[(0,.05,2.4,4.4,'rect','bronze'),(-3.6,3.2,.9,2,'round'),(3.6,3.2,.9,2,'round')],tv,frame=tb,th=.8)
        for i in(1,2,3): b.bays(R[i],R[(i+1)%4],.35,7.2,3,[(0,3.0,1.0,2.3,'round')],tv,frame=tb,th=.7)
        b.mould(R,2.3,[(0,0),(.12,.05),(.12,.25),(0,.3)],tb); b.cornice(R,6.9,.6,.65,tb,dent=.5)
        for sx in(-1,1):
            for sy in(-1,1): b.cbox(sx*(w/2-.5),sy*(d/2-.5),.35,1.25,1.25,6.4,tv)
        b.hip(R,7.6,3.0,'lead',.35); b.lathe([(.25,0),(.1,.5),(.22,.9),(.08,1.3),(.12,1.7),(.02,2.6)],'bronze',10,z=10.4)
    XT,YT=PX+5.2,PY+5
    tw=[(-XT,-9.6,-pi/2),(-XT,9.6,-pi/2),(-XT,-YT,0),(XT,-YT,0),(XT,-13,pi/2),(XT,13,pi/2),(XT,YT,0),(-XT,YT,0)]
    b.inst(tower,[T(x,y,0,r) for x,y,r in tw])
    # colonnades between towers
    def gal(p,q,ht=5.6,dp=6.5):
        m,L=edge(p,q); n=max(2,round(L/3.1))
        with b.at(m=m):
            b.box(0,-.6,-1,L,dp,.36,tb)
            b.inst(lambda:(b.cbox(0,.6,.36,.7,.7,ht-1.2,tv),b.cbox(0,.6,ht-1.05,.95,.95,.25,tb)),[T(i*L/n) for i in range(n+1)])
            b.box(0,.1,ht-.8,L,dp,ht+.5,tv,True); b.cornice([(0,.1),(L,.1)],ht,.5,.55,tb,closed=False)
            b.box(0,.1,ht+.5,L,dp,ht+.62,'lead')
            with b.at(0,dp-.6,.36): b.wall(L,ht-1.1,.6,[((i+.5)*L/n,1.1,1.1,2.2,'round') for i in range(n)],tv,frame=None)
            with b.at(m=T(L,dp,.36,pi)): b.wall(L,ht-1.1,.4,[((i+.5)*L/n,1.1,1.1,2.2,'round') for i in range(n)],tv)
    # open face (-y local) must look into the plaza
    gal((XT-5.5,-PY-1.5),(-XT+5.5,-PY-1.5)); 
    for sx,(ya,yb) in((-1,(14.6,YT-4.6)),(-1,(-YT+4.6,-14.6)),(1,(18.2,YT-4.6)),(1,(-YT+4.6,-18.2))):
        if sx<0: gal((-PX-1.5,ya),(-PX-1.5,yb)) if False else gal((-PX-1.5,ya),(-PX-1.5,yb))
        else: gal((PX+1.5,yb),(PX+1.5,ya))
    for s in(-1,1): gal((s*XT-s*5.5 if s<0 else 34,PY+1.5),(-34 if s<0 else XT-5.5,PY+1.5)) if False else None
    # Inonu sarcophagus
    b.cbox(0,-PY-1,.3,4.6,2.6,.9,tb); b.cbox(0,-PY-1,1.2,3.2,1.5,1.3,'marble_red')
    # steps to plaza
    b.stairs(-PX-14,0,-1.0,12.8,6,.165,.45,tb,rz=-pi/2)
    # exit stair + flagpole
    b.stairs(PX+30,0,-4.6,24,28,4.6/28,.55,tb,rz=pi/2)
    b.box(PX+8,-12,-6,PX+15,12,0,tb)
    b.cbox(PX+4,0,0,4,4,.7,tb); b.cbox(PX+4,0,.7,2.4,2.4,1.1,tv); b.cyl(PX+4,0,1.8,30.8,.22,'paint_white',14,.058); b.lathe([(0.001,0),(.16,.15),(0.001,.32)],'gold',10,cx=PX+4,z=30.8)
    turkish_flag(b,PX+4.1,0,24.2,4.4)
    # Lion Road
    xr=-PX-14.5; L=262.2
    b.box(xr-L,-6.4,-4.5,xr,6.4,-1.0,tb); 
    n=52
    for k in range(n):
        for j in range(4):
            if b.lod<2: b.box(xr-L+k*L/n+.06,-6.4+j*3.2+.06,-1.0,xr-L+(k+1)*L/n-.06,-6.4+(j+1)*3.2-.06,-.95,cols[(k+j)%2*3])
    for s in(-1,1): b.box(xr-L,s*12-5.4,-4.5,xr,s*12+5.4,-1.05,'limestone_grey'); b.box(xr-L,s*12-5.0,-1.1,xr,s*12+5.0,-.98,'grass')
    def lion():
        b.cbox(0,0,0,1.5,3.0,.4,tb); m='marble'
        sec=[(-1.25,.42,.38,.28),(-1.0,.55,.62,.42),(-.4,.62,.72,.46),(.2,.68,.78,.42),(.7,.85,.95,.42),(1.0,1.05,.8,.36)]
        b.strip([[(w*1.25*math.cos(t),y,.4+zc*.75+h*.5*math.sin(t)+.1) for t in np.linspace(0,tau,12,endpoint=False)][::-1] for y,zc,h,w in sec],m,smooth=70,cap0=True,cap1=True)
        for sx in(-1,1):
            b.strip([[(sx*.36+.17*math.cos(t),y,.55+.16*math.sin(t)) for t in np.linspace(0,tau,8,endpoint=False)][::-1] for y in(.3,1.45)],m,smooth=70,cap0=True,cap1=True)
            b.lathe([(.001,0),(.36,.15),(.42,.45),(.2,.85),(.001,.95)],m,10,cx=sx*.42,cy=-.75,z=.4,smooth=70)
        b.lathe([(.3,0),(.52,.25),(.58,.55),(.46,.85),(.001,1.0)],m,14,cy=1.0,z=.95,smooth=70); b.cbox(0,1.5,1.25,.42,.45,.42,m,True)
        for sx in(-1,1): b.lathe([(.12,0),(.001,.2)],m,6,cx=sx*.3,cy=.95,z=1.85)
    ls=[]
    for k in range(6):
        for d in(-1.5,1.5):
            for s in(-1,1): ls.append(T(xr-L+18+k*43+d,s*8.1,-1.0,0 if s<0 else pi))
    b.inst(lion,[m@T(rz=pi) for m in ls])
    b.stairs(xr-L-26*.4,0,-5.0,12.8,26,4/26,.4,tb,rz=-pi/2)
    for s in(-1,1):
        with b.at(xr-L-3,s*13,-1.0,-pi/2): tower()
    for s in(-1,1): # statue groups
        with b.at(xr-L-14,s*13,-5): 
            b.cbox(0,0,0,4,4,1.2,tb)
            for a in range(3): 
                t=a*tau/3; b.lathe([(.55,0),(.5,1.4),(.62,2.8),(.7,3.6),(.3,4.05),(.36,4.5),(.3,4.85),(.001,5.0)],tv,12,cx=.8*math.cos(t),cy=.8*math.sin(t),z=1.2)
def atakule(b):
    """Shape follows photos: square shaft with chamfered corners, octagonal lower pod, flared bowl, geodesic glass dome, wedge-shaped mall"""
    c,p,g='concrete','concrete_white','glass_silver'
    # mall: rounded wedge, tower stands behind its nose
    def wedge(o=0,k=14):
        from shapely.geometry import Polygon
        M=[(-90.0, 62.3), (-89.5, 59.9), (-85.3, 40.2), (-82.7, 28.2), (-80.3, 16.4), (-79.4, 10.8), (-74.2, 2.1), (-70.7, -9.8), (-66.3, -30.7), (-60.9, -47.7), (-55.2, -58.7), (-48.0, -66.7), (-41.1, -70.6), (-30.2, -70.9), (-18.1, -65.4), (-15.6, -63.4), (17.2, -36.3), (27.0, -33.2), (66.1, 3.3), (78.8, 15.0), (79.0, 15.2), (74.1, 20.3), (68.6, 26.1), (47.0, 20.6), (20.4, 14.7), (-8.9, 15.9), (-35.0, 27.1), (-35.6, 31.2), (-54.6, 45.3), (-70.8, 60.6), (-76.0, 68.4)]  # OpenStreetMap outline, tower at 0,0, x=east y=north
        g=Polygon(M).simplify(.6); g=g.buffer(o,join_style=2) if o else g
        return ccw([tuple(p) for p in g.exterior.coords[:-1]])
    P=wedge(); b.prism(wedge(5),-4,.25,'paving_grey')
    b.prism(wedge(-1.2),0,5.2,'glass_dark'); b.prism(wedge(.5),5.0,6.0,p,bottom=True)
    b.prism(P,6.0,16.0,g); b.prism(wedge(.6),15.9,17.0,'alu',bottom=True); b.prism(wedge(-.4),17.0,17.05,'concrete')
    for q0,q1 in zip(P,P[1:]+P[:1]):
        L=math.dist(q0,q1); n=max(1,round(L/2.6)); m=edge(q0,q1)[0]
        with b.at(m=m):
            for i in range(n): b.box(L*i/n-.07,-.22,6,L*i/n+.07,.05,16,'alu',True)
            for z in(9.3,12.6): b.box(0,-.16,z,L,.05,z+.14,'alu',True)
            if L<4.5: b.box(-.05,-.5,10.2,L+.05,-.2,15.4,'alu_dark')
            for i in range(0,n,3): b.cyl(L*i/n,-.1,.2,5.1,.32,'paint_white',10)
    b.box(-46,-46,17,-22,-26,20.5,p); b.inst(lambda:b.box(-1.5,-1.2,0,1.5,1.2,1.6,'alu',True),[T(x,y,17.05) for x,y in((-55,-20),(-60,0),(-70,30),(30,-18),(45,2),(60,8),(-30,8),(-20,-10))])
    # shaft
    def sq(h,ch,z=None): return [(h,-h+ch),(h,h-ch),(h-ch,h),(-h+ch,h),(-h,h-ch),(-h,-h+ch),(-h+ch,-h),(h-ch,-h)]
    S=sq(4.7,1.5); b.prism(S,0,86,p)
    for i in range(4):
        with b.at(rz=i*pi/2):
            b.box(-1.15,-4.78,17,1.15,-4.6,80,'glass_dark',True)
            for x in(-1.3,1.3): b.box(x-.15,-4.95,17,x+.15,-4.6,80.3,p,True)
            b.inst(lambda:b.box(-1.2,-4.86,0,1.2,-4.6,.18,'alu_dark',True),[T(0,0,17+k*3.5) for k in range(19)])
    for z in np.arange(20,84,8): b.prism(offset(S,.03),z,z+.12,c)
    # lower octagonal pod
    oc=lambda r:ngon(8,r,pi/8); R3=lambda r,z:[(x,y,z) for x,y in oc(r)]
    b.strip([R3(5.3,83.5),R3(10.7,88.2),R3(11.0,88.9),R3(10.4,89.0)],p,smooth=0); b.strip([R3(9.5,88.9),R3(9.9,92.0)],'glass_dark',smooth=0)
    O=oc(9.9)
    for q0,q1 in zip(O,O[1:]+O[:1]):
        L=math.dist(q0,q1)
        with b.at(m=edge(q0,q1)[0]):
            for i in range(6): b.box(L*i/6-.08,-.12,88.9,L*i/6+.08,.3,92.1,'alu',True)
            b.box(0,-.05,90.4,L,.2,90.5,'alu',True)
    b.strip([R3(9.6,91.9),R3(11.5,92.3),R3(11.9,93.6),R3(11.2,93.7),R3(7,93.7)],p,smooth=0); b.balus(oc(11.4),93.7,1.2,'steel',True,pitch=.7)
    b.lathe([(7.2,93.7),(7.2,96.4)],'glass_dark',32,smooth=30)
    # flared bowl, ring balcony, clad band
    b.lathe([(7.0,95.6),(8.2,96.0),(11.6,98.6),(14.1,100.8),(14.5,101.2),(14.5,102.0),(13.6,102.05)],p,64,smooth=28)
    b.inst(lambda:b.beam((8.3,0,95.98),(14.1,0,100.75),.12,.12,c),[T(rz=tau*i/32) for i in range(32)])
    b.balus(ngon(48,14.35),102.0,1.15,'steel',True,pitch=.7)
    b.lathe([(13.3,102.0),(13.45,105.6),(13.7,105.7),(13.7,106.0),(13.3,106.05)],'alu',64,smooth=20); b.inst(lambda:b.box(13.35,-.05,102.1,13.55,.05,105.6,'alu_dark',True),[T(rz=tau*i/64) for i in range(64)])
    # geodesic dome
    Rr,hh=13.3,13.2; dm=lambda e,r=1.0:(max(.001,Rr*r*math.cos(e)),106+hh*r*math.sin(e))
    b.lathe([dm(e,.985) for e in np.linspace(0,pi/2,15)],'glass_dark',56,smooth=40)
    K=8; rows=[]
    for i in range(K+1):
        e=pi/2*i/K; n=[30,30,30,30,30,15,15,5,1][i] ; r,z=dm(e,1.0); rows.append([(r*math.cos(tau*(j+(.5 if i%2 else 0))/n),r*math.sin(tau*(j+(.5 if i%2 else 0))/n),z) for j in range(n)])
    E=set()
    for i in range(K):
        a,d=rows[i],rows[i+1]
        for j in range(len(a)): E.add((a[j],a[(j+1)%len(a)]))
        for x in a:
            near=sorted(d,key=lambda y:math.dist(x,y))[:2 if len(d)>1 else 1]
            for y in near: E.add((x,y))
        for y in d:
            for x in sorted(a,key=lambda x:math.dist(x,y))[:2]: E.add((x,y))
    for x,y in sorted(E):
        if math.dist(x,y)>.05: b.beam(x,y,.17,.17,'paint_white')
    # pyramid mast
    for i in range(4): t=pi/4+i*pi/2; b.beam((1.6*math.cos(t),1.6*math.sin(t),118.8),(.1*math.cos(t),.1*math.sin(t),123),.12,.12,'steel')
    b.cyl(0,0,119,125,.09,'steel',8,.04); b.box(-.8,-.8,120.4,.8,.8,120.5,'steel',True)
def kocatepe(b):
    m='marble'; S=33.5; 
    b.prism(rect(0,-14,112,128),-4,4.6,'limestone_grey',topmat='paving_grey'); b.cornice(rect(0,-14,112,128),3.9,.5,.7,m)
    b.bayring(offset(rect(0,-14,112,128),.08),0,3.8,5,[(0,.05,3.2,3.1,'seg','glass_dark')],'limestone_grey',th=.8,reveal=.06)
    b.stairs(0,-78-14,0,40,30,4.6/30,.47,'marble_grey')
    with b.at(0,12,4.6):
        P=rect(0,0,67,64); hall(b,P,0,17,5.6,[(1.2,2.2,4.2,'rect'),(7,1.7,3.6,'pointed'),(12,1.4,2.8,'pointed')],m,frame='marble_grey')
        _four(b,m,S=33.5,Hw=17,R=12.75,z1=35.2,dome_h=11.4)
        for sx in(-1,1):
            for sy in(-1,1): b.minaret(sx*37,sy*35,0,84,1.9,(.42,.56,.70),m,al=3.5)
        portico(b,(-33,-42),(33,-42),0,11,9,6,m,'marble_grey',depth=9.5)
    # court
    for x in(-1,1):
        p,q=((-33.5,-31.5),(-33.5,-62)) if x>0 else((33.5,-62),(33.5,-31.5))
        portico(b,q,p,4.6,8,5,5,m,'marble_grey') if False else portico(b,p,q,4.6,8,5,5,m,'marble_grey') if False else None
    b.lathe([(4,4.6),(4,5.4),(3.6,5.5)],'marble_grey',16,cy=-55); b.lathe([(3.2,5.4),(3.2,8.5)],'glass',12,cy=-55); b.inst(lambda:b.column(4,.4,'turkish','marble'),[T(4.6*math.cos(tau*i/12),-55+4.6*math.sin(tau*i/12),4.6) for i in range(12)]); b.lathe([(5.4,8.6),(5.5,9.2),(5.2,9.3)],m,24,cy=-55); b.dome(0,-55,9.2,5,3,'lead',32,16,2)
def _four(b,m,S,Hw,R,z1,dome_h,ribs=48,semi=(0,1,2,3),dome='lead',exed=True,dh=4.2,nw=32,corner=True,tower=True,ty=None,semi_h=None,Sy=None,fin=4):
    """central dome with semidomes at given quarter turns, tympana elsewhere"""
    Sy=Sy or S; zs=z1-R*.72; b.prism(rect(0,0,2*R+3,2*R+3),Hw,z1,m,topmat='lead'); b.cornice(rect(0,0,2*R+3,2*R+3),z1-.6,.6,.6,m)
    base2=rect(0,0,min(2*S-3,2*R*2.05),min(2*Sy-3,2*R*2.05)); 
    for q in range(4):
        a=q*pi/2; 
        if q in semi:
            semidome(b,*( (R+.8)*math.cos(a),(R+.8)*math.sin(a)),zs,R*.93,a,semi_h or R*.80,m,dome,nw=11,dh=zs-Hw)
            if exed:
                for s in(-1,1):
                    ca=a+s*.86; cx=(R+.8)*math.cos(a)+R*.80*math.cos(ca); cy=(R+.8)*math.sin(a)+R*.80*math.sin(ca)
                    zz=max(Hw+1.6,zs-R*.36); b.drum(cx,cy,Hw,R*.42,zz-Hw,9,1.0,(zz-Hw)*.6,m,a0=ca-pi/2,a1=ca+pi/2); b.dome(cx,cy,zz,R*.42,R*.36,dome,28,14,0,ca-pi/2,ca+pi/2)
        else: bigarch(b,R,Hw,z1-.2,R+2.1,m,ty or ((9,1.5,2.6),(7,1.5,2.4),(5,1.4,2.0),(3,1.3,1.6)),rz=a+pi/2)
    if tower:
        for sx in(-1,1):
            for sy in(-1,1): turret(b,sx*(R+2.1),sy*(R+2.1),Hw,R*.21,z1-Hw+2.6,m)
    if corner:
        r=min(S,Sy)-R-3; r=min(r/2*1.05,R*.42); 
        for sx in(-1,1):
            for sy in(-1,1): x,y=sx*(S-r-1.6),sy*(Sy-r-1.6); b.drum(x,y,Hw,r,2.4,12,.9,1.4,m); b.dome(x,y,Hw+2.4,r,r*.82,dome,32,16,2.2)
    maindome(b,z1,R,dome_h,nw,dh,m,ribs,fin,dome=dome)
def tbmm(b):
    """Plan from the OpenStreetMap outline; north front with the pier portico from photos"""
    from shapely.geometry import Polygon
    m='stone_ankara'; g='limestone_grey'; e='travertine_beige'
    M=[(-134.9, -36.5), (-121.5, -39.5), (-118.2, -25.0), (-68.5, -36.0), (-71.3, -48.7), (-71.7, -50.6), (-53.0, -54.8), (-57.9, -76.9), (-73.5, -73.5), (-79.0, -75.2), (-83.9, -78.7), (-87.9, -83.9), (-90.2, -90.5), (-90.6, -95.1), (-87.6, -103.7), (-83.2, -109.0), (-77.0, -113.1), (-67.2, -115.2), (-70.3, -129.0), (-58.6, -131.6), (-61.5, -144.8), (-45.0, -148.4), (-46.4, -154.6), (-26.8, -158.9), (-25.6, -153.7), (-10.1, -157.1), (-7.2, -144.1), (5.3, -146.9), (9.0, -129.9), (55.9, -140.3), (62.9, -108.8), (15.8, -98.4), (20.8, -76.2), (44.0, -81.3), (47.4, -65.9), (90.7, -75.5), (87.1, -91.7), (104.5, -95.6), (112.1, -61.8), (49.4, -48.0), (51.8, -36.9), (58.8, -6.0), (86.7, -12.2), (84.4, -22.7), (102.1, -26.6), (107.9, -0.5), (61.5, 9.8), (59.6, 1.1), (43.5, 4.7), (41.6, -3.6), (34.8, -33.2), (29.7, -57.2), (13.9, -53.7), (14.9, -49.2), (-36.2, -37.9), (-37.1, -41.8), (-54.4, -38.0), (-49.2, -14.5), (-42.5, 15.1), (-40.9, 22.4), (-55.8, 25.7), (-53.2, 37.3), (-98.7, 47.3), (-105.2, 18.4), (-60.5, 8.5), (-64.8, -11.0), (-67.2, -21.4), (-128.5, -7.8)]  # metres east, north
    h=math.radians(13.1); f=lambda E,N:((E+12)*-math.cos(h)+(N+60)*math.sin(h),-((E+12)*math.sin(h)+(N+60)*math.cos(h)))
    G=Polygon([f(*p) for p in M]).buffer(.4,join_style=2).buffer(-.4,join_style=2).simplify(.5); P=ccw([tuple(p) for p in G.exterior.coords[:-1]])
    xs=[p[0] for p in P]; ys=[p[1] for p in P]; b.prism([(min(xs)-10,min(ys)-14),(max(xs)+10,min(ys)-14),(max(xs)+10,max(ys)+10),(min(xs)-10,max(ys)+10)],-4,.3,g,topmat='paving_grey')
    H=15.2; r3=[(0,1.2,1.8,2.8,'rect'),(0,5.6,1.8,3.2,'rect'),(0,10.6,1.8,2.4,'rect')]
    b.prism(offset(P,.4),-1,1.6,g); b.bayring(P,1.6,H,5.2,r3,m,frame=e,th=.7,mull=(2,3)); b.cornice(P,H+1.0,1.1,.9,e); b.prism(P,H+1.55,H+1.85,'lead',topmat='concrete')
    # inner storey set back from the edge
    I=G.buffer(-5,join_style=2); I=max(getattr(I,'geoms',[I]),key=lambda q:q.area); Q=ccw([tuple(p) for p in I.simplify(.5).exterior.coords[:-1]]); b.prism(Q,H+1.8,H+4.6,m,topmat='lead')
    # central block and portico
    cx,y0,W=2.3,-16.6,26.0; C=[(cx-W,y0),(cx+W,y0),(cx+W,y0+46),(cx-W,y0+46)]
    b.bayring(C,1.6,20.4,5.2,[(0,1.2,2.3,4.4,'rect'),(0,7.4,2.3,5.2,'rect'),(0,14.4,2.3,4,'rect')],m,frame=e,th=.7,mull=(2,3)); b.prism(C,21.9,22.2,'lead')
    b.steps([(cx-W-1,y0-6),(cx+W+1,y0-6),(cx+W+1,y0+2),(cx-W-1,y0+2)],1.6,8,.2,.42,g,down=2)
    b.inst(lambda:(b.cbox(0,0,0,1.7,1.7,.5,e),b.cbox(0,0,.5,1.25,1.6,18.6,m),b.cbox(0,0,19.1,1.6,1.9,.5,e)),[T(x,y0-4.4,1.6) for x in np.linspace(cx-W+1,cx+W-1,12)])
    R=[(cx-W-.4,y0-5.6),(cx+W+.4,y0-5.6),(cx+W+.4,y0+46.4),(cx-W-.4,y0+46.4)]; b.prism(R,21.2,22.6,m,bottom=True); b.cornice(R,22.3,1.5,.8,e); b.prism(offset(R,1.2),23.0,23.35,e,topmat='concrete',bottom=True)
    # assembly chamber roof
    C=rect(cx,38,40,34); b.prism(C,20,30,m,topmat='lead'); b.cornice(C,29.2,.9,1,e); b.bayring(offset(C,.08),24.4,4.4,4.4,[(0,.6,2.4,3.0,'rect','glass_blue')],m,th=.4,reveal=.06,frame=e)
    b.box(cx-12,28,30,cx+12,48,31.8,'glass_blue')
    for i in range(7): b.box(cx-12+i*4-.1,27.9,30,cx-12+i*4+.1,48.1,31.95,'alu')
    for s in(-1,1): b.cyl(cx+s*31,y0-24,0,22,.16,'paint_white',10,.07)
    for s in(-1,1): b.box(cx+s*20-13,y0-52,.3,cx+s*20+13,y0-16,.42,'grass')
def kulliye(b):
    """Presidential Complex main building: three pavilions with wide flared eaves on a dark stone base (shape after photos, 121 x 88 m footprint from OpenStreetMap)"""
    w='plaster_white'; k='basalt'; g='glass_dark'
    b.prism(rect(0,-14,170,150),-5,.3,'limestone_grey',topmat='paving_grey')
    def pav(x,y,sx,sy,H,e,bay):
        P=rect(x,y,sx,sy); b.prism(offset(P,.6),-3,1.2,k); b.bayring(P,1.2,7.4,bay,[(0,1.4,bay*.42,4.2,'rect',g)],k,frame='marble_grey',th=.7,mull=(2,2),sill=False); b.cornice(P,8.0,.7,.6,w)
        b.bayring(P,8.6,H-12.6,bay,[(0,.4,bay*.6,H-13.4,'rect',g)],w,th=.9,frame=None,mull=(3,max(4,int((H-13)/2.1))),sill=False)
        for i in range(4):
            m,L=edge(P[i],P[(i+1)%4],0); n=round(L/bay)
            with b.at(m=m):
                b.inst(lambda:(b.box(-.62,-.95,8.6,.62,0,H-4,w),b.box(-.85,-1.2,8.6,.85,0,9.4,w),b.box(-.85,-1.2,H-5,.85,0,H-4,w)),[T(q*L/n) for q in range(n+1)])
                for q in range(1,4): b.box(0,-.1,8.6+(H-12.6)*q/4,L,.4,9.1+(H-12.6)*q/4,'alu_dark',True)
        # flared eaves with ribs
        O=lambda o,z:[(a,c,z) for a,c in offset(P,o)]
        b.strip([O(.1,H-4.1),O(1.5,H-3.2),O(e*.62,H-1.9),O(e,H-.9),O(e+.15,H-.8),O(e+.15,H-.1)],w,smooth=0); b.prism(offset(P,.3),H-4.2,H-3.9,w,bottom=True)
        for i in range(4):
            m,L=edge(P[i],P[(i+1)%4],0); n=round(L/(bay/2))
            with b.at(m=m): b.inst(lambda:b.beam((0,-1.4,H-3.45),(0,-e+.2,H-1.05),.3,.45,'wood'),[T((q+.5)*L/n) for q in range(n)])
        b.prism(offset(P,e+.3),H-.15,H+.15,'slate',bottom=True); b.hip(offset(P,e-.2),H+.15,2.4,'slate',.2)
    # links and rear office block
    pav(0,-24,30,34,34,5.2,5.0)
    for s in(-1,1):
        pav(s*46.5,-21,26,34,29.5,4.4,4.35)
        L=rect(s*23.4,-14,21,26); b.prism(L,-3,1.2,k); b.bayring(L,1.2,7.4,4.2,[(0,1.4,1.8,4.2,'rect',g)],k,frame='marble_grey',th=.6,mull=(2,2),sill=False); b.bayring(L,8.6,14,4.2,[(0,.6+4.6*q,2.6,3.4,'rect',g) for q in range(3)],w,frame=None,th=.6,mull=(2,2),sill=False); b.cornice(L,21.6,1.0,1.0,w); b.prism(L,22.6,22.8,'slate')
    R=rect(0,24,108,40); b.prism(R,-3,1.2,k); b.bayring(R,1.2,7.4,4.32,[(0,1.4,1.9,4.2,'rect',g)],k,frame='marble_grey',th=.6,mull=(2,2),sill=False); b.bayring(R,8.6,14,4.32,[(0,.6+4.6*q,2.6,3.4,'rect',g) for q in range(3)],w,frame=None,th=.6,mull=(2,2),sill=False); b.cornice(R,21.6,2.2,1.0,w); b.prism(offset(R,1.6),22.4,22.8,'slate')
    b.prism(rect(0,4,60,24),1,22.6,w,topmat='slate')
    # entrance: colonnade, doors, stairs, emblem
    b.steps([(-20,-52),(20,-52),(20,-41),(-20,-41)],1.3,8,.16,.42,'marble_grey',down=1.5)
    b.inst(lambda:(b.cbox(0,0,0,1.5,1.5,.5,w),b.cyl(0,0,.5,6.3,.55,w,14),b.cbox(0,0,6.3,1.6,1.6,.5,w)),[T(x,-45.5,1.3) for x in np.linspace(-13.5,13.5,6)]); b.box(-15,-46.6,8.1,15,-41,9.2,w); b.balus([(-15,-46.4),(15,-46.4)],9.2,1.1,w,False,pitch=1.2)
    b.lathe([(.001,0),(1.7,.05),(1.7,.3),(.001,.45)],'gold',28,cz=0) if 0 else b.inst(lambda:b.lathe([(1.75,0),(1.75,.25),(0,.35)],'gold',28),[T(0,-41.9,28.2)@T(0,0,0) @ np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])])
    for s in(-1,1): b.box(s*36-9,-47,.3,s*36+9,-40,1.1,'grass')
def ngon3(n,r,z,a=None): return [(x,y,z) for x,y in ngon(n,r,pi/n if a is None else a)]
ALL=dict(anitkabir=anitkabir,atakule=atakule,kocatepe_mosque=kocatepe,tbmm=tbmm,presidential_complex=kulliye)
