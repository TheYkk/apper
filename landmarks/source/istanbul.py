from ottoman import *
from ankara import _four
def court(b,x0,x1,y0,y1,H,nx,ny,d,mat,col,z=0,gate=True,walls=True,gh=1.5):
    """arcaded courtyard; hall side is y1 (portico there is taller and handled by caller)"""
    b.prism([(x0-1,y0-1),(x1+1,y0-1),(x1+1,y1),(x0-1,y1)],z-4,z+.3,'limestone_grey',topmat='marble_grey')
    P=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    rows=[(0,1.3,1.5,2.6,'rect'),(0,H*.6,1.1,1.9,'round')]
    m=mat
    b.bays(P[0],P[1],z,H+.2,nx,rows,m,frame='marble_grey',th=.6); b.bays(P[1],P[2],z,H+.2,ny,rows,m,frame='marble_grey',th=.6); b.bays(P[3],P[0],z,H+.2,ny,rows,m,frame='marble_grey',th=.6)
    # inner arcades look into the court
    portico(b,(x1-d,y0+d),(x0+d,y0+d),z,H,nx-2,d-.3,m,col)
    portico(b,(x1-d,y1),(x1-d,y0+d),z,H,ny-1,d-.3,m,col); portico(b,(x0+d,y0+d),(x0+d,y1),z,H,ny-1,d-.3,m,col)
    for sx in(x0+d/2,x1-d/2): b.dome(sx,y0+d/2,z+H+.2,d*.42,d*.3,'lead',24,fin=1)
    for a,c in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x0,y1),(x0,y0))): b.cornice([a,c],z+H-.2,.5,.5,m,closed=False)
    if gate:
        w=d*1.35; gatehouse(b,(x0+x1)/2,y0-1.6,w,H*gh,d*.9,0,m,w*.34,H*.62); b.dome((x0+x1)/2,y0+d*.2,H*gh+z,d*.4,d*.34,'lead',24,fin=1.6)
        for X,r in((x1+1.4,pi/2),(x0-1.4,-pi/2)): gatehouse(b,X,(y0+y1)/2+d,w*.85,H*1.25,d*.6,r,m,w*.3,H*.55)
    # sadirvan
    cx,cy=(x0+x1)/2,(y0+y1)/2; b.lathe([(3.1,z+.3),(3.1,z+1.6),(2.9,z+1.7),(2.9,z+2.6)],'marble',12,cx=cx,cy=cy,smooth=0)
    b.inst(lambda:b.column(3.4,.35,'turkish',col,0,12),[T(cx+3.5*math.cos(tau*i/6+.5),cy+3.5*math.sin(tau*i/6+.5),z+.3) for i in range(6)]); b.lathe([(3.9,z+3.7),(4,z+4.5),(3.7,z+4.6)],mat,12,cx=cx,cy=cy,smooth=0); b.dome(cx,cy,z+4.6,3.6,2,'lead',24,12,1.4)
def sidegal(b,x,y0,y1,z,H,n,d,s,mat='limestone'):
    p,q=((x,y1),(x,y0)) if s<0 else((x,y0),(x,y1)); portico(b,p,q,z,H,n,d,mat,'marble_grey') if False else None
    m,L=edge(p,q,z); w=L/n
    with b.at(m=m):
        for lv,(zz,hh) in enumerate(((0,H*.55),(H*.55,H*.45))):
            b.inst(lambda:b.wall(w,hh,.7,[(w/2,.02 if lv==0 else 1.0,w*.72,hh*.86-(0 if lv==0 else 1),'pointed',None)],mat,back=True,arc=8),[T(i*w,-d,zz) for i in range(n)])
        for X in(0,L): b.box(X-.4,-d,0,X+.4,0,H,mat)
        b.box(0,-d,H*.55-.2,L,0,H*.55,mat,True); b.box(0,-d,H-.1,L,0,H,mat,True)
        b.mesh([(-.5,-d-.6,H),(L+.5,-d-.6,H),(L+.5,0,H+1.4),(-.5,0,H+1.4)],[(0,1,2),(0,2,3)],'lead'); b.box(-.5,-d-.6,H-.25,L+.5,-d+.1,H,mat,True)
def blue_mosque(b):
    m='limestone_grey'; S=26.5
    b.prism(rect(0,-28,78,136),-4,.4,m,topmat='paving_grey')
    with b.at(0,8,.4):
        P=rect(0,0,2*S,2*S); hall(b,P,0,15.5,4.8,[(1.4,1.6,3,'rect'),(6,1.5,3,'pointed'),(10.8,1.3,2.6,'pointed')],m)
        _four(b,m,S,15.5,11.75,30.2,9.6,nw=28)
        for s in(-1,1): sidegal(b,s*S,-S+4,S-4,0,12,9,4.6,s,m)
        portico(b,(-S,-S-7),(S,-S-7),0,10.5,9,7,m,'marble_grey')
    court(b,-26.5,26.5,-77,-25.4,9.2,9,8,5.9,m,'marble_grey',.4)
    for sx in(-1,1):
        b.minaret(sx*28.6,-17,.4,63.5,1.75,(.42,.55,.68),m); b.minaret(sx*28.6,36,.4,63.5,1.75,(.42,.55,.68),m); b.minaret(sx*28.6,-76,.4,55,1.6,(.46,.62),m)
def suleymaniye(b):
    m='limestone'; S=29.5
    b.prism(rect(0,-22,96,150),-5,.4,m,topmat='paving')
    with b.at(0,10,.4):
        P=rect(0,0,59,58); hall(b,P,0,17,5.3,[(1.4,1.8,3.2,'rect'),(6.6,1.6,3.2,'pointed'),(12,1.3,2.6,'pointed')],m)
        _four(b,m,29.5,17,13.25,38.5,11.2,semi=(1,3),nw=32,Sy=29,ty=((7,1.7,3.2),(7,1.7,3.0),(5,1.6,2.8),(3,1.5,2.4)),corner=False)
        for sx in(-1,1): # five alternating side domes
            for y,r in((-22.5,4.6),(-11.6,3.6),(0,4.9),(11.6,3.6),(22.5,4.6)): b.drum(sx*(29.5-6.4),y,17,r,1.8,12,.8,1.1,m); b.dome(sx*(29.5-6.4),y,18.8,r,r*.8,'lead',32,16,1.8)
            sidegal(b,sx*29.5,-24,24,0,12.5,11,4.8,sx,m)
            for y in(-8.5,8.5): b.box(sx*18.2-1.8,y-1.1,17,sx*18.2+1.8,y+1.1,27,m); b.hip(rect(sx*18.2,y,3.6,2.2),27.1,1.3,'lead',.2)
        portico(b,(-29,-36.5),(29,-36.5),0,12,9,7.4,m,'marble_grey')
    court(b,-29,29,-73,-26.5,9.6,9,7,6.4,m,'marble_grey',.4,gh=1.75)
    for sx in(-1,1): b.minaret(sx*31,-20.5,.4,73.5,2.0,(.40,.54,.68),m); b.minaret(sx*31,-73,.4,53.5,1.7,(.45,.62),m)
def camlica_mosque(b):
    m='marble'; S=36
    b.prism(rect(0,-22,190,200),-5,3,'limestone_grey',topmat='paving_grey'); b.cornice(rect(0,-22,190,200),2.3,.5,.7,m)
    b.stairs(0,-122-8,0,60,18,3/18,.44,'marble_grey')
    with b.at(0,20,3):
        P=rect(0,0,72,72); hall(b,P,0,24,6,[(1.5,2.4,5,'rect'),(9,2,4.6,'pointed'),(16.5,1.8,4,'pointed')],m,frame='marble_grey')
        _four(b,m,36,24,17,52,14.5,nw=36,dh=5.5)
        for s in(-1,1): sidegal(b,s*36,-30,30,0,15,11,6,s,m)
        portico(b,(-36,-45.5),(36,-45.5),0,15,9,9.5,m,'marble_grey')
    b_=b
    with b.at(0,0,3): court(b,-36,36,-88,-25.5,11.5,11,9,6.5,m,'marble_grey',0,gh=1.8)
    for sx in(-1,1):
        for y in(-14,54): b.minaret(sx*39,y,3,104,2.3,(.40,.54,.68),m,al=3.5)
        b.minaret(sx*39,-88,3,87,2.0,(.45,.62),m,al=3.2)
def hagia_sophia(b):
    m='plaster_salmon'; R=15.9; lm='limestone'
    b.prism(rect(0,-6,104,122),-4,.3,'limestone_grey',topmat='paving_grey')
    # aisles/galleries block 70 x 74, main axis along y (front = west/narthex at -y)
    P=rect(0,0,70,74); hall(b,P,0,21,6.4,[(1.6,1.9,4,'round'),(8.6,2.0,4.2,'round'),(15,1.9,3.6,'round')],m,frame=None,corn=.8)
    N=rect(0,-41.5,70,10); hall(b,N,0,14,7,[(1.2,2.2,4.6,'rect'),(8.2,1.8,3.6,'round')],m,frame=None); b.hip(N,14.1,2.2,'lead',.5)
    N=rect(0,-49,62,6); hall(b,N,0,7.5,6.9,[(.1,2.2,4.4,'rect','wood')],m,frame='marble_grey'); 
    # sloping gallery roofs
    for s in(-1,1): b.mesh([(s*35,-37,21.1),(s*35,37,21.1),(s*18,37,25.5),(s*18,-37,25.5)],[(0,1,2),(0,2,3)] if s>0 else [(0,2,1),(0,3,2)],'lead'); 
    for s in(-1,1):
        b.box(s*18-.15,-36.95,21,s*18+.15,36.95,25.5,m)
    for y,f in((-37,0),(37,1)):
        for s in(-1,1): b.mesh([(s*35,y,21),(s*18,y,25.5),(s*18,y,21)],[(0,1,2)] if (s>0)!=bool(f) else [(0,2,1)],m)
    # base cube with corner buttress towers
    q=rect(0,0,2*R+4.5,2*R+4.5); b.prism(q,21,41.2,m,topmat='lead'); b.cornice(q,40.4,.7,.8,m)
    for sx in(-1,1):
        for sy in(-1,1):
            x,y=sx*(R+7.2),sy*(R-1.8); 
            b.box(x-6.4,y-3.4,21,x+6.4,y+3.4,36,m); b.cornice(rect(x,y,12.8,6.8),35.3,.5,.7,m); b.mesh([(x-6.4,y-3.4,36.05),(x+6.4,y-3.4,36.05),(x+6.4,y+3.4,36.05),(x-6.4,y+3.4,36.05),(x-sx*6.4,y-3.4,40),(x-sx*6.4,y+3.4,40)],[(0,1,5),(0,5,4),(1,2,5),(3,0,4),(3,4,5),(2,3,5)] if sx<0 else [(1,0,4),(0,3,5),(0,5,4),(1,4,5),(1,5,2),(2,5,3)],'lead')
            turret(b,sx*(R+12.2),y,36,1.5,2.6,m,fin=1)
    for rz in(0,pi): bigarch(b,R,24,40.8,R+2.9,m,((7,1.6,3.4),(5,1.8,3.8)),t=3.2,rz=rz+pi/2)
    # semi domes E/W with exedrae
    for a in(pi/2,-pi/2):
        semidome(b,0,math.sin(a)*(R+2),30.5,R*.98,a,R*.80,m,'lead',nw=9,dh=9.5,ow=1.8,oh=3.0,butt=1.2)
        for s in(-1,1): 
            ca=a+s*.95; cx=R*.92*math.cos(ca); cy=math.sin(a)*(R+2)+R*.92*math.sin(ca); b.drum(cx,cy,21,R*.46,5,9,1.3,2.8,m,a0=ca-pi/2,a1=ca+pi/2); b.dome(cx,cy,26,R*.46,R*.36,'lead',32,12,0,ca-pi/2,ca+pi/2)
    # apse
    b.drum(0,37,0,6.5,20,7,2.2,5,m,a0=0,a1=pi,oz=12.5); b.dome(0,37,20,6.5,4.5,'lead',32,12,0,0,pi)
    # 40 windowed dome
    b.drum(0,0,41.2,R+1.0,4.2,40,1.35,3.0,m,butt=1.5); b.dome(0,0,45.2,R+.5,10.2,'lead',80,40,0); b.crescent(0,0,55.3,4.5)
    # flying buttresses on west
    for x in(-24,-8,8,24): b.box(x-1.3,-50.5,0,x+1.3,-46,12,m); b.box(x-1.2,-47,12,x+1.2,-40,16,m)
    for sx in(-1,1):
        for y in(-22,0,22): b.box(sx*35-(0 if sx>0 else 6),y-2.4,0,sx*35+(6 if sx>0 else 0),y+2.4,17,m); 
    # minarets: 1 brick, 3 stone
    b.minaret(37.5,41,0,60,2.4,(.60,),'brick',0,al=2.2); b.minaret(-37.5,41,0,60,2.1,(.60,),lm,14,al=2.2); 
    for s in(-1,1): b.minaret(s*37.5,-46,0,60,2.9,(.58,),lm,18,base=16,al=2.2,sq=9)
    # tombs
    for x,y,r in((44,-22,6.5),(44,-4,7.5),(45,14,5.5)): P=ngon(8,r,pi/8,x,y); b.bayring(P,0,9,99,[(0,1,1.3,2.6,'rect'),(0,5,1.2,2.4,'pointed')],'marble_grey'); b.cornice(P,8.5,.5,.5,'marble'); b.dome(x,y,9,r*.98,r*.8,'lead',32,16,1.6)
def ortakoy(b):
    m='limestone'; w='marble'
    b.prism(rect(0,-3,30,46),-4,.8,'limestone_grey',topmat='paving_grey')
    R=6.1; q=rect(0,8,13.8,13.8)
    with b.at(0,8,.8):
        P=rect(0,0,13.8,13.8)
        for i in range(4):
            m_,L=edge(P[i],P[(i+1)%4])
            with b.at(m=m_):
                b.wall(L,18.5,1.0,[(L/2+k*3.3,2.2,2.3,6.0,'round') for k in(-1,0,1)]+[(L/2+k*3.3,10.2,2.3,5.2,'round') for k in(-1,0,1)],m,frame=w,mull=(4,8),reveal=.45)
                b.inst(lambda:(b.column(8.2,.55,'corinthian',w,0,16),b.box(-.45,-.45,8.2,.45,.6,9.2,w,True)),[T(L/2+k*3.3,-.35,.9) for k in(-1.5,-.5,.5,1.5)])
                b.inst(lambda:b.column(6.4,.5,'corinthian',w,0,16),[T(L/2+k*3.3,-.35,10.1) for k in(-1.5,-.5,.5,1.5)])
                b.box(1.3,-.8,16.5,L-1.3,0,17.3,w,True)
                # curved baroque pediment
                a=[(L/2+(L/2-.4)*math.cos(t),17.6+3.6*math.sin(t)) for t in np.linspace(0,pi,21)]; v,t,r=tri2d(a); b.mesh(np.c_[v[:,0],np.full(len(v),-.15),v[:,1]],t,m); b.strip([np.c_[r[0][:,0],np.full(len(r[0]),y),r[0][:,1]] for y in(1.6,-.15)],w,flat_uv=True)
        for z in(.2,9.2): b.cornice(P,z,.55,.6,w,dent=.5)
        b.prism(P,18.4,18.5,'lead')
        for sx in(-1,1):
            for sy in(-1,1):
                x,y=sx*6.9,sy*6.9; b.prism(rect(x,y,2.6,2.6),0,21,m); 
                for z in(9.2,17.5,20.6): b.cornice(rect(x,y,2.6,2.6),z,.4,.5,w)
                b.lathe([(1.2,21),(1.25,22.5),(1.5,22.8),(1.2,23.3),(.8,24.4),(.25,25.2),(.001,26)],w,16,cx=x,cy=y)
        b.drum(0,0,21,R+.35,3.4,16,1.3,2.2,m,butt=.5); b.dome(0,0,24.3,R+.2,R*.98,'plaster_grey',64,24,2.6)
    # sultan's lodge wings
    for s in(-1,1): P=rect(s*7.2,-9.5,8.5,16); b.bayring(P,.8,10.5,3.2,[(0,1.1,1.5,3,'rect'),(0,6,1.5,3,'round')],m,frame=w,th=.5); b.cornice(P,6,.35,.4,w); b.cornice(P,10.8,.6,.6,w,dent=.4); b.prism(P,11.3,11.4,'lead'); b.balus(P,11.4,1,w,True)
    P=rect(0,-8,6,13); b.bayring(P,.8,8.8,3,[(0,1.1,1.5,3,'rect'),(0,5.2,1.5,2.6,'round')],m,frame=w,th=.5); b.cornice(P,9.1,.5,.5,w); b.prism(P,9.5,9.6,'lead')
    for s in(-1,1): b.stairs(s*2.2,-17.5,.8,3.4,8,.16,.35,'marble_grey') 
    for s in(-1,1): b.minaret(s*9.6,-1.2,.8,41,.95,(.72,),m,12,base=20,al=1.8)
def ringwin(b,r,z,h,n,w,kind='round',mat='limestone',glass='dark',off=0,arcb=True,x=0,y=0):
    """windows with stone surrounds placed on a round tower"""
    def f():
        a=arch(w,h,kind,10); e=arch(w*1.45,h+w*.25,kind,10)
        for o,d,mt in((e,.10,mat),(a,.14,glass)):
            v,t,rg=tri2d(o); b.mesh(np.c_[v[:,0],np.full(len(v),-d),v[:,1]],t,mt); b.strip([np.c_[rg[0][:,0],np.full(len(rg[0]),yy),rg[0][:,1]] for yy in(.3,-d)],mt,flat_uv=True)
    b.inst(f,[T(x+r*math.sin(tau*(i+off)/n),y-r*math.cos(tau*(i+off)/n),z,tau*(i+off)/n) for i in range(n)])
def galata(b):
    m='rubble'; g='limestone_grey'
    b.prism(ngon(40,13.5),-4,.4,g,topmat='paving_grey'); b.lathe([(8.9,.4),(8.7,1.6),(8.35,2)],g,48)
    b.lathe([(8.25,0),(8.22,20),(8.15,43.5)],m,64)
    for z,p in((15.2,.25),(36.4,.35),(42.9,.5)): b.lathe([(8.15,z),(8.2+p,z+.3),(8.2+p,z+.75),(8.15,z+1)],g,64)
    ringwin(b,8.18,10.5,1.9,8,.9,'round',g); ringwin(b,8.18,18,1.9,12,.9,'round',g); ringwin(b,8.18,24,1.9,12,.9,'round',g,off=.5); ringwin(b,8.18,30,1.9,12,.9,'round',g)
    ringwin(b,8.12,38,3.2,14,1.9,'round','brick','glass_dark')
    # gallery level with big arches + balcony
    b.lathe([(8.15,43.4),(9.4,44.2),(9.6,44.3),(9.6,44.65),(7.4,44.7)],g,64)
    b.lathe([(9.42,45.75),(9.5,45.75),(9.5,45.85),(9.42,45.85)],'iron_brown',64); b.inst(lambda:b.box(9.43,-.025,44.65,9.49,.025,45.8,'iron_brown'),[T(rz=tau*i/120) for i in range(120)])
    P=ngon(14,7.75); b.bayring(P,44.65,5.4,99,[(0,.2,2.2,4.2,'round','glass_dark')],m,th=.7,frame='brick',mull=None); b.cornice(P,49.4,.7,.7,g)
    b.lathe([(8.7,50),(8.75,50.3),(8.3,50.5),(3.95,56.9),(1.5,61.2),(1.4,61.3)],'lead',64,smooth=20)
    b.inst(lambda:b.tube([(8.32,0,50.55),(3.97,0,56.95),(1.52,0,61.25)],.07,'lead',4,caps=False),[T(rz=tau*i/36) for i in range(36)])
    b.inst(lambda:(b.box(6.6,-.55,51.6,8.0,.55,52.9,'lead'),b.box(7.95,-.4,51.7,8.05,.4,52.8,'dark'),b.mesh([(8.1,-.7,52.9),(8.1,.7,52.9),(8.1,0,53.7),(5.8,0,53.7),(6.2,-.7,52.9),(6.2,.7,52.9)],[(0,1,2),(0,2,3),(0,3,4),(1,5,3),(1,3,2)],'lead')),[T(rz=tau*(i+.5)/8) for i in range(8)])
    b.lathe([(1.5,61.2),(1.5,62),(1.0,62.1),(1.0,62.9),(1.2,63),(.2,64.6),(.06,64.8)],'lead',16); b.crescent(0,0,64.7,2.3)
    b.stairs(0,-12.6,.4,3.2,14,.17,.31,g); b.box(-1.6,-9.2,.4,1.6,-7.5,6.4,g); b.box(-.95,-9.3,2.8,.95,-9.15,5.4,'wood'); b.gable(-1.6,-9.2,1.6,-7.6,6.4,.9,g,g,.25,.2)
def maidens(b):
    g='limestone_grey'; w='plaster_white'
    isl=[(24*math.cos(t)*(1+.05*math.sin(5*t)),15.5*math.sin(t)*(1+.05*math.cos(4*t))) for t in np.linspace(0,tau,40,endpoint=False)]
    b.strip([[(x*1.12,y*1.12,-4) for x,y in isl],[(x*1.05,y*1.05,.4) for x,y in isl],[(x,y,1.7) for x,y in isl]],'rock',smooth=20); b.prism(isl,1.6,1.75,g,topmat='paving_grey')
    rng=np.random.RandomState(3)
    def rock(): b.strip([[(math.cos(t)*r*(1+.25*math.sin(3*t+k)),math.sin(t)*r,z) for t in np.linspace(0,tau,7,endpoint=False)] for k,(r,z) in enumerate(((1,-.6),(1.1,.1),(.7,.7),(.2,.95)))],'rock',smooth=20,cap1=True)
    b.inst(rock,[T(26*math.cos(t)*1.02,16.8*math.sin(t)*1.02,rng.uniform(-.4,.5),rng.uniform(0,6),rng.uniform(.8,1.7)) for t in np.linspace(0,tau,60,endpoint=False)])
    # low fort building
    P=rect(-5,0,19,17); b.bayring(P,1.7,6.2,3.2,[(0,1.4,1.5,2.7,'round')],w,frame=g,th=.6); b.cornice(P,7.4,.5,.5,g); b.prism(P,7.7,7.9,g,topmat='paving'); b.merlons(P,7.9,1.1,1.0,.5,w)
    P=rect(9.5,0,10,12); b.bayring(P,1.7,5,2.5,[(0,1.2,1.3,2.5,'round')],w,frame=g,th=.5); b.cornice(P,6.3,.4,.4,g); b.hip(P,6.7,2.2,'rooftile',.7)
    # tower
    Q=rect(-2,0,8.4,8.4); b.bayring(Q,7.8,9.2,4.2,[(0,1.2,1.2,2.4,'round'),(0,5.2,1.2,2.4,'round')],w,frame=g,th=.5); b.cornice(Q,16.4,.9,.8,g); 
    b.balus(offset(Q,.75),17.2,1.1,g,True); 
    P=ngon(8,3.5,pi/8,-2,0); b.prism(offset(Q,.9),17.0,17.2,g); b.bayring(P,17.2,4.4,99,[(0,.4,1.7,3.3,'round')],w,frame=g,th=.35); b.cornice(P,21.2,.8,.6,g)
    b.dome(-2,0,21.8,3.9,2.6,'lead',32,16); b.lathe([(1.0,24.2),(1.0,25.6),(1.25,25.8),(.8,26.8),(.15,27.4)],'lead',12,cx=-2); b.cyl(-2,0,27.3,34,.09,'paint_white',8,.04)
    turkish_flag(b,-1.92,0,31.4,2.1)
    b.box(20,-3,-3,33,3,1.2,g); 
    b.lathe([(1.1,1.7),(1.0,6.5),(1.3,6.7),(1.3,7),(.9,7.1),(.9,8.6),(1.1,8.7),(.1,9.6)],'paint_white',14,cx=20,cy=-7)
ALL=dict(hagia_sophia=hagia_sophia,blue_mosque=blue_mosque,suleymaniye_mosque=suleymaniye,camlica_mosque=camlica_mosque,ortakoy_mosque=ortakoy,galata_tower=galata,maidens_tower=maidens)
