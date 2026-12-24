from ottoman import *
from istanbul import ringwin
def palace_bay(b,p,q,z,n,floors,mat,trim,pil=True,order='corinthian',pw=.7,th=.7,frame=None):
    """floors: list of (height, w, h, kind). pilaster order + cornices per floor"""
    m,L=edge(p,q); w=L/n; 
    for H,ww,hh,k in floors:
        with b.at(m=m):
            with b.at(0,0,z):
                b.inst(lambda:b.wall(w,H,th,[(w/2,H*.16,ww,hh,k)],mat,frame=frame or trim,mull=(2,4),arc=10),[T(i*w) for i in range(n)])
                if pil: b.inst(lambda:(b.box(-pw/2,-.28,0,pw/2,0,.5,trim),b.box(-pw*.4,-.2,.5,pw*.4,0,H-1.3,trim),b.box(-pw*.55,-.32,H-1.3,pw*.55,0,H-.75,trim)),[T(i*w) for i in range(n+1)])
                b.cornice([(0,0),(L,0)],H-.75,.6,.75,trim,dent=.5,closed=False)
                if b.lod==0: b.inst(lambda:(b.box(-ww*.7,-.3,0,ww*.7,0,.22,trim,True),b.mesh([(-ww*.72,-.3,.0),(ww*.72,-.3,0),(0,-.3,ww*.32),(-ww*.72,0,0),(ww*.72,0,0),(0,0,ww*.32)],[(0,1,2),(0,2,5),(0,5,3),(1,4,5),(1,5,2)],trim)) if k=='rect' else b.box(-.18,-.3,-.3,.18,0,.3,trim,True),[T((i+.5)*w,0,H*.16+hh+.25) for i in range(n)])
        z+=H
    return z
def pal_block(b,poly,z,pitch,floors,mat,trim,roof='lead',balus=True,bp=.8,**k):
    for i in range(len(poly)):
        p,q=poly[i],poly[(i+1)%len(poly)]; zz=palace_bay(b,p,q,z,max(1,round(math.dist(p,q)/pitch)),floors,mat,trim,**k)
    b.prism(poly,zz-.1,zz+.12,trim,topmat=roof)
    if balus: b.balus(poly,zz+.1,1.25,trim,True,pitch=bp,post=pitch)
    return zz
def dolmabahce(b):
    m='stone_cream'; w='marble_warm'
    b.prism(rect(0,6,292,66),-5,.6,'limestone_grey',topmat='paving'); b.balus([(-146,-26.6),(-6,-26.6)],.6,1.1,w,pitch=.6); b.balus([(6,-26.6),(146,-26.6)],.6,1.1,w,pitch=.6)
    F=[(7.2,1.6,4.2,'rect'),(8,1.6,5,'round')]
    # ceremonial hall in the centre
    P=rect(0,8,46,48); zz=pal_block(b,P,.8,5.1,[(9.6,2.1,6.2,'rect'),(10.4,2.1,7,'round')],m,w)
    Q=rect(0,8,43,45); b.prism(Q,zz,zz+8.6,m,topmat='lead'); b.cornice(Q,zz+7.7,1.1,1.0,w,dent=.7); b.bayring(offset(Q,.08),zz+.8,6.6,5.1,[(0,.8,2.0,4.6,'round')],m,frame=w,th=.4,reveal=.06)
    b.hip(rect(0,8,36,38),zz+8.65,2.6,'lead',.4); b.balus(Q,zz+8.6,1.5,w,True,pitch=.9); b.inst(lambda:b.lathe([(.55,0),(.55,1.6),(.8,1.8),(.35,2.3),(.6,3.0),(.45,3.7),(.001,4.5)],w,10),[T(x,y,zz+8.6) for x in np.linspace(-21,21,8) for y in(-14.2,30.2)]+[T(x,y,zz+8.6) for x in(-21,21) for y in np.linspace(-7,23,5)]); b.inst(lambda:b.column(8.4,1.0,'corinthian',w,0,16),[T(x,-15.0,zz-.1) for x in np.linspace(-20.4,20.4,8)]); 
    for i in(-1,1):
        for j in(-1,1): None
    # sea front colonnaded projection
    b.inst(lambda:(b.column(9,1,'corinthian',w,0,20),),[T(x,-19.6,.9) for x in np.linspace(-12.5,12.5,6)]); b.inst(lambda:b.column(9.6,.95,'corinthian',w,0,20),[T(x,-19.6,10.4) for x in np.linspace(-12.5,12.5,6)])
    b.box(-13.8,-20.4,9.4,13.8,-15.9,10.4,w,True); b.box(-13.8,-20.4,20,13.8,-15.9,21,w,True); b.balus([(-13.8,-15.9),(-13.8,-20.4),(13.8,-20.4),(13.8,-15.9)],21,1.3,w,pitch=.8); b.stairs(0,-25,.6,24,6,.1,.35,w)
    # Selamlik (left) and Harem (right): articulated blocks
    for s in(-1,1):
        xs=[(24,58,12),(58,84,17),(84,112,11),(112,140,17)]
        for a,c,d in xs:
            x0,x1=sorted((s*a,s*c)); pal_block(b,[(x0,8-d-(4 if d>12 else 0)),(x1,8-d-(4 if d>12 else 0)),(x1,8+d),(x0,8+d)],.8,4.4,F,m,w)
            for i in range(3): b.cbox(x0+(x1-x0)*(i+.5)/3,10,16,1.4,1,3.2,m)
            Q=[(x0+3,8-d+3),(x1-3,8-d+3),(x1-3,5+d),(x0+3,5+d)]; b.hip(Q,16.2,2.6,'lead',.2)
        for a in(71,126):
            b.inst(lambda:b.column(6.9,.75,'corinthian',w,0,16),[T(s*a+x,-14.6,.9) for x in np.linspace(-6,6,4)]+[T(s*a+x,-14.6,8.2) for x in np.linspace(-6,6,4)])
            for z in(7.4,15): b.box(s*a-6.8,-15.2,z,s*a+6.8,-12.9,z+.8,w,True)
            b.gable(s*a-6.8,-15.2,s*a+6.8,-12.8,15.8,2.3,'lead',w,.3,.25)
    b.inst(lambda:(b.cbox(0,0,.6,1.1,1.1,3.6,w),b.cbox(0,0,4.2,1.5,1.5,.35,w),b.lathe([(.35,0),(.55,.4),(.3,.9),(.001,1.4)],w,10,z=4.55)),[T(x,-26.6) for x in np.linspace(-144,144,41) if min(abs(x-c) for c in(-90,-45,0,45,90))>4])
    b.inst(lambda:b.box(-.04,-.04,1.6,.04,.04,3.6,'iron_brown'),[T(x,-26.6) for x in np.arange(-144,144,.6 if b.lod==0 else 2.4) if min(abs(x-c) for c in(-90,-45,0,45,90))>3.2]) if b.lod<2 else None
    # sea gates
    for x in(-90,-45,0,45,90):
        for d in(-2.6,2.6): b.prism(rect(x+d,-26.6,1.5,1.5),.6,5.2,w); b.cornice(rect(x+d,-26.6,1.5,1.5),4.6,.4,.5,w); b.lathe([(.5,5.1),(.75,5.7),(.5,6.4),(.2,7),(.001,7.4)],w,12,cx=x+d,cy=-26.6)
        if x==0: b.tube([(x+2.2*math.cos(t),-26.6,5+2.4*math.sin(t)) for t in np.linspace(0,pi,13)],.25,w,8)
def camlica_tower(b):
    c='paint_white'; ell=lambda a,e,z,rz=0,ph=0,n=64:[(x*math.cos(rz)-y*math.sin(rz),x*math.sin(rz)+y*math.cos(rz),z) for x,y in((a*math.cos(t),a*e*math.sin(t)) for t in np.linspace(0,tau,b.seg(n),endpoint=False))]
    b.prism(ngon(72,58,sy=.85),-5,.3,'limestone_grey',topmat='paving_grey')
    # podium: layered petals
    for i,(a,z0,z1) in enumerate(((44,.3,4.8),(36,5.4,10),(26,10.6,15.5))):
        rz=i*.5; b.strip([ell(a*.94,.72,z0,rz),ell(a*.94,.72,z1,rz)],'glass_dark'); b.strip([ell(a*.95,.72,z1-.2,rz),ell(a*1.06,.72,z1+.1,rz),ell(a*1.07,.72,z1+.8,rz),ell(a*.98,.72,z1+1.1,rz)],'paint_white',cap1=True,cap0=True,smooth=25)
    # facade body: ellipse whose radius and twist change with height
    prof=[(0,17),(12,15.5),(30,12.4),(55,10.6),(85,10.8),(112,12.6),(130,16.5),(142,20.5),(150,22),(165,21.2),(180,18.6),(196,14.6),(210,10.4),(222,7.6)]
    z=np.array([p[0] for p in prof],float); r=np.array([p[1] for p in prof],float)
    from scipy.interpolate import PchipInterpolator as P
    f=P(z,r); lv=np.arange(0,221,4.44); e=.80
    n=lv.size
    for i in range(n-1):
        z0,z1=lv[i],lv[i+1]; a0,a1=f(z0),f(z1); t0,t1=z0/222*1.1,z1/222*1.1; dz=z1-z0
        gm='glass_blue' if 135<z0<200 else 'glass_dark'
        if b.lod==2: b.strip([ell(a0,e,z0,t0),ell(a1,e,z1,t1)],c if i%2 else gm); continue
        k=dz*.64; am=a0+(a1-a0)*.64; tm=t0+(t1-t0)*.64
        b.strip([ell(a0*1.0,e,z0,t0),ell(a0*1.045,e,z0+.25,t0),ell(am*1.035,e,z0+k,tm),ell(am*.985,e,z0+k+.12,tm)],c,smooth=25)
        b.strip([ell(am*.975,e,z0+k-.1,tm),ell(a1*.975,e,z1+.05,t1)],gm)
    b.strip([ell(f(220),e,221,1.1),ell(6.4,e,223,1.1)],c,cap1=True)
    # outriggers: vertical fins that follow the twist
    def fin(ph): 
        pts=[]; 
        for zz in np.linspace(2,218,46): t=zz/222*1.1; a=f(zz)*1.05; x,y=a*math.cos(ph),a*e*math.sin(ph); pts.append((x*math.cos(t)-y*math.sin(t),x*math.sin(t)+y*math.cos(t),zz))
        b.tube(pts,.32,'paint_white',4)
    for i in range(12): fin(tau*i/12)
    # antenna mast to 369 m (145 m steel)
    b.lathe([(5.2,221),(5.0,250),(4.2,251),(4.0,280),(3.1,281),(2.9,308),(2.0,309),(1.8,334),(1.0,335),(.8,355),(.25,356),(.12,369)],'paint_white',24,smooth=25)
    for zz in range(226,355,9): 
        rr=5.6 if zz<250 else 4.7 if zz<280 else 3.5 if zz<308 else 2.4 if zz<334 else 1.3; b.lathe([(rr*.6,zz),(rr,zz+.1),(rr,zz+.4),(rr*.6,zz+.5)],'paint_red' if (zz//9)%2 else 'paint_grey',20)
def tower_floors(b,poly,z0,z1,fh,wall='glass_blue',band='alu',bh=.9,mul=1.5,mulmat=None,md=.18,scale=None,fins=True):
    """curtain-wall tower: spandrel band + vision glass per floor + mullions"""
    n=max(1,round((z1-z0)/fh)); fh=(z1-z0)/n
    if b.lod==2: b.prism(poly,z0,z1,wall,topmat='concrete'); return
    b.prism(poly,z0,z1,wall,topmat='concrete')
    P=[(x,y) for x,y in poly]; o=offset(P,.12)
    def f(): b.strip([[(x,y,0) for x,y in P],[(x,y,0) for x,y in o],[(x,y,bh) for x,y in o],[(x,y,bh) for x,y in P]],band,smooth=0)
    st=1 if b.lod==0 else 3; b.inst(f,[T(0,0,z0+i*fh) for i in range(0,n,st)])
    if mul and b.lod==0:
        for i in range(len(P)):
            m,L=edge(P[i],P[(i+1)%len(P)],z0); k=max(1,round(L/mul))
            with b.at(m=m): b.inst(lambda:b.box(-.06,-md,0,.06,0,z1-z0,mulmat or band),[T(j*L/k) for j in range(k+1)])
def sapphire(b):
    b.prism(rect(8,-5,146,62),-4,.4,'limestone_grey',topmat='paving_grey')
    P=[(-60,-29),(2,-28),(76,-25),(74,22),(1,20),(-60,18)]; tower_floors(b,P,.4,19,4.6,'glass_dark','alu',1.1,3)
    # main slab: twin offset volumes with outer glass skin
    b.strip([[(18,y,z) if False else (x,y,z) for y in(-24,17)] for x,z in((18.6,44),(19.4,36),(21.5,30),(26,25.5),(34,22.6),(48,21),(70,20.2))],'alu',False,40); b.strip([[(x,y,z-.5) for y in(17,-24)] for x,z in((18.6,44),(19.4,36),(21.5,30),(26,25.5),(34,22.6),(48,21),(70,20.2))],'glass_dark',False,40)
    A=[(-20,-12),(16,-15),(18,-3),(18,12),(-14,14),(-20,3)]
    H=236; tower_floors(b,A,18,H-6,3.66,'glass_blue','alu',.9,1.6)
    for k in range(6): # sky gardens every ~9 floors
        z=44+k*31; b.prism(offset(A,.3),z,z+2.2,'glass_dark',bottom=True); b.prism(offset(A,.5),z-.4,z+.1,'paint_white',bottom=True); b.prism(offset(A,.5),z+2.1,z+2.6,'paint_white',bottom=True)
    b.box(-20.8,-13.2,18,-19.4,3,H,'paint_white'); b.box(17.4,-15.6,18,18.8,12.4,H+2,'paint_white')
    b.prism(offset(A,-1.5),H-6,H,'glass_blue',topmat='concrete'); b.balus(A,H-6,1.2,'alu',True,pitch=1.2)
    b.lathe([(1.1,H),(1.0,H+8),(.5,H+8.3),(.35,H+18),(.1,261)],'paint_white',14,cx=3,cy=0)
    for i in range(4): b.beam((3+3*math.cos(i*pi/2),3*math.sin(i*pi/2),H),(3,0,H+8),.25,.25,'paint_white')
def haydarpasa(b):
    m='stone_gold'; w='sandstone'; r='slate'
    b.prism([(-45,-40),(45,-40),(45,64),(-45,64)],-5,.5,'limestone_grey',topmat='paving_grey'); 
    b.stairs(0,-33.6,.5,26,10,.17,.36,'marble_grey')
    F=[(6.6,2.6,4.6,'seg'),(5.6,1.9,3.5,'rect'),(5.2,1.9,3.2,'round')]
    U=[(-33,-28),(33,-28),(33,50),(17,50),(17,-10),(-17,-10),(-17,50),(-33,50)]
    b.prism(offset(U,.5),-3,2.4,m); z=2.4
    for h,ww,hh,k in F: 
        b.bayring(U,z,h,4.4,[(-1.05,h*.16,ww*.5,hh,'round' if k!='rect' else k),(1.05,h*.16,ww*.5,hh,'round' if k!='rect' else k)] if k!='seg' else [(0,h*.12,ww,hh,'round')],m,frame=w,th=.8); z+=h; b.cornice(U,z-.7,.55,.7,w)
    for i in range(8):
        mm,L=edge(U[i],U[(i+1)%8],2.4); n=max(1,round(L/8.8))
        with b.at(m=mm): b.inst(lambda:b.box(-.6,-.35,0,.6,0,z-3,w),[T(j*L/n) for j in range(n+1)])
    # steep mansard roof (three wings)
    def mans(P,h=7): 
        q=offset(P,-3.2); b.strip([[(x,y,z) for x,y in offset(P,.7)],[(x,y,z+.3) for x,y in offset(P,.7)],[(x,y,z+h) for x,y in q]],r,smooth=0); b.hip(q,z+h,3.2,r,.25)
        for i in range(4):
            mm,L=edge(P[i],P[(i+1)%4],z+.4); n=max(1,int(L/8.8))
            with b.at(m=mm): b.inst(lambda:(b.box(-1.1,.5,0,1.1,4,2.6,m),b.box(-.7,.44,.5,.7,.52,2.2,'glass_dark'),b.gable(-1.1,.5,1.1,4,2.6,1.1,r,w,.25,.15)),[T((j+.5)*L/n) for j in range(n)])
    mans([(-33,-28),(33,-28),(33,-10),(-33,-10)],8); mans([(-33,-10),(-17,-10),(-17,50),(-33,50)]); mans([(17,-10),(33,-10),(33,50),(17,50)])
    # central gable with clock
    b.box(-8.98,-28.75,2.4,8.98,-20,z+2,m); 
    with b.at(-9,-29.62,2.4): b.wall(18,z-.4,.8,[(3.2,.05,3.4,5.6,'round','wood'),(9,.05,3.6,6,'round','wood'),(14.8,.05,3.4,5.6,'round','wood')]+[(3.2+5.8*i,8.2,3.4,9.2,'round') for i in range(3)],m,frame=w,mull=(3,6))
    g=[(-9,z+1.6),(9,z+1.6),(8.2,z+3.4),(6.2,z+4),(5.4,z+7),(3,z+8),(2.2,z+10.4),(0,z+11.2),(-2.2,z+10.4),(-3,z+8),(-5.4,z+7),(-6.2,z+4),(-8.2,z+3.4)]
    v,t,rg=tri2d(g); 
    for y,f in((-29.7,0),(-27.5,1)): b.mesh(np.c_[v[:,0],np.full(len(v),y),v[:,1]],t[:,::-1] if f else t,m)
    b.strip([np.c_[rg[0][:,0],np.full(len(rg[0]),y),rg[0][:,1]] for y in(-27.4,-30)],w,smooth=0,flat_uv=True)
    b.mesh([(-7,-27.6,z+2),(7,-27.6,z+2),(0,-27.6,z+10),(-7,-15,z+2),(7,-15,z+2),(0,-15,z+10)],[(0,2,5),(0,5,3),(1,4,5),(1,5,2)],r)
    clock(b,0,-29.8,z+5.2,1.6); b.crescent(0,-28.6,z+11,2.2,'bronze')
    # round corner towers with conical roofs
    for s in(-1,1):
        x,y=s*32.4,-27.4; b.lathe([(4.6,-2),(4.6,2.2),(4.1,2.6),(4.05,z+2.6)],m,40,cx=x,cy=y)
        for zz in(8.6,14.4,z-.6,z+2): b.lathe([(4.05,zz),(4.55,zz+.25),(4.55,zz+.6),(4.05,zz+.75)],w,40,cx=x,cy=y)
        for zz,h in((3.8,3.4),(10,3),(15.6,2.8)): ringwin(b,4.08,zz,h,9,1.15,'round',w,'glass_dark',x=x,y=y)
        ringwin(b,4.08,z+.4,1.3,12,.8,'round',w,'glass_dark',x=x,y=y)
        b.lathe([(4.8,z+2.7),(4.7,z+3),(3.3,z+6),(1.75,z+11)],r,32,cx=x,cy=y)
        # white lantern on the slate cone
        b.lathe([(1.7,z+10.9),(2.0,z+11.1),(2.0,z+11.5),(1.3,z+11.6),(1.3,z+12)],'plaster_white',20,cx=x,cy=y); b.lathe([(.85,z+12),(.85,z+14.4)],'dark',12,cx=x,cy=y); b.inst(lambda:b.cyl(1.25,0,0,2.4,.2,'plaster_white',8),[T(x,y,z+12,i*tau/8) for i in range(8)]); b.lathe([(1.3,z+14.3),(1.6,z+14.5),(1.6,z+14.8),(1.35,z+15),(1.2,z+15.8),(.5,z+16.8),(.2,z+17.6),(.05,z+20)],'plaster_white',20,cx=x,cy=y)
        # stepped side gable
        G=[(-3.2,z-.2),(3.2,z-.2),(3.2,z+2.4),(2.4,z+3.2),(1.9,z+5),(1.2,z+5.4),(1.0,z+6.6),(-1.0,z+6.6),(-1.2,z+5.4),(-1.9,z+5),(-2.4,z+3.2),(-3.2,z+2.4)]; v,t,rg=tri2d(G); gx=s*20
        for yy,f in((-28.6,0),(-27.4,1)): b.mesh(np.c_[v[:,0]+gx,np.full(len(v),yy),v[:,1]],t[:,::-1] if f else t,m)
        b.strip([np.c_[rg[0][:,0]+gx,np.full(len(rg[0]),yy),rg[0][:,1]] for yy in(-27.3,-28.8)],w,smooth=0,flat_uv=True); b.box(gx-.9,-28.75,z+1.2,gx+.9,-28.5,z+3.4,'glass_dark')
def clock(b,x,y,z,r,rz=0,face='clock',rim='bronze',ink='dark'):
    with b.at(x,y,z,rz,rx=pi/2):
        b.lathe([(r*1.14,0),(r*1.14,.18),(r,.2),(r,.1),(0,.1)],rim,32); b.lathe([(r*.99,.115),(0,.115)],face,32)
        if b.lod==0:
            for i in range(12): a=i*pi/6; b.beam((r*.78*math.cos(a),r*.78*math.sin(a),.14),(r*.94*math.cos(a),r*.94*math.sin(a),.14),r*.06,.03,ink)
            b.beam((0,0,.17),(r*.45*math.cos(2.6),r*.45*math.sin(2.6),.17),r*.08,.03,ink); b.beam((0,0,.2),(r*.78*math.cos(1),r*.78*math.sin(1),.2),r*.05,.03,ink)
def rumeli(b):
    m='rubble'; g='limestone_grey'
    # terrain: slope rises from the shore (-y) to the hill
    def zt(x,y): return 1+max(0,(y+48))*.42+ .025*abs(x-12)
    T3=[(12,-48,11.8,22,12),(-97,48,13.3,21,24),(128,26,11.9,28,24)]  # Halil Pasa (12-gon), Saruca, Zaganos
    from shapely.geometry import Polygon,Point
    W=[(12,-48),(-25,-49),(-60,-48),(-95,-47),(-98,-12),(-97,48)]; E_=[(12,-48),(33,-36),(72,-28),(109,-24),(128,26)]; B=[(-97,48),(-45,37),(-14,36),(16,36),(50,33),(88,28),(128,26)]  # outline from OpenStreetMap
    pg=Polygon(E_+B[::-1][1:]+W[::-1][1:-1]); N=[96,54,26][b.lod]; gx=np.linspace(-100,130,N); gy=np.linspace(-50,50,N)
    V=[(x,y,zt(x,y)) for y in gy for x in gx]; F=[]
    for j in range(N-1):
        for i in range(N-1):
            if pg.contains(Point((gx[i]+gx[i+1])/2,(gy[j]+gy[j+1])/2)): F+=[(j*N+i,j*N+i+1,(j+1)*N+i+1),(j*N+i,(j+1)*N+i+1,(j+1)*N+i)]
    b.mesh(V,F,'grass',smooth=60)
    for x,y,r,h,n in T3:
        z=zt(x,y)-4; k=n; b.lathe([(r*1.03,z-10),(r*1.03,z+.01)],m,k,cx=x,cy=y); b.lathe([(r*1.03,0),(r,6),(r*.985,h+3),(r*1.0,h+3.2),(r*1.0,h+4)],m,k,cx=x,cy=y,z=z,smooth=0 if n==12 else 40); zz=z+h+4
        P=ngon(max(k,12),r,0,x,y); b.prism(P,zz-1.4,zz-1.2,g); b.merlons(P,zz-.02,1.5,1.7,.9,m,gap=1.2 if n==12 else 1.6); b.lathe([(r,zz-1.3),(r-.9,zz-1.3)][::-1],m,k,cx=x,cy=y); b.lathe([(r-.9,zz),(r-.9,zz-1.3)],m,k,cx=x,cy=y)
        P=ngon(k,r*.62,0,x,y); b.prism(P,zz-1.3,zz+6,m,smooth=40); b.merlons(P,zz+5.9,1.3,1.5,.8,m,gap=1.0)
        ringwin(b,r*.985,9,1.8,8,.7,'round','brick',x=x,y=y) if False else None
        for q in range(3): ringwin(b,r*.97 if n!=12 else r*.955,z+9+q*6,1.5,10 if n!=12 else 12,.55,'round','brick',x=x,y=y,off=.5*(q%2) if n!=12 else .5)
    # curtain walls with small bastions following the slope
    def curtain(p,q,n,H=9,t=4):
        for i in range(n):
            a=np.array(p)+(np.array(q)-p)*i/n; c=np.array(p)+(np.array(q)-p)*(i+1)/n; z=min(zt(*a),zt(*c)); mm,L=edge(a,c,z)
            zz=max(zt(*a),zt(*c))-z+H
            with b.at(m=mm):
                b.box(-.1,-t/2,-14,L+.1,t/2,zz,m,True); b.merlons([(0,-t/2),(L,-t/2)],zz,1.4,1.6,.8,m,gap=1.1,closed=False); b.box(0,t/2-.5,zz,L,t/2,zz+.8,m)
    for path in(W,E_,B):
        for p,q in zip(path[:-1],path[1:]): curtain(p,q,max(3,int(math.dist(p,q)/7)))
        for x,y in path[1:-1]:
            z=zt(x,y); b.cyl(x,y,z-14,z+13,4.6,m,20,4.4); b.merlons(ngon(16,4.5,0,x,y),z+13,1.0,1.4,.7,m,gap=.7)
    # barbican on the shore
    curtain((-8,-64),(32,-64),5,5,2.4); 
    for x in(-8,32): b.cyl(x,-64,-3,8.5,2.8,m,16); b.merlons(ngon(10,2.8,0,x,-64),8.5,.9,1.2,.6,m)
    # ruined minaret of the small mosque
    x,y=2,14; z=zt(x,y); b.lathe([(1.6,-2),(1.6,3),(1.1,4.5),(1.05,11),(1.4,11.6),(1.4,12),(.9,12.1),(.85,15)],'brick',16,cx=x,cy=y,z=z); b.lathe([(8,z-3),(8,z+.6)],m,32,cx=x,cy=y+6)
def valens(b):
    m='stone_valens'; k='stone_brown'; n=70; w=8.4; L=n*w; 
    b.box(-L/2-6,-8,-3,L/2+6,8,.1,'paving_grey')
    hs=[min(28.5,9+ (28.5-9)*min(1,(i+1)/6,(n-i)/9)) for i in range(n)]
    top=28.8
    for i in range(n):
        x=-L/2+i*w; base=max(0,top-hs[i]-.3) ; two=hs[i]>17
        with b.at(x,-2.85,0):
            if two:
                b.wall(w,15.2,5.7,[(w/2,.05,4.5,11.8,'round',None)],m,back=True,reveal=5.7,arc=14)
                with b.at(0,.35,15.2): b.wall(w,top-15.2,5,[(w/2,1.6,3.3,8.9,'round',None)],m,back=True,reveal=5,arc=14)
                b.box(0,-.25,14.8,w,5.95,15.3,k,True)
            else: b.wall(w,top if two else top-0,5.7,[(w/2,.05,4.2,max(5,hs[i]-6),'round',None)],m,back=True,reveal=5.7,arc=14)
            for zz,r,h0 in(((0,2.25,11.8),(15.2,1.65,10.5)) if two else ((0,2.1,max(5,hs[i]-6)),)):
                c=zz+h0-r; 
                for y in((-.06,5.76) if zz==0 else (.29,5.41)):
                    a=np.linspace(0,pi,13); o=[(w/2+(r+.5)*math.cos(t),y,c+(r+.5)*math.sin(t)) for t in a]; q=[(w/2+r*math.cos(t),y,c+r*math.sin(t)) for t in a]; b.strip([o,q],k,False,flat_uv=True) if y<2 else b.strip([q,o],k,False,flat_uv=True)
        b.box(x,-2.8,top-.1,x+w,2.8,top+.9,m); b.box(x,-3.1,top-.7,x+w,3.1,top-.2,k,True)
        if two: b.box(x-1.2,-3.7,0,x+1.2,3.7,3.2,m)
def ist_tower(b):
    """Istanbul Airport control tower, 90 m: two curved leaves of a tulip on a wide flat disc"""
    from scipy.interpolate import PchipInterpolator as Pc
    n=b.seg(72); w='paint_white'; el=lambda a,e,z,x=0:[(x+a*math.cos(t),e*math.sin(t),z) for t in np.linspace(0,tau,n,endpoint=False)]
    b.prism(ngon(64,48,sy=.86),-4,.3,'asphalt',topmat='paving_grey')
    # disc shaped base building with a thin sharp rim
    b.strip([el(27,21,.3,-3),el(28,22,2.2,-3)],w); b.strip([el(27.4,21.4,2.2,-3),el(30,24,5.0,-3)],'glass_dark'); b.strip([el(30.2,24.2,5.0,-3),el(37,31,6.6,-3),el(37.6,31.6,7.2,-3),el(36.6,30.6,7.9,-3),el(27,22,10.4,-2.6),el(17,13,12.6,-2),el(13,9,14.6,-1.4)],w,cap1=True,smooth=40)
    b.inst(lambda:b.box(-.12,-.12,2.2,.12,.12,5.4,w),[T(-3+28.6*math.cos(t),22.6*math.sin(t)) for t in np.linspace(0,tau,48,endpoint=False)])
    zs=[8,20,35,50,62,72,80,90]; A=Pc(zs,[11,9.6,8.7,8.8,9.8,11.4,12.6,13.0]); E=Pc(zs,[6.6,5.9,5.4,5.6,6.6,7.9,8.8,9.2]); X=Pc(zs,[0,.5,1.0,.9,.2,-1.0,-1.8,-1.6])
    pt=lambda t,z,k=1.,d=0.:(float(X(z))+d+float(A(z))*k*math.cos(t),float(E(z))*k*math.sin(t),z)
    # glass core visible between the leaves
    b.strip([[pt(t,z,.86) for t in np.linspace(0,tau,n,endpoint=False)] for z in np.linspace(8,84,30)],'glass_dark',cap1=True,smooth=50)
    c1=math.radians(48); N=[41,25,13][b.lod]; K=[44,24,12][b.lod]
    def leaf(th,top,d,k=1.):
        S=[[pt(t,8+(top(t)-8)*u,k,d(8+(top(t)-8)*u)) for t in th] for u in np.linspace(0,1,K)]; I=[[pt(t,8+(top(t)-8)*u,k*.945,d(8+(top(t)-8)*u)) for t in th] for u in np.linspace(0,1,K)]
        b.strip(S,w,False,50); b.strip([r[::-1] for r in I],'alu',False,50)
        for a,c in(([r[0] for r in S],[r[0] for r in I]),([r[-1] for r in I],[r[-1] for r in S]),(I[-1],S[-1])): b.strip([a,c],w,False,40); b.strip([c,a],w,False,40)
    # tall leaf: low on the cab side (-x), rising to the peak at its two edges
    q=lambda t:max(0,min(1,(math.cos(t)+1)/(1+math.cos(c1))))
    leaf(np.linspace(c1,tau-c1,N),lambda t:70.5+21*q(t)**.8,lambda z:0)
    # second leaf splits away on the other side
    c2=math.radians(40); leaf(np.linspace(-c2,c2,N//2+1),lambda t:81-9*(abs(t)/c2)**2.4,lambda z:.5+3.4*max(0,(z-20)/60)**1.6)
    # control cab: glazed, leaning outward, under the slanted hood
    ring=lambda z,k:[pt(t,z,k) for t in np.linspace(0,tau,n,endpoint=False)]
    b.strip([ring(z,(.93+.03*(z-69)/14)) for z in np.linspace(69,83.5,8)],'glass_dark',smooth=40)
    for z in(69.2,74.2,79.2): k=.94+.03*(z-69)/14; b.strip([ring(z,k-.02),ring(z,k+.012),ring(z+.8,k+.016),ring(z+.8,k-.02)],w,smooth=0)
    if b.lod<2: b.inst(lambda:None,[]); [b.beam(pt(t,69.4,.94),pt(t,83.5,.97),.16,.22,w) for t in np.linspace(c1,tau-c1,40)]
    sl=lambda z,k:[(x,y,z+(x+14)*.21) for x,y,_ in ring(83,k)]
    b.strip([sl(82.6,.96),sl(83.0,.99),sl(83.8,.99),sl(84.9,.75),sl(85.4,.3)],w,cap0=True,cap1=True,smooth=35)
    b.cyl(3,0,87,91.5,.5,w,12); b.cyl(3,0,91.5,96,.08,'paint_red',6)
ALL=dict(dolmabahce_palace=dolmabahce,camlica_tower=camlica_tower,istanbul_sapphire=sapphire,haydarpasa_station=haydarpasa,rumeli_fortress=rumeli,valens_aqueduct=valens,istanbul_airport_tower=ist_tower)
