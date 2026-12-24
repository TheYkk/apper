import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wtex import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=71 if setn=='sword' else 77); t.rescale(1.6); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; xm=X*1e3
cz=np.where(X>=0,gen.K*xm*xm,.35*gen.K*xm*xm)/1e3; RS=((0,-1,0),(0,0,1)); LS=((0,1,0),(0,0,1)); W='#fff'; GOLD=(.88,.57,.20)
def uvimg(a,u,v,ok):
    "sample an L image with u,v in 0..1 (v down)"
    r=np.zeros(t.n,f32); i=np.flatnonzero(ok&(u>0)&(u<1)&(v>0)&(v<1)); a=np.asarray(a).astype(f32)/255
    if len(i): r[i]=ndi.map_coordinates(a,[v[i]*a.shape[0]-.5,u[i]*a.shape[1]-.5],order=1,mode='nearest')
    return r
def petals(d,x,y,R,ph,k,fill=255,line=0,lw=1,rng=None):
    for i in range(5):
        a=ph+i*2*math.pi/5; u=np.linspace(-1,1,17); wd=.62*R*np.sqrt(np.clip(1-u**2,0,1))**.8; L=R*(1+u)*.5; L=np.where(np.abs(u-1)<.01,L*.84,L); up=[(x+math.cos(a)*l-math.sin(a)*w_*.62,y+math.sin(a)*l+math.cos(a)*w_*.62) for l,w_ in zip(L,wd)]; dn=[(x+math.cos(a)*l+math.sin(a)*w_*.62,y+math.sin(a)*l-math.cos(a)*w_*.62) for l,w_ in zip(L,wd)][::-1]
        p=[(q[0]*k,q[1]*k) for q in up+dn]; d.polygon(p,fill=fill); 
        if line is not None: d.line(p+[p[0]],fill=line,width=max(1,int(lw*k)))
def nanako(m,u,v,p=.00105,h=2.4e-4):
    "rows of tiny punched beads"
    j=np.floor(v/(p*.866)); fv=v/(p*.866)-j-.5; fu=(u/p+.5*(j%2))%1-.5; d=np.hypot(fu,fv*.866)/.5; t.H+=m*(np.sqrt(np.clip(1-d*d,0,1))-1)*h; t.lay(m*ss(.72,1.0,d)*.7,(.006,.005,.007),.6,name='nanako'); t.lay(m*ss(.5,.1,d)*.4,t.C*2.2+.02,.22)
# shared metals
bright(t,M('gold'),(.84,.55,.20),.24); t.lay(M('gold')*t.crev*.6,(.16,.075,.025),.5); bright(t,M('habaki'),(.80,.50,.19),.28)
sk=M('shakudo'); t.lay(sk,np.array([.050,.043,.066],f32)*(.8+.4*sn(9,4,3))[:,None],.28+(sn(20,3,4)-.5)*.12,1)
if setn=='sword':
    # ---- blade ----
    bl=M('blade'); xs=np.linspace(1.6,725.9,900); B_=[gen.blade(x) for x in xs]; ze=np.interp(xm,xs,[b[0][1] for b in B_])/1e3; zr=np.interp(xm,xs,[b[2][1] for b in B_])/1e3; zm=np.interp(xm,xs,[b[8][1] for b in B_])/1e3
    d=Z-ze; ji=bl*ss(-.0001,.0001,zr-Z); sj=bl*(1-ji); fb_=lambda f,o,s_:fb(np.stack([X,(Z-cz),Y*0],1),f,o,s_)
    g1=fb_((26,260,1),4,11); g2=fb_((90,900,1),3,12); hada=.5+.5*np.sin((g1*7+g2*1.4)*2*np.pi)
    t.lay(bl,np.array([.36,.365,.375],f32)*(.86+.12*hada+.10*g2)[:,None],.20+(hada-.5)*.05,1,(hada-.5)*2.5e-6); ln=fb_((9,3200,1),2,13); t.lay(sj*.9,np.array([.30,.305,.32],f32)*(.88+.24*ln)[:,None],.11,1,name='burnish')
    # hamon : irregular clove waves, misty edge, frosted hard steel, activities
    wv=.0066+.0016*np.sin(X/.0135+3*fb_((14,1,1),2,14))+.0013*np.sin(X/.0061+5*fb_((20,1,1),2,15))+(fb_((60,1,1),3,16)-.5)*.0050+(fb_((230,60,1),2,17)-.5)*.0018; tip=ss(.690,.700,X); wv=wv*(1-tip)+tip*(.0050+.010*ss(.700,.722,X)); q=(wv-d); hm=ji*ss(-.0005,.0007,q+(fb_((420,900,1),2,18)-.5)*.0011); 
    t.lay(hm,np.array([.60,.605,.61],f32)*(.90+.20*fb_((700,700,1),2,19))[:,None],.36,1,name='hamon'); nioi=ji*np.exp(-(q/.00042)**2); t.lay(nioi*.75,(.80,.80,.80),.30,1,name='hamon'); ut=ji*np.exp(-((q+.0035+.004*(g1-.5))/.0012)**2)*ss(.45,.7,fb_((40,200,1),3,20)); t.lay(ut*.30,(.52,.525,.53),.27,1)
    ks=hm*ss(.62,.72,fb_((60,1500,1),2,21)); t.lay(ks*.5,(.42,.425,.43),.26,1); ed=bl*ss(.0007,.0002,d); t.lay(ed*.8,(.74,.74,.74),.18,1,name='edge_polish')
    yk=bl*ss(.00035,.00015,np.abs(X-.690-(Z-zr)*.10))*(Z<zr+.0002); t.lay(yk*.9,(.80,.80,.80),.2,1,add_h=3e-5); t.lay(bl*(X>.690)*ji*.35,(.55,.555,.56),.34,1)
    # groove shadow, polish strokes, oil film, hairlines, two tiny edge nicks and old finger marks
    t.lay(sj*t.crev*.5,(.10,.10,.11),.3,1); s1=ss(.72,.82,fb_((4,2600,1),1,22)); t.lay(bl*s1*.25,(.50,.50,.50),.16,1,add_h=-3e-6,name='hairlines'); scratch(t,bl,.28,(.60,.60,.60),900,1,5,.83,1,.2,6e-6); t.R+=bl*(ss(.45,.8,sn(9,4,23))*.10-ss(.5,.8,sn(6,3,24))*.05); specks(t,sj,.12,200)
    # habaki : cat scratch file lines and a stepped border
    hb=Pt('habaki'); dz=Z-(cz-.0155); u=(X*.8+Z*1.0)/.0011; fl=np.abs(u%1-.5)*2; f=hb*(np.abs(t.N[:,1])>.6)*(X<.0215); t.H+=f*(fl-1)*1.6e-4; t.lay(f*ss(.4,.1,fl)*.6,(.20,.10,.035),.5); t.H-=hb*ss(.0004,.0002,np.abs(X-.0222))*3e-4; t.lay(hb*ss(.45,.8,t.edge)*.6,(.55,.27,.13),.26,1,name='edge_polish')
    # ---- guard : hammered iron, gold branch in overlay ----
    ir=M('iron'); iron(t,ir,(.055,.046,.040),.50,hammer=.8,rust=.18,wear=.35,f=70); k=60 if t.S>2000 else 30; R_=44; 
    def tart(seed):
        im=Image.new('L',(2*R_*k,2*R_*k),0); D=ImageDraw.Draw(im); r=np.random.default_rng(seed)
        for y0,z0,a0,n in((17,14,2.2,30),(-19,-13,5.4,30),(-26,14,1.2,18),(22,-20,-1.2,18)):
            x,y,a=y0,-z0,-a0
            for i in range(n):
                nx_,ny_=x+math.cos(a)*1.0,y+math.sin(a)*1.0
                if math.hypot(nx_,ny_)>34 or (abs(nx_)<14 and abs(ny_)<23): a+=.9; continue
                D.line([((x+R_)*k,(y+R_)*k),((nx_+R_)*k,(ny_+R_)*k)],fill=255,width=max(1,int((.75-.45*i/n)*k))); x,y=nx_,ny_; a+=r.normal(0,.28)+.03
                if i%4==2:
                    b=a+r.choice([-1,1])*1.1; ex,ey=x+math.cos(b)*2.6,y+math.sin(b)*2.6; D.line([((x+R_)*k,(y+R_)*k),((ex+R_)*k,(ey+R_)*k)],fill=255,width=max(1,int(.35*k))); (petals(D,ex+R_,ey+R_,1.9,r.random()*6,k,255,0,.12) if r.random()<.6 else D.ellipse([(ex+R_-.6)*k,(ey+R_-.6)*k,(ex+R_+.6)*k,(ey+R_+.6)*k],fill=255))
        return im
    ts_=Pt('tsuba$'); 
    for s_,sd in((-1,3),(1,8)):
        a=uvimg(tart(sd),(Y*1e3+R_)/(2*R_),(R_-Z*1e3)/(2*R_),ts_&(t.N[:,0]*s_>.8)); w=ss(.25,.40,sn(120,3,31)+.12); inlay(t,a*w,GOLD,9e-5)
    t.lay(Pt('tsuba_rim')*ss(.4,.7,sn(30,4,32)+t.edge*.2)*.4,(.22,.20,.185),.30,1,name='hand_polish')
    # ---- collars : fish-roe ground with gold blossoms ----
    ang=np.arctan2(Z-cz,Y); u=ang*.0165; fu=Pt('fuchi$')&(np.abs(t.N[:,0])<.5); ka=Pt('kashira$'); nanako(fu.astype(f32),u,X); kf=ka&(np.abs(t.N[:,0])<.6); nanako(kf.astype(f32),u,X); ke=ka&~kf; nanako(ke.astype(f32),Y,Z)
    im=Image.new('L',(1200,1200),0); petals(ImageDraw.Draw(im),10,10,8.6,.3,60,255,60,.35); im2=Image.new('L',(1200,1200),0); D=ImageDraw.Draw(im2); 
    for i in range(10): a=i*math.pi/5+.3; D.line([(600,600),(600+190*math.cos(a),600+190*math.sin(a))],fill=255,width=14); D.ellipse([600+190*math.cos(a)-20,600+190*math.sin(a)-20,600+190*math.cos(a)+20,600+190*math.sin(a)+20],fill=255)
    rg=lambda a,c:Image.merge('RGBA',[a,a,a,a])
    for c,o in(((-.0152,-.0128,-.0005),RS),((-.0152,-.0128,.0105),RS),((-.0150,-.0118,-.0110),RS),((-.0152,.0128,.0020),LS),((-.0150,.0124,-.0095),LS),((-.0151,.0120,.0122),LS),((-.0270*10+.0045,-.0128,.004),RS),((-.0270*10+.0045,.0128,.004),LS),((-.2755,0,.002),((-1,0,0),(0,0,1))),((-.2752,.004,-.008),((-1,0,0),(0,0,1)))):
        s=samp(t,rg(im,0),(c[0],c[1],c[2]+(gen.cz(c[0]*1e3)/1e3)),*o,.0098,m=sk,depth=.007,cosmin=.3); t.H+=s*3.4e-4; t.lay(s,(GOLD if c[2]>-.006 else (.62,.60,.56)),.24,1,name='gold_inlay'); s2=samp(t,rg(im2,0),(c[0],c[1],c[2]+(gen.cz(c[0]*1e3)/1e3)),*o,.0098,m=sk,depth=.007,cosmin=.3); t.lay(s2*s*.8,(.25,.12,.04),.5,add_h=-2e-4)
    mk=Pt('menuki'); g=fb(np.stack([X,Z-cz,Y*0],1),(500,260,1),3,33); t.H+=mk*(g-.5)*1.1e-3; sc=np.abs(np.sin((X+np.abs(Z-cz)*.8)/.0011*3.14)); t.H+=mk*(sc-1)*2.2e-4; t.lay(mk*np.maximum(ss(.5,.3,g),ss(.35,.05,sc))*.7,(.13,.060,.020),.5); t.H-=Pt('seppa')*(np.abs(t.N[:,0])<.5)*ss(.35,.05,np.abs(np.sin(ang*70)))*2e-4
    # ---- ray skin ----
    sm=M('rayskin'); c,ci=t.cells(330,41); c2,_=t.cells(520,42); b1=np.sqrt(np.clip(1-(c/.62)**2,0,1)); t.lay(sm,np.array([.66,.60,.46],f32)*(.55+.55*b1+(sn(8,4,43)-.5)*.35)[:,None],.52-.24*b1,0); t.H+=sm*b1*4.2e-4; t.lay(sm*ss(.45,.62,c)*.75,(.17,.120,.070),.8,name='ray_grime')
    big=((X+.262)/.0042); r_=np.hypot((big%1-.5)*.0042,(Z-cz))/.0021; b2=sm*np.sqrt(np.clip(1-r_**2,0,1)); t.lay(sm*(b2>0),(.70,.65,.52),.28); t.H+=b2*7e-4
    # ---- silk wrap : braided chevrons along each ribbon ----
    si=M('silk'); th=np.arctan2(Z-cz,Y); 
    for n,sg in(('a',1),('b',-1)):
        m=Pt('ito_%s\\d'%n); q=(th*sg)/(2*np.pi); c_=(X*1e3-(gen.x0+3.6))/gen.P_-q; c_=c_-np.round(c_); fa=np.abs(np.cos(th)); k=c_*gen.P_/(gen.P_*(.60-.25*fa**3))*2; L=(q%1)*.092
        z1=np.sin((L+np.abs(k)*.0022)/.00105*2*np.pi); z2=np.sin(k*np.pi*6.5); t.lay(m,np.array([.0085,.0115,.024],f32)*(.62+.42*z1*(.6+.4*z2)+.9*sn(10,4,44))[:,None],.66,0); t.H+=m*(z1*8e-5+z2*9e-5+(sn(1500,2,45)-.5)*5e-5); t.lay(m*ss(.86,.97,np.abs(k))*.5,(.006,.008,.016),.8); t.lay(m*ss(.45,.85,t.edge+fa**6*.35+sn(24,4,46)*.4-.2)*.45,(.028,.033,.052),.55,name='silk_wear')
    kn=Pt('ito_knot'); kS,kA=polycoord(t,kn>0,[np.asarray(v)/1e3 for v in gen.KPATH.values()]); kc=np.abs(np.cos(kA)); kz=np.sin((kS+kc*.0018)/.00105*2*np.pi); kq=np.sin(kc*np.pi*6.5); t.lay(kn,np.array([.0085,.0115,.024],f32)*(.62+.42*kz*(.6+.4*kq)+.9*sn(10,4,44))[:,None],.66,0); t.H+=kn*(kz*8e-5+kq*5e-5+(sn(1500,2,45)-.5)*5e-5); t.lay(kn*ss(.45,.85,t.edge+sn(24,4,46)*.4-.1)*.45,(.028,.033,.052),.55,name='silk_wear'); t.base(M('bamboo'),(.34,.21,.085),.4,var=.2); fz=ss(.70,.80,sn(700,2,47))*si; t.lay(fz*.30,(.045,.05,.07),.9,name='fuzz')
    sweat=si*np.exp(-((X+.085)/.05)**2)*ss(.4,.7,sn(12,4,48)); t.lay(sweat*.40,(.012,.013,.018),.42,name='hand_grime')
else:
    # ---- lacquer : deep black with sprinkled gold near the mouth and tip ----
    la=M('lacquer'); v=sn(5,4,51); red=ss(.40,.74,X+(sn(7,3,52)-.5)*.12); t.lay(la,np.array([.0075,.0065,.0070],f32)*(1-red[:,None])+np.array([.060,.0055,.0050],f32)*red[:,None],.085+(v-.5)*.05,0); t.H+=la*(sn(60,3,53)-.5)*1.4e-5
    c,ci=t.cells(1050,54); dens=np.maximum(ss(.12,.02,X),ss(.60,.74,X))*.55+.05+.30*ss(.5,.75,sn(9,4,55)); fk=ss(.42,.30,c)*(ci<dens); t.lay(la*fk*.85,np.array([.80,.50,.17],f32)*(.6+.7*sn(1800,1,56))[:,None],.30,1,name='gold_dust')
    # maki-e : cherry branch along both faces, petals blowing toward the tip
    k=20 if t.S>2000 else 9; WW,HH=560,36
    def art(seed):
        r=np.random.default_rng(seed); br=Image.new('L',(WW*k,HH*k),0); bf=br.copy(); bo=br.copy(); Db,Df,Do=map(ImageDraw.Draw,(br,bf,bo)); bl_=[]
        def grow(x,y,a,w,n,dep):
            for i in range(n):
                nx_=x+math.cos(a)*3; ny_=y+math.sin(a)*3; Db.line([(x*k,y*k),(nx_*k,ny_*k)],fill=255,width=max(1,int(w*k))); Db.ellipse([(nx_-w/2)*k,(ny_-w/2)*k,(nx_+w/2)*k,(ny_+w/2)*k],fill=255); x,y=nx_,ny_; a+=r.normal(0,.20)-.035*(a)-(y-HH/2)*.006; w*=.985
                if dep<2 and r.random()<(.24 if dep==0 else .16): grow(x,y,a+r.choice([-1,1])*r.uniform(.5,1.0),w*.55,int(r.integers(4,11)),dep+1)
                
                if r.random()<.40+.12*dep:
                    c=(x+r.normal(0,2.4),y+r.normal(0,3.2),r.uniform(2.6,5.4))
                    if all(math.hypot(c[0]-b[0],c[1]-b[1])>.80*(c[2]+b[2]) for b in bl_): bl_.append(c)
        grow(2,22,-.10,2.5,100,0)
        for x,y,R in bl_:
            if r.random()<.72: 
                ph=r.random()*6; petals(Df,x,y,R,ph,k,int(r.integers(150,255)),0,.22); petals(Do,x,y,R,ph,k,0,255,.20)
                for i in range(10): a=i*math.pi/5+ph; Do.line([(x*k,y*k),((x+R*.42*math.cos(a))*k,(y+R*.42*math.sin(a))*k)],fill=220,width=max(1,int(.12*k))); q=(x+R*.42*math.cos(a),y+R*.42*math.sin(a)); Do.ellipse([(q[0]-.2)*k,(q[1]-.2)*k,(q[0]+.2)*k,(q[1]+.2)*k],fill=255)
            else: Df.ellipse([(x-1)*k,(y-1.3)*k,(x+1)*k,(y+1.3)*k],fill=230)
        for i in range(70):
            x=WW*(1-r.random()**1.5*.75); y=r.uniform(3,HH-3); a=r.random()*6; R=r.uniform(.9,1.7); Df.polygon([((x+R*math.cos(a+j)*(.55 if j in(1.57,4.71) else 1))*k,(y+R*math.sin(a+j)*(.55 if j in(1.57,4.71) else 1))*k) for j in(0,.8,1.57,2.4,3.14,3.9,4.71,5.5)],fill=int(r.integers(150,255)))
        return br,bf,bo
    for s_,sd in((-1,5),(1,9)):
        br,bf,bo=art(sd); ok=la&(Y*s_>0)&(np.abs(t.N[:,1])>.12); u=(xm-150)/WW; vv=.5-(Z*1e3-cz*1e3-gen.DZ)/HH; B=uvimg(br,u,vv,ok); F=uvimg(bf,u,vv,ok); O=uvimg(bo,u,vv,ok); w=ss(.27,.40,sn(75,4,57)+.10)
        t.lay(B*w,np.array([.80,.49,.16],f32)*(.65+.6*sn(160,3,58))[:,None],.30,1,name='makie_gold'); t.H+=B*w*1.8e-4*(.6+.8*sn(300,3,59)); m=(F>.2)*np.clip(F*1.6,0,1); t.lay(m*w,np.array([.86,.62,.34],f32)*(.40+.75*F)[:,None],.32,1,name='makie_blossom'); t.H+=m*w*1.5e-4; t.lay(O*w*.85,(.30,.13,.045),.42,1,name='makie_lines'); t.H-=O*w*8e-5
    # lacquer wear : fine rubbing swirls, ring marks, chips down to red under-coat and wood
    scratch(t,la,.30,(.060,.055,.055),900,1,6,.80,None,.30,7e-6); e=t.edge*(.4+.8*sn(36,4,61))+(sn(120,3,62)-.5)*.4+(sn(5,3,63)-.5)*.6; near_=np.maximum(ss(.024,.013,X),ss(.705,.718,X)); f=e+near_*.42+.10*t.dn; a=ss(.62,.65,f)*la; b=ss(.74,.77,f)*la; t.lay(a,(.17,.018,.010),.42,0,add_h=-5e-5,name='undercoat'); t.lay(b,(.22,.13,.065),.7,0,add_h=-9e-5,name='wood_chips')
    r_=np.abs(sn(16,3,64)-.5); cr=la*ss(.010,.003,r_)*ss(.55,.68,sn(5,3,65)); t.lay(cr*.6,(.030,.012,.008),.5,add_h=-4e-5,name='craquelure'); rub=la*ss(.55,.8,sn(9,4,66)); t.R+=rub*.12
    # horn mouth and knob
    ho=M('horn'); st=fb(t.P*t.kz,(12,160,160),3,67); t.lay(ho,ramp(st,[(.2,(.008,.007,.006)),(.5,(.022,.016,.011)),(.75,(.11,.066,.030)),(1,(.22,.14,.07))]),.20+(st-.5)*.1,0); t.base(M('void'),(.004,.004,.004),.9)
    ang=np.arctan2(Z-cz-gen.DZ/1e3,Y); u=ang*.0165; kj=Pt('kojiri$|semegane$'); nanako((kj&(np.abs(t.N[:,0])<.6)).astype(f32),u,X)
    im=Image.new('L',(1200,1200),0); petals(ImageDraw.Draw(im),10,10,8.6,.3,60,255,60,.35)
    for x_,s_,z_,w_ in((.7285,-1,0,.012),(.7285,1,0,.012),(.5105,-1,0,.0072),(.5105,1,0,.0072),(.5105,-1,.0095,.0066),(.5105,-1,-.0095,.0066)):
        s=samp(t,Image.merge('RGBA',[im]*4),(x_,s_*.0128,z_+(gen.cz(x_*1e3)+gen.DZ)/1e3),*(RS if s_<0 else LS),w_,m=sk,depth=.008,cosmin=.3); t.H+=s*3e-4; t.lay(s,GOLD,.24,1,name='gold_inlay')
    # sageo : silk braid with a fine gold thread
    sg=M('sageo'); pa=[np.asarray(v)/1e3 for v in gen.PATH.values()]; S_,A_=polycoord(t,sg,[p[::1] for p in pa]); co=Pt('sageo_coil'); S_=np.where(co,ang*.0185,S_); kv=np.where(co,((X*1e3-112)/7.317-(ang-np.pi)/(2*np.pi)),0); kv=kv-np.round(kv); ac=np.where(co,np.abs(kv)*2.1,np.abs(np.cos(A_))); L=(S_+ac*.0026)/.00165; z1=np.sin(L*2*np.pi); ts2=Pt('tassels')
    t.lay(sg,np.array([.215,.012,.012],f32)*(.62+.40*z1+.7*(sn(10,4,68)-.5))[:,None],.62,0); t.H+=sg*(1-ts2)*(z1*1.3e-4+(sn(1500,2,69)-.5)*5e-5); gt=sg*(1-ts2)*((np.floor(L)%4)==0)*ss(.2,.7,z1); t.lay(gt*.8,(.66,.42,.15),.36,.8,name='gold_thread'); t.lay(ts2*ss(.5,.8,sn(900,2,70,sq=(.05,1,1)))*.6,(.40,.05,.04),.7); t.lay(sg*ss(.45,.85,t.edge+sn(24,4,71)*.35-.1)*.35,(.36,.065,.055),.6,name='silk_wear')
    scratch(t,ho,.35,(.10,.08,.06),700,3,4,.81,None,.35)
print('base %.1f'%(time.time()-t0),flush=True)
fi=M('gold','shakudo','habaki'); scratch(t,fi,.35,None,700,4,5,.81,1,.26,1.2e-5); patina(t,M('gold','habaki'),.45,(.14,.068,.026)); t.lay(M('gold','habaki')*ss(.4,.8,t.edge+sn(40,3,79)*.3)*.6,(.95,.68,.30),.18,1,name='edge_polish'); t.lay(sk*ss(.5,.85,t.edge*(.6+.8*sn(40,3,80)))*.7,(.33,.21,.15),.28,1,name='edge_polish')
cl=1-M('blade').astype(f32)*.92-M('lacquer').astype(f32)*.55; t.smudges(cl,.10); t.grime(cl,.85,(.014,.010,.007),.66); t.dust(cl,.16,(.27,.235,.18))
t.save(out,'Katana_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
