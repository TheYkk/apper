from lib import *
def bendmap(h,x0,x1):
    X=np.linspace(x0-60,x1+60,6000); H=h(X); dx=X[1]-X[0]; i0=np.argmin(abs(X)); px=np.concatenate([[0],np.cumsum((np.cos(H[1:])+np.cos(H[:-1]))/2*dx)]); py=np.concatenate([[0],np.cumsum((np.sin(H[1:])+np.sin(H[:-1]))/2*dx)]); px-=px[i0]; py-=py[i0]
    def f(v,n):
        a=np.interp(v[:,0],X,H); c,s=np.cos(a),np.sin(a); return np.stack([np.interp(v[:,0],X,px)-s*v[:,1],np.interp(v[:,0],X,py)+c*v[:,1],v[:,2]],1),np.stack([c*n[:,0]-s*n[:,1],s*n[:,0]+c*n[:,1],n[:,2]],1)
    return f
def ribs(b,x,y0,y1,z0,z1,step,d=.25,w=.35):
    """vertical fluting on both faces of a cross beam; x=(front,back) faces"""
    if b.lod: return
    ys=np.arange(y0+step/2,y1,step)
    for X,s in((x[0],-1),(x[1],1)): b.box(np.stack([0*ys+X+s*d/2,ys,0*ys+(z0+z1)/2],1),(d,w,z1-z0))
def barrier(b,ys,xs,zf,h=.9,w=.45):
    if b.lod==2: return
    for y in ys: b.sweep([(y-w/2,0),(y+w/2,0),(y+w*.2,h),(y-w*.2,h)],xs,zf)

P3_=lambda x,y,z:np.stack(np.broadcast_arrays(A(x),A(y),A(z)),-1).astype(float)

def canakkale(lod):
    b=B('canakkale_1915_bridge',lod); common(b); b.tide=(-1,3)
    b.material('tower_red','paint',8,'c4161c'); b.material('tower_white','paint',8,'eeeeea'); b.material('deck_paint','paint',8,'c9ced2'); b.material('cable','paint',3,'d9dbdc'); b.material('concrete','concrete',6,'e6e3dc'); b.material('road','road_canakkale',1); b.material('walk','asphalt',6,'c8c8c8')
    L=2023.;S=770.;T=L/2;E=T+S; g=lambda x:np.where(abs(A(x))<T,77-5*(A(x)/T)**2,72-10/T*(abs(A(x))-T)); XE,XW=E+680,-E-365
    dx=(20,60,200)[lod]; xs=np.unique(np.concatenate([steps(-E,-T,dx),steps(-T,T,dx),steps(T,E,dx)]))
    b.at('deck','deck_paint'); box=A([(4.5,0),(20.9,0),(22.53,-.5),(22.53,-.8),(18.4,-3.5),(8.2,-3.5),(4.5,-2.0)])
    for s in(1,-1): b.sweep(box*[s,1],xs,lambda x:g(x)-.12)
    if lod<2:
        c=np.arange(-E+13,E,24.); z=g(c); b.box(np.stack([c,0*c,z-1.7],1),(3.,9.6,2.6)); barrier(b,[4.9,-4.9,20.0-.35,-20.0+.35],xs,lambda x:g(x)-.1); 
        for y in(22.4,-22.4): b.rail(y,xs,lambda x:g(x)-.4)
        if lod==0:
            b.beams(np.stack([xs[:-1],0*xs[:-1]+15,g(xs[:-1])-3.75],1),np.stack([xs[1:],0*xs[1:]+15,g(xs[1:])-3.75],1),.35,.35); b.beams(np.stack([xs[:-1],0*xs[:-1]-15,g(xs[:-1])-3.75],1),np.stack([xs[1:],0*xs[1:]-15,g(xs[1:])-3.75],1),.35,.35)
        lx=np.arange(-E+20,E,48.); b.lamps(lx,5.0,g,3.); b.lamps(lx,-5.0,g,-3.)
    xa=np.concatenate([steps(XW,-E,dx),]),steps(E,XE,dx)
    allx=np.unique(np.concatenate([xa[0],xs,xa[1]])); b.at('deck','road')
    b.road(4.8,19.8,allx,g); b.road(-4.8,-19.8,allx,g)
    b.at('deck','walk'); b.road(20.2,22.4,allx,lambda x:g(x)-.05) if lod==0 else None; b.road(-22.4,-20.2,allx,lambda x:g(x)-.05) if lod==0 else None
    # towers
    H=318.; yc=lambda z:20.3+(H-z)/H*7.8
    for sx in(-1,1):
        X=sx*T; b.at('towers','tower_red')
        for s in(-1,1):
            zs=[12,60,120,200,300,H]; R=[rect(X,s*yc(z),12.5-4*z/H,7.7-.9*z/H,z,1.1 if lod<2 else 0) for z in zs]; b.loft(R,cap1=True)
            if lod==0: # face recess lines and diaphragm bands
                for z in np.arange(24,H-5,14.): b.loft([rect(X,s*yc(q),12.5-4*q/H+.16,7.7-.9*q/H+.16,q,1.15) for q in(z,z+.35)])
                for sg in(-1,1): b.beams([(X+sg*(6.25-2*z/H+.03),s*yc(z),z) for z in zs[:-1]],[(X+sg*(6.25-2*z/H+.03),s*yc(z),z) for z in zs[1:]],2.2,.35,(1,0,0))
            b.at(mat='tower_white'); yy_=s*yc(H)       # saddle housing and artillery shell finial (318 -> 334 m)
            b.loft([rect(X,yy_,9.6,7.4,H,.6),rect(X,yy_,9.6,7.4,H+3.2,.6)],cap1=True)
            n=(24,12,6)[lod]; k=[(1.9,3.2),(2.25,3.6),(2.25,4.2),(2.0,4.4),(2.0,9.5),(1.88,11),(1.55,12.7),(1.05,14.3),(.5,15.5),(.08,16)]
            b.loft([circ(X,yy_,r,H+z,n) for r,z in k],smooth=lod==0); b.at(mat='tower_red')
        b.at(mat='tower_white')
        for zt_ in(127.,222.5,313.):      # three white portal beams above the deck, arched underneath (site photos)
            w=yc(zt_)-3.; d=8.2-2.*zt_/H; m=(17,9,5)[lod]; u=np.linspace(-1,1,m); lo=zt_-6.4-6.*abs(u)**3; b.extrude([(X-d/2,q*w,z) for q,z in zip(u,lo)]+[(X-d/2,w,zt_),(X-d/2,-w,zt_)],(d,0,0))
            if lod==0:
                for sg in(-1,1): q=P3_(X+sg*(d/2+.12),u*w,lo+.45); b.beams(q[:-1],q[1:],.28,.7,(1,0,0)); b.box((X+sg*(d/2+.12),0,zt_-.45),(.28,2*w,.7)); c=np.linspace(-w+4,w-4,9); b.box(P3_(X+sg*(d/2+.06),c,zt_-3.4),(.14,.35,5.2))
        for s in(-1,1): b.box((X,s*(yc(72)+.2),70.6),(27,12.6,1.5)); b.box((X,s*(yc(72)+.2),69.4),(19,10.2,1.1))   # deck collar around each leg
        b.at(mat='concrete')
        n=(40,16,8)[lod]
        for s in(-1,1): b.loft([circ(X,s*28,9.5,z,n) for z in(-14,9)],smooth=lod<2,cap1=False); b.loft([circ(X,s*28,r,z,n) for r,z in((9.5,9),(10.2,9.4),(10.2,12.),(9.8,12.4))],cap1=True)
        b.box((X,0,5),(9,46,9)); b.loft([rect(X,0,74,83,-14,8),rect(X,0,74,83,-4,8)],cap1=True)
        b.beacon([(X+4,s*20.3,H+3.6) for s in(1,-1)]+[(X+d,s*(yc(165)+4.4),165) for s in(1,-1) for d in(-3,3)],.9)
    hx=np.arange(-T+23.5,T-20,24.); side=np.arange(24,S-60,24.); zd=lambda x:g(x)-.1; r=.44
    suspension(b,L,H+1,81.5,[(sg*E,float(g(E))+.5,34.3,sg*(T+side)) for sg in(1,-1)],(20.3,-20.3),r,hx,zd,.055,.6)
    # anchorages + concrete approach viaducts
    for sg,ln in((1,680.),(-1,365.)):
        b.at('approaches','concrete'); z=float(g(E)); b.extrude([(sg*(E-14),-28,-6),(sg*(E+46),-28,-6),(sg*(E+46),-28,z-12),(sg*(E+22),-28,z-4),(sg*(E-4),-28,z-4),(sg*(E-14),-28,z-14)],(0,56,0))
        for s in(1,-1): b.box((sg*(E+4),s*24.9,z-1),(16,4.6,9)); b.box((sg*(E+4),s*20.3,z+.4),(7,1.6,2.2))
        q=steps(E,E+ln,dx)*sg; q=np.sort(q); n=round(ln/45); P=np.linspace(E,E+ln,n+1)[1:-1]
        for s in(1,-1):
            b.sweep(A([(4.5,-.12),(22.5,-.12),(22.5,-.5),(17.5,-1.1),(15.8,-3.4),(9.4,-3.4),(7.7,-1.1),(4.5,-.5)])*[s,1],q,g)
            if lod<2:
                barrier(b,[s*4.9,s*22.2],q,g)
            for p in P:
                zt=float(g(p))-3.4; k=[(4.2,3.),(3.,2.6),(3.,3.4),(3.2,7.)]; zz=[-6,8,zt-9,zt-.6]
                for t in((-1.9,1.9) if lod==0 else (0,)):                    # four-legged piers (Martyrs' Monument motif)
                    b.loft([rect(sg*p+t*1.,s*12.6,(1.7 if lod==0 else 4.5),a*2.,h_,.3 if lod==0 else 0) for (u,a),h_ in zip(k,zz)])
                b.box((sg*p,s*12.6,zt-.35),(6.2,8,.8))
        b.box((sg*(E+ln+4),0,float(g(E+ln))-9),(9,47,17.8))
    return b

def bosphorus(lod):
    b=B('15_july_martyrs_bridge',lod); common(b); b.tide=(-1,3)
    b.material('steel','paint',8,'b9c1c6'); b.material('cable','paint',3,'c3c8ca'); b.material('concrete','concrete',6,'dedad0'); b.material('road','road_15july',1); b.material('walk','asphalt',6,'b8b8b8')
    L=1074.;T=L/2;E0,E1=-T-231,T+255; g=lambda x:np.where(abs(A(x))<T,68.5-3.2*(A(x)/T)**2,65.3-6.4/T*(abs(A(x))-T)); dx=(17.9,53.7,180)[lod]
    xs=np.unique(np.concatenate([steps(E0,-T,dx),steps(-T,T,dx),steps(T,E1,dx)])); b.at('deck','steel')
    b.sweep([(14.2,-.1),(16.7,-.45),(16.7,-.62),(13.9,-1.35),(9.,-3.1),(-9.,-3.1),(-13.9,-1.35),(-16.7,-.62),(-16.7,-.45),(-14.2,-.1)],xs,g)
    b.at(mat='road'); b.road(-14,14,xs,g); b.at(mat='steel')
    if lod<2:
        barrier(b,[13.75,-13.75,0],xs,g,.85); b.rail(16.6,xs,lambda x:g(x)-.4,1.3); b.rail(-16.6,xs,lambda x:g(x)-.4,1.3)
        b.lamps(np.arange(E0+20,E1-10,35.8),0,g,4.,11); b.lamps(np.arange(E0+20,E1-10,35.8),0,g,-4.,11)
        c=np.arange(-T+8.95,T,17.9); 
        for s in(1,-1): b.box(np.stack([c,0*c+s*15.2,g(c)-.95],1),(.35,2.8,.7))
        if lod==0: b.at(mat='walk'); [b.road(*sorted((s*14.2,s*16.5)),xs,lambda x:g(x)-.38) for s in(1,-1)]
    H=165.; yc=lambda z:14+(H-z)/H*8.
    for X in(-T,T):
        b.at('towers','steel')
        for s in(-1,1):
            f=lambda z:rect(X,s*yc(z),7.-2.*z/H,5.2-1.4*z/H,z,.45 if lod<2 else 0); b.loft([f(z) for z in(8,60,110,H)],cap1=True)
            if lod==0:
                for z in np.arange(16,H-3,9.6): b.loft([rect(X,s*yc(q),7.-2.*q/H+.1,5.2-1.4*q/H+.1,q,.5) for q in(z,z+.22)])
            b.loft([rect(X,s*14,5.6,3.4,H,.4),rect(X,s*14,4.6,2.6,H+2.6,.4)],cap1=True); 
            b.at(mat='concrete'); b.loft([rect(X,s*22.3,17,14,-10,3),rect(X,s*22.3,17,14,5,3)],cap1=True); b.loft([rect(X,s*22,11,9.4,5,1),rect(X,s*22,10,8.4,8,1)],cap1=True); b.at(mat='steel')
        for z0,z1 in((56.5,61.5),(107,112),(158,163.5)):
            w=yc((z0+z1)/2)-1.; dx_=4.8-1.4*z0/H; b.box((X,0,(z0+z1)/2),(dx_,2*w,z1-z0),caps=False); ribs(b,(X-dx_/2,X+dx_/2),-w+2,w-2,z0,z1,2.4,.1,.14)
        b.beacon([(X,s*14,H+3) for s in(1,-1)],.8)
    zd=lambda x:g(x)-.3
    suspension(b,L,H+1.6,71.6,[(E0,float(g(E0))-4,3.,None),(E1,float(g(E1))-4,3.,None)],(14.15,-14.15),.29,np.arange(-T+17.9,T-10,17.9),zd,.05)
    b.at('approaches','steel')
    for sg,e,n in((-1,E0,5),(1,E1,6)):
        for x in np.linspace(sg*T,e,n+1)[1:-1]:
            z=float(g(x))-3.1; b.cyls([(x,s*9,-5) for s in(1,-1)],[(x,s*9,z) for s in(1,-1)],1.15,(20,8,4)[lod]); b.box((x,0,z-.8),(1.8,18,1.6))
        b.at(mat='concrete'); z=float(g(e)); b.box((e+sg*9,0,z/2-5.2),(19,38,z+10-.4)); 
        for s in(1,-1): b.box((e+sg*7,s*15.4,z-2.4),(15,3.6,7.5))
        b.at(mat='steel')
    return b

def yss(lod):
    b=B('yavuz_sultan_selim_bridge',lod); common(b); b.tide=(-1,3)
    b.material('concrete','concrete',6,'e9e6df'); b.material('steel','paint',8,'d6dadc'); b.material('cable','paint',3,'e6e7e6'); b.material('stay','paint',3,'ececea'); b.material('road','road_yss',1); b.material('ballast','ballast',4,'d0ccc4'); b.material('rail_steel','paint',2,'6e5a4c',rough=.6)
    L=1408.;T=704.;S=378.;E=T+S; g=lambda x:np.where(abs(A(x))<T,75-4*(A(x)/T)**2,71-8/T*(abs(A(x))-T)); dx=(24,48,176)[lod]
    xs=np.unique(np.concatenate([steps(-E,-T,dx),steps(-T,T,dx),steps(T,E,dx)])); j=T-24
    prof=[(29.25,-1.9),(27.8,-.12),(-27.8,-.12),(-29.25,-1.9),(-21,-5.5),(21,-5.5)]
    b.at('deck','steel'); b.sweep(prof,np.concatenate([[-j],xs[abs(xs)<j],[j]]),g)
    b.at(mat='concrete')
    for sg in(1,-1): q=np.sort(np.concatenate([[sg*j],xs[(sg*xs>j)]])); b.sweep(prof,q,g)
    b.at(mat='road'); b.road(9.6,26.6,xs,g); b.road(-26.6,-9.6,xs,g)
    b.at(mat='ballast'); b.sweep([(6.0,-.1),(5.6,.25),(-5.6,.25),(-6.,-.1)],xs,g,caps=False,closed=False)
    if lod<2:
        b.at(mat='rail_steel')
        for y in(-3.,3.):
            for r in(-.7175,.7175): 
                p=np.stack([xs,0*xs+y+r,g(xs)+.42],1); b.beams(p[:-1],p[1:],.08,.17)
        if lod==0:
            b.at(mat='concrete'); c=np.arange(-E,E,1.2)
            for y in(-3.,3.): b.box(np.stack([c,0*c+y,g(c)+.27],1),(.28,2.5,.12))
        b.at(mat='galv'); c=np.arange(-E+24,E,48.)
        for s in(1,-1): b.beams(np.stack([c,0*c+s*7.6,g(c)],1),np.stack([c,0*c+s*7.6,g(c)+8],1),.3,.3); b.beams(np.stack([c,0*c+s*7.6,g(c)+7],1),np.stack([c,0*c+s*2.6,g(c)+7.4],1),.09,.09)
        for y in(-3.,3.): p=np.stack([xs,0*xs+y,g(xs)+6],1); b.beams(p[:-1],p[1:],.03,.03); 
        b.at(mat='steel'); barrier(b,[9.2,-9.2,26.9,-26.9],xs,lambda x:g(x)-.05)
        for s in(1,-1):   # wind screens
            c=np.arange(-E,E+.1,(4,24)[lod]); 
            if lod==0: b.beams(np.stack([c,0*c+s*27.7,g(c)-.1],1),np.stack([c,0*c+s*27.9,g(c)+3.4],1),.14,.2)
            for k in range((5,2)[lod]): p=np.stack([xs,0*xs+s*27.8,g(xs)+1.1+k*(.55,1.4)[lod]],1); b.beams(p[:-1],p[1:],.05,(.30,.7)[lod])
        b.lamps(np.arange(-E+30,E,48.),9.2,g,3.,10); b.lamps(np.arange(-E+30,E,48.),-9.2,g,-3.,10)
    H=322.; yc=lambda z:6.6+(H-z)*.1175; wd=lambda z:15.5-7.*z/H; ld=lambda z:17-7.5*z/H
    def leg(X,s,z,e=0.):  # triangular section with chamfered corners, flat face outward along the deck edge
        w,l=wd(z)/2+e,ld(z)/2+e; c=.30; o=s*yc(z); p=[(-l,1),(-l*(1-c*.5),1.0),(l*(1-c*.5),1),(l,1),(l,.55),(l*.32,-1),(-l*.32,-1),(-l,.55)]; return A([(X+a,o+s*q*w,z) for a,q in p])
    stays=[]
    for sg in(-1,1):
        X=sg*T; b.at('towers','concrete')
        for s in(-1,1):
            b.loft([leg(X,s,z) for z in([4,*np.arange(24,320,24),H] if lod==0 else [4,H])],cap1=True)
            if lod==0:
                for z in np.arange(16,318,12.): b.loft([leg(X,s,q,.05) for q in(z,z+.18)])
            n=(40,18,8)[lod]; b.loft([circ(X,s*yc(4),12.,z,n) for z in(-12,3.)],smooth=lod<2); b.loft([circ(X,s*yc(4),r,z,n) for r,z in((12.6,3),(12.6,5),(12.,5.4))],cap1=True)
        z0,z1=56.,65.; w=yc(60)-3; b.box((X,0,(z0+z1)/2),(10,2*w,z1-z0),caps=False)
        b.box((X,0,311),(6.5,2*yc(311),16),caps=True); b.at(mat='steel'); b.box((X,0,H+1.5),(11,17,3.)); b.beacon([(X,s*6.6,H+4) for s in(1,-1)],1.2); b.beacon([(X,s*(yc(160)+6.6),160) for s in(1,-1)],1.)
        for i in range(22):
            zt=212+i*4.45; xm=X-sg*(48+i*24); xb=X+sg*(30+i*15.4)
            for s in(1,-1): stays+= [((X-sg*(ld(zt)/2-.6),s*(yc(zt)+1.2),zt),(xm,s*28.3,float(g(xm))+.2)),((X+sg*(ld(zt)/2-.6),s*(yc(zt)-.5),zt),(xb,s*8.4,float(g(xb))+.2))]
    a,c=A([p for p,_ in stays]),A([q for _,q in stays]); b.at('cables','stay'); u=(a-c)/np.linalg.norm(a-c,axis=1,keepdims=True)
    if lod==0: b.cyls(c,c+u*5,.24,8); b.cyls(a,a-u*3,.24,8); b.box(c-[0,0,.5],(1.6,.9,1.))
    b.cyls(c,a,(.125,.17,.3)[lod],(8,4,3)[lod])
    suspension(b,L,H+3.2,79.5,[(sg*(E+30),float(g(E))-2,2.,None) for sg in(1,-1)],(6.6,-6.6),.36,np.arange(-396,397,24.),lambda x:g(x)+.1,.075)
    b.at('approaches','concrete')
    for sg in(1,-1):
        for d in(98,169,229,289,334):
            x=sg*(T+d); z=float(g(x))-5.5
            for s in(1,-1): b.loft([rect(x,s*14,5,9,-6,.8 if lod<2 else 0),rect(x,s*14,4,9,z,.8 if lod<2 else 0)])
        z=float(g(E)); b.extrude([(sg*(E-1),-31,-6),(sg*(E+60),-31,-6),(sg*(E+60),-31,z-.2),(sg*(E-1),-31,z-.2)],(0,62,0)); 
        for s in(1,-1): b.extrude([(sg*(E+4),s*6.6-1.4,z-.2),(sg*(E+40),s*6.6-1.4,z-.2),(sg*(E+40),s*6.6-1.4,z+2.4),(sg*(E+22),s*6.6-1.4,z+4)],(0,2.8,0))
    return b

# ------------------------------------------------------------- masonry
def semi(c,r,zs): return lambda x:zs+np.sqrt(np.clip(r*r-(x-c)**2,0,None))
def pointed(c,a,h,zs): R=(a*a+h*h)/(2*a); return lambda x:zs+np.sqrt(np.clip(R*R-(abs(x-c)+R-a)**2,0,None))
def cosx(x0,x1,n): return (x0+x1)/2-(x1-x0)/2*np.cos(np.linspace(0,np.pi,n+1))
def band(b,xs,lo,hi,yf,tone=1.):
    """both faces of a wall between lo(x) and hi(x); yf(z) = half width"""
    xs=A(xs); l=np.broadcast_to(A(lo(xs)),xs.shape); h=np.broadcast_to(A(hi(xs)),xs.shape); L0=np.stack([xs,-yf(l),l],1); H0=np.stack([xs,-yf(h),h],1)
    Q=np.stack([L0[:-1],L0[1:],H0[1:],H0[:-1]],1); m=[1,-1,1]; uv=Q[:,:,[0,2]]; b.quads(np.concatenate([Q,(Q*m)[:,::-1]]),np.concatenate([uv,(uv)[:,::-1]]),tone,edges=(False,False))
def soffit(b,xs,f,yf,up=False,tone=.92):
    xs=A(xs); z=f(xs); a=np.stack([xs,-yf(z),z],1); c=a*[1,-1,1]; Q=np.stack([a[:-1],c[:-1],c[1:],a[1:]],1); s=np.concatenate([[0],np.cumsum(np.hypot(np.diff(xs),np.diff(z)))]); y=a[:,1]
    uv=np.stack([np.stack([y[:-1],s[:-1]],1),np.stack([-y[:-1],s[:-1]],1),np.stack([-y[1:],s[1:]],1),np.stack([y[1:],s[1:]],1)],1); 
    if up: Q=Q[:,::-1]; uv=uv[:,::-1]
    b.quads(Q,uv,tone,edges=(True,False))
def jamb(b,x,z0,z1,yf,sg,tone=.92):
    q=A([(x,-yf(z0),z0),(x,yf(z0),z0),(x,yf(z1),z1),(x,-yf(z1),z1)]); b.quads([q if sg>0 else q[::-1]],tone=tone,edges=(True,False))
def ring(b,xs,f,yf,t,proud=.07,seed=0,n=None):
    """projecting voussoir ring"""
    if b.lod: return
    P=np.stack([xs,f(xs)],1); d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); n=n or max(9,int(d[-1]/.62)); n+=1-n%2; q=np.linspace(0,d[-1],n+1); X=np.interp(q,d,xs); Z=np.interp(q,d,P[:,1]); r=np.random.default_rng(seed)
    dx,dz=np.diff(X),np.diff(Z); l=np.hypot(dx,dz); nx,nz=-dz/l,dx/l; mx,mz=(X[1:]+X[:-1])/2,(Z[1:]+Z[:-1])/2
    for s in(1,-1):
        cy=s*(yf(mz)-.12); p0=np.stack([X[:-1]+nx*t/2+dx/l*.012,cy,Z[:-1]+nz*t/2+dz/l*.012],1); p1=np.stack([X[1:]+nx*t/2-dx/l*.012,cy,Z[1:]+nz*t/2-dz/l*.012],1); b.beams(p0,p1,.24+2*proud,t,np.stack([nx,0*nx,nz],1),caps=True,tone=1.-r.uniform(0,.22,n))

def varda(lod):
    b=B('varda_viaduct',lod); common(b); b.sub=1.1; b.reach=5.; b.material('stone','rockface',4,'f4e6cc'); b.material('dressed','portland',3,'f6e8cf'); b.material('ballast','ballast',4,'d8d2c6'); b.material('rail_steel','paint',2,'7a5a44',rough=.6); b.material('timber','paint',2,'5a4a3c')
    TOP=97.; yf=lambda z:2.75+.024*(TOP-A(z)); b.map=bendmap(lambda x:x/1200.,-120,120); n=(28,10,4)[lod]; gz=lambda x:96*(min(abs(x),96)/96.)**1.5
    pw=[]; op=[]                                                # openings: (x0,x1)
    x=-86.; edges=[x]
    for s in [10]*4+[30]*3+[12]*3+[6]: x+=s; edges.append(x)
    wid=[5 if s==30 else 2.2 for s in [10]*4+[30]*3+[12]*3+[6]]; W=[2.]+[5. if i in(4,5,6,7) else 1.9 for i in range(1,11)]+[2.]
    spr={}; b.at('viaduct','stone')
    for i in range(11):
        x0=edges[i]+W[i]/2; x1=edges[i+1]-W[i+1]/2; r=(x1-x0)/2; c=(x0+x1)/2; crown=TOP-(2.6 if r>9 else 1.7); zs=crown-r; f=semi(c,r,zs); X=cosx(x0,x1,n if r>9 else max(4,n//2)); band(b,X,f,lambda x:0*x+TOP,yf); soffit(b,X,f,yf); b.at(mat='dressed'); ring(b,X,f,yf,1.15 if r>9 else .7,seed=i); b.at(mat='stone'); spr[i]=zs
    # piers with spandrel relief arches over the four main ones
    for i in range(12):
        e,w=edges[i],W[i]; big=i in(4,5,6,7); zl=min(spr.get(i-1,99),spr.get(i,99)); zr=[spr.get(i-1),spr.get(i)]; zb=gz(e)-7
        if i in(0,11): sg=-1 if i==0 else 1; X=[e-sg*w/2,e+sg*9]; X.sort(); band(b,X,lambda x:0*x+75,lambda x:0*x+TOP,yf); jamb(b,e+sg*9,75,TOP,yf,sg); jamb(b,e-sg*w/2,75,spr[0 if i==0 else 10],yf,-sg); continue
        if big:
            a=1.35; z0=zl+2.2; z1=TOP-4.6; X=cosx(e-a,e+a,max(4,n//3)); f=semi(e,a,z1); band(b,[e-w/2,e-a],lambda x:0*x+zl,lambda x:0*x+TOP,yf); band(b,[e+a,e+w/2],lambda x:0*x+zl,lambda x:0*x+TOP,yf)
            band(b,X,lambda x:0*x+zl,lambda x:0*x+z0,yf); band(b,X,f,lambda x:0*x+TOP,yf); soffit(b,X,f,yf); soffit(b,[e-a,e+a],lambda x:0*x+z0,yf,True); jamb(b,e-a,z0,z1,yf,1); jamb(b,e+a,z0,z1,yf,-1); b.at(mat='dressed'); ring(b,X,f,yf,.55,seed=50+i,n=9); b.at(mat='stone')
        else: band(b,[e-w/2,e+w/2],lambda x:0*x+zl,lambda x:0*x+TOP,yf)
        for z,sg in((zr[0],-1),(zr[1],1)):
            if z and z>zl+.01: jamb(b,e+sg*w/2,zl,z,yf,sg)
        k=.022; zz=[zb,zl]; 
        lev=[zl]
        while lev[-1]-17>zb+8 and big: lev.append(lev[-1]-17)
        lev.append(zb); cur=0.
        for a_,c_ in zip(lev[:-1],lev[1:]):                     # stepped, battered lifts with string courses
            f=lambda z,o=0.: rect(e,0,w+2*cur+2*o+2*k*(a_-z),2*yf(z)+2*cur+2*o,z)
            b.loft([f(c_),f(a_)]); 
            if lod<2: b.at(mat='dressed'); b.loft([rect(e,0,w+2*cur+.44,2*yf(a_)+2*cur+.44,a_-.5),rect(e,0,w+2*cur+.44,2*yf(a_)+2*cur+.44,a_+.05)],cap0=True,cap1=True); b.at(mat='stone')
            cur+=.25+k*(a_-c_)
    x0,x1=edges[0]-9,edges[-1]+9; X=steps(x0,x1,(4,12,40)[lod]); b.at(mat='dressed'); yT=2.75
    if lod<2:
        b.sweep([(yT+.45,TOP),(yT+.45,TOP+.45),(-yT-.45,TOP+.45),(-yT-.45,TOP)],X,lambda x:0*x)
        c=np.arange(x0+.5,x1,1.)
        if lod==0: [b.box(np.stack([c,0*c+s*(yT+.18),0*c+TOP-.2],1),(.45,.5,.42)) for s in(1,-1)]
    else: b.sweep([(yT+.3,TOP),(yT+.3,TOP+.45),(-yT-.3,TOP+.45),(-yT-.3,TOP)],X,lambda x:0*x)
    z=TOP+.45; b.at('viaduct','ballast'); b.sweep([(2.4,z),(1.6,z+.4),(-1.6,z+.4),(-2.4,z)],X,lambda x:0*x,closed=False)
    if lod<2:
        b.at(mat='rail_steel'); 
        for y in(-.7675,.7675): p=np.stack([X,0*X+y,0*X+z+.55],1); b.beams(p[:-1],p[1:],.08,.17)
        if lod==0: b.at(mat='timber'); c=np.arange(x0,x1,.62); b.box(np.stack([c,0*c,0*c+z+.40],1),(.25,2.5,.16))
        b.at(mat='galv'); b.rail(yT+.3,X,lambda x:0*x+z,1.1,2.); b.rail(-yT-.3,X,lambda x:0*x+z,1.1,2.)
    return b

def malabadi(lod):
    b=B('malabadi_bridge',lod); common(b); b.tide=(0,2.2); b.sub=.7; b.reach=4.; b.material('stone','greystone',3.0,'fff4e2'); b.material('dressed','portland',3,'f2dcb8'); b.material('pave','greystone',3,'d8cfc0'); n=(36,14,6)[lod]
    HL=140.83; yw=3.575; yf=lambda z:0*A(z)+yw
    def zt(x): a=abs(A(x)); return np.interp(a,[0,2.5,45,80,HL],[26.4,26.2,18.6,12.2,7.2])
    h=lambda x:np.radians(np.interp(x,[-38,-31,31,37],[-42.4,0,0,3.1])); b.map=bendmap(h,-150,150); a=20.43; zs=.8
    f=pointed(0,a,24.5-zs-.0,zs); b.at('bridge','stone'); X=cosx(-a,0,n)[:]; X=np.concatenate([X,-X[::-1][1:]]); fine=lambda u,v:steps(u,v,(3,6,20)[lod])
    band(b,X,f,zt,yf); soffit(b,X,f,yf); b.at(mat='dressed'); ring(b,X,f,yf,1.2,.10,1)
    if lod==0: # archivolt band 0.40 m, 1.20 m above the intrados
        for s in(1,-1):
            P=np.stack([X,0*X+s*(yw+.1),f(X)],1); d=np.gradient(P,axis=0); l=np.hypot(d[:,0],d[:,2]); q=P+np.stack([-d[:,2]/l,0*l,d[:,0]/l],1)*1.4; m=abs(q[:,0])<a+2; q=q[m]; b.beams(q[:-1],q[1:],.26,.4,(0,0,1))
    b.at(mat='stone')
    # (centre, half span, rise, spring z) of flood arches and the through chambers in the haunches
    ops=[(-62,3.4,4.6,1.5),(-33.5,2.6,4.,2.5),(34.5,3.2,4.6,2.),(60,2.4,3.4,2.)]; ch=[(-27.2,.95,1.4,13.2,2.0),(27.2,.95,1.4,13.2,2.0),(-31.2,.8,1.2,12.6,1.8),(31.2,.8,1.2,12.6,1.8)]
    def solid(u,v,lo=-6.): band(b,fine(u,v),lambda x:0*x+lo,zt,yf)
    marks=[]
    for c,w,r,z in ops: marks.append((c-w,c+w,'f',c,w,r,z,0))
    for c,w,r,z,hh in ch: marks.append((c-w,c+w,'c',c,w,r,z,hh))
    marks.sort(key=lambda m:m[0])
    # a flood arch and a chamber may share columns: slice by unique x
    for sgn in(-1,1):
        cuts=sorted({sgn*a,sgn*HL}|{m[k] for m in marks for k in(0,1,3) if m[0]*sgn>0 or m[1]*sgn>0}); 
        for u,v in zip(cuts[:-1],cuts[1:]):
            mid=(u+v)/2; holes=[m for m in marks if m[0]<mid<m[1]]; holes.sort(key=lambda m:m[6]); 
            if not holes: solid(u,v); continue
            xs=(np.linspace(u,v,max(3,n//3)+1)); lo=lambda x:0*x-6.
            for m in holes:
                pf=pointed(m[3],m[4],m[5],m[6]+m[7])
                if m[2]=='c': band(b,xs,lo,lambda x,m=m:0*x+m[6],yf); soffit(b,xs,lambda x,m=m:0*x+m[6],yf,True)
                soffit(b,xs,pf,yf); lo=pf
            band(b,xs,lo,zt,yf)
        jamb(b,sgn*a,-6,zs,yf,-sgn); jamb(b,sgn*HL,-6,float(zt(HL)),yf,sgn)
    for m in marks:
        z0=-6 if m[2]=='f' else m[6]; z1=m[6]+m[7]; jamb(b,m[0],z0,z1,yf,1); jamb(b,m[1],z0,z1,yf,-1); X=np.linspace(m[0],m[1],17); b.at(mat='dressed'); ring(b,X,pointed(m[3],m[4],m[5],z1),yf,.6 if m[2]=='f' else .32,.06,int(m[0])%97); b.at(mat='stone')
    # cutwaters: triangular upstream (+y), round with cones downstream (-y)
    for s in(-1,1):
        for c,w,top in((s*25.,8.2,11.),(s*48.5,6.,8.)):
            P=lambda z,k=1.:A([(c-w/2*k,yw-.05,z),(c,yw+w*.72*k,z),(c+w/2*k,yw-.05,z)]); b.loft([P(-6),P(top)]); b.loft([P(top),A([(c-.05,yw-.02,top+w*.6),(c,yw+.02,top+w*.6),(c+.05,yw-.02,top+w*.6)])]); 
            m=(18,8,5)[lod]; t=np.linspace(np.pi,2*np.pi,m+1); C=lambda r,z:np.stack([c+r*np.cos(t),-yw+.05+r*np.sin(t),0*t+z],1); r=w*.46
            for A0,A1 in((C(r,-6),C(r,top)),(C(r+.22,top),C(r+.22,top+.5)),(C(r,top+.5),C(.04,top+.5+r*1.5))): b.loft([A0,A1],closed=False)
            b.poly(C(r+.22,top+.5),(0,0,1)); b.poly(C(r+.22,top),(0,0,-1))
    X=np.unique(np.concatenate([fine(-HL,-80),fine(-80,-45),fine(-45,0),fine(0,45),fine(45,80),fine(80,HL)])); b.at(mat='pave'); b.sweep([(yw,0),(-yw,0)],X,lambda x:zt(x)+.0,closed=False)
    b.at(mat='dressed')
    for s in(1,-1): b.sweep([(s*yw+s*.12,-.35),(s*yw+s*.12,.95),(s*yw-s*.02,1.1),(s*yw-s*.30,1.1),(s*yw-s*.42,.95),(s*yw-s*.42,-.35)],X,zt)
    for s in(-1,1): # kiosks (toll booths) at both sides of the main span, stairs down to the chambers read as a dark hatch
        x=s*29.; z=float(zt(x)); b.box((x,yw-.9,z+1.),(2.6,1.7,2.)); b.loft([rect(x,yw-.9,2.9,2.,z+2.),rect(x,yw-.9,.1,.1,z+3.1)],cap0=True)
    return b
