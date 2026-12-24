import parts, core; from parts import *
def wins(W,z,w,h,n,margin=1.,kind='win'):
    s=(W-2*margin)/n; return [(margin+s*i+(s-w)/2,z,w,h,kind) for i in range(n)]
def four_masts(g,X,Y,h,L,xs=(-.5,.5),off=.35,**k):
    for sx in xs:
        for sy in (-1,1): mast(g,sx*L,sy*(Y+off),h,(sx*L*.55,-sy*Y*.15),**k)
def balls(g,L,W,n=3,seed=1):
    r=random.Random(seed); [ballp(g,r.uniform(-.4,.4)*L,r.uniform(-.4,.4)*W) for _ in range(n)]
# 1 ------------------------------------------------------------
def mahalle(g):
    "Classic neighbourhood pitch"
    slab(g,'asphalt',-29,-22,29,17,0,.5,kerb=True); slab(g,'paving',-28.6,-21.6,28.6,-13.6,.05,.1); slab(g,'concrete',-24.6,-13.7,24.6,13.7,.045,.1)
    X,Y=pitch(g,44,24,box='rect',seed=1,wear=.8); fence(g,X,Y,6,gates=((0,.45),),mesh='chaingreen',netm='netgreen',post=paint('#1f6b3a'),ads={2:[0,12,16,17,14],1:[1,15,18],3:[13,12]},low=3); roofnet(g,X,Y,6)
    goal(g,-22,1); goal(g,22,-1); [mast(g,x,s*(Y+.4),9,(x*.8,0),n=2) for x in (-15,0,15) for s in (-1,1)]; balls(g,44,24)
    g.collide((0,0,3),(2*X,2*Y,6))
    container(g,-14,-18.6,.05,c='#1d6fa5',open_=(.7,2.6,4.3),kiosk=3,rz=0); awning(g,-17,-19.85,2.55,6,1.7); container(g,-7,-18.6,.05,c='#2f855a',open_=(3.8,1.2,1.2),kiosk=10)
    container(g,-14+27,-18.9,.05,c='#8a9197',open_=(3.8,1.2,1.2),kiosk=2)
    for i,(x,y) in enumerate([(-2,-19),(1,-17.4),(4,-19.4),(7,-17.5)]): table(g,x,y,.05,['#f3f3f3','#b3261e'][i%2],rz=i*20,par=['#c1272d',None,'#0d5c2f',None][i])
    for x in (-18,-11,12,19): bench(g,x,-14.5,.05)
    bin_(g,-21,-15,.05); bin_(g,9.5,-15,.05)
    # low brick boundary wall with coping
    for a,b,c,d in [(-29,16.6,29,17),(-29,-22,-28.6,16.6),(28.6,-22,29,16.6)]: g.box('brick',((a+c)/2,(b+d)/2,.6),(c-a,d-b,1.2)); g.box('concrete',((a+c)/2,(b+d)/2,1.24),(c-a+.1,d-b+.1,.09),.015)
    for x in (-24,-8,8,24): tree(g,x,15.2,0,7.5,2.0,seed=int(x)+40)
    tree(g,23,-18.5,0,8,2.5,seed=9); car(g,25.6,-8,0,90,'#b3261e'); car(g,25.6,2,0,90,'#dfe3e6'); container(g,-26.6,4,0,rz=90,c='#a35f1c')
# 2 ------------------------------------------------------------
def cati(g):
    "Rooftop pitch on a commercial block"
    x0,x1,y0,y1=-25,25,-16,16; H=8.4; slab(g,'paving',-28,-19,28,19,.12,.6,kerb=True)
    m=tint('plaster','#d9d2c3'); shops=[(1+i*6.1,.15,5.2,3.1,'shop') for i in range(8)]; up=wins(50,5.1,2.0,1.9,16); sh2=[(1+i*6.2,.15,5.2,3.1,'shop' if i%2 else 'roll') for i in range(5)]
    house(g,m,x0,y0,x1,y1,H,[shops+up,sh2+wins(32,5.1,2,1.9,10),[(3,.1,7,3.6,'open'),(40,.1,7,3.6,'open')]+wins(50,5.1,2,1.9,16)+[(14+i*4,.15,2.4,2.2,'roll') for i in range(6)],sh2+wins(32,5.1,2,1.9,10)],z=.12,parapet=1.0)
    for x in (3,40): g.quad('asphalt',(x1-x,y1-.15,.14),(x1-x-7,y1-.15,.14),(x1-x-7,y1-6,.14),(x1-x,y1-6,.14)); g.box(paint('#141618'),(x1-x-3.5,y1-6,2),(7,.1,3.7)); 
    b=paint('#2b2f33'); 
    for yy,s in ((y0-.12,-1),(y1+.12,1)): g.box(b,(0,yy,4.15),(50.4,.3,.5),.02)
    for xx in (x0-.12,x1+.12): g.box(b,(xx,0,4.15),(.3,32.4,.5),.02)
    for i,s in enumerate((4,5,14,8,9,15,6,11)): sign(g,(x0+1+i*6.1,y0-.28,3.42),(1,0,0),5.2,s,h=.68); awning(g,x0+1+i*6.1,y0-.28,3.35,5.2,1.3,['#c1272d','#1d6fa5','#0d5c2f','#e07a1f'][i%4],n=8,drop=.4) if i%2 else None
    for i in range(9): g.box(m,(x0+.6+i*6.1,y0-.06,4.4),(.5,.14,8.2),.02)
    z=H+.17
    with g.push(-3,0,z):
        slab(g,tint('concrete','#c8c8c4'),-20.25,-12.25,20.25,12.25,.06,.06); X,Y=pitch(g,36,20,z=.08,c1='#2c6fb3',c2='#255f9c',sur='#1c3f63',box='arc',stripes=9,seed=2,wear=.25); fence(g,X,Y,5,gates=((1,.3),),mesh='chainblack',netm='netdark',post=paint('#23272b'),low=3,ads={0:[24,12,16],2:[24,6,12]}); roofnet(g,X,Y,5,m='netdark'); goal(g,-18,1,z=.08); goal(g,18,-1,z=.08); balls(g,36,20)
        four_masts(g,X,Y,8,36,xs=(-.42,0,.42),off=.3,n=2,m=paint('#23272b'))
    # stair tower + roof plant
    house(g,m,18.6,8.5,24.6,15.6,3.2,[[(1,.05,1.1,2.2,'door'),(3.2,1,1.8,1.2,'win')],None,None,[(2,.05,1.2,2.2,'door')]],z=z,parapet=.35); sign(g,(18.45,14.6,z+2.45),(0,-1,0),5,24,h=.62)
    for i in range(4): solar(g,21.8,-13.2+i*3.1,z,rz=90)
    for i in range(3): tank(g,20+i*1.6,12,z+3.35,.6,1.3,['#2b6cb0','#dfe3e6','#2b6cb0'][i])
    for i in range(5): ac(g,19.3+i*1.1,7.6,z)
    for i in range(6): ac(g,x0+4+i*8,y1+.35,4.6,180)
    g.cyl('galv',(24,15,z+3),(24,15,z+7),.04,n=8); [g.cyl('galv',(23.4,15,z+5.5+i*.4),(24.6,15,z+5.5+i*.4),.012,n=5) for i in range(4)]
    for i,x in enumerate((-23,-9,5,19)): tree(g,x,-18.1,.1,6,1.5,seed=i+3)
    bench(g,-16,-18,.12); bench(g,12,-18,.12); bin_(g,-13,-18.2,.12)
# 3 ------------------------------------------------------------
def ikiz(g):
    "Twin pitches with a central clubhouse"
    slab(g,'paving',-31,-32,31,32,0,.5,kerb=True); slab(g,'asphalt',-31,-50,31,-32.1,-.01,.5)
    for s in (-1,1):
        with g.push(s*15.5,3,0,rz=90): 
            slab(g,'concrete',-26,-14,26,14,.045,.1); X,Y=pitch(g,48,25,c1=['#3f8a3a','#4b8f2f'][s>0],c2=['#2f7330','#3b7a28'][s>0],sur='#8f2d24' if s>0 else '#1f4f7a',box=['rect','arc'][s>0],seed=3+s,stripes=12); goal(g,-24,1); goal(g,24,-1); fence(g,X,Y,6,gates=((3,.5),),mesh='chainlink',netm='netdark',ads={1:[27,12,16],(0 if s>0 else 2):[1,17,14,19,15]},low=4); balls(g,48,25,4,s+3)
            g.collide((0,0,3),(2*X,2*Y,6))
    for y in (-15,3,21):
        for s in (-1,1): mast(g,s*30.2,y,13,(s*15,y),n=3,r=.14)
        # shared centre masts, lamps both ways
        mast(g,0,y,13,(-15,y),n=3,r=.15); 
        for i in (-1,0,1): lamp(g,.2,y+i*.8,13.1,15,y+i*4)
    m=tint('plaster','#f1ede4'); a=tint('plaster','#1f7a4d')
    house(g,m,-11,-31.5,11,-24.8,3.6,[[(1,0.05,3.2,2.7,'shop'),(4.8,.05,3.2,2.7,'shop'),(9.5,.05,1.8,2.4,'door'),(13,.9,1.6,1.4,'win'),(15.4,.9,1.6,1.4,'win'),(18.6,.05,1.1,2.2,'door')],wins(6.7,1.5,1.2,.8,3),wins(22,1.7,1.2,.7,8),wins(6.7,1.5,1.2,.8,3)],parapet=.0)
    house(g,a,-11,-31.5,1,-24.8,3.2,[[(.8,.1,4.8,2.4,'shop'),(6.4,.1,4.8,2.4,'shop')],[(2.5,.05,1.2,2.2,'door')],[(.8,.1,4.8,2.4,'shop'),(6.4,.1,4.8,2.4,'shop')],wins(6.7,.9,1.6,1.5,2)],z=3.67,parapet=.4)
    slab(g,'woodgrey',1.05,-31.4,10.9,-24.9,3.69,.08)
    for p,q in [((1.1,-31.35),(10.9,-31.35)),((10.9,-31.35),(10.9,-24.95)),((10.9,-24.95),(1.1,-24.95))]: railing(g,(*p,3.69),(*q,3.69))
    for i,(x,y) in enumerate([(3.4,-29.8),(6.3,-27),(9,-29.8)]): table(g,x,y,3.69,'#f3f3f3',i*25,par=['#1f7a4d','#e07a1f','#1f7a4d'][i])
    sign(g,(-9.5,-31.56,6.35),(1,0,0),9,27,h=1.0); sign(g,(-10,-31.56,2.85),(1,0,0),5,11,h=.6); sign(g,(1.6,-31.56,2.95),(1,0,0),4.4,10,h=.5)
    for i in range(3): ac(g,-9+i*1.2,-27,6.95)
    solar(g,-3,-28,6.95,180); tank(g,-6,-29.8,6.95)
    st=9; parking(g,-27.5,-49.6,22,flip=1); [car(g,-26.25+i*2.5,-47,.0,90,c) for i,c in ((1,'#dfe3e6'),(2,'#1c2126'),(5,'#8b1e1e'),(9,'#7d8790'),(12,'#dfe3e6'),(13,'#234a7c'),(18,'#1c2126'))]
    [tree(g,x,-33.2,0,6.5,1.8,seed=int(x)+60) for x in (-28,-19,19,28)]; [bench(g,s*4.5,y,0,rz=0) for s in (-3.2,3.2) for y in (-24.2,)]
    [bin_(g,x,-24.2,0) for x in (-11.8,11.8)]
# 4 ------------------------------------------------------------
def kapali(g):
    "Covered pitch under arched steel trusses"
    hx,hy=26,15.5; slab(g,'concrete',-30,-20,30,20,0,.5,kerb=True); X,Y=pitch(g,46,25,c1='#43953c',c2='#347d33',sur='#24532c',box='rect',seed=5,wear=.35)
    R=[]; n=10; st=paint('#c9d0d6'); ns=[24,12,8][core.LOD]
    def arc(y,o=0): t=np.clip(y/hy,-1,1); return 6.2+5.3*np.sqrt(np.maximum(0,1-(t*.93)**2))-5.3*math.sqrt(1-.93**2)+o
    ys=hy*np.sin(np.linspace(-1,1,ns+1)*math.pi/2*.92)/math.sin(math.pi/2*.92)
    for i in range(n+1):
        x=-hx+2*hx*i/n
        for s in (-1,1): 
            g.cyl(st,(x,s*hy,0),(x,s*hy,6.2),.15,n=14); g.box('concrete',(x,s*hy,.25),(.7,.7,.5),.04); g.box(st,(x,s*hy,.53),(.5,.5,.04))
        lo=[(x,y,arc(y)-.0-.62*math.cos(y/hy*math.pi/2)**.5) for y in ys]; hi=[(x,y,arc(y)+.08) for y in ys]; g.tube(st,hi,.07,8); g.tube(st,lo,.06,8)
        if core.LOD<2: [g.cyl(st,lo[j],hi[j+(1 if j%2 else -1)] if 0<j<ns else hi[j],.028,n=6) for j in range(ns+1)]
    for j in (range(2,ns-1,3) if core.LOD==0 else (ns//4,ns//2,3*ns//4)): g.cyl(st,(-hx,ys[j],arc(ys[j])-.01),(hx,ys[j],arc(ys[j])-.01),.045,n=8)
    for s in (-1,1): g.bar(st,(-hx,s*hy,6.2),(hx,s*hy,6.2),.2,.25); g.cyl(paint('#8b9196'),(-hx-.6,s*(hy+.45),6.05),(hx+.6,s*(hy+.45),6.05),.12,n=10)
    if core.LOD<2:
        for i in (0,n-1):
            for s in (-1,1): xa,xb=-hx+2*hx*i/n,-hx+2*hx*(i+1)/n; g.cyl('galv',(xa,s*hy,.6),(xb,s*hy,6),.016,n=6); g.cyl('galv',(xb,s*hy,.6),(xa,s*hy,6),.016,n=6)
    mem=tint('membrane','#f3f6f7',ds=True); blu=tint('membrane','#1f5fa8',ds=True); q=[4,2,1][core.LOD]; ye=np.concatenate([[-hy-.5],ys,[hy+.5]])
    for i in range(n):
        xs=np.linspace(-hx+2*hx*i/n-(.6 if i==0 else 0),-hx+2*hx*(i+1)/n+(.6 if i==n-1 else 0),q+1); g.grid(blu if i in (0,n-1,3,6) else mem,[[(x,y,arc(y,.2)-.10*math.sin(math.pi*k/q)*(abs(y)<hy)-(0.12 if abs(y)>hy else 0)) for y in ye] for k,x in enumerate(xs)])
    for s in (-1,1):  # end tympanum
        P=[(s*hx,y,arc(y,.12)) for y in ys]; B=[(s*hx,y,6.2) for y in ys]; g.grid(blu,[B,P]); sign(g,(s*(hx+.08),-s*5,7.0),(0,s,0),10,26,h=1.4)
    fence(g,X,Y,6,gates=((0,.5),),mesh='net',netm='net',post=paint('#24532c'),low=3,ads={0:[26,12,16,17],2:[1,14,19,12],1:[15,13],3:[17,16]},stay=False); goal(g,-23,1); goal(g,23,-1); balls(g,46,25)
    for x in (-18,-9,0,9,18):
        for s in (-1,1): lamp(g,x,s*8,arc(8)-.9,x,s*4); 
    g.collide((0,0,5.8),(2*hx+1,2*hy+1,11.6))
    for x in (-14,14): dugout(g,x,-Y-1.1,0,5,180 if 0 else 0)
    container(g,-20,-18.4,0,c='#e8eaec',open_=(.7,2.6,4.3),kiosk=11); container(g,-13,-18.4,0,c='#1f5fa8',open_=(3.8,1.2,1.2),kiosk=10); [table(g,x,-18.2,0,'#f3f3f3',x*9) for x in (-7,-4)]; [bench(g,x,-17.4,0) for x in (4,8,18)]; bin_(g,1,-17.6,0)
# 5 ------------------------------------------------------------
def balon(g):
    "Air-supported dome"
    a,b,H=27,16.5,10.5; slab(g,'asphalt',-34,-22,34,22,0,.5,kerb=True); slab(g,'paving',-33.97,-21.97,33.97,-18.5,.045,.1)
    pitch(g,46,25,c1='#3c9147',c2='#2f7a3b',sur='#29543a',seed=6,wear=.3); goal(g,-23,1); goal(g,23,-1); balls(g,46,25)
    for A in ((-1,0),(1,0),(0,1),(0,-1)): x,y=A; g.box('concrete',(x*a,y*b,.3),(.7 if x else 2*a+.7,.7 if y else 2*b-.7,.6),.05)
    def srf(x,y): return .55+H*(np.maximum(0,1-np.abs(x/a)**2.6)**.5)*(np.maximum(0,1-np.abs(y/b)**2.2)**.5)
    nu,nv=[(221,141),(73,47),(29,19)][core.LOD]; u,v=np.meshgrid(np.linspace(-1,1,nu),np.linspace(-1,1,nv),indexing='ij'); f=lambda t:np.sin(t*np.pi/2)*.55+t*.45
    def pt(u,v):
        x,y=a*f(u),b*f(v); z=srf(x,y); return x,y,z
    x,y,z=pt(u,v); P=np.stack([x,y,z],-1); nn=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1)); nn/=np.linalg.norm(nn,axis=-1,keepdims=True)+1e-9
    if core.LOD<2: q=np.abs(np.sin((u*9+v*6)*np.pi/1)*np.sin((u*9-v*6)*np.pi/1))**.5*np.clip((1-np.maximum(np.abs(u),np.abs(v)))*12,0,1); P=P+nn*(q*.20)[...,None]
    P[0,:,2]=P[-1,:,2]=P[:,0,2]=P[:,-1,2]=.5; W=tint('membrane','#f4f7f8',ds=True); G=tint('membrane','#2a7f4f',ds=True)
    k=max(2,int(nv*.13)); 
    g.grid(W,P[:,k:nv-k]); g.grid(G,P[:,:k+1]); g.grid(G,P[:,nv-k-1:])
    if core.LOD<2:  # diagonal cable net in the quilting valleys
        for sg in (-1,1):
            for c in range(-15,16):
                L=[]
                for uu in np.linspace(-1,1,[181,37][core.LOD]):
                    vv=sg*(uu*9-c)/6
                    if abs(vv)<=.995 and abs(uu)<=.995: X,Y,Z=pt(np.array(uu),np.array(vv)); e=1e-3; q0=np.array(pt(np.array(uu),np.array(vv))); t1=np.array(pt(np.array(uu+e),np.array(vv)))-q0; t2=np.array(pt(np.array(uu),np.array(vv+e)))-q0; m_=np.cross(t1,t2); L.append(q0+m_/np.linalg.norm(m_)*.045)
                if len(L)>2: g.tube('galv',L if core.LOD else L[::2]+([L[-1]] if len(L)%2==0 else []),.02,4)
    # airlock + revolving door housing, blower, generator
    house(g,tint('corrugated','#e4e8ea'),-3,-20.6,3,-15.6,2.9,[[(2.2,.05,1.6,2.3,'door'),(.5,.9,1.1,1.2,'win'),(4.4,.9,1.1,1.2,'win')],None,None,None],parapet=.15); sign(g,(-2.8,-20.66,3.1),(1,0,0),5.6,23,h=.8)
    g.tube(G,[(0,-15.8,.2),(0,-15.8,.2)],[.1,.1]) if 0 else None
    for x in (-29.8,):
        g.box(paint('#3b6ea5'),(x,-8,1.1),(2.4,3.4,2.0),.04); g.box('galv',(x,-8,.06),(2.7,3.7,.12)); g.tube(tint('membrane','#c9ced1'),[(x+1.1,-8,1.3),(x+2,-8,1.3),(x+3.6,-8,1.1)],[.55,.5,.5],16)
        if core.LOD==0: [g.box(paint('#2b5078'),(x,-9.72,.5+i*.16),(2.0,.03,.07)) for i in range(9)]
        g.box(paint('#d99a1c'),(x,-2.5,.95),(1.5,3,1.7),.04); g.cyl('galv',(x,-1.6,1.8),(x,-1.6,2.5),.06,n=8)
    g.collide((0,0,5),(48,29,10)); 
    for x in (-32.5,32.5):
        for y in (-19.5,19.5): mast(g,x,y,8,(x*.5,y*.5),n=1)
    [car(g,31,-10+i*3.2,0,0,c) for i,c in ((0,'#1c2126'),(1,'#dfe3e6'),(3,'#234a7c'),(5,'#8b1e1e'))]; [bench(g,x,-20,.05) for x in (-12,-7,7,12)]; [bin_(g,x,-20,.05) for x in (-9.5,9.5)]; [tree(g,x,20.4,0,6.5,1.4,seed=int(x)+90) for x in (-26,-13,0,13,26)]
# 6 ------------------------------------------------------------
def okul(g):
    "School yard pitch with basketball court"
    slab(g,'asphalt',-36,-26,36,30,0,.5,kerb=True); 
    with g.push(-9,-7,0):
        slab(g,'rubber' if 0 else tint('rubber','#a63d2a'),-25.2,-15.2,25.2,15.2,.035,.06)
        for r in (0,1.1,2.2):
            for s in (-1,1): g.box(paint('#eceae4'),(0,s*(12.0+r),.056),(43,.06,.008),faces='Z'); g.box(paint('#eceae4'),(s*(21.8+r),0,.056),(.06,23,.008),faces='Z')
            for sx in (-1,1):
                for sy in (-1,1):
                    q=np.linspace(0,math.pi/2,[9,5,3][core.LOD]); R=.6+r if 0 else .3+r; c=(sx*21.5,sy*11.7); g.grid(paint('#eceae4'),[[(c[0]+sx*(R+d)*math.cos(t),c[1]+sy*(R+d)*math.sin(t),.060) for d in (-.03,.03)] for t in q],flip=sx*sy>0)
        X,Y=pitch(g,40,20,c1='#4a9440',c2='#3a7f36',seed=7,box='arc',wear=.6); fence(g,X,Y,4,gates=((0,.5),(2,.3)),mesh='chaingreen',netm='chaingreen',post=paint('#1f6b3a'),low=4,rails=(.05,2)); goal(g,-20,1,w=4,h=2); goal(g,20,-1,w=4,h=2); balls(g,40,20)
        for sx in (-1,1):
            for sy in (-1,1): mast(g,sx*15,sy*(Y+.35),9,(sx*8,0),n=2)
    # basketball court
    with g.push(27,-7,0,rz=90):
        slab(g,tint('rubber','#2563a8'),-12,-7,12,7,.045,.07); w=paint('#f2f2ee')
        for s in (-1,1): 
            g.box(w,(0,s*6.5,.072),(22,.06,.006),faces='Z'); g.box(w,(s*11,0,.072),(.06,13,.006),faces='Z'); slab(g,tint('rubber','#d9622b'),s*8.4-2.55,-2.1,s*8.4+2.55,2.1,.058,.02)
            k=np.linspace(-math.pi/2,math.pi/2,[33,17,7][core.LOD]); g.grid(w,[[(s*(10-r*math.cos(t)),r*math.sin(t),.076) for r in (6.0,6.07)] for t in k],flip=s<0)
            g.box('galv',(s*12.2,0,1.8),(.16,.16,3.6),.01); g.bar('galv',(s*12.2,0,3.5),(s*10.1,0,3.5),.12); g.box(paint('#fafafa'),(s*10,0,3.5),(.05,1.8,1.05),.01); g.box(paint('#c1272d'),(s*9.97,0,3.3),(.05,.6,.45)); t=np.linspace(0,2*math.pi,17); g.tube(paint('#e2571e'),[(s*9.7+.225*math.cos(q),.225*math.sin(q),3.05) for q in t],.012,6); g.tube('net',[(s*9.7,0,3.05),(s*9.7,0,2.65)],[.225,.13],12)
        g.box(w,(0,0,.072),(.06,13,.006),faces='Z'); t=np.linspace(0,2*math.pi,[41,21,9][core.LOD]); g.grid(w,[[(r*math.cos(q),r*math.sin(q),.076) for r in (1.8,1.86)] for q in t],flip=True)
    # school block
    m=tint('plaster','#f0d9a8'); m2=tint('plaster','#b5532f'); y0,y1=16,28; H=10.5
    f=[o for k in range(3) for o in wins(56,.95+k*3.4,2.3,1.75,16) if not(k==0 and 24<o[0]<30)]+[(25.6,.52,4.8,2.25,'shop')]; bk=[o for k in range(3) for o in wins(56,.95+k*3.4,2.3,1.75,16)]; sd=[o for k in range(3) for o in wins(12,1.2+k*3.4,1.2,1.4,2,3)]
    house(g,m,-28,y0,28,y1,H,[f,sd,bk,sd],roof='none'); gable(g,-28,y0,28,y1,H,2.9,wall=m,over=.6)
    for i in range(9): g.box(m2,(-28+7*i if i not in (0,8) else (-27.75 if i==0 else 27.75),y0-.08,H/2),(.5,.2,H),.02)
    for k in (1,2): g.box(m2,(0,y0-.05,k*3.4+.35),(56,.12,.22),.01)
    g.box('concrete',(0,y0-1.6,3.15),(7,3.4,.22),.03); [g.cyl(m2,(s*3.1,y0-3,0),(s*3.1,y0-3,3.05),.17,n=16) for s in (-1,1)]; [g.box('concrete',(0,y0-(2.65-.32*i)/2,.085*(i+1)),(6-.3*i,2.65-.32*i,.17*(i+1)),.01) for i in range(3)]; sign(g,(-3.4,y0-3.34,3.3),(1,0,0),6.8,25,h=.85)
    for x in (-16,0,16): g.box(m,(x,(y0+y1)/2+1,H+2.9),(.9,.9,1.6)); g.box('concrete',(x,(y0+y1)/2+1,H+3.74),(1.1,1.1,.1),.01)
    flagpole(g,9,11.8,0,9,rz=20)
    # concrete bleachers
    for i in range(4): g.box('concrete',(-9,9.4+i*.8,(i+1)*.21),(26,.8,(i+1)*.42),.02); [g.box(paint(c),(-9-13+ (j+.5)*26/6,9.35+i*.8,(i+1)*.42+.025),(26/6-.15,.36,.05),.01) for j,c in enumerate(['#d62828','#f77f00','#fcbf49','#2a9d8f','#277da1','#7b2cbf'])]
    # yard wall with murals towards the street
    g.box(m,(0,-25.8,1.1),(72,.25,2.2)); g.box('concrete',(0,-25.8,2.24),(72.1,.36,.1),.015)
    for i in range(7): picture(g,'mural',(-34+i*10,-25.965-.09*core.LOD,.12),(1,0,0),8,2,((i%4)/4,0,(i%4+1)/4,.5*2))
    [tree(g,x,y,0,7.5,2.1,seed=int(x+y)+70) for x,y in ((-33,12),(-33,-2),(-33,-16),(33,12),(18,-22.6),(33,-23))]; [bench(g,x,-23.6,0) for x in (-24,-16,-8,0,8)]; [bin_(g,x,-23.6,0) for x in (-12,4)]
# 7 ------------------------------------------------------------
def stadyum(g):
    "Mini stadium with roofed stands"
    slab(g,'paving',-38,-29,38,29,0,.5,kerb=True); X,Y=pitch(g,54,32,c1='#3b8f35',c2='#2c752b',sur='#2b5d2b',stripes=14,seed=8,centre=4.5,wear=.35); 
    slab(g,tint('rubber','#a63d2a'),-32,-18.6,32,18.6,.04,.06)
    for s,f in ((-1,1),(1,-1)): goal(g,s*27,f,w=6,h=2.2)
    balls(g,54,32,4); C1,C2='#c1121f','#f1f1ee'; rows,rd,rr_,L=9,.82,.44,50
    for s in (-1,1):
        with g.push(0,s*19.4,0,rz=180 if s<0 else 0):   # local: stand rises towards +y, faces -y
            g.box('concwall',(0,.0,.55),(L,.2,1.1),.02); D=rows*rd
            for r in range(rows): z=1.0+r*rr_; g.box('concrete',(0,.1+(r+.5)*rd,z-.24),(L-.26,rd,.48) if core.LOD else (L-.26,rd+.1,.48),faces='xXyZ')
            zt=1+rows*rr_-.15; 
            facade(g,'concwall',(L/2,D+.1),(-1,0),L,zt+1.1,[(2+i*6,.05,4.6,2.6,'open' if i%3 else 'roll') for i in range(8)])
            g.box('concwall',(0,D-.02,zt+.5),(L-.26,.18,1.18),.0); g.box('concrete',(0,D+.01,zt+1.13),(L+.1,.3,.08),.012); g.box(tint('plaster','#4a4d50'),(0,D-.45,zt/2-.1),(L-.4,.06,zt-.3))
            for sx in (-1,1):
                q=[(sx*L/2,.1,0),(sx*L/2,D+.1,0),(sx*L/2,D+.1,zt+1.1),(sx*L/2,.1,1.1)]; g.quad('concwall',*(q if sx>0 else [q[1],q[0],q[3],q[2]])); qi=[(a-sx*.12,b,c) for a,b,c in q]; g.quad('concwall',*(qi if sx<0 else [qi[1],qi[0],qi[3],qi[2]])); g.bar('concrete',(sx*(L/2-.06),.1,1.1),(sx*(L/2-.06),D+.1,zt+1.1),.2,.08); railing(g,(sx*L/2,.2,1.05),(sx*L/2,D,zt),1.0)
            railing(g,(-L/2,.0,1.1),(L/2,.0,1.1),.6,mid=2.5)
            ais=[-12.5,0,12.5]
            for r in range(rows):
                z=1.0+r*rr_; y=.1+(r+.5)*rd
                if core.LOD==0:
                    for i in range(int((L-1)/.5)):
                        x=-L/2+.75+i*.5
                        if min(abs(x-a) for a in ais)<.62 or (s>0 and r<2 and abs(x)<2.2): continue
                        c=C2 if (abs(x)%12.5>4.4 and abs(x)%12.5<8.1 and 2<=r<=6) else C1; seat(g,x,y+.12,z+.42,c,180)
                else:
                    e=[-L/2+.5]+[v for a in ais for v in (a-.6,a+.6)]+[L/2-.5]
                    for a,b in zip(e[::2],e[1::2]): 
                        P=paint(C1); g.box(P,((a+b)/2,y+.12,z+.42),(b-a,.4,.04),faces='yZ'); g.box(P,((a+b)/2,y+.32,z+.6),(b-a,.04,.36),faces='yYZ')
                        if 2<=r<=6: c=(a+b)/2; g.box(paint(C2),(c,y+.12,z+.43),(3.7,.41,.045),faces='yZ'); g.box(paint(C2),(c,y+.32,z+.61),(3.7,.05,.365),faces='yYZ')
                if core.LOD==0: [g.box('concrete',(a,y-.28,z+.11),(1.0,.28,.22)) for a in ais]
            # cantilever roof
            st=paint('#e6e9eb'); nb=10; hb=zt+4.6
            for i in range(nb+1):
                x=-L/2+L*i/nb; g.tube(st,[(x,D+.35,0),(x,D+.35,hb-1.2),(x,D+.1,hb-.3),(x,D-1.2,hb+.15),(x,-1.0,hb+1.0)],[.2,.18,.17,.16,.07],12); g.cyl('galv',(x,D+.45,hb-1),(x,D+2.2,.0),.03,n=6); g.box('concrete',(x,D+.4,.2),(.8,.9,.4),.03)
            rf=tint('corrugated','#dfe4e7',ds=True); 
            g.quad(rf,(-L/2-.6,-1.2,hb+1.15),(L/2+.6,-1.2,hb+1.15),(L/2+.6,D+.6,hb+.28),(-L/2-.6,D+.6,hb+.28),[(0,0),(L+1.2,0),(L+1.2,-9),(0,-9)]); g.box(paint(C1),(0,-1.2,hb+1.05),(L+1.3,.1,.55),.01)
            if core.LOD<2: [g.bar(st,(-L/2-.5,y,hb+1.05-(y+1.2)*.087),(L/2+.5,y,hb+1.05-(y+1.2)*.087),.07,.12) for y in np.linspace(-1,D,6)]
            for i in range(5): sign(g,(-L/2+3+i*9.4,-.12,.12),(1,0,0),6.6,[28,12,17,16,14][i],h=.82)
            for i in range(8): x=-L/2+L*(i+.5)/8; lamp(g,x,-1.0,hb+.75,x,-14 )
            g.collide((0,D/2,2.6),(L,D,5.2)); g.collide((0,D/2-.4,hb+.7),(L+1,D+2,1.0)); sign(g,(-9,-1.27,hb+1.45),(1,0,0),18,28,h=2.0); sign(g,(9,-1.23,hb+1.45),(-1,0,0),18,28,h=2.0); [g.bar(st,(x,-1.25,hb+1.0),(x,-1.25,hb+1.6),.1) for x in (-8,-4,0,4,8)]
    for s in (-1,1): 
        with g.push(s*(X+.05),0,0,rz=90*s): side(g,2*Y,7,mesh='net',netm='net',post=paint('#e6e9eb'),mid=4,ends=True,ads=[12,17,14,16],low=2,stay=False) if 0 else None
        with g.push(s*(X+.3),-s*Y,0,rz=90*s): side(g,2*Y,7,mesh='net',netm='net',post=paint('#e6e9eb'),mid=4,ads=[12,17,14,16],low=2,stay=False)
    for s in (-1,1): dugout(g,s*8,17.9,.04,6,0,'#1f4fa8' if s>0 else '#c1121f')
    # end building with changing rooms + scoreboard
    m=tint('plaster','#e9e6df'); house(g,m,31.8,-10,37.4,10,3.6,[wins(5.6,1.6,1.4,.8,2),[(9,.05,2,2.5,'door')]+wins(8,1.2,1.4,1.2,3,.8)+[(o[0]+11.5,*o[1:]) for o in wins(8,1.2,1.4,1.2,3,.8)],wins(5.6,1.6,1.4,.8,2),[(8.6,.05,2.8,2.5,'open')]+[(1+i*2.2,1.5,1.4,1,'win') for i in range(3)]+[(12.6+i*2.2,1.5,1.4,1,'win') for i in range(3)]],parapet=.4); g.box(paint('#141618'),(33.4,0,1.3),(.1,3,2.6)); sign(g,(31.7,3.4,2.75),(0,-1,0),6.8,10,h=.8)
    for y in (-3.6,3.6): g.box('galv',(-33.52,y,3.9),(.3,.3,7.8),.02)
    g.box(paint('#17191c'),(-33.5,0,7.8),(.5,10,5.1),.03); picture(g,'score',(-33.24,-4.8,5.4),(0,1,0),9.6,4.8); 
    for sx in (-1,1):
        for sy in (-1,1):
            x,y=sx*34.5,sy*25; g.cyl('galv',(x,y,0),(x,y,19),.34,.16,n=18); g.box('concrete',(x,y,.3),(1.6,1.6,.6),.05); d=np.array([-x,-y]); d/=np.linalg.norm(d); q=np.array([-d[1],d[0]])
            for k in range(3): 
                zz=17.6+k*.75; g.bar('galv',(*(np.array([x,y])-q*1.9),zz),(*(np.array([x,y])+q*1.9),zz),.08)
                for i in range(4): o=q*(i-1.5)*.95; lamp(g,x+o[0]+d[0]*.2,y+o[1]+d[1]*.2,zz+.15,sx*10-o[0]*3,sy*4-o[1]*3,.75)
            g.collide((x,y,9.8),(.7,.7,19.6))
    [flagpole(g,-36.4,y,0,10,rz=15) for y in (-12,12)]
# 8 ------------------------------------------------------------
def kafes(g):
    "Urban 5v5 steel cage"
    slab(g,'asphalt',-24,-17,24,17,0,.5,kerb=True); L,W=30,16; slab(g,'concrete',-17,-10,17,10,.05,.1)
    X,Y=pitch(g,L,W,c1='#6b2fa0',c2='#5c2790',sur='#e0457b',box='arc',centre=2.2,stripes=6,seed=9,wear=.0,line='#ffffff',mx=1.0); c=2.4; H=4.4; P=paint('#15171a')
    pts=[(-X+c,-Y),(X-c,-Y),(X,-Y+c),(X,Y-c),(X-c,Y),(-X+c,Y),(-X,Y-c),(-X,-Y+c)]; pk=paint('#f72585')
    for i in range(8):
        a,b=np.array(pts[i]),np.array(pts[(i+1)%8]); Ls=np.linalg.norm(b-a); r=math.degrees(math.atan2(*(b-a)[::-1])); go=i in (2,6); n=max(1,round(Ls/2.4))
        with g.push(a[0],a[1],.06,rz=r):
            s=Ls/n
            for k in range(n+1): g.box(P,(k*s,0,H/2),(.12,.12,H),.012)
            for zz in (H-.04,3.1,1.12): 
                if go and zz<3: 
                    m_=(Ls-3.6)/2; g.bar(P,(0,0,zz),(m_,0,zz),.08); g.bar(P,(Ls-m_,0,zz),(Ls,0,zz),.08)
                else: g.bar(pk if zz>4 else P,(0,0,zz),(Ls,0,zz),.08)
            gt=(i==0); 
            for k in range(n):
                x0,x1=k*s+.06,(k+1)*s-.06
                if gt and k==n//2:
                    continue
                if go and x0>(Ls-3.6)/2-.8 and x1<(Ls+3.6)/2+.8: pass
                elif not(go): g.box('wood' if i%2 else tint('plaster','#23262b'),((x0+x1)/2,0,.55),(x1-x0,.06,1.05),.008)
                if core.LOD==0 and not go:
                    for q in np.arange(x0+.1,x1,.125): g.cyl(P,(q,0,1.12),(q,0,3.1),.011,n=5,caps=False)
                elif not go: g.quad('chainblack',(x0,0,1.12),(x1,0,1.12),(x1,0,3.1),(x0,0,3.1))
            g.quad('chainblack',(0,0,3.1),(Ls,0,3.1),(Ls,0,H),(0,0,H))
            if go:  # recessed steel goal
                m_=(Ls-3.6)/2
                for x0,x1 in ((0,m_),(Ls-m_,Ls)):
                    g.box(tint('plaster','#23262b'),((x0+x1)/2,0,.55),(x1-x0-.1,.06,1.05),.008); [g.cyl(P,(q,0,1.12),(q,0,3.1),.011,n=5) for q in np.arange(x0+.1,x1,.125)] if core.LOD==0 else g.quad('chainblack',(x0,0,1.1),(x1,0,1.1),(x1,0,3.1),(x0,0,3.1))
                g.quad('chainblack',(m_,0,2.05),(Ls-m_,0,2.05),(Ls-m_,0,3.1),(m_,0,3.1)); G=paint('#ffffff'); g.bar(G,(m_,0,0),(m_,0,2.05),.1); g.bar(G,(Ls-m_,0,0),(Ls-m_,0,2.05),.1); g.bar(G,(m_-.05,0,2.05),(Ls-m_+.05,0,2.05),.1)
                for x in (m_,Ls-m_): g.quad('net',(x,-1,0),(x,0,0),(x,0,2.05),(x,-1,2.05)); g.bar(P,(x,-1,0),(x,-1,2.05),.05); g.bar(P,(x,-1,2.05),(x,0,2.05),.05)
                g.quad('net',(m_,-1,0),(Ls-m_,-1,0),(Ls-m_,-1,2.05),(m_,-1,2.05)); g.quad('net',(m_,-1,2.05),(Ls-m_,-1,2.05),(Ls-m_,0,2.05),(m_,0,2.05)); g.bar(P,(m_,-1,2.05),(Ls-m_,-1,2.05),.05)
    roofnet(g,X-.3,Y-.1,4.42,m='netdark',sag=.15); balls(g,24,12); g.collide((0,0,2.2),(2*X,2*Y,4.4))
    for x in (-10,0,10):   # portal light frames over the cage
        for s in (-1,1): g.box(P,(x,s*(Y+.35),3.4),(.16,.16,6.8),.012)
        g.bar(P,(x,-Y-.35,6.75),(x,Y+.35,6.75),.16)
        for y in (-4,0,4): lamp(g,x,y,6.45,x+.5,y)
        if core.LOD<2: g.bar('lamp',(x+.09,-Y,6.75),(x+.09,Y,6.75),.03)
    # graffiti walls
    for i in range(4): x=-20+i*10; picture(g,'mural',(x+.05,14.83,.1),(1,0,0),9.9,3.6,(i/4,0,(i+1)/4,1))
    g.box('concwall',(0,15,1.9),(41,.26,3.8),.02); g.box('concrete',(0,15,3.84),(41.1,.4,.1),.015); g.collide((0,15,1.9),(41,.4,3.8))
    with g.push(-21.4,-1,0,rz=90): g.box('concwall',(0,0,1.6),(20,.26,3.2),.02); picture(g,'mural',(-9.5,-.17,.1),(1,0,0),9,3,(.75,0,1,1)); picture(g,'mural',(.5,-.17,.1),(1,0,0),9,3,(.5,0,.75,1)); picture(g,'mural',(9.5,.17,.1),(-1,0,0),9,3,(0,0,.25,1)); picture(g,'mural',(-.5,.17,.1),(-1,0,0),9,3,(.25,0,.5,1))
    # stacked containers: kiosk, lockers, viewing deck
    container(g,-8,-14.4,0,c='#1b1d22',open_=(.7,2.6,4.3),kiosk=22); container(g,-1.7,-14.4,0,c='#f72585',open_=(3.8,1.2,1.2),kiosk=10); container(g,-8,-14.4,2.62,c='#06b6d4',open_=(.9,4.2)); slab(g,'woodgrey',-4.8,-15.62,1.33,-13.18,2.68,.06); 
    for p,q in [((-4.8,-13.2),(1.3,-13.2)),((-4.8,-15.6),(1.3,-15.6)),((1.3,-14.6),(1.3,-13.2))]: railing(g,(*p,2.68),(*q,2.68),m=pk)
    n=stairs(g,'galv',6.0,-15.1,0,1.0,2.68,rz=90,under=False); g.bar('galv',(1.35,-15.1,2.55),(1.6,-15.1,2.55),1.,.06); table(g,-2,-14.4,2.69,'#1b1d22',10)
    # steel bleacher
    with g.push(13,-13.0,0):
        for i in range(4): g.box('wood',(0,-i*.7,.45+i*.4),(9,.34,.05),.008); g.box('galv',(0,-i*.7-.35,.2+i*.4),(9,.36,.03)); 
        for x in np.linspace(-4.3,4.3,5): g.bar('galv',(x,.2,.02),(x,-2.4,1.62),.06); g.bar('galv',(x,-2.4,0),(x,-2.4,2.6),.06); g.bar('galv',(x,.2,.03),(x,-2.4,.03),.06)
        railing(g,(-4.3,-2.42,1.6),(4.3,-2.42,1.6),1.0)
    [tree(g,x,y,0,7,1.9,seed=int(x*3+y)+99) for x,y in ((21.6,12),(21.6,2),(21.6,-8))]; [bench(g,20.4,y,0,rz=90) for y in (7,-3)]; bin_(g,20.4,-12,0,'#f72585'); bin_(g,8,-12.4,0,'#1b1d22')
# 9 ------------------------------------------------------------
def sahil(g):
    "Beach-side pitch"
    n=[96,48,24][core.LOD]; rn=np.random.default_rng(4); ph=rn.random(4)*6.28; pol=[]
    for i in range(n): t=2*math.pi*i/n; q=1+.035*math.sin(3*t+ph[0])+.02*math.sin(7*t+ph[1]); c,s=math.cos(t),math.sin(t); pol.append((39*q*np.sign(c)*abs(c)**.6,29*q*np.sign(s)*abs(s)**.6))
    rings=[(0,-.5),(.5,-.5),(.53,.28),(.6,.29),(.8,.26),(.9,.24),(1,.16),(1.03,-.9)]; hz=lambda x,y,e:.07*math.sin(x*.5+y*.3)*math.sin(y*.45-x*.2)*e
    G=[[(x*r,y*r,z-.28+(hz(x*r,y*r,1) if r>.79 else 0)) for x,y in pol+[pol[0]]] for r,z in rings]; G=np.array(G); g.grid('sand',G,uv=np.stack([G[...,0]/5,-G[...,1]/5],-1),flip=False)
    slab(g,'woodgrey',-26,-15.6,26,15.6,.16,.5); X,Y=pitch(g,40,22,z=.18,c1='#1aa3a8',c2='#168f98',sur='#f2c14e',line='#ffffff',box='arc',seed=10,wear=.0,stripes=8)
    with g.push(0,0,.14): fence(g,X,Y,5,gates=((0,.5),),mesh='chainwhite',netm='net',post=paint('#f2f4f4'),low=2,ads={2:[20,18,16,12],1:[20,3],3:[18]},stay=False)
    goal(g,-20,1,z=.18); goal(g,20,-1,z=.18); 
    for sx in (-1,0,1):
        for s in (-1,1): mast(g,sx*15,s*(Y+.4),9,(sx*12,0),n=2,m=paint('#f2f4f4'),z=.14)
    g.collide((0,0,2.6),(2*X,2*Y,5.2))
    # beach bar with timber pergola
    slab(g,'wood',-11,-25,11,-15.6,.3,.6); W=tint('plaster','#f7f3ea'); T=tint('plaster','#1f9aa8')
    house(g,T,-10,-24.4,-2.5,-19.6,3,[wins(7.5,1.1,1.2,1.2,3,.6),[(1,1.0,2.6,1.3,'win')],[(1,1.0,3.6,1.4,'win'),(5.6,.05,1.1,2.2,'door')],[(1.8,.05,1.1,2.2,'door')]],z=.3,parapet=.3,frame='#ffffff'); sign(g,(-3,-19.55,2.9),(-1,0,0),6.5,20,h=.75); g.box('wood',(-5.3,-19.35,1.32),(3.9,.5,.06),.01)
    for i in range(3): [g.box('wood',(-1+i*5.4,y,1.75),(.18,.18,2.9),.015) for y in (-24.4,-16.6)]; g.box('wood',(-1+i*5.4,-20.5,3.28),(.14,9,.22),.015)
    for i in range(0,28 if core.LOD==0 else 14): k=1 if core.LOD==0 else 2; g.box('woodgrey',(4.4,-24.7+i*.31*k,3.45),(12,.09,.12),.0)
    for i,(x,y) in enumerate([(1.6,-22.8),(5,-20.2),(8.3,-22.8),(1.6,-18.2),(8.3,-18)]): table(g,x,y,.3,'#f7f7f5',i*31)
    # loungers + parasols
    for i in range(7):
        x=-31+i*3.6 if i<5 else 17+(i-5)*4; y=-22-.8*(i%2); 
        if -13<x<12: continue
        parasol(g,x,y,-.12,['#1f9aa8','#f28c28'][i%2],1.5,2.6)
        for s in (-1,1):
            with g.push(x+s*1.0,y+.2,-.1,rz=0): g.box('wood',(0,.2,.32),(.62,1.4,.06),.01); [g.bar('wood',(a,b,0),(a,b,.3),.05) for a in (-.26,.26) for b in (-.4,.8)]; g.push(0,-.5,.34,rx=-38); g.box('wood',(0,-.32,0),(.62,.66,.06),.01); g.box(tint('membrane',['#f7f4ea','#f28c28'][i%2]),(0,-.32,.05),(.52,.64,.05),.01); g.T.pop(); g.box(tint('membrane',['#f7f4ea','#f28c28'][i%2]),(0,.2,.38),(.52,1.36,.05),.015)
    for i,(x,y) in enumerate([(-30,-14),(-31,-4),(-30.5,7),(-29,17),(-18,20.5),(-7,21.5),(5,20.8),(16,21.4),(28,18),(31,7),(30.5,-3),(30,-13),(14.5,-19),(-14.5,-19.5)]): palm(g,x,y,-.1,6.5+(i*37%25)/10,seed=i+1)
    slab(g,'woodgrey',26,-1.2,36.5,1.2,.14,.3); balls(g,40,22); bench(g,-22,-14.6,.16); bench(g,22,-14.6,.16); [bin_(g,x,-14.8,.14,'#1f9aa8') for x in (-18,18)]
# 10 -----------------------------------------------------------
def yayla(g):
    "Black Sea highland terrace pitch"
    nx,ny=[(97,85),(49,43),(25,22)][core.LOD]; xs=np.linspace(-42,42,nx); ys=np.linspace(-36,40,ny); X0,Y0=23.5,14.3
    def th(x,y):
        if abs(x)<22 and -19<y<11: return -.7
        if core.LOD and abs(x)<26.3 and -22.4<y<14.9: return -.7  # coarse terrain must stay well under the terrace
        n=.35*math.sin(x*.21+1)*math.cos(y*.17)+.18*math.sin(x*.53+y*.41)
        def up(d): 
            return 0
        s=0; e=max(abs(x)-27.5,0)
        if y>15: t=(y-15); st=2.2; k=math.floor(t/4.2); f=t/4.2-k; s=1.9+k*1.55+1.55*min(1,max(0,(f-.72)/.28))
        elif y<-23: s=-(-23-y)*.62
        blend=min(1,e/6); s+=blend*(0 if y>15 else (y+4)*.16); w=min(1,max(0,max((abs(x)-28)/5,(y-16)/4,(-23.5-y)/4))); return s+n*w-.03
    Z=np.array([[th(x,y) for y in ys] for x in xs]); G=np.stack([*np.meshgrid(xs,ys,indexing='ij'),Z],-1); g.grid('grass',G,uv=np.stack([G[...,0]/4,-G[...,1]/4],-1))
    base=-9.5
    for E,fl in ((G[:,0],1),(G[::-1,-1],1),(G[-1,:],1),(G[0,::-1],1)):
        B=E.copy(); B[:,2]=base if 1 else 0; g.grid('stone',np.stack([B,E],1),flip=False)
    # levelled terrace with rubble retaining walls
    slab(g,'concrete',-26.5,-14.6,26.5,14.8,.05,.8); slab(g,'paving',-26.5,-22.6,26.5,-14.6,.06,.8); g.box('stone',(0,-22.8,-1.4),(54,.7,3.9)); g.box('concrete',(0,-22.8,.58),(54.1,.85,.1),.02); g.box('stone',(0,15.1,1.05),(54,.7,2.5)); g.box('concrete',(0,15.1,2.34),(54.1,.85,.1),.02)
    railing(g,(-26.5,-22.8,.62),(26.5,-22.8,.62),.8,m=paint('#5a3d25'),mid=2)
    X,Y=pitch(g,42,23,z=.07,c1='#47963a',c2='#377f30',box='rect',seed=11,wear=.7); fence(g,X,Y,6,gates=((0,.5),),mesh='netgreen',netm='netgreen',post=paint('#5a3d25'),low=2,ads={2:[21,19,16,19],0:[19,21]},stay=False,rails=(.05,1.1)); goal(g,-21,1,z=.07); goal(g,21,-1,z=.07); balls(g,42,23)
    for x in (-15,0,15):
        for s in (-1,1): mast(g,x,s*(Y+.4),9.5,(x*.8,0),n=2,m='bark' if 0 else paint('#5a3d25'))
    g.collide((0,0,3),(2*X,2*Y,6)); g.collide((0,-1,-3),(53,45,5.8))
    # timber chalet on a stone plinth
    x0,x1,y0,y1=-22,-9,-21.6,-16.2; g.box('stone',((x0+x1)/2,(y0+y1)/2,.45),(x1-x0+.3,y1-y0+.3,.9))
    house(g,'wood',x0,y0,x1,y1,2.9,[wins(13,.9,1.3,1.3,5),wins(5.4,.9,1.2,1.3,2),[(1.0,.1,1.1,2.1,'door'),(3,.9,1.3,1.3,'win'),(5.4,.9,1.3,1.3,'win'),(8,.9,3.4,1.3,'win')],wins(5.4,.9,1.2,1.3,2)],z=.9,roof='none',frame='#f3eee2'); red=tint('corrugated','#9c2b22',ds=True); gable(g,x0,y0,x1,y1,3.8,2.1,m=red,wall='wood',over=.9)
    g.box('stone',(x0+3,-19.6,5.6),(.8,.8,2.6)); g.box('concrete',(x0+3,-19.6,6.95),(1,1,.1),.02); stairs(g,'stone',x1-1.55,-14.75,.06,1.5,.84,rz=180,rail=False); sign(g,(-10,-16.1,3.02),(-1,0,0),6,21,h=.7)
    # tea house pergola
    for x in (-3,2,7): [g.box('wood',(x,y,1.35),(.16,.16,2.6),.012) for y in (-21.6,-16.6)]
    gable(g,-3.2,-21.8,7.2,-16.4,2.65,1.3,m=red,over=.4)
    for i,(x,y) in enumerate([(-1,-19.8),(2,-18.2),(5,-19.8)]): table(g,x,y,.06,'#7a5230',i*20)
    # tea rows on the uphill terraces
    for k in range(5):
        y=16.5+k*4.2; 
        for j in (0,1.35):
            if y+j>38.8: continue
            a=-26+rnd(k*3+j)*4; 
            while a<25: b=min(27,a+7+rnd(a+k)*6); m=(a+b)/2; hedge(g,a,y+j,b,y+j,1.85+k*1.55-.05,1.0,1.15); a=b+1.0
    P=[(-37,-12),(-35,0),(-38,8),(-33,16),(-38,22),(-34,30),(-39,35),(36,-14),(33.5,-3),(38,5),(34,13),(38.5,20),(33,27),(38,34),(-30,-27),(-19,-29),(-6,-28),(9,-30),(21,-28),(32,-27),(-38,-22),(39,-24),(-31,8.5),(31.5,-20)]
    for i,(x,y) in enumerate(P): spruce(g,x,y,th(x,y)-.1,9+(i*53%60)/10,seed=i)
    car(g,17,-18.6,.06,8,'#dfe3e6'); car(g,17,-21,.06,4,'#6a1f1b'); bench(g,10,-15.4,.06); bench(g,-5.5,-15.4,.06); bin_(g,7.8,-15.4,.06,'#5a3d25'); flagpole(g,24.8,-16.4,.06,8,rz=20)
def rnd(x): return (math.sin(x*12.9898+4.1)*43758.5453)%1
ALL=[('01_mahalle_klasik',mahalle),('02_cati_arena',cati),('03_ikiz_sahalar',ikiz),('04_kapali_celik_kemer',kapali),('05_balon_arena',balon),('06_okul_bahcesi',okul),('07_mini_stadyum',stadyum),('08_kafes_5v5',kafes),('09_sahil_arena',sahil),('10_yayla_terasi',yayla)]
