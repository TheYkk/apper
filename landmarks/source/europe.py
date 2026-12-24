from ottoman import *
from istanbul import ringwin
from istanbul2 import clock,tower_floors,pal_block,palace_bay
def lattice(b,P0,P1,w0,w1,n,ch,br,mat,faces=4,horiz=True,k=True):
    """square lattice truss leg from centre P0 (half width w0) to P1 (w1)"""
    P0,P1=np.array(P0,float),np.array(P1,float); c=[(-1,-1),(1,-1),(1,1),(-1,1)]
    pt=lambda i,t:P0+(P1-P0)*t+np.array([c[i%4][0],c[i%4][1],0])*(w0+(w1-w0)*t)
    for i in range(4): b.beam(pt(i,0),pt(i,1),ch,ch,mat)
    for s in range(n):
        t0,t1=s/n,(s+1)/n
        for i in range(4):
            if horiz: b.beam(pt(i,t1),pt(i+1,t1),br*1.2,br*1.2,mat)
            b.beam(pt(i,t0),pt(i+1,t1),br,br,mat); b.beam(pt(i+1,t0),pt(i,t1),br,br,mat)
def eiffel(b):
    m='iron_brown'; q=1 if b.lod==0 else .6 if b.lod==1 else .35
    prof=[(0,62.4,25/2),(57.6,33.5,8.2),(115.7,18.6,5.3)]   # z, outer half width, leg half width
    cx=lambda z:np.interp(z,[0,28,57.6,86,115.7],[62.4-12.5,46.2-10.4,33.0-8.0,25.2-6.4,18.4-5.0])
    hw=lambda z:np.interp(z,[0,57.6,115.7],[12.5,8.0,5.0])
    for sx in(-1,1):
        for sy in(-1,1):
            x,y=sx*50,sy*50; b.prism(rect(x,y,31,31),-4,1.5,'limestone_grey'); 
            for a in(-1,1):
                for d in(-1,1): b.prism(rect(x+a*11.7,y+d*11.7,6,6),1.4,4.2,'limestone')
            Z=np.linspace(2,57,int(9*q)+1); 
            Z2=np.linspace(63,114,int(9*q)+1)
            for ZZ in(Z,Z2):
                for z0,z1 in zip(ZZ[:-1],ZZ[1:]): 
                    c0,c1=cx(z0),cx(z1); lattice(b,(sx*c0,sy*c0,z0),(sx*c1,sy*c1,z1),hw(z0),hw(z1),2 if b.lod==0 else 1,1.25 if z0<60 else 1.0,.55,m)
                    if b.lod==0: lattice(b,(sx*c0,sy*c0,z0),(sx*c1,sy*c1,z1),hw(z0)*.42,hw(z1)*.42,1,.45,.28,m)
    # decorative arches between the legs
    for r in range(4):
        with b.at(rz=r*pi/2):
            for yoff,R,rr in((-1,37,39.8),):
                N=[36,20,10][b.lod]; pts=[];pt2=[]
                for i in range(N+1):
                    t=pi*i/N; zf=lambda RR:(RR*math.cos(t),10+ (RR+2)*math.sin(t)); a,c=zf(R),zf(rr); f=lambda p:(p[0],-(cx(max(0,min(57,p[1])))+hw(max(0,min(57,p[1])))+.2),p[1]); pts.append(f(a)); pt2.append(f(c))
                for i in range(N):
                    b.beam(pts[i],pts[i+1],.8,.5,m); b.beam(pt2[i],pt2[i+1],.8,.5,m); b.beam(pts[i],pt2[i+1],.25,.25,m); b.beam(pt2[i],pts[i+1],.25,.25,m)
            # deck fascia trusses
            for z,h,W,k in((52.5,5,35.4,28),(111.5,4,20.4,16)):
                k=max(4,int(k*q)); y=-(W-.4)
                for zz in(z,z+h): b.beam((-W,y,zz),(W,y,zz),.6,.6,m)
                for i in range(k):
                    a,c=-W+2*W*i/k,-W+2*W*(i+1)/k; b.beam((a,y,z),(c,y,z+h),.3,.3,m); b.beam((c,y,z),(a,y,z+h),.3,.3,m)
    for z,W,hole in((57.6,35.4,12),(115.7,20.6,5.5)):
        P=rect(0,0,2*W,2*W); H=[rect(0,0,2*hole,2*hole)] ; b.prism(P,z,z+.7,m,holes=H,bottom=True); b.prism(offset(P,1.6),z+.7,z+1.1,m,holes=H,bottom=True)
        b.balus(offset(P,1.4),z+1.1,1.3,m,True,pitch=.9,post=4)
        # arcaded gallery under/over deck
        if b.lod<2: b.bayring(offset(P,.3),z-3.4 if z<60 else z+1.1,3.4,4.4,[(0,.05,3.6,3.1,'round',None)],m,th=.2)
        Q=rect(0,0,2*W-9,2*W-9); 
        if z<60:
            for r in range(4):
                with b.at(rz=r*pi/2): b.box(-W+8,-W+4,z+1.1,W-8,-W+12,z+5.6,'glass_bronze'); b.box(-W+7,-W+3,z+5.6,W-7,-W+13,z+6.2,m,True)
        else: b.prism(Q,z+1.1,z+5,'glass_bronze',topmat=m); b.prism(offset(Q,1),z+5,z+5.6,m,bottom=True)
    # upper shaft: legs merge
    W=lambda z:np.interp(z,[116,130,150,175,200,235,276],[16.4,13.9,11.3,9.0,7.4,5.9,4.8]); HW=lambda z:np.interp(z,[116,190],[4.8,3.7]); Z=[116.8]
    # four legs stay separate, leaning in, until they fuse at about 190 m
    while Z[-1]<188: Z.append(min(190,Z[-1]+7.3/q**.8))
    for i,(z0,z1) in enumerate(zip(Z[:-1],Z[1:])):
        for sx in(-1,1):
            for sy in(-1,1): c0,c1=W(z0)-HW(z0),W(z1)-HW(z1); lattice(b,(sx*c0,sy*c0,z0),(sx*c1,sy*c1,z1),HW(z0),HW(z1),1,.75,.4,m)
        for r in range(4):
            with b.at(rz=r*pi/2): b.beam((-W(z1),-W(z1),z1),(W(z1),-W(z1),z1),.4,.55,m)
    Z=[190]
    while Z[-1]<274: Z.append(min(276,Z[-1]+W(Z[-1])*.95/q**.8))
    for z0,z1 in zip(Z[:-1],Z[1:]):
        lattice(b,(0,0,z0),(0,0,z1),W(z0),W(z1),1,.7,.4,m)
        if b.lod==0:
            for r in range(4):
                with b.at(rz=r*pi/2): 
                    for s in(-1,1): b.beam((s*W(z0)*.33,-W(z0),z0),(s*W(z1)*.33,-W(z1),z1),.35,.35,m)
    b.box(-1.5,-1.5,116,1.5,1.5,274,'iron_brown')
    # top cabin
    P=rect(0,0,8.2*2,8.2*2); b.strip([[(x,y,270) for x,y in rect(0,0,10,10)],[(x,y,275.6) for x,y in P]],m,smooth=0); b.prism(P,275.6,276.4,m); b.prism(rect(0,0,14.6,14.6),276.4,279.4,'glass_bronze',topmat=m); b.prism(rect(0,0,16.6,16.6),279.4,280,m,bottom=True); b.balus(rect(0,0,16,16),280,1.6,m,True,pitch=.7)
    b.prism(rect(0,0,9,9),280,284.5,m); b.lathe([(4.6,284.5),(4.8,285),(4.4,288),(3,291),(1.6,293),(1.5,296),(2,296.3),(2,297),(1,297.4),(.9,300)],m,16)
    lattice(b,(0,0,300),(0,0,318),.9,.6,6,.2,.12,m); b.cyl(0,0,300,330,.35,'paint_grey',10,.12)
    for z in(303,307,311,315): b.inst(lambda:b.box(.9,-.6,0,1.5,.6,2.4,'paint_white',True),[T(0,0,z,i*pi/2) for i in range(4)])
def arc_triomphe(b):
    m='limestone'; W,D,H=44.8,22.2,50
    b.lathe([(60,-2),(60,.15),(0,.15)],'paving_grey',72); b.prism(rect(0,0,W+3,D+3),0,.7,m)
    # solid with great arch along y and small arch along x : build faces by hand
    aw,ah,sw,sh=14.6,29.2,8.4,18.7
    for s in(-1,1):
        with b.at(m=T(0,0,.7,0 if s<0 else pi)):
            with b.at(-W/2,-D/2,0): b.wall(W,37.5,D/2+.01,[(W/2,.02,aw,ah,'round',None)],m,reveal=D/2+.01,arc=32)
        with b.at(m=T(0,0,.7,s*pi/2)):
            with b.at(-D/2,-W/2,0): b.wall(D,37.5,(W-aw)/2,[(D/2,.02,sw,sh,'round',None)],m,reveal=(W-aw)/2,arc=24)
    P=rect(0,0,W,D); z=38.2
    b.cornice(P,z-1.0,1.6,2.2,m,dent=.9); b.prism(P,z,z+8.6,m); 
    for i in range(4):
        mm,L=edge(P[i],P[(i+1)%4],0)
        with b.at(m=mm):
            n=round(L/3.5); b.inst(lambda:(b.box(-.45,-.35,z+1.4,.45,0,z+7,m),b.lathe([(1.0,-.0),(1.0,.12),(.8,.3),(0,.35)],m,16)),[T((j+.5)*L/n) for j in range(0)]); 
            b.inst(lambda:b.box(-.4,-.35,z+1.4,.4,0,z+7,m),[T(j*L/n) for j in range(1,n)])
            def shield():
                with b.at(rx=pi/2): b.lathe([(1.05,0),(1.05,.14),(.85,.3),(0,.36)],m,18)
            b.inst(shield,[T((j+.5)*L/n,0,z+4.2) for j in range(n)])
            b.box(0,-.25,33.2,L,0,36.2,m,True); 
            if b.lod==0: # frieze figures
                rng=np.random.RandomState(i); 
                def fig(): b.lathe([(.28,0),(.32,.5),(.22,1.1),(.34,1.5),(.1,1.85),(.17,2.1),(.01,2.35)],m,7,smooth=70)
                b.inst(fig,[T(.5+j*.72,-.28,33.55,0,(1,.7,rng.uniform(.9,1.08))) for j in range(int(L/.72)-1)])
            for a_,c_ in(((0,L/2-aw/2-1.5),(L/2+aw/2+1.5,L)) if i%2==0 else ((0,L),)): b.cornice([(a_,0),(c_,0)],23.6,.7,1.1,m,dent=.6,closed=False); b.box(a_,-.7,24.65,c_,0,24.72,m)
    b.cornice(P,z+7.6,1.0,1.4,m,dent=.7); b.prism(P,z+9,H-.8,m); b.cornice(P,H-1.0,.3,.7,m); b.prism(P,H-.4,H-.3,m)
    # archivolt, keystones, spandrel victories, sculptural groups
    for s in(0,pi):
        with b.at(rz=s):
            t=np.linspace(0,pi,33); c=.7+ah-aw/2
            for r0,r1,y in((aw/2,aw/2+1.5,.35),(aw/2+.25,aw/2+1.15,.5)):
                a=[(r0*math.cos(k),-D/2,c+r0*math.sin(k)) for k in t]; e=[(r1*math.cos(k),-D/2,c+r1*math.sin(k)) for k in t]; f=lambda q:[(x,yy-y,zz) for x,yy,zz in q]
                b.strip([e,f(e),f(a),a],m,False,20,flat_uv=True)
            b.box(-.9,-D/2-.9,c+aw/2-.4,.9,-D/2,c+aw/2+2.4,m,True)
            for q in(-1,1):
                x=q*(W/2-7.6); b.box(x-4.4,-D/2-1.9,.7,x+4.4,-D/2,7.8,m); b.cornice(rect(x,-D/2-.95,8.8,1.9),7.2,.35,.6,m)
                rng=np.random.RandomState(int(q+5+s))
                def body(x,y,z,h,le,w=1): b.strip([[(x+le*t2*h+wd*w*math.cos(a),y-dp*w*math.sin(a),z+h*t2) for a in np.linspace(0,tau,10,endpoint=False)][::-1] for t2,wd,dp in((0,.75,.6),(.3,.8,.65),(.52,.6,.55),(.7,.85,.6),(.8,.7,.5),(.83,.25,.25),(.9,.36,.38),(.97,.32,.36),(1,.05,.05))],m,smooth=70)
                for k in range(7): body(x-3+k*1.0,-D/2-1.0+rng.uniform(-.3,.3),7.8,rng.uniform(5,7),rng.uniform(-.15,.15),.95)
                body(x,-D/2-.7,13.6,6.2,.06*q,1.1)
                for w_ in(-1,1): b.strip([[(x+w_*(.4+k*.95),-D/2-.9+.12*k,18.2+k*.62+u) for u in(0,-2.4+.42*k)] if w_<0 else [(x+w_*(.4+k*.95),-D/2-.9+.12*k,18.2+k*.62+u) for u in(-2.4+.42*k,0)] for k in range(5)],m,False,60)
                b.box(x-4.2,-D/2-.35,25.6,x+4.2,-D/2,31.4,m,True)
                body(q*8.6,-D/2-.15,25,6,-.75*q*.5,.8)
    b.inst(lambda:b.cyl(0,0,0,1.0,.22,'limestone_grey',8),[T(31*math.cos(a),31*math.sin(a),.15) for a in np.linspace(0,tau,100,endpoint=False)])
def big_ben(b):
    m='stone_honey'; g='gold'; r='slate'; W=12.2
    b.prism(rect(0,0,30,30),-3,.2,'limestone_grey',topmat='paving_grey')
    P=rect(0,0,W,W); b.prism(offset(P,.8),0,3,m); b.mould(offset(P,.0),3,[(.8,0),(.2,.8),(0,.8)],m)
    def face(z0,z1,n=7,lev=9):
        for i in range(4):
            mm,L=edge(P[i],P[(i+1)%4],z0); H=z1-z0; w=(L-3.0)/n; h=H/lev
            with b.at(m=mm):
                b.box(0,.45,0,L,.6,H,m)
                b.inst(lambda:(b.box(-.2,0,0,.2,.5,H,m),b.box(-.09,-.18,0,.09,0,H,m)),[T(1.5+j*w) for j in range(n+1)])
                for k in range(lev): b.box(1.5,.12,(k+1)*h-.85,L-1.5,.5,(k+1)*h-.05,m,True); 
                b.inst(lambda:(b.box(-w*.24,.38,h*.2,w*.24,.44,h*.78,'glass_dark'),) if True else 0,[T(1.5+(j+.5)*w,0,k*h) for j in range(n) for k in range(lev) if (j+k)%2==0 or 1<j<5])
                if b.lod==0: b.inst(lambda:b.wall(w-.4,1.2,.3,[((w-.4)/2,.0,w-.62,.95,'pointed',None)],m,arc=6),[T(1.7+j*w,.1,(k+1)*h-2.0) for j in range(n) for k in range(lev)])
    face(3.8,47)
    for sx in(-1,1):
        for sy in(-1,1): 
            x,y=sx*(W/2-.6),sy*(W/2-.6); b.prism(ngon(8,1.25,pi/8,x,y),0,62.6,m)
            for z in(8,14,20,26,32,38,44,47.5,58.6,62): b.lathe([(1.25,z),(1.45,z+.2),(1.45,z+.45),(1.25,z+.6)],m,8,pi/8,pi/8+tau,cx=x,cy=y,smooth=0)
            b.lathe([(1.25,62.6),(1.3,63),(.9,63.3),(.06,68.6)],m,8,cx=x,cy=y,smooth=0); b.lathe([(.12,0),(.22,.3),(.01,1.3)],g,8,cx=x,cy=y,z=68.4)
    b.cornice(P,46.4,1.2,1.4,m,dent=.5); Q=rect(0,0,W+1.5,W+1.5); b.prism(Q,47.8,58.8,m); b.cornice(Q,58.0,.7,1.0,m,dent=.45)
    for i in range(4):
        with b.at(rz=i*pi/2):
            b.box(-4.6,-W/2-1.0,48.7,4.6,-W/2-.7,57.9,g,True); b.box(-4.4,-W/2-1.05,48.9,4.4,-W/2-.9,57.7,g,True); clock(b,0,-W/2-1.05,53.3,3.45,rim='paint_navy',ink='paint_navy')
            for r0,r1 in((2.2,2.32),(3.28,3.4)):
                with b.at(0,-W/2-1.05,53.3,rx=pi/2): b.lathe([(r1,.12),(r1,.17),(r0,.17),(r0,.12)],'paint_navy',40)
            if b.lod==0:
                with b.at(0,-W/2-1.05,53.3,rx=pi/2):
                    for j in range(60): t_=j*tau/60; b.beam((2.95*math.cos(t_),2.95*math.sin(t_),.14),(3.3*math.cos(t_),3.3*math.sin(t_),.14),.05,.03,'paint_navy')
                    for j in range(24): t_=j*tau/24; b.beam((.5*math.cos(t_),.5*math.sin(t_),.13),(2.2*math.cos(t_+.26),2.2*math.sin(t_+.26),.13),.035,.02,g); b.beam((.5*math.cos(t_),.5*math.sin(t_),.13),(2.2*math.cos(t_-.26),2.2*math.sin(t_-.26),.13),.035,.02,g)
                for sx in(-1,1):
                    for sz in(-1,1):
                        with b.at(sx*3.6,-W/2-1.05,53.3+sz*3.6,rx=pi/2): b.lathe([(.62,0),(.62,.12),(.42,.14),(.42,.05),(0,.05)],'paint_navy',16)
                for j in range(6): b.box(-3.9+j*1.4,-W/2-1.12,58.05,-3.9+j*1.4+.8,-W/2-.9,58.75,'white'); b.box(-3.9+j*1.4+.32,-W/2-1.16,58.05,-3.9+j*1.4+.48,-W/2-.9,58.75,'paint_red'); b.box(-3.9+j*1.4,-W/2-1.16,58.33,-3.9+j*1.4+.8,-W/2-.9,58.47,'paint_red')
            b.box(-4.5,-W/2-1.0,47.95,4.5,-W/2-.6,48.6,g,True)
            for s in(-1,1): b.box(s*5.6-.7,-W/2-.95,48,s*5.6+.7,-W/2-.7,58,m,True)
    # belfry
    R_=rect(0,0,W+.6,W+.6); b.prism(rect(0,0,W-2,W-2),58.9,64.4,'dark')
    for i in range(4):
        mm,L=edge(R_[i],R_[(i+1)%4],59)
        with b.at(m=mm): b.inst(lambda:b.wall(L/7,5.2,.5,[(L/14,.4,L/7*.66,4.2,'pointed',None)],m,back=True,arc=8),[T(j*L/7) for j in range(7)])
    b.cornice(R_,63.8,.9,1.0,m,dent=.4); b.balus(offset(R_,.5),64.7,1.1,g,True,pitch=.5,post=2.4)
    # spire
    f=lambda w,z:[(x,y,z) for x,y in rect(0,0,w,w)]
    b.strip([f(12.4,64.7),f(8.0,74.5)],r,smooth=0); 
    for i in range(4):
        with b.at(rz=i*pi/2):
            for row,(z,n) in enumerate(((66.4,4),(70,3))):
                y=-(12.4-(z-64.7)*.449)/2
                b.inst(lambda:(b.box(-.45,-.15,0,.45,1.2,1.5,r),b.box(-.25,-.2,.2,.25,-.1,1.3,g),b.mesh([(-.55,-.25,1.5),(.55,-.25,1.5),(0,-.25,2.4),(0,1.3,2.4),(-.55,1.0,1.5),(.55,1.0,1.5)],[(0,1,2),(1,5,3),(1,3,2),(0,2,3),(0,3,4)],r)),[T((j-(n-1)/2)*2.3,y,z) for j in range(n)])
    S=rect(0,0,8,8); b.prism(S,74.4,75.2,g); 
    b.inst(lambda:b.box(-.18,-.18,0,.18,.18,3.6,g),[T(x,y,75.2) for x in np.linspace(-3.6,3.6,7) for y in(-3.6,3.6)]+[T(x,y,75.2) for y in np.linspace(-3.6,3.6,7) for x in(-3.6,3.6)]); b.prism(rect(0,0,5.6,5.6),75.2,78.8,'dark'); b.prism(rect(0,0,8.4,8.4),78.8,79.5,g,bottom=True)
    b.strip([f(8.6,79.5),f(5.4,83.5),f(2.6,89),f(.5,94)],r,smooth=0); b.lathe([(.3,93.6),(.5,94),(.15,94.4),(.4,94.9),(.08,95.3),(.03,96.3)],g,10)
    for i in range(4):
        with b.at(rz=pi/4+i*pi/2): b.tube([(8.7*.707,0,79.5),(5.45*.707,0,83.5),(2.65*.707,0,89),(.4,0,94)],.14,g,5); b.tube([(12.4*.707,0,64.8),(8*.707,0,74.4)],.16,g,5)
def colosseum(b):
    m='travertine_grey'; k='stone_tan'; A,B_=94.5,78; n=80
    b.prism([(x*1.12,y*1.14) for x,y in ngon(64,A,0,sy=B_/A)],-4,.1,'limestone_grey',topmat='paving_grey')
    el=lambda off,i,N=n:((A-off)*math.cos(tau*i/N),(B_-off)*math.sin(tau*i/N))
    lev=[(0,10.5,7.05,'doric'),(10.5,11.3,6.6,'ionic'),(21.8,11.6,6.5,'corinthian')]
    full=lambda i:26<=i<=62   # preserved outer ring (north side is +y)... here +y side
    def bay(p,q,z,H,ah,order,back=True):
        mm,L=edge(p,q,z)
        with b.at(m=mm):
            b.wall(L,H,2.4,[(L/2,.02,4.3,ah,'round',None)],m,back=back,reveal=2.4,arc=14)
            b.cornice([(0,0),(L,0)],H-1.6,.7,1.5,m,closed=False); b.box(0,-.25,H-2.3,L,0,H-1.7,m,True)
            with b.at(0,-.12,0): b.column(H-2.3,.95,order if order!='corinthian' else 'corinthian',m,0,12)
    for i in range(n):
        N2=lambda j:el(0,j)
        if 3<=i<=39:
            for z,H,ah,o in lev: bay(el(0,i),el(0,i+1),z,H,ah,o)
            mm,L=edge(el(0,i),el(0,i+1),33.4)
            with b.at(m=mm):
                b.wall(L,14.6,2.2,[(L/2,4.2,1.7,2.2,'rect','dark')] if i%2 else [],m,back=True); b.box(-.45,-.35,0,.45,0,12.8,m); b.cornice([(0,0),(L,0)],13.2,.8,1.4,m,closed=False)
                if b.lod==0: b.inst(lambda:b.box(-.25,-.7,9.4,.25,0,10,m,True),[T(L*(j+.5)/3) for j in range(3)])
        # inner ring (two storeys) all round
        p,q=el(12.5,i),el(12.5,i+1)
        for z,H,ah,o in lev[:2]:
            mm,L=edge(p,q,z)
            with b.at(m=mm): b.wall(L,H,2.0,[(L/2,.02,3.8,ah*.95,'round',None)],k if z else m,back=True,reveal=2,arc=12); b.box(0,-.3,H-.8,L,0,H,m,True)
        if 3<=i<=39: # ambulatory floors + attic behind
            for z in(10.4,21.7,33.2): b.mesh([(*el(2,i),z),(*el(2,i+1),z),(*el(12.6,i+1),z),(*el(12.6,i),z)],[(0,1,2),(0,2,3)],k); b.mesh([(*el(2,i),z-.6),(*el(2,i+1),z-.6),(*el(12.6,i+1),z-.6),(*el(12.6,i),z-.6)],[(0,2,1),(0,3,2)],k)
            mm,L=edge(p,q,21.8)
            with b.at(m=mm): b.wall(L,11.5,1.6,[(L/2,1,2.6,5,'round',None)],k,back=True)
    # stepped ruin end buttresses
    for i,s in((3,1),(40,-1)):
        x,y=el(4,i); t=math.atan2(y,x)
        with b.at(x,y,0,t):
            v=[(-9,0),(5,0),(4.4,47),(1,47),(-2,34),(-6,22),(-9,12)]; vv,tt,rg=tri2d(v)
            for yy,f in((-1.6,0),(1.6,1)): b.mesh(np.c_[vv[:,0],np.full(len(vv),yy),vv[:,1]],tt[:,::-1] if f else tt,k)
            b.strip([np.c_[rg[0][:,0],np.full(len(rg[0]),yy),rg[0][:,1]] for yy in(1.6,-1.6)],k,smooth=0,flat_uv=True)
    # cavea: ruined radial walls & seating slope
    N=96 if b.lod==0 else 48; 
    ri=np.random.RandomState(1); R=[]
    for off,z in((14.4,21.4),(18,21.2),(18.1,17),(26,13.5),(26.1,10.5),(36,6.2),(36.1,4.6),(46,2.6),(46.1,-3)):
        R.append([((A-off)*math.cos(t),(B_-off)*math.sin(t),z) for t in np.linspace(0,tau,N,endpoint=False)])
    b.strip(R[::-1],k,smooth=0)
    b.inst(lambda:None,[])
    for i in range(n):
        if b.lod==2: break
        a=el(14.4,i+.5); c=el(27,i+.5); mm,L=edge(a,c,0); h=17+ri.uniform(0,4.5); 
        with b.at(m=mm):
            pr=[(0,12),(L,12),(L,h-5),(L*.5,h-1),(0,h+1)]; vv,tt,rg=tri2d(pr)
            for yy,f in((-.55,0),(.55,1)): b.mesh(np.c_[vv[:,0],np.full(len(vv),yy),vv[:,1]],tt[:,::-1] if f else tt,k)
            b.strip([np.c_[rg[0][:,0],np.full(len(rg[0]),yy),rg[0][:,1]] for yy in(.55,-.55)],k,smooth=0,flat_uv=True)
    # arena: hypogeum
    aa,bb=43,27; b.prism(ngon(48,aa,sy=bb/aa),-3,.15,'paving'); b.strip([[(x,y,z) for x,y in ngon(64,aa+5,sy=(bb+5)/(aa+5))][::-1] for z in(.1,2.8)],k)
    if b.lod<2:
        for y in np.linspace(-22,22,13):
            w=aa*math.sqrt(max(0,1-(y/bb)**2))-1.5
            if abs(y)<2: continue
            n2=int(w*2/4.2)
            if n2>1:
                with b.at(-w,y-.45,.15): b.inst(lambda:b.wall(2*w/n2,2.5,.9,[(w/n2,.02,2.0,1.9,'round',None)],k,back=True,arc=8),[T(j*2*w/n2) for j in range(n2)])
    b.prism([(p[0],p[1]) for p in ngon(48,aa+4,sy=(bb+4)/(aa+4)) if p[0]>20],2.55,2.9,'wood',bottom=True)
def pisa(b):
    m='marble'; g='marble_grey'; b.lathe([(14,-3),(14,.15),(0,.15)],g,48)
    with b.at(0,0,-.5,ry=math.radians(3.97)):
        b.lathe([(8.6,-2),(8.5,.5),(8.1,1.0),(8.05,1.4)],g,48); b.lathe([(7.75,1.2),(7.75,11.2)],m,64)
        b.inst(lambda:b.column(8.0,.75,'corinthian',m,0,16),[T(7.85*math.cos(tau*i/15),7.85*math.sin(tau*i/15),1.4) for i in range(15)])
        n=15
        for i in range(n):
            t0,t1=tau*i/n,tau*(i+1)/n; p0=(8.0*math.cos(t0),8.0*math.sin(t0)); p1=(8.0*math.cos(t1),8.0*math.sin(t1)); mm,L=edge(p0,p1,9.3)
            with b.at(m=mm): b.wall(L,2.2,.5,[(L/2,.02,L*.78,1.45,'round',None)],m,back=True); b.box(L/2-.5,.42,-4.5,L/2+.5,.5,-3.5,'marble_grey')
        b.lathe([(8.2,11.4),(8.45,11.6),(8.45,11.95),(8.2,12.1),(6.4,12.1)],m,64)
        z=12.1; h=6.15
        for lv in range(6):
            b.lathe([(6.45,z),(6.45,z+h)],m,64); k=30
            b.inst(lambda:b.column(3.9,.34,'corinthian',m,0,10),[T(7.45*math.cos(tau*i/k),7.45*math.sin(tau*i/k),z) for i in range(k)])
            def arc_():
                p0,p1=[(7.65*math.cos(t),7.65*math.sin(t)) for t in(0,tau/k)]; mm,L=edge(p0,p1,3.9)
                with b.at(m=mm): b.wall(L,1.5,.42,[(L/2,.01,L*.76,1.05,'round',None)],m,back=True,arc=8)
            b.inst(arc_,[T(0,0,z,tau*i/k) for i in range(k)])
            b.lathe([(6.4,z+5.35),(7.7,z+5.4),(7.95,z+5.65),(7.95,z+6.0),(7.7,z+h),(6.0,z+h)],m,64,smooth=20); z+=h
        b.inst(lambda:b.box(6.4,-.5,0,6.5,.5,2.2,'dark'),[T(0,0,12.3+lv*h,1.1*lv) for lv in range(6)])
        # belfry
        P=ngon(12,5.55); b.bayring(P,z,6.6,99,[(0,.8,1.35,4.2,'round','dark')],m,th=.8,frame=g,mull=None); b.inst(lambda:b.column(5.2,.32,'corinthian',m,0,10),[T(5.75*math.cos(tau*i/12),5.75*math.sin(tau*i/12),z) for i in range(12)]); b.cornice(P,z+5.8,.6,.9,m,dent=.3); b.prism(P,z+6.5,z+6.7,m); b.lathe([(7.85,z),(7.85,z+.05)],m,48)
        b.inst(lambda:b.box(7.8,-.03,z,7.86,.03,z+1.1,'iron_brown'),[T(rz=tau*i/60) for i in range(60)]); b.lathe([(7.78,z+1.05),(7.9,z+1.05),(7.9,z+1.12),(7.78,z+1.12)],'iron_brown',48)
def brandenburg(b):
    m='sandstone_pale'; W,D=62.5,11
    b.prism(rect(0,0,100,30),-3,.05,'paving_grey',topmat='paving_grey')
    xs=[-13.9,-8.2,-2.85-0,2.85,8.2,13.9]; xs=[-13.4,-8.3,-2.85,2.85,8.3,13.4]
    for x in xs: # wall between front and rear columns
        b.box(x-.8,-3.6,0,x+.8,3.6,14.2,m)
        for y in(-1,1):
            b.cbox(x,y*4.4,0,2.3,2.3,.35,m)
            with b.at(x,y*4.4,.35): b.column(13.6,1.75,'doric',m,20)
    P=rect(0,0,30.5,D); b.prism(P,13.95,17.0,m,bottom=True); b.cornice(P,15.6,1.0,1.4,m,dent=0)
    for i in range(4):
        mm,L=edge(P[i],P[(i+1)%4],14.4); n=round(L/1.4)
        with b.at(m=mm): b.inst(lambda:b.box(-.33,-.18,0,.33,0,1.15,m,True),[T((j+.5)*L/n) for j in range(n)])
    A=rect(0,0,28.5,9); b.prism(A,17,20.2,m); b.cornice(A,19.6,.5,.7,m); 
    if b.lod<2: b.inst(lambda:b.box(-1.6,-.12,17.7,1.6,0,19.3,'sandstone_pale',True),[T(x,-4.5) for x in np.linspace(-11.5,11.5,7)]+[T(x,4.5,0,pi) for x in np.linspace(-11.5,11.5,7)])
    b.steps(rect(0,0,9,6.6),21.3,3,.36,1.2,m,down=0)
    # quadriga
    c='copper_green'
    def horse():
        sec=[(-1.55,2.15,.5,.42),(-1.2,2.3,.62,.5),(-.4,2.2,.56,.45),(.4,2.25,.6,.46),(.9,2.45,.62,.42),(1.25,2.95,.42,.28),(1.5,3.5,.32,.22),(1.7,3.9,.26,.18),(2.1,3.75,.22,.16),(2.45,3.45,.12,.1)]
        b.strip([[(w*math.cos(t),-y,zc+h*math.sin(t)) for t in np.linspace(0,tau,10,endpoint=False)] for y,zc,h,w in sec],c,smooth=80,cap0=True,cap1=True)
        for sx in(-1,1):
            b.tube([(sx*.28,1.2,2.1),(sx*.3,1.45,1.1),(sx*.3,1.3,0)],.13,c,6,rs=[.24,.12,.1]); b.tube([(sx*.26,-.95,2.1),(sx*.27,-1.35 if sx>0 else -1.05,1.15),(sx*.27,-1.0,.5 if sx>0 else 0)],.13,c,6,rs=[.22,.12,.09])
        b.tube([(0,1.5,2.5),(0,2.0,2.2),(0,2.1,1.2)],.12,c,6,rs=[.1,.16,.05])
    b.inst(horse,[T(x,-1.6,21.3) for x in(-2.4,-.8,.8,2.4)])
    b.lathe([(1.3,0),(1.35,.5),(1.4,1.2)],c,16,a0=-pi,a1=0,cy=2.0,z=22.1); b.cbox(0,2,22.0,2.4,1.8,.15,c,True)
    for s in(-1,1):
        with b.at(s*1.45,2.2,22.2,ry=pi/2): b.lathe([(.95,-.06),(.95,.06),(.8,.06),(.8,-.06),(.95,-.06)],c,20,smooth=0); [b.beam((0,0,0),(.85*math.cos(a),.85*math.sin(a),0),.08,.08,c) for a in np.linspace(0,tau,8,endpoint=False)]
    b.lathe([(.5,0),(.55,.6),(.36,1.5),(.42,2.0),(.14,2.35),(.2,2.6),(.01,2.9)],c,12,cy=1.9,z=22.2)
    for s in(-1,1): b.strip([[(s*(.2+k*.42),2.15+.1*k,24.2+k*.33-u*(1.5-.2*k)) for u in((0,1) if s<0 else (1,0))] for k in range(5)],'white' if False else c,False,60); b.strip([[(s*(.2+k*.42),2.17+.1*k,24.2+k*.33-u*(1.5-.2*k)) for u in((1,0) if s<0 else (0,1))] for k in range(5)],c,False,60)
    b.beam((.7,1.5,22.4),(.7,1.5,26.4),.07,.07,c); b.lathe([(.32,0),(.36,.06),(.32,.12),(.28,.06),(.32,0)],c,14,cx=.7,cy=1.5,z=26.2)
    # side lodges
    for s in(-1,1):
        x=s*22.3; P=rect(x,-3.5,8.6,17); 
        b.prism(offset(P,.3),0,.6,m); b.prism(rect(x,-2,6.6,13),.6,8,m); b.prism(P,8.0,10.2,m,bottom=True); b.cornice(P,9.6,.5,.8,m)
        b.inst(lambda:b.column(7.4,.95,'doric',m,16),[T(x+a,-11.2,.6) for a in(-3.5,-1.2,1.2,3.5)]+[T(x+a,y,.6) for a in(-3.6,3.6) for y in(-7.4,-3.6,.2,4)])
        b.gable(x-4.3,-12,x+4.3,5,10.35,1.8,m,m,.5,.35); b.prism(P,10.1,10.36,m)
    for s in(-1,1): b.box(min(s*15.3,s*18),-2,0,max(s*15.3,s*18),2,7.5,m)
def parthenon(b):
    m='limestone'; W,D=30.9,69.5; 
    st=rect(0,0,W,D); b.steps(st,1.65,3,.55,.7,m,down=3); b.prism(st,1.6,1.66,m)
    d=1.9; h=10.43; xs=np.linspace(-W/2+1,W/2-1,8); ys=np.linspace(-D/2+1,D/2-1,17); z=1.66
    miss_long={(1,j) for j in(7,8)}  # south/north gaps, partly restored
    tr=[(x,y) for x in xs for y in(ys[0],ys[-1])]+[(xs[i],y) for i in(0,7) for j,y in enumerate(ys[1:-1]) if (1 if i else 0,j) not in miss_long]
    b.inst(lambda:b.column(h,d,'doric',m,20),[T(x,y,z) for x,y in tr])
    b.inst(lambda:b.column(h*.95,1.65,'doric',m,20),[T(x,y,z+.7) for x in np.linspace(-W/2+5.6,W/2-5.6,6) for y in(-D/2+6,D/2-6)])
    def ent(p,q,frieze=True):
        mm,L=edge(p,q,z+h)
        with b.at(m=mm):
            b.box(0,-.2,0,L,1.6,1.35,m,True); b.box(0,-.05,1.35,L,1.5,2.7,m); b.box(0,-.3,1.3,L,0,1.42,m,True); b.cornice([(0,-.05),(L,-.05)],2.7,.75,.6,m,closed=False); b.box(0,-.05,2.7,L,1.5,3.29,m)
            n=round(L/2.13); b.inst(lambda:[b.box(-.42+k*.3,-.22,1.42,-.18+k*.3,0,2.68,m) for k in range(3)],[T(j*L/n) for j in range(n+1)])
    w=W/2-.05; e=D/2-.05
    ent((-w,-e),(w,-e)); ent((w,e),(-w,e)); ent((w,-e),(w,-e+13*2)); ent((w,3.6),(w,e)); ent((-w,e),(-w,-e))
    # ruined pediments: corners only at front, fuller at rear
    def ped(rz,parts):
        with b.at(0,0,z+h+3.29,rz):
            H=3.6
            for x0,x1 in parts:
                f=lambda x:H*(1-abs(x)/(w+.7)); pr=[(x0,0),(x1,0),(x1,f(x1)),(0,f(0)),(x0,f(x0))] if x0<0<x1 else [(x0,0),(x1,0),(x1,max(.05,f(x1))),(x0,max(.05,f(x0)))]
                v,t,r=tri2d(pr)
                for y,fl in((-e-.1,0),(-e+1.0,1)): b.mesh(np.c_[v[:,0],np.full(len(v),y),v[:,1]],t[:,::-1] if fl else t,m)
                b.strip([np.c_[r[0][:,0],np.full(len(r[0]),y),r[0][:,1]] for y in(-e+1.0,-e-.1)],m,smooth=0,flat_uv=True)
                b.beam((x0,-e-.35,f(x0)+.15),((0 if x0<0<x1 else x1),-e-.35,f(0 if x0<0<x1 else x1)+.15),1.5,.35,m)
                if x0<0<x1: b.beam((0,-e-.35,f(0)+.15),(x1,-e-.35,f(x1)+.15),1.5,.35,m)
    ped(0,[(-w,-w+6.5),(w-5,w)]); ped(pi,[(-w,w-3)])
    # cella walls ruined
    for s in(-1,1):
        for y0,y1,hh in((-24,-15,9),(-15,-9,5),(-9,2,2.2),(2,10,4.5),(10,24,10.2)): 
            if s>0: hh=max(1.2,hh*.8)
            b.box(s*10.2-.6,y0,z+.7,s*10.2+.6,y1,z+hh,m)
    b.box(-10.2,-24.4,z+.7,-3,-23.3,z+9,m); b.box(3,-24.4,z+.7,10.2,-23.3,z+9,m); b.box(-10.2,23.3,z+.7,-3,24.4,z+10,m); b.box(3,23.3,z+.7,10.2,24.4,z+10,m); b.box(-10,9.5,z+.7,10,10.6,z+3,m); b.prism(rect(0,0,W-9,D-10),z,z+.7,m)
    rng=np.random.RandomState(2); 
    b.inst(lambda:b.lathe([(.8,0),(.8,1.1),(0,1.1)],m,14),[T(rng.uniform(-24,24)*1+(8 if rng.rand()>.5 else -8),rng.uniform(-42,42),0,rng.uniform(0,6),rng.uniform(.6,1)) for _ in range(0)])
def st_basil(b):
    k='brick'; w='plaster_white'; 
    b.prism(ngon(24,29,0),-3,1.2,'limestone_grey',topmat='paving_red')
    def onion(x,y,z,r,cols,style,n=16,h=1.55):
        t=np.linspace(0,1,22); pr=[]
        ctrl=[(0,.78),(.08,.94),(.2,1.0),(.32,.97),(.46,.80),(.6,.52),(.74,.27),(.87,.11),(1,.03)]
        rr=np.interp(t,[c[0] for c in ctrl],[c[1] for c in ctrl])*r; H=2*r*h*.9; zz=t*H
        seg=b.seg(n*6 if b.lod==0 else 32); th=np.linspace(0,tau,seg,endpoint=False)
        rg=[]
        for i in range(len(t)):
            if style=='ribs': f=1+.07*np.abs(np.sin(n*th/2))
            elif style=='swirl': f=1+.08*np.abs(np.sin(n*(th+t[i]*2.2)/2))
            elif style=='zig': f=1+.05*np.sign(np.sin(n*th/2))*np.sign(math.sin(t[i]*30))
            else: f=1+.06*np.maximum(0,np.sin(n*th/2+(i%2)*pi))*(math.sin(t[i]*40)>0)
            rg.append(np.stack([x+rr[i]*f*np.cos(th),y+rr[i]*f*np.sin(th),np.full(seg,z+zz[i])],1))
        # colour bands per face
        R=np.array(rg); K,N=R.shape[:2]
        for ci,c in enumerate(cols):
            F=[]
            for i in range(K-1):
                for j in range(N):
                    a=th[j]+pi/seg; 
                    if style=='ribs': q=int(a*n/tau)%len(cols)
                    elif style=='swirl': q=int(math.floor((a+t[i]*2.2)*n/tau))%len(cols)
                    elif style=='zig': q=int(math.floor(t[i]*9+ .9*abs(((a*n/tau)%1)-.5)*2))%len(cols)
                    else: q=(int(a*n/tau)+i//2)%len(cols)
                    if q==ci: A=i*N+j; B2=i*N+(j+1)%N; C=(i+1)*N+(j+1)%N; D=(i+1)*N+j; F+=[(A,B2,C),(A,C,D)]
            b.mesh(R.reshape(-1,3),F,c,smooth=45)
        b.lathe([(.16*r/2,0),(.3*r/2.2,.3),(.05,.7)],'gold',10,cx=x,cy=y,z=z+H-.1); 
        for a,c,l in(((0,0,0),(0,0,2.4),.09),((-.65,0,1.5),(.65,0,1.5),.08),((-.35,0,1.95),(.35,0,1.95),.07),((-.4,0,1.0),(.4,0,.75),.07)): b.beam((x+a[0],y,z+H+.4+a[2]),(x+c[0],y,z+H+.4+c[2]),l,l,'gold')
    def koko(x,y,z,r,n,w_,h,mat='brick',tr='plaster_white'):
        def f():
            for s,d,mt in((1,.0,tr),(.78,.1,mat)): 
                a=arch(w_*s,h*s,'ogee',12); v,t,rg=tri2d(a); b.mesh(np.c_[v[:,0],np.full(len(v),-d),v[:,1]],t,mt); b.strip([np.c_[rg[0][:,0],np.full(len(rg[0]),yy),rg[0][:,1]] for yy in(.5,-d)],mt,flat_uv=True)
        b.inst(f,[T(x+r*math.sin(tau*i/n),y-r*math.cos(tau*i/n),z,tau*i/n) for i in range(n)])
    def tower(x,y,r,z1,cols,style,rr,n=16,h=1.55,base=1.2):
        P=ngon(8,r,pi/8,x,y); W=math.dist(P[0],P[1])
        b.bayring(P,base,z1*.62-base,99,[(0,1.4,W*.3,3.6,'round'),(0,7,W*.3,2.6,'round')] if z1>24 else [(0,1,W*.3,2.6,'round')],k,frame=w,th=.4,mull=None)
        for zz in(base+5.4,z1*.62-.9): b.cornice(P,zz,.45,.8,w,dent=.4)
        z=z1*.62; b.prism(P,z-.1,z,w)
        for t in range(2): koko(x,y,z,r*(.93-.2*t),8,W*.92-.3*t,W*.78); z+=W*.55
        Q=r*.56; hh=z1-z; b.lathe([(Q*1.15,z-W*.6),(Q*1.15,z+.4),(Q,z+.7),(Q,z+hh-.8),(Q*1.2,z+hh-.5),(Q*1.2,z+hh)],k,24,cx=x,cy=y)
        ringwin(b,Q,z+hh*.25,hh*.45,8,Q*.3,'round',w,'glass_dark',x=x,y=y); b.lathe([(Q*1.02,z+hh-1.1),(Q*1.22,z+hh-.8),(Q*1.22,z+hh-.5),(Q*1.02,z+hh-.3)],w,24,cx=x,cy=y)
        onion(x,y,z+hh,rr,cols,style,n,h)
    D=16.5
    big=[(0,-D,('paint_blue','paint_white'),'ribs'),(D,0,('paint_red','paint_green'),'dia'),(0,D,('paint_red','paint_white'),'swirl'),(-D,0,('paint_green','paint_white'),'swirl')]
    for x,y,c,s in big: tower(x,y,5.0,31,c,s,4.25)
    sm=[(1,-1,('paint_yellow','paint_green'),'dia'),(1,1,('paint_red','paint_yellow'),'zig'),(-1,1,('paint_blue','paint_white'),'zig'),(-1,-1,('paint_green','paint_white'),'swirl')]
    for sx,sy,c,s in sm: tower(sx*12.4,sy*12.4,3.6,22,c,s,2.7)
    # bell tower (separate, place from OpenStreetMap)
    bx,by=-23.5,18.5; P=ngon(8,4.6,pi/8,bx,by); b.prism(ngon(8,5.4,pi/8,bx,by),-3,1.2,'limestone_grey'); b.bayring(P,1.2,8.5,99,[(0,1.2,1.5,3.6,'round')],k,frame=w,th=.5,mull=None); b.cornice(P,9.2,.5,.7,w,dent=.4)
    P=ngon(8,4.2,pi/8,bx,by); b.bayring(P,9.7,6.2,99,[(0,.9,1.9,4.4,'round')],k,frame=w,th=.5,mull=None); b.cornice(P,15.4,.6,.8,w,dent=.4); koko(bx,by,15.9,3.7,8,2.9,2.2)
    b.lathe([(4.2,16.2),(.75,28.6)],'slate',8,pi/8,pi/8+tau,cx=bx,cy=by,smooth=0)
    for i in range(8):
        a=pi/8+i*pi/4; b.beam((bx+4.25*math.cos(a),by+4.25*math.sin(a),16.2),(bx+.8*math.cos(a),by+.8*math.sin(a),28.6),.28,.28,'paint_red')
    b.lathe([(.75,28.6),(.95,28.9),(.7,29.2),(.7,30.2)],w,12,cx=bx,cy=by); onion(bx,by,30.2,1.0,('gold',),'ribs',10,1.25)
    # central tent church
    P=ngon(8,6.2,pi/8); b.bayring(P,1.2,26,99,[(0,14,1.2,5,'round'),(0,20.5,1.0,3,'round')],k,frame=w,th=.5,mull=None); b.cornice(P,26.4,.6,.9,w,dent=.4)
    for t,(r,z) in enumerate(((5.7,27.2),(5.0,29.4),(4.4,31.2))): koko(0,0,z,r,8,3.6-.5*t,3.0-.4*t); b.lathe([(r,z-.4),(r-.3,z+1.8)],k,8,pi/8,pi/8+tau,smooth=0)
    O=ngon(8,4.0,pi/8); b.bayring(O,32.4,4.2,99,[(0,.8,.9,2.6,'round')],k,frame=w,th=.3,mull=None); b.cornice(O,36,.5,.7,w)
    b.lathe([(4.1,36.6),(1.35,52.2)],k,8,pi/8,pi/8+tau,smooth=0)
    for i in range(8):
        a=pi/8+i*pi/4; b.beam((4.15*math.cos(a),4.15*math.sin(a),36.6),(1.4*math.cos(a),1.4*math.sin(a),52.2),.3,.3,w)
    for z in np.arange(38.5,51,2.2): r=4.1-2.75*(z-36.6)/15.6; b.lathe([(r*1.0,z),(r+.12,z+.1),(r+.1,z+.4),(r*.985,z+.5)],'paint_yellow' if int(z)%2 else 'paint_green',8,pi/8,pi/8+tau,smooth=0)
    b.lathe([(1.35,52.2),(1.6,52.6),(1.2,53),(1.2,54.6),(1.5,54.9)],w,16); onion(0,0,54.9,1.75,('gold',),'ribs',12,1.25)
    # gallery at base with arches and tent porches
    G=ngon(8,24.2,pi/8); b.bayring(G,1.2,5.6,3.6,[(0,.6,2.0,3.8,'round')],k,frame=w,th=.6,mull=None); b.cornice(G,6.3,.5,.6,w,dent=.4); b.strip([[(x,y,6.8) for x,y in offset(G,.5)],[(x,y,9.4) for x,y in ngon(8,14,pi/8)]],'paint_green',smooth=0)
    for s in(-1,1):
        x=s*13; P=rect(x,-25,5,5); b.bayring(P,1.2,4.6,5,[(0,.05,3,3.8,'round','dark')],w,th=.5,frame='brick',mull=None); b.cornice(P,5.4,.4,.5,'brick'); b.hip(P,5.8,6.5,'paint_green',.3); b.lathe([(.2,0),(.35,.4),(.02,1.4)],'gold',8,cx=x,cy=-25,z=12.2)
    # bell tower
    x,y=19,18; P=ngon(8,3.6,pi/8,x,y); b.bayring(P,1.2,13,99,[(0,9,1.5,3.2,'round','dark')],k,frame=w,th=.5,mull=None); b.cornice(P,13.6,.5,.6,w); b.lathe([(3.8,14.2),(.5,26)],'paint_green',8,pi/8,pi/8+tau,cx=x,cy=y,smooth=0); onion(x,y,25.8,.9,('gold',),'ribs',10,1.2)
def fernsehturm(b):
    c='concrete_white'; b.prism(ngon(6,46,0),-3,.2,'paving_grey')
    for i in range(6): # folded roof pavilions
        with b.at(rz=i*pi/3):
            b.box(13,-7,.2,34,7,5.4,'glass_dark'); b.mesh([(9,-9,7),(38,-10,5.6),(38,10,5.6),(9,9,7),(24,0,11.5),(41,0,9.2)],[(0,1,4),(1,5,4),(5,2,4),(2,3,4),(3,0,4)],c); b.mesh([(9,-9,7),(38,-10,5.6),(38,10,5.6),(9,9,7),(41,0,5.4)],[(0,2,1),(0,3,2),(1,2,4)],c)
    z=np.linspace(0,200,24); r=16*np.exp(-z/16)*.0+ 4.6+ (11.5)*np.exp(-z/19)+ 3.4*(1-z/200); b.lathe(list(zip(r,z)),c,48,smooth=60)
    R=16; zc=214; t=np.linspace(-pi/2*.8,pi/2*.86,25)
    b.lathe([(R*math.cos(a),zc+R*math.sin(a)) for a in t],'steel',64,smooth=30)
    if b.lod<2: # faceted pyramid panels
        for a0,a1 in zip(t[:-1:2],t[2::2]):
            if zc+R*math.sin(a0)>203 and zc+R*math.sin(a1)<213: continue
            am=(a0+a1)/2; n=max(12,int(64*math.cos(am))); 
            def f():
                d=pi/n; q=lambda a,p,rr:(rr*math.cos(a)*math.cos(p),rr*math.cos(a)*math.sin(p),zc+rr*math.sin(a)); b.mesh([q(a0,-d,R*1.002),q(a0,d,R*1.002),q(a1,d,R*1.002),q(a1,-d,R*1.002),q(am,0,R*1.028)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'steel')
            b.inst(f,[T(rz=tau*i/n) for i in range(n)])
    for z0,h in((203.6,3),(207.8,3)): 
        rr=math.sqrt(R*R-(z0+h/2-zc)**2)+.35; b.lathe([(rr-.8,z0-.3),(rr+.2,z0),(rr+.1,z0+h),(rr-.8,z0+h+.3)],'glass_dark',64); b.inst(lambda:b.box(rr-.1,-.08,z0,rr+.3,.08,z0+h,'steel'),[T(rz=tau*i/60) for i in range(60)])
    b.lathe([(7,228.5),(6.4,232),(5.2,233),(5,236),(4.2,236.5),(4,247),(3,247.5)],c,32); 
    for z in(238,241.5,245): b.lathe([(4,z),(5.2,z+.2),(5.2,z+.7),(4,z+.9)],'paint_grey',32)
    zz=247.5
    for i,(r,h) in enumerate(((2.6,14),(2.6,14),(2.1,14),(2.1,14),(1.5,13),(1.5,13),(1.0,12),(1.0,12),(.6,9),(.25,5.5))): b.lathe([(r,zz),(r,zz+h),(0,zz+h)],'paint_red' if i%2==0 else 'paint_white',20); zz+=h
ALL=dict(eiffel_tower=eiffel,arc_de_triomphe=arc_triomphe,elizabeth_tower_big_ben=big_ben,colosseum=colosseum,leaning_tower_of_pisa=pisa,brandenburg_gate=brandenburg,parthenon=parthenon,saint_basils_cathedral=st_basil,berlin_tv_tower=fernsehturm)
