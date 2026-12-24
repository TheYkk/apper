from lib import *
from turkey import bendmap,barrier,ribs,semi,pointed,cosx,band,soffit,jamb,ring
P3=lambda x,y,z:np.stack(np.broadcast_arrays(A(x),A(y),A(z)),-1).astype(float)
def tracks(b,ys,xs,zf,sleepers=True):
    if b.lod==2: return
    m=b.mat; b.at(mat='rail_steel')
    for y in ys:
        for r in(-.7175,.7175): p=P3(xs,y+r,zf(xs)+.30); b.beams(p[:-1],p[1:],.08,.17)
    if b.lod==0 and sleepers:
        b.at(mat='timber'); c=np.arange(xs[0],xs[-1],.75)
        for y in ys: b.box(P3(c,y,zf(c)+.13),(.26,2.6,.18))
    b.at(mat=m)

def goldengate(lod):
    b=B('golden_gate_bridge',lod); common(b); b.tide=(-1,4)
    for n,t,ti in(('orange','rivet',4),('cable','paint',3),('orange_plain','paint',5)): b.material(n,t,ti,'c0432b')
    b.material('concrete','concrete',6,'d9d2c4'); b.material('road','road_goldengate',1); b.material('walk','concrete',5,'b9b4aa')
    L=1280.2;T=L/2;S=342.9;E=T+S; g=lambda x:np.where(abs(A(x))<T,79.5-4.2*(A(x)/T)**2,75.3-8.4/T*(abs(A(x))-T)); pan=7.62*(1,2,8)[lod]; YT=13.7
    def truss(x0,x1,D=7.62,lat=True):
        n=max(2,int(round((x1-x0)/pan))); n+=n%2; X=np.linspace(x0,x1,n+1); zt=g(X)-.75; zb=zt-D; b.at('deck','orange')
        if lod==2:
            for s in(1,-1): b.sweep([(s*YT-.4,-.4),(s*YT+.4,-.4),(s*YT+.4,-.4-D),(s*YT-.4,-.4-D)],X,g)
            return
        for s in(1,-1):
            t,u=P3(X,s*YT,zt),P3(X,s*YT,zb); b.beams(t[:-1],t[1:],.75,.85); b.beams(u[:-1],u[1:],.75,.85); b.beams(u,t,.45,.5,(0,1,0)); e=np.arange(0,n,2); b.beams(t[e],u[e+1],.45,.6,(0,1,0)); b.beams(u[e+1],t[e+2],.45,.6,(0,1,0))
            if lod==0: b.box(P3(X,s*YT,zt-.55),(1.9,.86,1.3)); b.box(P3(X,s*YT,zb+.55),(1.9,.86,1.3))
        b.beams(P3(X,-YT,zt-.6),P3(X,YT,zt-.6),.45,1.7)
        if lod==0:
            b.beams(P3(X,-YT,zb),P3(X,YT,zb),.4,.5); m=(X[:-1]+X[1:])/2; z=(zb[:-1]+zb[1:])/2
            for s in(1,-1): b.beams(P3(X[:-1],s*YT,zb[:-1]),P3(X[1:],0,zb[1:]),.35,.35); b.beams(P3(X[1:],0,zb[1:]),P3(X[1:],s*YT,zb[1:]),.3,.3)
            for y in(-7.5,-4.5,-1.5,1.5,4.5,7.5): q=P3(X,y,g(X)-.55); b.beams(q[:-1],q[1:],.25,.7)
    truss(-E+6,-T-8.5); truss(-T+8.5,T-8.5); truss(T+8.5,E-6)
    xN,xS=E+352.,-E-103.-290.; xs=np.unique(np.concatenate([steps(xS,-E,(15.24,45,150)[lod]),steps(-E,-T,(15.24,45,170)[lod]),steps(-T,T,(15.24,45,160)[lod]),steps(T,E,(15.24,45,170)[lod]),steps(E,xN,(15.24,45,150)[lod])]))
    b.at('deck','orange_plain'); b.sweep([(9.45,-.08),(9.45,-.35),(-9.45,-.35),(-9.45,-.08)],xs,g); b.at(mat='road'); b.road(-9.45,9.45,xs,g)
    def side(x):   # sidewalks bulge around the tower legs
        d=np.minimum(abs(A(x)-T),abs(A(x)+T)); return np.interp(d,[0,9,13,1e9],[1,1,0,0])*6.6
    XS=np.unique(np.concatenate([xs]+[c+np.array([-13,-9,0,9,13]) for c in(-T,T)]))
    if lod<2:
        for s in(1,-1):
            k=side(XS); a,c=9.6+k*.72,13.4+k; b.at(mat='walk'); z=g(XS)+.18; q=np.stack([P3(XS[:-1],s*a[:-1],z[:-1]),P3(XS[1:],s*a[1:],z[1:]),P3(XS[1:],s*c[1:],z[1:]),P3(XS[:-1],s*c[:-1],z[:-1])],1); q=q if s>0 else q[:,::-1]; b.quads(q); b.at(mat='orange_plain'); b.quads((q-[0,0,.4])[:,::-1])
            for y in(a,c): 
                p=P3(XS,s*y,z); 
                for h,w in((1.25,.12),(.12,.1)): b.beams(p[:-1]+[0,0,h],p[1:]+[0,0,h],.1,w)
                if lod==0:
                    X=np.arange(xs[0],xs[-1],1.27); q=P3(X,s*np.interp(X,XS,y),np.interp(X,XS,z)); b.beams(q,q+[0,0,1.2],.05,.5)
                else: b.beams(p[:-1]+[0,0,.65],p[1:]+[0,0,.65],.05,.8)
            b.sweep([(s*9.3,0),(s*9.55,0),(s*9.55,.75),(s*9.3,.75)],xs,g); b.lamps(np.arange(-E+22,E,45.72)+(11 if s>0 else 0),s*13.1,lambda x:g(x)+.2,-s*2.4,8.2)
    # towers
    st=[(13,40,16.4,10.),(40,66,15.4,9.4),(66,108,13.4,8.1),(108,146,12.,7.5),(146,183,10.6,6.9),(183,218,9.3,6.3),(218,227.,8.,5.6)]; struts=[(107,13.),(146,11.5),(183,10.2),(218.5,10.5)]
    for X in(-T,T):
        b.at('towers','orange')
        for s in(1,-1):
            for z0,z1,lx,ly in st:
                if lod==2: b.loft([rect(X,s*YT,lx,ly,z0),rect(X,s*YT,lx,ly,z1)],cap1=True); continue
                c=(.75,.45); b.loft([notched(X,s*YT,lx,ly,z,*c) for z in(z0,z1-1.2)],cap1=True); b.loft([notched(X,s*YT,lx-1.,ly-1,z,.6,.4) for z in(z1-1.2,z1)],cap1=True)
                if lod==0:
                    for q in np.arange(z0+3.5,z1-3,7.): b.loft([notched(X,s*YT,lx+.1,ly+.1,z,*c) for z in(q,q+.3)])
                    for y in(-1.4,0,1.4): b.box([(X+d*(lx/2),s*YT+y,(z0+z1)/2-.6) for d in(1,-1)],(.3,.5,z1-z0-3))
            b.loft([rect(X,s*YT,6.4,3.6,227,.5),rect(X,s*YT,4.4,2.6,230.4,.5)],cap1=True)
        for zc,h in struts:
            i=max(j for j,q in enumerate(st) if q[0]<zc+2); lx=st[i][2]*.72; w=YT-st[i][3]/2+.4; b.box((X,0,zc),(lx,2*w,h),caps=True)
            if lod<2:
                b.box([(X,0,zc+h/2-.5),(X,0,zc-h/2+.5)],(lx+.9,2*w,1.)); ribs(b,(X-lx/2,X+lx/2),-w+1,w-1,zc-h/2+1,zc+h/2-1,1.45,.35,.55)
                m=(8,3)[lod]; k=4.6   # curved haunches under each portal strut
                for s in(1,-1):
                    t=np.linspace(0,np.pi/2,m+1); c=[(X-lx/2,s*(w-k+k*np.sin(a)),zc-h/2-k+k*np.cos(a)) for a in t]; b.extrude([(X-lx/2,s*w,zc-h/2)]+c,(lx,0,0))
        for z0,z1 in((15,39),(42,64)):                                   # X bracing below the roadway
            w=YT-4.8
            for d in(-3.6,3.6): b.laced([(X+d,-w,z0),(X+d,w,z0)],[(X+d,w,z1),(X+d,-w,z1)],1.5,1.9,(1,0,0),.3,2.2)
        for zc in(40.5,): b.box((X,0,zc),(10,18,3.2))
        b.at(mat='concrete'); sth=X<0; n=(48,20,8)[lod]
        b.loft([stadium(X,0,24.5,48,z,n) for z in(-14,9)],cap1=True); b.loft([stadium(X,0,21,44.,z,n) for z in(9,13)],cap1=True)
        if sth: # oval fender of the south tower
            for r in(0,): O,I=[[stadium(X,0,47-e,94-e,z,n) for z in(-14,4.6)] for e in(0,8.5)]; b.loft(O); b.loft([q[::-1] for q in I]) ; q=np.stack([O[1],np.roll(O[1],-1,0),np.roll(I[1],-1,0),I[1]],1); b.quads(q)
            b.d[('towers','concrete')]=b.d[('towers','concrete')]
        b.beacon([(X,s*YT,231.4) for s in(1,-1)],1.1)
    zd=lambda x:g(x)-.4; side_h=np.arange(15.24,S-20,15.24)
    suspension(b,L,229.3,84.2,[(sg*E,float(g(E))+3.5,12.,sg*(T+side_h)) for sg in(1,-1)],(YT,-YT),.462,np.arange(-T+15.24,T-10,15.24),zd,.034*1.4,.9)
    # concrete pylons, Fort Point arch, viaducts
    def pylon(x,h=17.):
        b.at('approaches','concrete'); z=float(g(x))
        for s in(1,-1):
            for a,c,lx,ly in((-6,z-14,15,9.5),(z-14,z+h*.55,13,8),(z+h*.55,z+h*.85,11.2,6.6),(z+h*.85,z+h,9.4,5.)):
                b.loft([notched(x,s*16.4,lx,ly,q,.7,.5) if lod<2 else rect(x,s*16.4,lx,ly,q) for q in(a,c)],cap1=True)
                if lod==0:
                    for d in(-2.4,0,2.4): b.box([(x+d,s*(16.4+ly/2*1),(a+c)/2)],(.8,.3,(c-a)*.92))
        b.box((x,0,z/2-5),(11,26,z+8-4))
    pylon(-E); pylon(-E-103.); pylon(E); b.at('approaches','orange'); x0,x1=-E-103+6.5,-E-6.5; n=(12,12,6)[lod]; X=np.linspace(x0,x1,n+1); t=(X-(x0+x1)/2)/((x1-x0)/2); zl=60-38*t*t; zu=zl+4.6; zt=g(X)-1.
    for s in(1,-1):
        l,u,t_=P3(X,s*YT,zl),P3(X,s*YT,np.minimum(zu,zt-1)),P3(X,s*YT,zt); b.beams(l[:-1],l[1:],1.,1.2); b.beams(u[:-1],u[1:],1.,1.); b.beams(t_[:-1],t_[1:],.9,1.2); b.beams(l,t_,.6,.7,(0,1,0)) 
        if lod<2: b.beams(l[:-1],u[1:],.4,.5,(0,1,0)); b.beams(u[:-1],l[1:],.4,.5,(0,1,0)); b.beams(u[:-1:2],t_[1::2],.4,.4,(0,1,0)); b.beams(t_[1::2],u[2::2],.4,.4,(0,1,0))
    if lod<2: b.beams(P3(X,-YT,zl),P3(X,YT,zl),.5,.6); b.beams(P3(X,-YT,zt),P3(X,YT,zt),.5,1.6); b.beams(P3(X[:-1],-YT,zl[:-1]),P3(X[1:],YT,zl[1:]),.35,.35); b.beams(P3(X[:-1],YT,zl[:-1]),P3(X[1:],-YT,zl[1:]),.35,.35)
    for a,c in((xS,-E-103-7),(E+7,xN)):
        truss(a,c,6.); nb=round((c-a)/38.1); b.at('approaches','orange')
        for x in np.linspace(a,c,nb+1)[(1 if a<0 else 1):-1]:
            z=float(g(x))-7.; gd=max(0,min(z-8,(abs(x)-E-90)*.13))
            for d in(-3.8,3.8):
                b.beams([(x+d,s*15,gd-6) for s in(1,-1)],[(x+d*.8,s*11.5,z) for s in(1,-1)],1.,1.,(1,0,0))
                if lod<2:
                    k=max(1,int((z-gd)//13)); zz=np.linspace(gd,z,k+1); w=lambda q:np.interp(q,[gd-6,z],[15,11.5])
                    for u,v in zip(zz[:-1],zz[1:]): b.beams([(x+d,-w(u),u),(x+d,w(u),u),(x+d,-w(v),v)],[(x+d,w(v),v),(x+d,-w(v),v),(x+d,w(v),v)],.45,.45,(1,0,0))
            if lod<2: b.beams([(x-3.6,s*13,(gd+z)/2) for s in(1,-1)],[(x+3.6,s*13,(gd+z)/2) for s in(1,-1)],.5,.5)
        e=a if a<0 else c; b.at(mat='concrete'); b.box((e+np.sign(e)*4,0,float(g(e))-12),(9,30,23.4))
    return b

def sydney(lod):
    b=B('sydney_harbour_bridge',lod); common(b); b.tide=(-1,3)
    b.material('steel','rivet',4,'6b7276'); b.material('granite','granite',6,'f0e6d6'); b.material('dressed','granite',4,'fff4e4'); b.material('road','road_sydney',1); b.material('asphalt','asphalt',6); b.material('rail_steel','paint',2,'7a6455',rough=.6); b.material('timber','paint',2,'5d5045')
    n=28; HL=251.5; X=np.linspace(-HL,HL,n+1); t=X/HL; zl=9+107*(1-t*t); d=18+39*abs(t)**4.2; zu=zl+d; YT=15.; g=lambda x:59.5-5.*(A(x)/HL)**2 if 0 else np.where(abs(A(x))<HL,59.5-3.5*(A(x)/HL)**2,56-.028*(abs(A(x))-HL)); XE=HL+34+5*52.
    b.at('arch','steel'); sz=np.interp(abs(t),[0,1],[1.05,1.5])
    for s in(1,-1):
        l,u=P3(X,s*YT,zl),P3(X,s*YT,zu); k=(sz[1:]+sz[:-1])/2; b.beams(l[:-1],l[1:],k*1.05,k*1.35,(0,0,1)); b.beams(u[:-1],u[1:],k*.95,k*1.1); mid=n//2
        i0=np.where(np.arange(n)<mid,np.arange(n),np.arange(n)+1); i1=np.where(np.arange(n)<mid,np.arange(n)+1,np.arange(n)); 
        if lod==0:
            b.laced(l,u,1.0,1.1,(0,1,0),.24,1.6); b.laced(u[i0],l[i1],1.,1.15,(0,1,0),.26,1.6)
            b.box(P3(X,s*YT,zl+.9),(3.2,1.5,3.)); b.box(P3(X,s*YT,zu-.8),(3.,1.4,2.6))
        else: b.beams(l,u,.95,1.,(0,1,0)); b.beams(u[i0],l[i1],.95,1.,(0,1,0))
    cl=(abs(zl-52)<9)
    for z,w,h in((zl,.8,1.),(zu,.8,1.)):
        m=np.ones(n+1,bool) if z is zu else (zl>70)|(zl<46)
        b.beams(P3(X,-YT,z)[m],P3(X,YT,z)[m],w,h)
        if lod<2:
            mm=m[:-1]&m[1:]; a1,a2=P3(X[:-1],-YT,z[:-1])[mm],P3(X[1:],YT,z[1:])[mm]; c1,c2=P3(X[:-1],YT,z[:-1])[mm],P3(X[1:],-YT,z[1:])[mm]
            (b.laced if lod==0 else b.beams)(np.concatenate([a1,c1]),np.concatenate([a2,c2]),.7,.7)
    if lod<2: # sway frames between the trusses above the traffic envelope
        for i in range(n+1):
            z0=max(zl[i],68 if zl[i]<68 else zl[i]); z1=zu[i]
            if z1-z0>9: b.beams([(X[i],-YT,z0),(X[i],YT,z0)],[(X[i],YT,z1),(X[i],-YT,z1)],.5,.5,(1,0,0))
        gx=np.linspace(-9.,9.,2); up=np.abs(t)<.70; # crown gantry / arch walkway handrails
        for s in(1,-1):
            q=P3(X,s*YT,zu+1.7); b.beams(q[:-1],q[1:],.06,.06)
    # deck
    dx=(17.964,35.9,125.75)[lod]; xa=steps(-HL,HL,dx); xl=np.concatenate([-steps(HL,XE,(17.3,52,130)[lod])[::-1],xa[1:-1],steps(HL,XE,(17.3,52,130)[lod])]); b.at('deck','steel')
    b.sweep([(24.4,-.05),(24.4,-1.1),(-24.4,-1.1),(-24.4,-.05)],xl,g); b.at(mat='road'); b.road(-12,12,xl,lambda x:g(x)+.02); b.at(mat='asphalt'); b.road(16.6,22.2,xl,lambda x:g(x)+.02) if 0 else b.sweep([(22.2,.02),(16.6,.02)],xl,g,closed=False); b.at(mat='asphalt'); b.sweep([(24.3,.2),(22.4,.2)],xl,g,closed=False); tracks(b,(-18.7,-22.4),xl,g)
    if lod<2:
        b.at(mat='steel'); c=X[1:-1]; z=g(c); b.beams(P3(c,-24.2,z-2.6),P3(c,24.2,z-2.6),.9,3.2); lo=(zl[1:-1]>z-2)
        for s in(1,-1):
            b.beams(P3(c,s*YT,z-3),P3(c,s*YT,zl[1:-1]),.65,.75,(0,1,0))
            for y in(3.5,8.5,12.5,19.,23.5): q=P3(xa,s*y,g(xa)-1.6); b.beams(q[:-1],q[1:],.4,1.1)
        barrier(b,[12.4,-12.4,16.3,-16.3],xl,g,.9,.35); b.at(mat='galv'); [b.rail(y,xl,lambda x:g(x)+.2,h,3.,4) for y,h in((24.3,2.6),(22.3,1.2),(-24.3,2.6))]
        b.lamps(np.arange(-XE+20,XE,36.),12.5,g,-3.,9.5); b.lamps(np.arange(-XE+38,XE,36.),-12.5,g,3.,9.5)
    # abutment towers & pylons
    for sg in(1,-1):
        x=sg*(HL+17); b.at('pylons','granite'); zt=float(g(x)); w0,w1=HL+1.5,HL+33
        for lx,ly,a,c in((40,86,-10,7),(33,80,7,zt-10.),):
            b.loft([rect(x,0,lx,ly,a),rect(x,0,lx-1.2,ly-1.2,c)],cap1=True); b.at(mat='dressed'); b.loft([rect(x,0,lx+.3,ly+.3,c-1.2),rect(x,0,lx+.3,ly+.3,c+.3)],cap0=True,cap1=True) if lod<2 else None; b.at(mat='granite')
        b.loft([rect(x,0,29,56,zt-10,0),rect(x,0,29,56,zt-1.1)],cap1=True)
        if lod<2: 
            b.at(mat='glass'); [b.box((x+k*16.35,y,24),(.3,7,22)) for k in(1,-1) for y in(-10,10)] if 0 else None
        for s in(1,-1):
            y=s*32.4; b.at(mat='granite'); lv=[(zt-10,zt+1.5,21,13.6),(zt+1.5,zt+9,19.4,12.4),(zt+9,80,17.6,11.2),(80,85,16.2,10.),(85,89,13.8,8.2)]
            for i,(a,c,lx,ly) in enumerate(lv):
                b.at(mat='granite'); b.loft([rect(x,y,lx,ly,a),rect(x,y,lx-.5,ly-.4,c)],cap1=True)
                if lod<2: b.at(mat='dressed'); b.loft([rect(x,y,lx+.5,ly+.5,q) for q in(c-.9,c+.1)],cap0=True,cap1=True)
                if lod==0 and i==2:
                    for f in(-1,1):          # recessed bays with slit windows
                        b.box([(x+e,y+f*(ly/2+.05),(a+c)/2) for e in(-6.3,-2.1,2.1,6.3)],(1.6,.7,c-a-1.6)); b.box([(x+f*(lx/2+.05),y+e,(a+c)/2) for e in(-3.7,0,3.7)],(.7,1.3,c-a-1.6))
                        b.at(mat='glass'); b.box([(x+e,y+f*(ly/2-.02),z) for e in(-4.2,0,4.2) for z in(a+4,a+9.5)],(1.1,.14,3.2)); b.box([(x+f*(lx/2-.02),y+e,z) for e in(-1.85,1.85) for z in(a+4,a+9.5)],(.14,1.,3.2)); b.at(mat='dressed')
        # bearings
        b.at('arch','steel'); [b.extrude([(sg*(HL-3),s*YT-1.8,zl[0]+1.5),(sg*(HL+3),s*YT-1.8,zl[0]+2.5),(sg*(HL+3),s*YT-1.8,2),(sg*(HL-1),s*YT-1.8,3)],(0,3.6,0)) for s in(1,-1)]
        b.at('pylons','granite'); b.box((sg*(HL+3),0,1),(16,44,10))
        # approach spans
        for i in range(5):
            a=HL+34+i*52; m=(8,8,2)[lod]; xx=sg*np.linspace(a,a+52,m+1); zt_=g(xx)-1.5; D=8.; b.at('approaches','steel')
            for s in(1,-1):
                T_,U=P3(xx,s*YT,zt_),P3(xx,s*YT,zt_-D); 
                if lod==2: b.sweep([(s*YT-.4,-1.2),(s*YT+.4,-1.2),(s*YT+.4,-9.5),(s*YT-.4,-9.5)],np.sort(xx),g); continue
                b.beams(T_[:-1],T_[1:],.8,.9); b.beams(U[:-1],U[1:],.8,.9); b.beams(T_,U,.5,.55,(0,1,0)); b.beams(T_[0:-1:2],U[1::2],.6,.7,(0,1,0)); b.beams(U[1::2],T_[2::2],.6,.7,(0,1,0))
            if lod<2: b.beams(P3(xx,-24,zt_-.8),P3(xx,24,zt_-.8),.5,1.7); b.beams(P3(xx,-YT,zt_-D),P3(xx,YT,zt_-D),.4,.5); b.beams(P3(xx[:-1],-YT,zt_[:-1]-D),P3(xx[1:],YT,zt_[1:]-D),.35,.35)
            xp=sg*(a+52); z=float(g(xp))-10.; b.at(mat='granite')
            if i<4:
                for s in(1,-1): b.loft([rect(xp,s*YT,6.6,9.,-6),rect(xp,s*YT,4.6,6.6,z-1.)]); b.loft([rect(xp,s*YT,5.6,7.6,q) for q in(z-1.4,z+.1)],cap0=True,cap1=True)
                b.box((xp,0,z-4),(3.4,26,3.))
            else: b.box((xp+sg*3,0,float(g(xp))/2-3.6),(8,52,float(g(xp))+5))
    b.beacon([(0,s*YT,zu[n//2]+3) for s in(1,-1)],1.); b.at('arch','steel'); [b.cyls([(0,s*YT,zu[14])],[(0,s*YT,zu[14]+(12 if 1 else 0))],.16,6) for s in(1,-1)]
    return b

def millau(lod):
    b=B('millau_viaduct',lod); common(b); b.material('concrete','concrete',6,'f4f1ea'); b.material('white','paint',8,'f2f3f1'); b.material('cable','paint',3,'f4f4f2'); b.material('road','road_millau',1); b.material('screen','paint',3,'dfe6ea',rough=.35)
    H=[94.5,244.96,221.05,144.21,136.42,111.94,77.56]; X=np.array([-1026,-684,-342,0,342,684,1026.]); E=1230.; g=lambda x:250+.03025*(A(x)+684); b.map=bendmap(lambda x:x/20000.,-1300,1300)
    xs=np.unique(np.concatenate([steps(u,v,(14.25,57,171)[lod]) for u,v in zip([-E,*X],[*X,E])])); b.at('deck','white')
    b.sweep([(13.9,-.05),(16.,-.35),(16.,-.75),(13.6,-1.2),(5.5,-4.2),(-5.5,-4.2),(-13.6,-1.2),(-16.,-.75),(-16.,-.35),(-13.9,-.05)],xs,g); b.at(mat='road'); b.road(1.9,13.9,xs,g); b.road(-1.9,-13.9,xs,g)
    if lod<2:
        b.at(mat='white'); barrier(b,[14.1,-14.1,2.,-2.],xs,g,.85,.3)
        for s in(1,-1):
            c=np.arange(-E,E+.1,(4.17,28.5)[lod]); b.beams(P3(c,s*15.8,g(c)-.3),P3(c,s*15.2,g(c)+3.),.12,.22); b.at(mat='screen')
            for k in range((6,2)[lod]): q=P3(xs,s*(15.75-k*(.1,.3)[lod]),g(xs)+.35+k*(.5,1.5)[lod]); b.beams(q[:-1],q[1:],.05,(.3,.95)[lod])
            b.at(mat='white')
    st=[]
    for x,h in zip(X,H):
        z=float(g(x))-4.2; zg=z-h; sp=min(90.,h-8); zs=z-sp; b.at('piers','concrete')
        ox=lambda q:7.9+4.6*np.clip((z-q)/245,0,1.1)**1.; oy=lambda q:4.9+(3.6*np.clip((z-q)/245,0,1.1))
        def sec(q,x0,x1,e=0): # faceted section with chamfered outer corners
            hy=oy(q)+e; c=1.9; x0-=e; x1+=e; return A([(x+x0+c*.8,-hy,q),(x+x1-c*.8,-hy,q),(x+x1,-hy+c*1.3,q),(x+x1,hy-c*1.3,q),(x+x1-c*.8,hy,q),(x+x0+c*.8,hy,q),(x+x0,hy-c*1.3,q),(x+x0,-hy+c*1.3,q)])
        qs=np.concatenate([[zg-10],np.arange(zg,zs,16.)[1:] if lod==0 else [],[zs]]); b.loft([sec(q,-ox(q),ox(q)) for q in qs],cap1=True)
        qs=np.linspace(zs,z-1.3,(7,3,2)[lod])
        for s in(1,-1):
            f=lambda q,e=0:(lambda i,o:sec(q,min(s*i,s*o),max(s*i,s*o),e))(ox(q)-np.interp(q,[zs,z],[ox(zs)-.55,4.1]),ox(q)); b.loft([f(q) for q in qs],cap1=True)
            if lod==0:
                for q in np.arange(zs+6,z-3,8.): b.loft([f(q),f(q+.12)],) if 0 else b.loft([f(v,.05) for v in(q,q+.14)])
            b.at(mat='white'); b.box((x+s*(ox(z)-2.),0,z-.62),(3.2,7.,1.25)); b.at(mat='concrete')
        if lod==0:
            for q in np.arange(zg+4,zs-1,8.): b.loft([sec(v,-ox(v),ox(v),.05) for v in(q,q+.14)])
            # vertical recess on the wide faces
        b.box((x,0,zg-6),(25,20,8))
        # mast
        b.at('masts','white'); D=z+4.2; Mz=38.; ch=.35 if lod<2 else 0
        for s in(1,-1): b.loft([rect(x+s*(6.4),0,3.0,4.6,D-.3,ch),rect(x+s*1.55,0,2.9,3.6,D+Mz,ch)])
        b.loft([rect(x,0,6.,3.6,D+Mz-.5,ch),rect(x,0,5.,3.2,D+Mz+8,ch),rect(x,0,3.4,2.6,D+83,ch),rect(x,0,1.4,1.4,D+87,.2 if lod<2 else 0)],cap0=True,cap1=True)
        if lod==0:
            for q in np.arange(D+48,D+82,3.2): b.loft([rect(x,0,np.interp(q,[D+46,D+83],[5.,3.4])+.1,np.interp(q,[D+46,D+83],[3.2,2.6])+.1,v,.36) for v in(q,q+.12)])
        b.beacon([(x,0,D+87.7)],1.2)
        for i in range(11):
            for s in(1,-1):
                xd=x+s*(38+12.51*i); zt=D+50+3.15*i
                for y in((-.75,.75) if lod==0 else (0,)): st.append(((x+s*1.9,y,zt),(xd,y,float(g(xd))+.1)))
    a,c=A([p for p,_ in st]),A([q for _,q in st]); u=(a-c)/np.linalg.norm(a-c,axis=1,keepdims=True); b.at('cables','cable'); b.cyls(c,a,(.11,.2,.32)[lod],(8,4,3)[lod])
    if lod==0: b.cyls(c-u*.5,c+u*3.5,.2,8); b.cyls(a-u*1.8,a,.18,8)
    b.at('approaches','concrete')
    for sg in(1,-1): z=float(g(sg*E)); b.extrude([(sg*(E-3),-17,z-4.3),(sg*(E+2),-17,z-4.3),(sg*(E+2),-17,z-.1),(sg*(E+26),-17,z-.1),(sg*(E+26),-17,z-24),(sg*(E-3),-17,z-24)],(0,34,0))
    return b

def forth(lod):
    b=B('forth_bridge',lod); common(b); b.tide=(-1,3.5)
    b.material('red','rivet',4,'8a3a2c'); b.material('red_plain','paint',4,'8a3a2c'); b.material('granite','granite',6,'e8dfd0'); b.material('dressed','granite',4,'f6ecdc'); b.material('rail_steel','paint',2,'7a6455',rough=.6); b.material('timber','paint',2,'5d5045'); b.material('decking','concrete',5,'8d867c')
    ZB,ZT=6.,110.; yh=lambda z:18.3-(z-ZB)/(ZT-ZB)*13.3; seg=(20,8,5)[lod]; S=np.array([0,.225,.42,.59,.74,.875,1.]); ARM=207.; dk=48.
    tie=lambda p,q,w,h:b.laced(p,q,w,h,(0,1,0),.24 if w<1.6 else .34,max(w,h)*1.05)
    zb=lambda s:ZB+35.5*(1-(1-s)**1.75); zt=lambda s:ZT-56.*s; yb=lambda s:18.3-13.4*s; yt=lambda s:5.-.1*s
    faces=[]
    for c,hw in((0,39.6),(-583,22.1),(583,22.1)):
        b.at('cantilevers','red_plain')
        for s in(1,-1):
            B0=[A((c+d*hw,s*18.3,ZB)) for d in(-1,1)]; T0=[A((c+d*hw,s*5.,ZT)) for d in(-1,1)]
            b.cyls(B0,T0,1.83,seg); b.cyls([B0[0]],[B0[1]],1.83,seg); tie([T0[0]],[T0[1]],2.6,3.4)
            m=[(B0[k]+T0[k])/2 for k in(0,1)]
            b.cyls([B0[0],B0[1]],[T0[1],T0[0]],1.2,seg)
            if lod==0:
                for k in(0,1): b.cyls([B0[k]-[0,0,1.2]],[B0[k]+[0,0,2.6]],2.9,24); b.box(T0[k],(4.4,2.6,5.))
                for k in(0,1):      # tube stiffening rings
                    for q in np.linspace(.08,.92,12): p=B0[k]+(T0[k]-B0[k])*q; b.cyls([p],[p+(T0[k]-B0[k])*.003],1.93,seg)
            b.at(mat='granite')
            for p in B0: b.loft([circ(p[0],p[1],r,z,(32,14,8)[lod]) for r,z in((8.4,-9),(7.5,ZB-2.4))],smooth=lod<2); b.at(mat='dressed'); b.loft([circ(p[0],p[1],r,z,(32,14,8)[lod]) for r,z in((7.9,ZB-2.4),(7.9,ZB-1.3))],cap0=True,cap1=True); b.at(mat='granite')
            b.at(mat='red_plain')
        # transverse bracing of the tower legs
        for d in(-1,1):
            x=c+d*hw; lv=[ZB,42,75,ZT]
            b.cyls([(x,-18.3,ZB)],[(x,18.3,ZB)],1.1,seg)
            for z0,z1 in zip(lv[:-1],lv[1:]): tie([(x,-yh(z0),z0),(x,yh(z0),z0)],[(x,yh(z1),z1),(x,-yh(z1),z1)],1.2,1.2)
            tie([(x,-yh(z),z) for z in lv[1:]],[(x,yh(z),z) for z in lv[1:]],1.2,1.8)
        b.beams([(c-hw,-18.3,ZB),(c-hw,18.3,ZB)],[(c+hw,18.3,ZB),(c+hw,-18.3,ZB)],1.3,1.3)
        for d in(-1,1):
            x0=c+d*hw; XN=x0+d*ARM*S; r=np.interp(S,[0,1],[1.83,.75])
            for s in(1,-1):
                bt=P3(XN,s*yb(S),zb(S)); tp=P3(XN,s*yt(S),zt(S)); n=(10,4,1)[lod]; q=np.linspace(0,1,6*n+1); 
                pts=P3(np.interp(q*6,range(7),XN),s*np.interp(q*6,range(7),yb(S)),np.interp(q*6,range(7),bt[:,2])); b.tube(pts,np.interp(np.interp(q*6,range(7),S),[0,1],[1.83,.75]),seg)
                for i in range(6):
                    k=1-S[i]; w=1.+1.7*k; tie([tp[i]],[tp[i+1]],.8+1.8*k,1.2+2.*k)                  # top tension member
                    if i<5 or 1: b.cyls([bt[i]],[tp[i+1]],.45+.75*k,seg)                               # tubular strut
                    tie([tp[i]],[bt[i+1]],.7+1.*k,.9+1.3*k)                                          # lattice tie
                    if lod==0: b.box([bt[i+1]],(2.2+1.6*k,1.+k,2.2+1.8*k)); b.box([tp[i+1]],(2.4+1.4*k,1.+k,2.2+1.4*k))
            bl,br=P3(XN,-yb(S),zb(S)),P3(XN,yb(S),zb(S)); tl,tr=P3(XN,-yt(S),zt(S)),P3(XN,yt(S),zt(S))
            tie(bl[1:],br[1:],.9,1.1)
            if lod<2:
                b.beams(np.concatenate([bl[:-1],br[:-1]]),np.concatenate([br[1:],bl[1:]]),.7,.7); b.beams(tl[1:],tr[1:],.6,.8)
                for i in range(6): # sway frames in the plane of each pair of tubular struts, above the train envelope
                    z0,z1=zb(S[i]),zt(S[i+1]); h=dk+9
                    if z1-h<9: continue
                    q=lambda sd,z,i=i:A((XN[i],sd*yb(S[i]),zb(S[i])))+(A((XN[i+1],sd*yt(S[i+1]),zt(S[i+1])))-A((XN[i],sd*yb(S[i]),zb(S[i]))))*(z-zb(S[i]))/(zt(S[i+1])-zb(S[i]))
                    m=(h+z1)/2; b.beams([q(1,h),q(1,m)],[q(-1,h),q(-1,m)],.5,.6); b.beams([q(1,h),q(-1,h),q(1,m),q(-1,m)],[q(-1,m),q(1,m),q(-1,z1),q(1,z1)],.45,.45)
                for i in range(1,6): # trestles carrying the internal viaduct
                    if dk-4-zb(S[i])>3: b.beams([(XN[i],-yb(S[i])*.93,zb(S[i])),(XN[i],yb(S[i])*.93,zb(S[i]))],[(XN[i],-4.4,dk-3.6),(XN[i],4.4,dk-3.6)],.9,.9,(1,0,0))
            faces.append((XN[-1],d))
    b.at('cantilevers','red_plain'); e=np.array([39.6+ARM,583-22.1-ARM])                                                       # suspended spans
    for sg in(1,-1):
        n=8; X=np.linspace(*(sg*e),n+1); u=np.linspace(-1,1,n+1); zu=54.+3.6*(1-u*u); zd_=0*u+41.5
        for s in(1,-1):
            T_,U=P3(X,s*4.9,zu),P3(X,s*4.9,zd_); tie(T_[:-1],T_[1:],.9,1.2); tie(U[:-1],U[1:],.9,1.2); b.beams(T_,U,.5,.6,(0,1,0))
            tie(T_[:-1],U[1:],.55,.8); tie(U[:-1],T_[1:],.55,.8)
        if lod<2: b.beams(P3(X,-4.9,zu),P3(X,4.9,zu),.5,.6); b.beams(P3(X[:-1],-4.9,zu[:-1]),P3(X[1:],4.9,zu[1:]),.35,.35); b.beams(P3(X[:-1],4.9,zu[:-1]),P3(X[1:],-4.9,zu[1:]),.35,.35)
    XA=583+22.1+ARM; XN_,XS_=XA+5*51.2,-XA-10*51.2                                                                      # approach viaducts, deck
    X=np.unique(np.concatenate([steps(XS_,-XA,(6.4,25.6,170)[lod]),steps(-XA,XA,(6.4,25.6,205)[lod]),steps(XA,XN_,(6.4,25.6,128)[lod])])); b.at('deck','red'); fl=lambda x:0*A(x)+dk
    b.sweep([(4.7,-.3),(4.7,-.7),(-4.7,-.7),(-4.7,-.3)],X,fl); b.at(mat='decking'); b.sweep([(4.6,-.02),(-4.6,-.02)],X,fl,closed=False); tracks(b,(-1.85,1.85),X,fl); b.at(mat='red')
    m=abs(X)<=XA+.01; Xi=X[m]
    for s in(1,-1):
        for z,h in((dk-.2,.5),(dk-3.6,.5)): b.beams(P3(Xi[:-1],s*4.3,z),P3(Xi[1:],s*4.3,z),.5,h)
        if lod==0: b.beams(P3(Xi[:-1],s*4.3,dk-.4),P3(Xi[1:],s*4.3,dk-3.5),.2,.35,(0,1,0)); b.beams(P3(Xi[:-1],s*4.3,dk-3.5),P3(Xi[1:],s*4.3,dk-.4),.2,.35,(0,1,0)); b.beams(P3(Xi,s*4.3,dk-3.5),P3(Xi,s*4.3,dk-.4),.3,.3,(0,1,0))
        else: b.beams(P3(Xi[:-1],s*4.3,dk-1.9),P3(Xi[1:],s*4.3,dk-1.9),.2,2.6)
        if lod<2: b.at(mat='galv'); b.rail(s*4.75,X,fl,1.4,3.2,4); b.at(mat='red')
    for a,n,sg in((XA,5,1),(XA,10,-1)):
        for i in range(n):
            u=sg*np.linspace(a+i*51.2,a+(i+1)*51.2,(9,9,2)[lod]); b.at('approaches','red')
            for s in(1,-1):
                T_,U=P3(u,s*4.4,dk-.9),P3(u,s*4.4,dk-7.6)
                if lod==2: b.sweep([(s*4.4-.35,-.6),(s*4.4+.35,-.6),(s*4.4+.35,-7.9),(s*4.4-.35,-7.9)],np.sort(u),fl); continue
                b.beams(T_[:-1],T_[1:],.7,.7); b.beams(U[:-1],U[1:],.7,.7); b.beams(T_,U,.4,.45,(0,1,0)); b.beams(T_[:-1],U[1:],.35,.55,(0,1,0)); b.beams(U[:-1],T_[1:],.35,.55,(0,1,0))
            if lod<2: b.beams(P3(u,-4.4,dk-7.6),P3(u,4.4,dk-7.6),.35,.4); b.beams(P3(u[:-1],-4.4,dk-7.6),P3(u[1:],4.4,dk-7.6),.3,.3)
            x=sg*(a+(i+1)*51.2); b.at(mat='granite'); z=dk-8.1
            if i<n-1: b.loft([rect(x,0,7.4,16.5,-7),rect(x,0,4.6,11.6,z-1.4)]); b.at(mat='dressed'); b.loft([rect(x,0,5.4,12.6,q) for q in(z-1.4,z)],cap0=True,cap1=True)
            else: b.box((x+sg*6,0,dk/2-3.6),(13,13,dk+6.)); b.box([(x+sg*6,s*5.8,dk+.6) for s in(1,-1)],(13,1.2,1.3))
        # cantilever end pier with arched portal
        x=sg*(XA+1.); b.at('approaches','granite'); b.loft([rect(x,0,12.5,18,-7),rect(x,0,9.5,14.,dk-8.4)],cap1=True); b.at(mat='dressed'); b.loft([rect(x,0,10.4,14.9,q) for q in(dk-9.6,dk-8.3)],cap0=True,cap1=True); b.at(mat='granite')
        for s in(1,-1): b.box((x+sg*0,s*6.3,dk+.5),(8.6,2.4,17.6)); b.at(mat='dressed'); b.box((x,s*6.3,dk+9.2),(9.4,3.,.9)); b.at(mat='granite')
        t=np.linspace(0,np.pi,(17,9,5)[lod]); b.extrude([(x-4.3,5.1*np.cos(q),dk+4.6+3.2*np.sin(q)) for q in t]+[(x-4.3,-5.1,dk+9.3),(x-4.3,5.1,dk+9.3)],(8.6,0,0)); b.at(mat='dressed'); b.box((x,0,dk+9.7),(9.4,15.6,.8))
    b.beacon([(c+d*hw,s*5,ZT+3.2) for c,hw in((0,39.6),(-583,22.1),(583,22.1)) for d in(1,-1) for s in(1,-1)],1.1)
    return b

# ---------------------------------------------------------------- Tower Bridge
def tower(lod):
    b=B('tower_bridge',lod); common(b); b.tide=(-1,3.5)
    b.sub=.9; b.reach=4.; b.material('granite','rockface',4,'efe8dc'); b.material('portland','portland',3,'fffaf0'); b.material('slate','slate',4,'d8dde4'); b.material('blue','rivet',3,'4f93bf'); b.material('white','paint',3,'eceeea'); b.material('navy','rivet',3,'2f5f8c'); b.material('gold','paint',2,'d9a83a',metal=.9,rough=.35); b.material('road','road_tower',1); b.material('walk','concrete',4,'c2bdb2')
    PX,PW=41.15,21.3; R=10.4; g=lambda x:np.interp(abs(A(x)),[0,30.5,52,135,190],[R+.35,R,R,8.6,7.2]); L0=lod==0
    def fp(face,cx,cy,lx,ly):
        """local frame of a wall: (u along wall, w outward) -> world"""
        o,u,w={'+x':((cx+lx/2,cy),(0,1),(1,0)),'-x':((cx-lx/2,cy),(0,-1),(-1,0)),'+y':((cx,cy+ly/2),(-1,0),(0,1)),'-y':((cx,cy-ly/2),(1,0),(0,-1))}[face]
        def P(a,z,d=0.): return (o[0]+u[0]*a+w[0]*d,o[1]+u[1]*a+w[1]*d,z)
        def bx(a,z,sa,sz,d0,d1,m,tone=1.):   # box centred at a,z, from depth d0 to d1
            b.at(mat=m); p=A(P(a,z,(d0+d1)/2)); q=(abs(u[0])*sa+abs(w[0])*(d1-d0),abs(u[1])*sa+abs(w[1])*(d1-d0),sz); b.box(p,q,tone=tone)
        return P,bx,A((w[0],w[1],0.))
    def window(F,a,z0,w,h,lights=2,arch=True,transom=True):
        P,bx,n=F; 
        if lod==2: return
        rise=w*.62 if arch else 0; hs=h-rise; f=pointed(0,w/2,rise,z0+hs) if arch else None
        b.at(mat='glass'); us=np.linspace(-w/2,w/2,9); 
        if arch: pts=[P(a-w/2,z0,.04),P(a+w/2,z0,.04)]+[P(a+q,float(f(q)),.04) for q in us[::-1]]
        else: pts=[P(a-w/2,z0,.04),P(a+w/2,z0,.04),P(a+w/2,z0+h,.04),P(a-w/2,z0+h,.04)]
        b.poly(pts,n)
        if not L0: return
        bx(a-w/2-.16,z0+hs/2,.34,hs+.2,-.05,.26,'portland'); bx(a+w/2+.16,z0+hs/2,.34,hs+.2,-.05,.26,'portland'); bx(a,z0-.18,w+1.,.36,-.05,.42,'portland')
        for i in range(1,lights): q=-w/2+w*i/lights; bx(a+q,z0+(hs+rise*.45)/2,.16,hs+rise*.45,0,.16,'portland')
        if transom and hs>2: bx(a,z0+hs*.55,w,.14,0,.14,'portland')
        b.at(mat='portland')
        if arch:
            us=np.linspace(-w/2-.05,w/2+.05,9); q=A([P(a+k,float(f(np.clip(k,-w/2,w/2)))+.12,.14) for k in us]); b.beams(q[:-1],q[1:],.40,.30,n); 
            for s in(-1,1): k=np.linspace(0,1,5); q=A([P(a+s*w/4+w/4*np.cos(np.pi*v),z0+hs-.1+w/4*1.25*np.sin(np.pi*v),.09) for v in k]); b.beams(q[:-1],q[1:],.14,.14,n)
        else: bx(a,z0+h+.18,w+.9,.34,-.05,.36,'portland')
    def turret(cx,cy,r,z0,z1,spire,levels):
        n=8; b.at(mat='granite'); b.loft([circ(cx,cy,r,z,n) for z in(z0,z1)])
        if lod<2:
            b.at(mat='portland')
            for z in levels: b.loft([circ(cx,cy,r+e,z+d,n) for e,d in((.05,-.35),(.28,-.1),(.28,.15),(.05,.35))])
            if L0:
                a=np.arange(8)*np.pi/4+np.pi/8; 
                for z,zz in zip(levels[:-1],levels[1:]): b.beams(P3(cx+r*np.cos(a),cy+r*np.sin(a),z),P3(cx+r*np.cos(a),cy+r*np.sin(a),zz),.32,.32,(1,0,0))
                a=np.arange(8)*np.pi/4; b.at(mat='glass'); ap=r*np.cos(np.pi/8)
                for z,zz in zip(levels[:-1],levels[1:]):
                    if zz-z>5: h=min(3.2,(zz-z)*.5); q=P3(cx+(ap+.0)*np.cos(a),cy+(ap+.0)*np.sin(a),(z+zz)/2); [b.beams([p-[0,0,h/2]],[p+[0,0,h/2]],.42,.1,(np.cos(t),np.sin(t),0),caps=True) for p,t in zip(q,a)]
        b.at(mat='portland'); b.loft([circ(cx,cy,r+.45,z,n) for z in(z1-.5,z1+.5)],cap0=True,cap1=True)
        if L0: a=np.arange(16)*np.pi/8; b.box(P3(cx+(r+.2)*np.cos(a),cy+(r+.2)*np.sin(a),z1+.95),(.42,.42,.95))
        b.loft([circ(cx,cy,rr,z,n) for rr,z in((r*.82,z1+.5),(r*.80,z1+1.6),(.12,spire))]); 
        if lod<2: b.at(mat='gold'); b.cyls([(cx,cy,spire-.3)],[(cx,cy,spire+1.7)],.07,6); b.box((cx,cy,spire+1.2),(.5,.09,.09)); b.box((cx,cy,spire+.1),(.36,.36,.36))
        if L0:
            b.at(mat='portland'); 
            for q in(.25,.45,.65): rr=r*.8*(1-q)+.12*q; a=np.arange(8)*np.pi/4+np.pi/8; b.box(P3(cx+(rr+.08)*np.cos(a),cy+(rr+.08)*np.sin(a),z1+1.6+(spire-z1-1.6)*q),(.3,.3,.4))
    def gable(F,w,z0,h):
        P,bx,n=F; b.at(mat='granite'); d=1.6; pts=[P(-w/2,z0,-d),P(w/2,z0,-d),P(w/2,z0+h*.38,-d),P(w*.12,z0+h,-d),P(-w*.12,z0+h,-d),P(-w/2,z0+h*.38,-d)]; b.extrude(pts,n*(d+.30))
        if lod==2: return
        b.at(mat='portland'); 
        for s in(1,-1): b.beams([P(s*w/2,z0+h*.38,-.5)],[P(s*w*.12,z0+h,-.5)],.45,1.5,(0,0,1)) ; bx(s*(w/2+.1),z0+h*.3,.8,h*.75,-.7,.4,'portland'); b.at(mat='portland'); q=A(P(s*(w/2+.1),z0+h*.675,-.15)); b.loft([rect(q[0],q[1],1.1,1.1,q[2]),rect(q[0],q[1],.06,.06,q[2]+h*.32)])
        q=A(P(0,z0+h,-.7)); b.loft([rect(q[0],q[1],1.3,1.3,q[2]),rect(q[0],q[1],1.3,1.3,q[2]+.4),rect(q[0],q[1],.08,.08,q[2]+2.6)]); window((P,bx,n) if 0 else ((lambda a,z,dd=0.:P(a,z,dd+.30)),(lambda a,z,sa,sz,d0,d1,m,tone=1.:bx(a,z,sa,sz,d0+.30,d1+.30,m,tone)),n),0,z0+h*.10,w*.36,h*.52,3)
    def gothic(cx,lx,ly,rt,lv,zpar,spire,zr,arch_w,zsp,zcr,win,sg,small=False):
        """tower with road arch along x. lv = string course levels"""
        z0=lv[0]-2.; tx,ty=cx,0
        for i in(-1,1):
            for j in(-1,1): turret(cx+i*(lx/2-.4),j*(ly/2-.4),rt,z0,zpar+1.6,spire,lv+[zpar])
        # side walls (y faces) + end walls (x faces) with the road arch cut out
        b.at(mat='granite'); aw=arch_w/2
        for s in(1,-1): b.quads(edges=(False,False),P=[[(cx+k*lx/2*s,-s*ly/2 if 0 else s*ly/2,z) for k,z in((1,z0),(-1,z0),(-1,zpar),(1,zpar))]])
        f=pointed(0,aw,zcr-zsp,zsp); ys=cosx(-aw,aw,(20,8,4)[lod]); fz=f(ys)
        for s in(1,-1):
            x=cx+s*lx/2
            Q=[[(x,-ly/2,z0),(x,-aw,z0),(x,-aw,zpar),(x,-ly/2,zpar)],[(x,aw,z0),(x,ly/2,z0),(x,ly/2,zpar),(x,aw,zpar)]]+[[(x,ys[i],fz[i]),(x,ys[i+1],fz[i+1]),(x,ys[i+1],zpar),(x,ys[i],zpar)] for i in range(len(ys)-1)]
            Q=A(Q); b.quads(Q if s>0 else Q[:,::-1],edges=(False,False))
            if L0:
                b.at(mat='portland')
                for e,dd in((.35,.35),(1.0,.18)):
                    k=(aw+e)/aw; q=P3(x+s*dd/2-.0,ys*k,zsp+(fz-zsp)*k+0); q=np.concatenate([[[x+s*dd/2,-aw-e,z0+2]],q,[[x+s*dd/2,aw+e,z0+2]]]); b.beams(q[:-1],q[1:],dd,.5,(1,0,0)) if 0 else b.beams(q[:-1],q[1:],.5,dd+.2,(1,0,0))
                b.at(mat='granite')
        xx0,xx1=cx-lx/2,cx+lx/2; T_=[[(xx0,ys[i],fz[i]),(xx0,ys[i+1],fz[i+1]),(xx1,ys[i+1],fz[i+1]),(xx1,ys[i],fz[i])] for i in range(len(ys)-1)]; T_=A(T_); n=np.cross(T_[0][2]-T_[0][0],T_[0][3]-T_[0][1]); b.at(mat='portland'); b.quads(T_ if n[2]<0 else T_[:,::-1],tone=.85)
        for s in(1,-1): q=A([(xx0,s*aw,z0),(xx1,s*aw,z0),(xx1,s*aw,zsp),(xx0,s*aw,zsp)]); n=np.cross(q[2]-q[0],q[3]-q[1]); b.quads([q if n[1]*s<0 else q[::-1]],tone=.85)
        F={k:fp(k,cx,0,lx,ly) for k in('+x','-x','+y','-y')}
        if lod<2:
            for k,(P,bx,n) in F.items():
                W=(ly if 'x' in k else lx)
                for z in lv[1:]+[zpar]:
                    if 'x' in k and z<zcr+.6: 
                        for s in(1,-1): bx(s*(W/4+aw/2),z,W/2-aw-.6,.55,-.05,.30,'portland')
                    else: bx(0,z,W,.55,-.05,.30,'portland')
                bx(0,zpar+.9,W,1.3,-.5,.12,'granite'); 
                if L0: [bx(a,zpar+1.9,.75,.8,-.45,.12,'portland') for a in np.arange(-W/2+rt+.6,W/2-rt,1.5)]
        for k,F_ in F.items():
            for (a,zz,w,h,li) in win['x' if 'x' in k else 'y']: window(F_,a,zz,w,h,li)
            W=(ly if 'x' in k else lx); gable(F_,W*.46,zpar+.2,(zr-zpar)*.62)
        # slate roof with flat crest and lantern
        b.at(mat='slate'); m=.30; z1=zpar+.6; a=rect(cx,0,lx-1.2,ly-1.2,z1); c=rect(cx,0,(lx)*m*.8,(ly)*m*.8,zr); b.loft([a,c],cap0=False,cap1=True)
        if lod<2:
            b.at(mat='portland' ); b.beams(a,c,.4,.4)
            b.at(mat='gold'); q=np.concatenate([c,c[:1]])+[0,0,.0]; b.beams(q[:-1]+[0,0,.8],q[1:]+[0,0,.8],.08,.08); 
            for p,r_ in zip(q[:-1],q[1:]): k=np.linspace(0,1,(9 if L0 else 3))[:,None]; w=p+(r_-p)*k; b.beams(w,w+[0,0,1.1],.07,.07)
        h=(zr-zpar)*.42; b.at(mat='portland'); b.loft([circ(cx,0,r_,z,8) for r_,z in((lx*.085,zr-.1),(lx*.085,zr+h*.45),(lx*.11,zr+h*.47),(lx*.11,zr+h*.53),(.1,zr+h*1.35))])
        if lod<2: b.at(mat='gold'); b.cyls([(cx,0,zr+h*1.3)],[(cx,0,zr+h*1.3+1.8)],.08,6); b.box((cx,0,zr+h*1.3+1.4),(.1,.7,.1))
    for sg in(1,-1):
        b.at('piers','granite'); X=sg*PX; n=(28,14,8)[lod]
        def cut(z,e=0.): # pier with pointed cutwaters up and downstream
            w=PW/2+e; return A([(X-w,-18-e,z),(X-w*.55,-25-e,z),(X,-28.2-e,z),(X+w*.55,-25-e,z),(X+w,-18-e,z),(X+w,18+e,z),(X+w*.55,25+e,z),(X,28.2+e,z),(X-w*.55,25+e,z),(X-w,18+e,z)])
        b.loft([cut(-9,.8),cut(6.5,0)]); b.at(mat='portland'); b.loft([cut(6.5,.45),cut(7.6,.45)],cap0=True,cap1=True); b.at(mat='granite'); b.loft([cut(7.6,-.4),cut(R-.3,-.4)],cap1=True); b.loft([cut(R-.3,-.4),cut(R+.8,-.4)]) if 0 else None
        if lod<2: # quay parapet around the pier
            q=cut(R+.35,-.8); q2=np.roll(q,-1,0); k=[0,1,2,3,5,6,7,8]; b.beams(q[k],q2[k],.45,1.3)
            q=cut(R,-1.2); o=[(X+a,c_) for a in(-6,6) for c_ in(-17,17)]; b.at(mat='galv'); b.cyls([(x_,y_,R-.3) for x_,y_ in o],[(x_,y_,R+4.4) for x_,y_ in o],.09,6); b.at(mat='lamp'); b.box([(x_,y_,R+4.6) for x_,y_ in o],(.4,.4,.55))
        lv=[R,21.6,30.,38.6]; W3=lambda zz,h:[(0,zz,3.4,h,4),(-4.7,zz,1.5,h*.8,2),(4.7,zz,1.5,h*.8,2)]
        win=dict(x=W3(23.2,5.2)+W3(31.6,5.2)+W3(40.3,5.2),y=[(-3.4,12.2,1.8,5.6,2),(3.4,12.2,1.8,5.6,2),(0,18.2,1.5,2.4,1)]+[(q[0]*.86,*q[1:]) for q in W3(23.2,5.2)+W3(31.6,5.2)+W3(40.3,5.2)])
        b.at('towers'); gothic(X,16.6,18.8,2.35,lv,47.2,57.5,59.0,10.2,15.8,20.6,win,sg)
        # abutment towers
        b.at('towers'); Xa=sg*(PX+PW/2+82.3+4.6); za=float(g(Xa)); lv=[za,za+9.4,za+15.5]
        gothic(Xa,8.8,19.6,1.45,lv,za+18.,za+25.5,za+27.,10.6,za+4.6,za+8.4,dict(x=[(0,za+10.6,2.6,3.9,3),(-5.6,za+10.6,1.4,3.4,2),(5.6,za+10.6,1.4,3.4,2)],y=[(0,za+2.2,1.7,4.2,2),(0,za+10.8,1.7,3.6,2)]),sg,True)
        b.at('piers','granite'); b.box((Xa,0,za/2-4.6),(14,30,za+8.8)); xe=sg*190.; b.at(mat='granite'); xq=np.sort([Xa+sg*6,xe]); 
        b.loft([[(x,y,z) for y,z in((-9.6,-8),(9.6,-8),(9.6,float(g(x))-.05),(-9.6,float(g(x))-.05))] for x in xq],cap0=True,cap1=True)
        for s in(1,-1): b.beams([(xq[0],s*9.35,float(g(xq[0]))+.5)],[(xq[1],s*9.35,float(g(xq[1]))+.5)],.5,1.2,caps=True)
    # walkways
    b.at('walkways','white'); xw=PX-8.3
    for s in(1,-1):
        y=s*5.6; b.at(mat='navy'); b.box([(0,y,42.4),(0,y,46.8)],(2*xw,3.8,.5)); 
        if lod==2: b.at(mat='white'); b.box((0,y,44.6),(2*xw,3.4,4.)); continue
        b.at(mat='glass'); b.box((0,y,44.7),(2*xw,3.0,3.4)); X=np.linspace(-xw,xw,23)
        for k in(1,-1):
            yy=y+k*1.75; b.at(mat='white'); b.beams(P3(X[:-1],yy,42.7),P3(X[1:],yy,46.6),.14,.2,(0,1,0)); b.beams(P3(X[1:],yy,42.7),P3(X[:-1],yy,46.6),.14,.2,(0,1,0)); b.at(mat='blue'); b.beams(P3(X,yy,42.6),P3(X,yy,46.6),.24,.24,(0,1,0)); b.box((0,yy,44.),(2*xw,.18,.18))
            xb=np.linspace(-1,1,17); q=P3(xb*xw,yy,41.9-3.8*abs(xb)**3.2); b.beams(q[:-1],q[1:],.3,.35); b.beams(q[1:-1],q[1:-1]*[1,1,0]+[0,0,42.2],.12,.12,(0,1,0))
        b.at(mat='slate'); b.loft([[(x,y-2.1,47.05),(x,y,47.9),(x,y+2.1,47.05)] for x in(-xw,xw)],cap0=True,cap1=True)
        b.at(mat='gold'); b.box((0,y+s*2.1,44.8),(2.4,.25,2.6))
    b.at(mat='blue'); b.beams([(x,-3.8,42.4) for x in(-14,0,14)],[(x,3.8,42.4) for x in(-14,0,14)],.35,.4) if lod<2 else None
    # suspended side spans with stiffened chains
    for sg in(1,-1):
        x0,x1=PX+PW/2-1.,PX+PW/2+82.3+.6; xs=np.linspace(x0,x1,(16,8,3)[lod]); X=np.sort(sg*xs); b.at('side_spans','navy'); hw=9.15; b.sweep([(hw,-.06),(hw,-.45),(-hw,-.45),(-hw,-.06)],X,g); 
        for s in(1,-1): b.sweep([(s*hw-.35,-.3),(s*hw+.35,-.3),(s*hw+.35,-2.3),(s*hw-.35,-2.3)],X,g)
        if lod<2: 
            for y in(-5.5,-1.8,1.8,5.5): b.sweep([(y-.2,-.4),(y+.2,-.4),(y+.2,-1.5),(y-.2,-1.5)],X,g)
            c=np.arange(x0+3,x1,5.2)*sg; b.beams(P3(c,-hw,g(c)-1.4),P3(c,hw,g(c)-1.4),.4,1.5)
        xl,zl=x0+57.,float(g(x0+57))+3.4; xt,zt=PX+8.3,43.6; xa,za=x1+.2,float(g(x1))+15.5
        def chain(a,za_,c,zc,sagm,dep,n):
            t=np.linspace(0,1,n+1); x=a+(c-a)*t; base=za_+(zc-za_)*t; bow=4*t*(1-t); return x,base-sagm*bow,base-(sagm+dep)*bow
        for s in(1,-1):
            hx=[];hz=[]
            for q in(chain(xt,zt,xl,zl,4.4,4.2,(12,8,4)[lod]),chain(xa,za,xl,zl,1.,2.4,(6,4,2)[lod])):
                x,u,l=q; U,Lw=P3(sg*x,s*hw,u),P3(sg*x,s*hw,l); b.at(mat='blue'); b.beams(U[:-1],U[1:],.55,.75,(0,0,1)); b.beams(Lw[:-1],Lw[1:],.55,.75,(0,0,1)); b.at(mat='white')
                if lod<2: k=u-l>.5; b.beams(U[k],Lw[k],.3,.35,(0,1,0)); b.beams(U[:-1],Lw[1:],.2,.3,(0,1,0)); b.beams(Lw[:-1],U[1:],.2,.3,(0,1,0))
                o=np.argsort(x); hx.append(x[o]); hz.append(l[o])
            hh=np.concatenate(hx); zz=np.concatenate(hz); o=np.argsort(hh); c=np.arange(x0+5,x1-2,5.2); zc=np.interp(c,hh[o],zz[o]); k=zc-g(c)>.6; b.at(mat='white'); 
            if lod<2: b.cyls(P3(sg*c,s*hw,g(c)-.3)[k],P3(sg*c,s*hw,zc)[k],.09,(8,3)[lod])
            b.at(mat='blue'); b.cyls([(sg*xl,s*hw-.6,zl)],[(sg*xl,s*hw+.6,zl)],.75,(20,8,5)[lod]); b.box((sg*xl,s*hw,(zl+float(g(xl)))/2),(.6,.5,zl-float(g(xl))))
    # parapets, road
    segs=[(29.9,190)]
    for sg in(1,-1):
        X=np.sort(sg*steps(29.9 if 0 else 30.5,190,(5.2,12,60)[lod])); b.at('side_spans','road'); b.road(-4.9,4.9,X,g); b.at(mat='walk'); 
        for s in(1,-1): b.sweep([(s*5.,.0),(s*5.,.16),(s*8.9,.16),(s*8.9,0)][::1],X,g,closed=False) if lod<2 else None
        if lod<2:
            q=X[(abs(X)>PX+PW/2)&(abs(X)<PX+PW/2+82.)]
            for s in(1,-1):
                b.at(mat='blue'); b.rail(s*8.8,q,lambda x:g(x)+.1,1.25,1.3,2); b.at(mat='white'); p=P3(q,s*8.8,g(q)+.6); b.beams(p[:-1],p[1:],.05,.7)
            b.lamps(np.arange(60,130,17.)*sg,5.3,g,-.01,5.5); b.lamps(np.arange(60,130,17.)*sg,-5.3,g,.01,5.5)
    # bascule leaves: separate nodes, origin on the trunnion, so the game can open them (rotate about local Z)
    for sg,nm in((1,'bascule_east'),(-1,'bascule_west')):
        nm={'bascule_east':'bascule_px','bascule_west':'bascule_nx'}[nm]; pv=(sg*33.,0.,R-2.6); b.pivot[nm]=pv; X=np.sort(sg*np.linspace(.06,33.4,(13,7,3)[lod])); b.at(nm,'navy')
        b.sweep([(7.5,-.06),(7.5,-.42),(-7.5,-.42),(-7.5,-.06)],X,g); dep=lambda x:1.3+3.6*(abs(A(x))/33.4)**2.2
        for y in(-6.9,-2.4,2.4,6.9) if lod<2 else (-6.9,6.9):
            z=g(X)-.4; Q=[[(x,y-.28,a),(x,y+.28,a),(x,y+.28,a-d),(x,y-.28,a-d)] for x,a,d in zip(X,z,dep(X))]; b.loft(Q,cap0=True,cap1=True)
            if L0: b.at(mat='blue'); b.beams(P3(X,y,z),P3(X,y,z-dep(X)),.62,.2,(0,1,0)); q=P3(X,y,z-dep(X)); b.beams(q[:-1],q[1:],.95,.16); b.at(mat='navy')
        if lod<2: c=X[1:-1]; b.beams(P3(c,-6.9,g(c)-1.),P3(c,6.9,g(c)-1.),.3,1.)
        b.at(mat='road'); b.road(-4.9,4.9,X,g); b.at(mat='walk'); [b.sweep([(s*4.95,0),(s*4.95,.15),(s*7.4,.15),(s*7.4,0)],X,g,closed=False) for s in(1,-1)] if lod<2 else None
        if lod<2:
            for s in(1,-1): b.at(mat='blue'); b.rail(s*7.4,X,lambda x:g(x)+.1,1.25,1.3,2); b.at(mat='white'); p=P3(X,s*7.4,g(X)+.6); b.beams(p[:-1],p[1:],.05,.7)
    return b
