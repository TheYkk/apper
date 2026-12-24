import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
from texkit import _fbm
class Art(Art):
    "shrinks a text line that would run off the canvas"
    def text(s,x,y,t,size,fill='#fff',f='BarlowCondensed-Bold',anchor='mm'):
        W_=s.im.width/s.k; room={'m':2*min(x,W_-x),'l':W_-x,'r':x}[anchor[0]]*.94*s.k; w=font(f,max(4,int(size*s.k*1.35))).getlength(t)
        s.d.text((x*s.k,y*s.k),t,fill=fill,font=font(f,max(4,int(size*s.k*1.35*min(1,room/max(w,1))))),anchor=anchor)
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=7); BRAND='TARNFELD'; t.rescale(.85 if setn=='wood' else 1.5); M=t.mat; P=t.P; N=t.N; X,Y,Z=P.T
BLUE=hexc('#1d4f86'); RED=hexc('#8f1d14'); GREEN=hexc('#20503c'); AMBER=hexc('#c98a10')
ZT=.9002                                     # bench top level
def tick(s): print('%s %.1f'%(s,time.time()-t0),flush=True)
def fb(L,f,o=3,seed=0,g=.55): return _fbm(np.ascontiguousarray(L.astype(f32)),f[0],f[1],f[2],o,seed,g)

if setn=='wood':
    # ---- board frames: every board gets its own grain axis, face axis and offset ----
    LN=np.zeros((t.n,3),f32); L=np.zeros((t.n,3),f32); HL=np.zeros(t.n,f32); BW=np.zeros(t.n,f32)
    order=np.argsort(t.pid,kind='stable'); sp=t.pid[order]; st=np.flatnonzero(np.r_[True,sp[1:]!=sp[:-1]]); en=np.r_[st[1:],len(sp)]
    FORCE={'vise_pad':(1,0,0),'saw_handle':(1,0,0),'drw_bottom':(1,0,0),'peg_board':(1,0,0)}; boards={}
    for a,b in zip(st,en):
        i=order[a:b]; nm=t.parts[sp[a]-1]; p=P[i]; c=(p.min(0)+p.max(0))/2
        f=[v for k,v in FORCE.items() if nm.startswith(k)]
        if f: l=np.array(f[0],float)
        else:
            w,v=np.linalg.eigh(np.cov(p[::max(1,len(p)//20000)].T)); l=v[:,2]
            k=np.argmax(np.abs(l)); l=np.eye(3)[k] if abs(l[k])>.9993 else l*np.sign(l[k])
        cand=[k for k in range(3) if abs(l[k])<.35]; ext=[np.ptp(p[:,k]) for k in cand]; ta=np.eye(3)[cand[int(np.argmin(ext))]]; ta=ta-l*(ta@l); ta/=np.linalg.norm(ta); wa=np.cross(ta,l)
        F=np.stack([l,wa,ta],1).astype(f32); q=(p-c.astype(f32))@F; L[i]=q; LN[i]=N[i]@F; HL[i]=q[:,0].max(); BW[i]=q[:,1].max(); boards[nm]=(i,q)
    end=ss(.62,.80,np.abs(LN[:,0])); tface=np.abs(LN[:,2])>=np.abs(LN[:,1]); rng=np.random.default_rng(21); OFF=rng.random((len(t.parts)+2,4)).astype(f32)[t.pid]
    LO=L+OFF[:,:3]*7                          # decorrelated local noise space (l,w,t)
    # knots: a few per board, grain lines are bent around them
    knot=np.zeros(t.n,f32); kr=np.zeros(t.n,f32); bend=np.zeros(t.n,f32)
    for nm,(i,q) in boards.items():
        if not re.match('top_|leg|apron|stretch|slat|drw_front|brace|post|offcut|peg_trim|knee|rail_',nm): continue
        r=np.random.default_rng(abs(hash_:=sum(ord(ch)*(j+3) for j,ch in enumerate(nm)))%9999); hl=q[:,0].max(); hw=q[:,1].max(); n=r.poisson(hl*2*(1.6 if 'drw' in nm else 2.4)*min(hw*2/.1,1.3))
        for _ in range(min(n,6)):
            kl,kw,R=r.uniform(-.92,.92)*hl,r.uniform(-.8,.8)*hw,r.uniform(.005,.012); dl=(q[:,0]-kl)/1.45; dw=q[:,1]-kw; d=np.hypot(dl,dw)/R; g=np.exp(-(d/2.1)**2)
            bend[i]+=-dw*g*.75; o=d<1.5; kk=i[o]; knot[kk]=np.maximum(knot[kk],1-ss(.75,1.15,d[o])); kr[kk]=d[o]
    knot*=(1-end); tick('frames')
    GR={'rough_wood':1,'plywood':0,'wood_table_worn':0,'weathered_brown_planks':0,'wood_table_001':1}
    from scipy import ndimage as nd
    def scan(name,kind,u,v,px,lum=True):
        a=loadtex(f'{name}_{kind}'); a=a if a.dtype==f32 else a.astype(f32); a=a.transpose(1,0,2) if GR[name] else a
        return a
    def samp(a,u,v,sm):
        if sm>1.3: a=nd.uniform_filter(a,(int(round(sm)),int(round(sm)),0) if False else (int(round(sm)),int(round(sm)),1),mode='wrap')
        H_,W_=a.shape[:2]; r=np.empty((len(u),a.shape[2]),f32); x=u*W_; y=v*H_; x0=np.floor(x); y0=np.floor(y); fx=(x-x0)[:,None]; fy=(y-y0)[:,None]; i=x0.astype(np.int64)%W_; j=y0.astype(np.int64)%H_; i2=(i+1)%W_; j2=(j+1)%H_
        return ((a[j,i]*(1-fx)+a[j,i2]*fx)*(1-fy)+(a[j2,i]*(1-fx)+a[j2,i2]*fx)*fy).astype(f32)
    seams=[80,237,393,552,710,868,1025,1181,1338,1496,1653,1813,1973]
    def wood(m,name,scale,tint,keep=.35,contrast=1.,strips=False,hue=.12,val=.22,relief=2.2e-4,rough=.66):
        i=np.flatnonzero(m); 
        if not len(i): return
        cross=np.where(tface[i],L[i,1]+bend[i],L[i,2]+.31); u=L[i,0]/scale+OFF[i,0]; sm=float(np.median(t.tx[i]))/(scale/2048)
        if strips:                         # one scanned plank per board, never crossing a scanned gap
            k=(OFF[i,1]*11.99).astype(int); s0=np.array(seams)[k]+9; s1=np.array(seams)[k+1]-9; hw=np.where(tface[i],BW[i],.03)+1e-4; fr=np.clip((cross-np.where(tface[i],0,.31))/hw*.5+.5,0,1); v=(s0+(s1-s0)*fr)/2048
        else: v=cross/scale+OFF[i,1]
        c=samp(scan(name,'diff',0,0,0),u,v,sm); r=samp(scan(name,'rough',0,0,0),u,v,sm)[:,0]; h=samp(scan(name,'disp',0,0,0),u,v,sm)[:,0]
        mean=c.mean(0); lum=(c@np.array([.3,.6,.1],f32)); lm=lum.mean(); d=np.clip(lum/lm,.05,4)**contrast
        col=(np.asarray(tint,f32)*d[:,None])*(1-keep)+np.clip(c/mean,.05,4)**contrast*np.asarray(tint,f32)*keep
        a=OFF[i,2:3]-.5; b=OFF[i,3:4]-.5; col=col*(1+2*val*a)*(1+2*hue*b*np.array([1.,.1,-1.],f32))
        # slow colour drift along the grain + growth-band streaks
        s1_=fb(LO[i],(2.2,16,16),3,5)-.5; s2_=fb(LO[i],(6,150,150),3,6)-.5; col*=(1+s1_*.75+s2_*.65)[:,None]
        t.C[i]=np.clip(col,.002,.9); t.R[i]=np.clip(rough+(r-r.mean())*.5-s2_*.10,.2,.95); t.M[i]=0; t.H[i]=(h-h.mean())*relief*4+s2_*relief*1.2
    TOP=M('wood_top'); FR=M('wood_frame'); SH=M('wood_shelf'); DR=M('wood_drawer'); PG=M('pegboard'); HD=M('wood_handle'); PC=M('pencil'); W=TOP|FR|SH|DR; up=N[:,2]>.8; top=t.part('top_')&up
    wood(TOP,'rough_wood',.80,(.235,.128,.062),.40,.95,val=.20,relief=3.0e-4,rough=.60)
    wood(FR,'weathered_brown_planks',1.35,(.150,.088,.050),.45,1.0,True,val=.22,relief=2.0e-4,rough=.72)
    wood(SH,'rough_wood',.70,(.200,.140,.088),.45,.85,val=.26,hue=.16,relief=2.6e-4,rough=.76)
    wood(DR,'plywood',.62,(.330,.165,.066),.4,1.5,val=.12,relief=1.2e-4,rough=.42)
    wood(HD,'plywood',.30,(.300,.130,.045),.4,1.6,val=.12,relief=5e-5,rough=.30)
    tick('scans')
    # knots, checks, end grain
    ring=.5+.5*np.sin(kr*15+t.noise(60,2,3)*5); t.lay(knot*W*.85,np.stack([.050+.045*ring,.024+.020*ring,.011+.008*ring],1),.55,add_h=-1.5e-4,name='knots'); t.lay(W*np.exp(-((kr-1.05)/.13)**2)*(kr>0)*.6,(.018,.010,.006),.8,add_h=-3e-4)
    crk=fb(LO,(1.7,30,30),3,31); cm=ss(.52,.64,fb(LO,(2.6,9,9),2,32)); wd=.0035+.010*cm; ck=(1-ss(wd*.5,wd,np.abs(crk-.5)))*cm*(1-end)*(W&~DR)
    nearend=ss(.88,.995,np.abs(L[:,0])/np.maximum(HL,1e-4)); ck2=(1-ss(.004,.012,np.abs(fb(LO,(.8,55,55),2,33)-.5)))*nearend*(1-end)*W*ss(.4,.6,t.noise(12,2,34))
    ck=np.maximum(ck,ck2); t.lay(ck*.92,(.012,.008,.005),.9,add_h=-9e-4,name='cracks')
    rr=np.hypot(L[:,1]+(OFF[:,0]-.5)*.07,L[:,2]+.035+OFF[:,1]*.05)+(t.noise(30,3,35)-.5)*.004; ga=.5+.5*np.sin(rr*2*np.pi/.0042); ang=np.arctan2(L[:,2]+.035+OFF[:,1]*.05,L[:,1]+(OFF[:,0]-.5)*.07); ray=(1-ss(.0,.10,np.abs(np.sin(ang*5+OFF[:,2]*6+(t.noise(40,2,36)-.5)*1.2))))*ss(.4,.6,t.noise(50,2,37))
    saw=fb(L@np.array([[1,0,0],[0,.8,.6],[0,-.6,.8]],f32),(8,8,700),2,38)-.5
    e_=end*W; t.lay(e_*.92,t.C*(.34+.36*ga)[:,None]*np.array([.98,.86,.76],f32),.88,name='end_grain'); t.H+=e_*((ga-.5)*1.5e-4+saw*2.5e-4); t.lay(e_*ray*.9,(.010,.007,.004),.9,add_h=-8e-4)
    # rough sawn faces: faint circular-saw arcs on frame and shelf timber
    arc=np.sin((L[:,0]+np.sqrt(np.maximum(.09-L[:,1]**2,0)))*2*np.pi/.0085+t.noise(8,2,39)*4); am=(FR|SH)*(1-end)*ss(.42,.6,t.noise(5,3,40)); t.H+=arc*am*4.5e-5; t.C*=(1+arc*am*.055)[:,None]
    # varnish on drawers and handles, worn away by hands
    for x,yy in((-.319,-.307),(.319,-.472)):
        g=t.near((x,yy,.735),.15)*t.part('drw_front'); v=ss(.35,.8,g+(t.noise(22,4,41)-.5)*.6); t.lay(v*.45,t.C*1.25+.03,.62); t.lay(ss(.3,.9,t.near((x,yy,.715),.085)+(t.noise(30,4,42)-.5)*.5)*t.part('drw_front')*.55,(.055,.032,.017),.35,name='hand_grime')
    # pegboard: painted hardboard, holes on a 25.4 mm grid, tool shadows
    if PG.any():
        CR=hexc('#c2b48c'); t.lay(PG,CR*(1+(t.noise(5,4,50)-.5)*.35+(t.noise(60,3,51)-.5)*.12)[:,None],.55); t.H+=PG*(t.noise(420,2,52)-.5)*5e-5
        bkf=PG&(N[:,1]>.5); t.lay(bkf,np.array([.135,.072,.034],f32)*(1+(t.noise(300,2,53)-.5)*.7+(t.noise(8,3,54)-.5)*.5)[:,None],.8); t.H+=bkf*(np.sin(X*2*np.pi/.0017)*np.sin(Z*2*np.pi/.0017))*7e-5
        front=PG&(N[:,1]<-.5); wr=lambda x_,z_:((x_*1000)+720,(1422-z_*1000))
        a=Art(1440,464,3); O='#2b3a44'
        def poly(pts,w=4.6): q=[wr(*p) for p in pts]; a.line(q+q[:2],O,w)
        c_,s_=math.cos(math.radians(2)),math.sin(math.radians(2)); rs=lambda p,ox,oz,g=1.:[(ox+x*c_+z*s_,oz-x*s_+z*c_) for x,z in p]
        poly(rs([(-.300,.120),(-.10,.094),(.070,.071),(.086,.050),(.080,-.012),(-.30,-.012)],-.225,1.242)); 
        poly([(-.040,1.012),(.008,1.012),(.011,1.300),(.064,1.304),(.064,1.354),(-.055,1.354),(-.112,1.288),(-.096,1.284),(-.050,1.312),(-.034,1.300)])
        for i,(l_,w_) in enumerate(((.250,.026),(.224,.0235),(.2,.021),(.176,.0185),(.154,.0165),(.134,.0148))):
            x=.110+i*.052; zt=1.337+w_*.75; zb=1.337-l_-w_*.95; g=w_*1.12; sh=w_*.62; poly([(x-g,zt),(x+g,zt),(x+g,zt-w_*2),(x+sh,zt-w_*2.6),(x+sh,zb+w_*3.),(x+g*1.1,zb+w_*2.3),(x+g*1.1,zb),(x-g*1.1,zb),(x-g*1.1,zb+w_*2.3),(x-sh,zb+w_*3.),(x-sh,zt-w_*2.6),(x-g,zt-w_*2)],2.4)
            a.text(*wr(x,zb-.012),str((19,17,14,12,10,8)[i]),13,O)
        poly([(.476,1.352),(.504,1.352),(.514,1.30),(.524,1.23),(.518,1.145),(.462,1.145),(.456,1.23),(.466,1.30)]); u_,v_=wr(.590,1.235); a.circ(u_,v_,60,outline=O,lw=3); 
        a.text(*wr(-.355,1.375),'SAW',15,O); a.text(*wr(-.012,.997),'HAMMER',13,O); a.text(*wr(.24,1.375),'SPANNERS  mm',15,O); a.text(*wr(-.44,.997),'SCREWDRIVERS',14,O)
        a.text(*wr(.555,1.020),'PUT IT BACK!',22,'#8f1d14','SairaStencilOne')
        t.decal(a.im,(0,.3225,1.190),(0,-1,0),(0,0,1),1.44,.464,m=front,rough=.5,height=3e-5,wear=.22,depth=.02)
        ch=t.chips(PG,.46,primer=(.30,.20,.11),metal_c=(.17,.090,.042),rust=.0,flat=.05); t.M[PG]=0
        gx=(X+.0127)/.0254; gz=(Z-1.190)/.0254; dh=np.hypot(gx-np.rint(gx),gz-np.rint(gz))*.0254; ok=PG&(np.abs(N[:,1])>.5); hol=(1-ss(.0026,.0034,dh))*ok
        t.lay((1-ss(.0030,.0060,dh))*ok*(1-hol)*.45*ss(.35,.6,t.noise(40,3,55)),(.11,.062,.032),.8); t.lay(hol,(.004,.003,.002),.95,0); t.H-=(1-ss(.0020,.0036,dh))*ok*2.2e-3; t.ao*=1-.85*hol; t.layers['peg_holes']=hol.astype(f32)
    t.lay(PC,hexc('#c9920f'),.35); t.lay(PC&(np.abs(LN[:,0])<.985)&(L[:,0]*np.sign(1)>.066),(.42,.25,.12),.7); t.lay(PC&(L[:,0]>.0755),(.02,.02,.022),.4); t.lay(PC&(L[:,0]<-.066),hexc('#8a2318'),.6)
    tick('materials')
    # ---- bench top history -------------------------------------------------
    ti=np.flatnonzero(top); px=X[ti]; py=Y[ti]; tx_=float(np.median(t.tx[ti])); C2=lambda col:np.asarray(col,f32)
    def put(mask,color=None,rough=None,add_h=None,name=None):
        m=np.zeros(t.n,f32); m[ti]=mask
        if color is not None and np.ndim(color)==2: q=np.zeros((t.n,3),f32); q[ti]=color; color=q
        t.lay(m,color,rough,None,add_h=add_h,name=name)
    def seg(x0,y0,x1,y1,w,soft=None):
        dx,dy=x1-x0,y1-y0; l=math.hypot(dx,dy); s=np.clip(((px-x0)*dx+(py-y0)*dy)/l**2,0,1); d=np.hypot(px-x0-s*dx,py-y0-s*dy); w=max(w,tx_*.75); ta=ss(0,.12,s)*(1-ss(.8,1,s)); return (1-ss(w*.45,w*.45+max(w*.35,tx_*.7),d))*(.35+.65*ta)
    n1=t.noise(20,4,60)[ti]; n2=t.noise(110,3,61)[ti]; n3=t.noise(7,4,62)[ti]; r=np.random.default_rng(5)
    # traffic wear: pale, fibrous working area in front; darker grease toward the back
    use=ss(.35,.75,(1-ss(-.28,.12,py))*.75+(n3-.5)*1.1); put(use*.42,t.C[ti]*1.45+C2((.045,.032,.018)),.72,name='pale_wear')
    put(ss(.45,.75,ss(-.05,.33,py)*.6+(n3-.4)*.9)*.50,(.060,.034,.018),.50,name='old_grease')
    # saw cuts: families near the front edge plus strays
    cut=np.zeros(len(ti),f32); fam=[(.245,-.300,88,16,.07),(-.110,-.298,92,9,.06),(.56,-.285,84,12,.09),(-.30,-.02,12,7,.13),(.42,.03,170,8,.15),(.10,.12,38,6,.12)]
    for cx,cy,an,k,ln in fam:
        for _ in range(k):
            a_=math.radians(an+r.normal(0,5)); x,y=cx+r.normal(0,.035),cy+r.normal(0,.010); l=ln*r.uniform(.4,1.3); c_,s_=math.cos(a_),math.sin(a_); cut=np.maximum(cut,seg(x-c_*l/2,y-s_*l/2,x+c_*l/2,y+s_*l/2,r.uniform(.0007,.0016))*r.uniform(.5,1))
    for _ in range(60):
        a_=r.uniform(0,math.pi); x,y=r.uniform(-.72,.72),r.uniform(-.31,.2); l=r.uniform(.02,.16); cut=np.maximum(cut,seg(x,y,x+math.cos(a_)*l,y+math.sin(a_)*l,r.uniform(.0005,.0010))*r.uniform(.3,.9))
    put(np.clip(cut*1.15,0,1)*.9,(.034,.020,.011),.85,-6e-4,'saw_cuts')
    # hammer dents (crescents), gouges and drill holes
    for _ in range(95):
        x,y=r.normal(.30,.20) if r.random()<.55 else r.uniform(-.7,.7),r.normal(-.17,.08); R=r.uniform(.004,.0095); d=np.hypot(px-x,py-y); a_=r.uniform(0,6.28); side=((px-x)*math.cos(a_)+(py-y)*math.sin(a_))/R
        b=(1-ss(R*.8,R,d)); put(b*.30*r.uniform(.4,1),t.C[ti]*.72,.55,-3.2e-4*r.uniform(.5,1.4),'dents'); put(np.exp(-((d-R)/(R*.13+tx_*.4))**2)*ss(-.1,.7,side)*.55,(.040,.024,.013),.7,-1.5e-4)
    for x,y,R in [(.52,-.20,.004),(.535,-.185,.003),(.555,-.215,.005),(.50,-.225,.0025),(-.05,-.22,.004),(-.62,-.03,.005),(-.60,-.02,.003),(.15,.05,.003),(.33,.02,.004),(.62,-.13,.006),(-.31,-.13,.0035),(.05,-.29,.004),(.58,-.24,.003),(-.24,.11,.004)]:
        R=max(R,tx_*1.6); d=np.hypot(px-x,py-y); b=1-ss(R*.85,R*1.12,d); put(np.exp(-((d-R*1.25)/(R*.3))**2)*.55,t.C[ti]*1.5+.05,.85,1.2e-4); put(b,(.006,.004,.003),.95,-2.5e-3,'drill_holes')
    # burns: soldering iron lines, a hot-pan ring, cigarette marks on the front edge
    for x0,y0,x1,y1,w in [(.605,-.05,.665,-.085,.007),(.615,-.03,.668,-.058,.006),(.59,-.075,.63,-.104,.005),(-.02,-.315,-.012,-.286,.010),(.345,-.318,.352,-.294,.009),(-.70,-.305,-.684,-.280,.009)]:
        dx,dy=x1-x0,y1-y0; s=np.clip(((px-x0)*dx+(py-y0)*dy)/(dx*dx+dy*dy),0,1); d=np.hypot(px-x0-s*dx,py-y0-s*dy)+(n2-.5)*.004; put((1-ss(w*.5,w*2.1,d))*.8,(.040,.016,.006),.6); put(1-ss(w*.35,w*.75,d),(.006,.005,.004),.92,-3.5e-4,'burns')
    def rings(x,y,R,w,k,col=(.030,.016,.008),ro=.45,arc0=None):
        d=np.hypot(px-x,py-y)+(n1-.5)*.003; m=np.exp(-((d-R)/w)**2)*(.35+1.1*n1)*ss(.22,.5,n2+.15); 
        if arc0 is not None: m*=ss(-.5,.3,np.cos(np.arctan2(py-y,px-x)-arc0))
        put(np.clip(m,0,1)*k,col,ro,name='ring_stains'); put((1-ss(R*.8,R,d))*k*.12,col,ro)
    for a_ in [(.115,-.045,.040,.0022,.9),(.150,-.075,.040,.0018,.65,(.030,.016,.008),.45,1.),(-.035,-.10,.0425,.0020,.75),(.35,-.06,.046,.0020,.8,(.085,.030,.010),.6),(.285,-.135,.046,.0017,.6,(.085,.030,.010),.6,2.),(-.28,.17,.082,.0032,.8,(.050,.020,.010),.5),(.53,.17,.040,.0022,.8),(-.62,.16,.038,.0020,.7),(-.20,-.14,.036,.0018,.6,(.03,.016,.008),.45,-1.)]: rings(*a_)
    # paint: splats, drips and a wiped smear in the shop colours
    sm=ss(.52,.66,fb(np.stack([px*math.cos(.5)+py*math.sin(.5),-px*math.sin(.5)+py*math.cos(.5),px*0],1),(7,95,1),3,70))*(1-ss(.35,1.,np.hypot((px-.47)/.16,(py-.10)/.06)+(n1-.5)*.6)); put(sm*.85,BLUE*1.1,.45,6e-5,'paint')
    for k,(cx,cy,sd,cnt,col) in enumerate([(.45,.08,.085,34,BLUE*1.1),(-.12,.12,.10,20,hexc('#d8d2c0')),(.62,-.22,.05,12,RED*1.2),(-.52,.10,.10,14,hexc('#c2b48c')),(.02,.22,.12,16,GREEN*1.2)]):
        m=np.zeros(len(ti),f32)
        for _ in range(cnt):
            R=min(r.lognormal(-6.0,.65),.011); d=np.hypot((px-r.normal(cx,sd)),(py-r.normal(cy,sd*.7)))*(1+(n2-.5)*.45); m=np.maximum(m,1-ss(R-tx_*.6,R+tx_*.4,d))
        put(m*ss(.16,.24,n1+.02),col,.36,2.2e-4,'paint')
    # oil: under the vise, the oil can and the bolt tin
    for x,y,R,k in [(-.44,-.17,.27,.85),(.02,-.05,.125,.95),(-.04,.02,.060,.85),(.17,-.01,.062,.8),(-.24,-.22,.085,.85),(-.17,-.09,.040,.8),(-.09,-.13,.030,.85),(-.20,-.03,.018,.9),(.09,-.17,.022,.9),(-.67,-.22,.07,.75),(.56,.02,.09,.65),(-.35,.20,.10,.6),(.28,-.13,.10,.55),(.10,-.21,.04,.7),(-.30,-.26,.05,.7),(.40,-.20,.055,.5),(-.55,.05,.07,.5)]:
        d=np.hypot(px-x,py-y)/R*(.62+.8*n1); put((1-ss(.45,1.,d))*k*.88,t.C[ti]*.16+C2((.004,.003,.002)),.34,name='oil'); put(np.exp(-((d-.97)/.05)**2)*k*.4,(.020,.011,.006),.5)
    # pencil: marking lines and a sum, a brand burnt into the wood
    pen=np.zeros(len(ti),f32)
    for a_ in [(.60,-.31,.60,-.12,.0007),(.655,-.31,.655,-.12,.0007),(.58,-.20,.70,-.20,.0007),(-.26,-.31,-.17,-.14,.0007),(-.10,.05,.02,.082,.0008)]: pen=np.maximum(pen,seg(*a_))
    put(pen*.75,(.030,.030,.032),.4)
    a=Art(120,70); [a.text(60,12+i*17,s_,15,'#26262a','ShareTechMono') for i,s_ in enumerate(('618','+ 247','865'))]; a.line([(25,38),(95,34.5)],'#26262a',.9); t.decal(a.im,(.690,.245-.08,ZT),(0,0,1),(.15,1,0),.075,m=top,rough=.4,wear=.36,opacity=.85)
    a=Art(200,60); a.rect(2,2,196,56,outline='#1a0c05',lw=3.5,r=7); a.text(100,23,BRAND,30,'#1a0c05'); a.text(100,46,'BENCH WORKS  No 7',12,'#1a0c05')
    for i in range(1): t.decal(a.im,(-.319+.17,-.307,.690),(0,-1,0),(0,0,1),.105,m=t.part('drw_front_l'),rough=.85,wear=.22,height=-3.5e-4,opacity=.92,depth=.006); t.decal(a.im,(.319+.17,-.472,.690),(0,-1,0),(0,0,1),.105,m=t.part('drw_front_r'),rough=.85,wear=.25,height=-3.5e-4,opacity=.9,depth=.006)
    a=Art(90,60); a.text(45,18,'PINE  C24',17,'#6a1f18','SairaStencilOne'); a.text(45,40,'95 x 95  KD',13,'#6a1f18','ShareTechMono'); 
    t.decal(a.im,(.7055,-.26,.42),(1,0,0),(0,0,1),.07,m=t.part('leg_fr'),rough=.7,wear=.45,opacity=.75); t.decal(a.im,(-.7055,.26,.45),(-1,0,0),(0,0,1),.07,m=t.part('leg_bl'),rough=.7,wear=.45,opacity=.75)
    tick('bench top')
    # drips over the front edge and on the shelf below the paint can
    fe=t.part('top_1')&(N[:,1]<-.5); 
    for x,w,l,col in [(.452,.0042,.043,BLUE*1.1),(.462,.0032,.026,BLUE*1.1),(.489,.0038,.050,BLUE*1.1),(.63,.0036,.034,RED*1.2),(-.10,.0035,.040,hexc('#d8d2c0')),(-.115,.003,.022,hexc('#d8d2c0')),(-.43,.007,.050,C2((.012,.008,.005))),(-.455,.005,.038,C2((.012,.008,.005))),(-.505,.006,.050,C2((.012,.008,.005)))]:
        zb=.9-l; ww=w*(.95-.40*ss(.9,zb+.006,Z)); d=np.abs(X-x-(t.noise(30,2,72)-.5)*.004); m=np.maximum((1-ss(ww*.75,ww,d))*(Z>zb),1-ss(w*.72,w*.92,np.hypot(X-x-(t.noise(30,2,72)-.5)*.004,(Z-zb)*np.where(Z>zb,.6,1.)))); t.lay(m*fe,col,.34,add_h=2.5e-4,name='paint')
    sl=t.part('slat')&up; d=np.hypot(X-.135,Y+.09); 
    for x,y,R in [(.235,-.13,.010),(.25,-.10,.005),(.22,-.17,.006),(.05,-.19,.007),(.265,-.15,.0035),(.12,-.21,.009),(.15,-.225,.004)]: t.lay((1-ss(R*.9,R*1.1,np.hypot(X-x,Y-y)*(1+(t.noise(90,2,73)-.5)*.4)))*sl,BLUE*1.1,.35,add_h=2.5e-4,name='paint')
    t.lay(np.exp(-((d-.092)/.003)**2)*sl*ss(.4,.6,t.noise(30,3,74)),BLUE,.4,add_h=1e-4,name='paint')
    # ---- wear on every timber -----------------------------------------------
    w1=t.noise(34,4,80); w2=t.noise(150,3,81); eg=ss(.36,.58,t.edge*(.42+.95*w1)+(w2-.5)*.30)*W*(1-end*.6); t.lay(eg*np.where(TOP,.72,np.where(DR,.80,.62)),np.where(DR[:,None],C2((.46,.30,.155)),C2((.40,.27,.155)))*(1+(w2-.5)*.5)[:,None],.80,add_h=-1.6e-4,name='worn_edges')
    chip=ss(.60,.66,t.edge*.55+(t.noise(48,3,82)-.5)*1.1+.18*t.edge)*t.edge*(TOP|FR|SH); t.lay(chip*.75,(.36,.235,.125),.88,add_h=-7e-4,name='edge_chips')
    sc=t.scratches(300,3,5,.80); t.lay(sc*(DR|FR|SH)*.55,t.C*1.5+.04,.75,add_h=-5e-5,name='scratches'); t.lay(sc*top*.5,t.C*1.4+.03,.75,add_h=-6e-5,name='scratches')
    t.lay(HD*t.edge*.5,t.C*1.35+.04,.3); t.lay(HD*ss(.55,.75,t.noise(26,4,83))*.45,(.075,.030,.012),.28); hm=t.part('hammer_handle'); t.lay(hm&(Z<1.14)&(Z>1.134),(.02,.02,.02),.4); t.lay(hm*(1-ss(1.05,1.16,Z+(t.noise(30,3,84)-.5)*.05))*.55,(.050,.024,.012),.30)
    # iron stains bleeding from bolts and screws into the oak
    pts=[(sx*.660,-.305,z) for sx in(-1,1) for z in(.824,.643)]+[(sx*.702,s*y,z) for sx in(-1,1) for s in(-1,1) for y,z in((.085,.646),(.223,.504))]
    for p in pts+[(sx*.660+.012*((i*7)%3-1),-.262+i*.1305,.9) for sx in(-1,1) for i in range(5)]:
        d=P-C2(p); dd=np.linalg.norm(d,axis=1); drip=(np.abs(N[:,2])<.5)*(1-ss(.004,.011,np.abs(d[:,0])+np.abs(d[:,1])*(np.abs(N[:,0])>.5)*0+0.0*dd+(np.abs(d[:,1]) if abs(p[0])>.69 else 0)))*(d[:,2]<0)*(1-ss(.02,.09,-d[:,2]+(t.noise(60,2,85)-.5)*.06))
        t.lay(np.clip((1-ss(.012,.026,dd+(t.noise(50,3,86)-.5)*.012))*.75+drip*.6*(dd<.12),0,1)*W,(.022,.013,.009),.75,name='iron_stain')
    z=Z; low=1-ss(.05,.30,z+(t.noise(9,3,87)-.5)*.16); t.lay(low*(FR|SH)*.42*t.part('leg|stretch'),(.045,.033,.022),.85,name='damp'); t.runs(FR&t.part('leg|post|apron|stretch'),(.030,.019,.011),.55,60,.05,.7,name='runs')
    t.smudges(1,.10); t.grime(1.-.35*PG,.80,(.018,.013,.009)); t.dust(1-.68*TOP-.3*PG,.50,(.34,.28,.20),low=.14)
    # sawdust: grains in the plank gaps, round the vise, in the open drawer and on the shelf
    f1,fi=t.cells(1500,90); gr=ss(.42,.30,f1)*0+ (1-ss(.30,.42,f1)); den=t.crev*.55*TOP+1.1*t.near((.245,-.285,ZT),.12)*up+.8*t.near((-.10,-.285,ZT),.09)*up+.6*t.near((-.44,-.10,ZT),.13)*up+.6*t.near((.56,-.26,ZT),.11)*up+up*t.part('slat')*.40*(.2+t.noise(5,2,91))+up*t.part('drw_bottom_r')*(.20+.45*t.crev+.25*t.noise(4,2,95))+up*t.part('stretch|rail_mid')*.4+up*top*.09
    pb=.45*t.noise(16,4,92)+.35*t.noise(75,3,93)+.35*t.noise(320,2,94); pile=ss(.34,.56,den*(.05+1.75*pb)); spk=gr*(fi<np.clip(den*.75*ss(.3,.7,pb),0,.7)); t.lay(np.clip(pile*.75+spk*.9,0,1)*(W|PG),np.array([.50,.325,.165],f32)*((.55+.6*fi)*(.55+.9*pb))[:,None],.95,add_h=4e-4*pb,name='sawdust')
else:
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'metal.py')).read())
t.R=np.clip(t.R,.08,1)
t.save(out,'Workbench_'+setn.capitalize(),masks='--masks' in sys.argv); tick('done')
