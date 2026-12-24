import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=161 if setn=='head' else 167); t.rescale(1.6); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=24 if hi else 12; an=np.arctan2(Z,Y)
XC=gen.XC/1e3; CY=np.array([.04,.62,.95],f32); VI=np.array([.42,.10,.95],f32); G=(.13,.060,.022)
go=M('gold'); gilt(t,go,.40,(.80,.50,.17),(.70,.46,.20)); si=M('silver'); bright(t,si,(.58,.57,.55),.28)
# ---- wood : black bog oak, fibres run along every root and prong ----
wd=M('wood','vine'); names=[n for n in gen.PATHS]; S=np.zeros(t.n,f32); A=S.copy(); RR=S+.010
for n in names:
    m=Pt(n+'$')
    if not m.any(): continue
    P,R=gen.PATHS[n]; s_,a_=polycoord(t,m,[P/1e3]); S[m]=s_[m]+(P[0][0]/1e3 if n.startswith('root') else .37*names.index(n)); A[m]=a_[m]; L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]/1e3; RR[m]=np.interp(s_[m],L_,R/1e3)
bu=Pt('burls'); S[bu]=X[bu]; A[bu]=np.arctan2(Z[bu],Y[bu]); q=np.stack([S,np.cos(A)*RR,np.sin(A)*RR],1); wob=fb(q,(24,60,60),3,3)-.5; q2=q+np.stack([wob*0,wob*.010,-wob*.010],1)
g1=fb(q2,(16,420,420),4,4); g2=fb(q2,(38,1500,1500),3,5); g3=fb(q2,(9,130,130),3,6); gro=ss(.50,.36,g1); v=sn(5,4,7)
col=ramp(np.clip(g1*1.5-.28+(g2-.5)*.5+(v-.5)*.5,0,1),[(0,(.007,.005,.004)),(.35,(.030,.019,.012)),(.65,(.075,.048,.029)),(1,(.17,.115,.070))]); t.lay(wd,col,.62-.14*g2,0); t.H+=wd*((g1-.5)*1.25e-3+(g2-.5)*2.4e-4-gro*5.5e-4); t.lay(wd*gro*.7,(.005,.004,.003),.85,name='bark_grooves'); t.lay(wd*ss(.62,.80,g1+(g2-.5)*.4)*.55,(.20,.140,.088),.42,name='rubbed_fibres')
kn=np.abs(((g3*7)%1)-.5); t.lay(wd*ss(.10,.02,kn)*.35,(.018,.011,.007),.7,add_h=-1.5e-4,name='growth_rings')
vi=M('vine'); t.lay(vi*.75,np.array([.120,.070,.032],f32)*(.5+1.0*g2)[:,None],.55,name='vine_bark')
mo=ss(.60,.70,sn(17,5,8)+t.up*.10+t.crev*.18+(X<.2)*.03)*wd*(1-ss(.36,.42,X)*.7); mc,mi=t.cells(520,9); t.lay(mo*.92,np.array([.070,.095,.022],f32)*(.45+1.0*mi)[:,None],.95,name='moss'); t.H+=mo*(.55-mc)*8e-4+mo*3e-4; li=wd*ss(.70,.73,sn(38,4,10)+(mi-.5)*.10+(sn(300,2,36)-.5)*.16)*(1-mo); t.lay(li*.75,np.array([.30,.34,.26],f32)*(.6+.7*sn(260,2,11))[:,None],.9,add_h=2e-4,name='lichen')
# ---- arcane light : cracks that glow near the crystals ----
pw=np.exp(-((X-.455)/.075)**2)*.95
for c in gen.CL: pw=np.maximum(pw,np.exp(-(np.linalg.norm(t.P-np.asarray(c,f32)/1e3,axis=1)/.036)**2)*.9)
pw=pw*wd; cr=np.minimum(np.abs(fb(q2,(13,95,95),3,12)-.5),np.abs(fb(q2,(24,150,150),2,13)-.5)*1.5+.004); reach=ss(.34,.85,pw+(sn(30,4,14)-.5)*.55); ln=ss(.017,.005,cr)*ss(.25,.55,reach); hal=ss(.080,.0,cr)*reach; t.H-=ln*7e-4; t.lay(ln,(.02,.12,.17),.3,name='arcane_cracks'); t.Em+=ln[:,None]*CY*.95+(hal**2)[:,None]*CY*np.array([.10,.13,.17],f32); t.lay(hal*.35*wd,(.010,.022,.030),.5)
# ---- crystal : veils, flaws, growth lines, brighter core and rims ----
cy=M('crystal'); w=t.warp(16,.03,3,15); ve=w.noise(26,5,16); ve2=w.noise(70,4,17); fl=np.full(t.n,9,f32); rg=np.random.default_rng(3)
for i in range(6):
    nn=rg.normal(size=3)*np.array([.6,1,1]); nn/=np.linalg.norm(nn); e_=fb(t.P,(70,70,70),2,60+i)-.5; dq=np.abs(((t.P@nn.astype(f32)+e_*.006)/.034+rg.random())%1-.5)*.034; fl=np.minimum(fl,np.where(fb(t.P,(45,45,45),2,70+i)>.56,dq*22,9))
fl=fl.astype(f32); pl=np.abs(np.sin((X*1.0+Y*.55+Z*.8)*2*np.pi/.011+(ve-.5)*5)); base=ramp(np.clip((ve-.5)*2.6+.5,0,1),[(0,(.003,.028,.085)),(.5,(.008,.13,.26)),(1,(.09,.42,.58))]); t.lay(cy,base,.055+.10*ss(.55,.75,ve2),0); co=np.clip((ve-.42)*2.4,0,1)**1.4; E=.035+.42*co+.16*ss(.90,.99,pl)*ss(.4,.6,ve2)+.55*ss(.014,.003,fl)+.40*ss(.35,.8,t.edge)
mx=ss(.55,.75,sn(11,3,19))[:,None]*.65; ec=CY*(1-mx)+VI*mx; big=Pt('crystal$'); E=np.where(big,E*(.75+.5*np.exp(-((X-XC)/.055)**2)),E*.9); t.Em+=(cy*E)[:,None]*ec*.50; t.lay(cy*ss(.014,.004,fl)*.7,(.55,.85,.95),.18,name='crystal_flaws'); t.H+=cy*(ss(.88,.99,np.abs(np.sin(X*2*np.pi/.0032+(ve-.5)*3)))*3e-5*(np.abs(t.N[:,0])<.5)); nicks(t,cy.astype(f32),.35,120,20,2.5e-4)
def rot3(rx,ry,rz):
    a,b,c=map(math.radians,(rx,ry,rz)); Rx=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Ry=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]); Rz=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]); return (Rz@Ry@Rx).astype(f32)
def runeband(m,ang,h,R,wid,seq,rep,glow=1.,col_=CY,seed=0,gild=False):
    "glowing runes round a cylinder: ang radians, h metres from the middle"
    n=len(seq)*rep; L=2*math.pi*R*1e3; k=ppm*1.6; im=np.asarray(runes(L,wid*1e3,list(seq)*rep,k,.55 if wid<.009 else .75,wid*1e3*.62,L/n))[...,3].astype(f32)/255; u=((ang/(2*np.pi))%1)*(im.shape[1]-1); v=(wid/2-h)*1e3*k; i=np.flatnonzero(m&(v>0)&(v<im.shape[0]-1)); g=np.zeros(t.n,f32); g[i]=ndi.map_coordinates(im,[v[i],u[i]],order=1); t.H-=g*3e-4; t.lay(g,(.03,.16,.22),.3,0,name='runes'); fk=.55+.6*sn(22,3,21+seed); t.Em+=(g*fk*glow)[:,None]*col_; return g
print('base %.1f'%(time.time()-t0),flush=True)
if setn=='head':
    for i,(R,w_,th,ro) in enumerate(gen.RI):
        m=Pt(f'ring_{i}$'); L=(t.P-np.array([XC,0,0],f32))@rot3(*ro); Nl=t.N@rot3(*ro); a_=np.arctan2(L[:,1],L[:,0]); r=np.hypot(L[:,0],L[:,1])*1e3; h=L[:,2]; o=(Nl[:,0]*L[:,0]+Nl[:,1]*L[:,1])/np.maximum(r/1e3,1e-5); of=m&(np.abs(o)>.75); engrave(t,of*np.maximum(ss(.00040,.0002,np.abs(np.abs(h)-w_*.5e-3+.0016)),0),2.2e-4,G); runeband(of,a_,h,R/1e3,w_*.72e-3,'rkstahgi' if i==0 else 'dohtunma',5 if i==0 else 5,1.0,CY if i==0 else CY,i); sd=m&(np.abs(Nl[:,2])>.75); engrave(t,sd*ss(.16,.06,np.abs((a_*90/(2*np.pi))%1-.5)),1.5e-4,G)
    cu=Pt('cup$'); u=(X-.436)/.052; lf=np.abs(((an*9/(2*np.pi))%1)-.5)*2; d=lf-np.clip(1-np.clip((u-.45)/.5,0,1),0,1)**.6; engrave(t,cu*ss(.10,.03,np.abs(d))*(u>.40),2.6e-4,G); engrave(t,cu*(d<-.06)*(u>.40)*ss(.14,.05,np.abs(((u*9-lf*1.4)%1)-.5)),1.6e-4,G,.6); engrave(t,cu*(u<.36)*ss(.16,.06,np.abs((an*30/(2*np.pi))%1-.5)),1.6e-4,G); t.H+=Pt('cup_claws')*np.sin(X/.0028*2*np.pi)*1.2e-4
    ca=Pt('collar_a$'); q_=((an-math.pi/6)/(math.pi/3))%1; q_=np.minimum(q_,1-q_)*(math.pi/3)*.0258; nanako(t,ca*ss(.0062,.0068,np.hypot(q_,X-.344))*ss(.0072,.0068,np.abs(X-.344)),X,an*.0258,.0010,1.6e-4,G); engrave(t,ca*ss(.0004,.0002,np.abs(np.abs(X-.344)-.0072)),2.2e-4,G); engrave(t,Pt('collar_a[12]$')*ss(.18,.07,np.abs((an*44/(2*np.pi)+X/.003)%1-.5)),1.6e-4,G)
    # charms : turquoise, feathers, vial of violet light, fang, cork
    tq=M('turquoise'); c=np.abs(sn(120,3,22)-.5); t.lay(tq,np.array([.045,.30,.29],f32)*(.7+.6*sn(60,3,23))[:,None],.28,0); t.lay(tq*ss(.030,.010,c)*.9,(.05,.026,.012),.5,add_h=-6e-5,name='turquoise_matrix')
    bo=M('bone'); bone(t,bo,(.66,.55,.38),(0,0,1))
    fe=M('feather')
    for i,(c_,L_,w_,a) in enumerate((((284,-15,-88),92,11,-6),((281,-12,-86),74,9.6,13))):
        m=Pt(f'feather_{i}$'); R=rot3(0,a,0); l=(t.P*1e3-np.array(c_,f32))@R; x=l[:,0]; z=-l[:,2]; b=(z-np.abs(x)*1.5); sh=ss(1.5,.9,np.abs(x)); f1=np.abs((b/.85)%1-.5)*2; split=fb(np.stack([b,x*0,x*0],1),(.35,1,1),3,31+i); bn=ss(.45,.55,np.sin(z/(9.5)*2*np.pi*.5+np.abs(x)*.14)*.5+.5+(sn(90,3,24)-.5)*.35); tip=ss(L_*.74,L_*.80,z+(sn(90,3,25)-.5)*9); cc=np.array([.035,.040,.055],f32)*(1-bn)[:,None]+np.array([.23,.19,.14],f32)*bn[:,None]; cc=cc*(1-tip[:,None])+np.array([.62,.57,.48],f32)*tip[:,None]; t.lay(m,cc*(.55+.65*f1)[:,None],.62-.2*bn,0,name='feather_barbs'); t.H+=m*(f1-.5)*2.6e-4; t.lay(m*ss(.72,.80,split)*(np.abs(x)>1.2)*.8,(.006,.006,.007),.9,add_h=-4e-4,name='feather_splits'); t.lay(m*sh,(.60,.50,.34),.35,add_h=3e-4,name='feather_shaft')
    va=M('vial'); zz=Z*1e3; lv=ss(-99.2,-99.8,zz); t.lay(va,(.10,.13,.13),.05,0); sw=fb(np.stack([an*0+np.arctan2(Y+.016,X-.3205),Z*90+np.arctan2(Y+.016,X-.3205)*.6,X*0],1),(1.6,1.5,1),4,26); t.lay(va*lv,np.array([.10,.018,.20],f32)*(.4+1.6*sw)[:,None],.05,name='vial_liquid'); bb,bi=t.cells(330,27); t.Em+=(va*lv*(.10+.75*np.clip((sw-.42)*3.2,0,1)+.6*ss(.20,.12,bb)*(bi>.6)))[:,None]*VI*.85; t.lay(va*ss(.7,.2,np.abs(zz+99.5))*.8,(.60,.40,.85),.08,name='meniscus'); t.lay(va*(1-lv)*ss(.5,.8,sn(40,4,28))*.3,(.35,.38,.36),.3,name='glass_dust'); t.base(M('cork'),(.33,.19,.10),.85,var=.2,grain=2e-4,grain_f=500); cp=M('cork')*ss(.70,.76,sn(200,3,29)); t.lay(cp*.8,(.09,.045,.02),.9,add_h=-2e-4)
    LINES=[np.asarray(q)/1e3 for q in gen.CH]+[np.asarray(gen.hel(296,312,3,lambda x:(23.6,23.6),1.2,16))/1e3]; co_=M('cord'); S_,A_=polycoord(t,co_,LINES); rope(t,co_,S_,A_,(.22,.13,.065),.0034,2,2e-4)
else:
    # leather grip : overlapping spiral with stitched lip, crossed cord, hand polish
    le=M('leather'); ld=M('leather_dark'); leather(t,le,(.098,.030,.017),.50,.9); leather(t,ld,(.03,.012,.008),.7); LE=np.asarray(gen.LE)/1e3; pit=.254/15; ph=((X+.070)/pit-(an/(2*np.pi)))%1; h0=np.median(ph[le&(t.edge>.4)]) if le.any() else 0
    x0=LE[0,0]; ph=((X-x0)/pit-an/(2*np.pi)+.5)%1-.5; w_=ph*pit; 
    for s_ in(-1,1): stitches(t,le.astype(f32),an*.0225+w_*0,w_-s_*.0061,.0034,.0005,(.55,.42,.24))
    t.lay(le*ss(.0004,.0002,np.abs(np.abs(w_)-.0040))*.7,(.018,.006,.004),.7,add_h=-1.8e-4,name='tooling'); t.lay(le*ss(.45,.85,t.edge*(.5+.9*sn(40,4,31)))*.75,(.26,.125,.062),.55,name='scuffs'); ru=le*(np.abs(w_)<.0036); d=np.abs(((an*.0225)/.0095)%1-.5); dm=d*.0095+np.abs(w_)*1.0; t.lay(ru*ss(.0005,.0002,np.abs(dm-.0030))*.8,(.018,.006,.004),.7,add_h=-2.2e-4,name='tooling'); t.lay(ru*ss(.0014,.0010,dm)*.8,(.70,.44,.15),.35,.8,name='gold_leaf')
    hz=np.exp(-((X-.05)/.07)**2)*le; t.lay(hz*ss(.35,.65,sn(12,4,32))*.5,(.026,.010,.006),.27,name='hand_grime')
    co_=M('cord'); hc=[np.asarray(h)/1e3 for h in gen.CO]; S_,A_=polycoord(t,co_,hc+[np.array([(152,-20,-12),(147,-24.4,-24),(141,-27.4,-34),(140,-27.6,-38)])/1e3]); rope(t,co_,S_,A_,(.30,.20,.105),.0040,3,2.2e-4)
    cn=Pt('coin$'); r=np.hypot(X-.140,Z+.040); a_=np.arctan2(Z+.040,X-.140); f=cn&(np.abs(t.N[:,1])>.8); engrave(t,f*np.maximum(ss(.0003,.00015,np.abs(r-.0108)),ss(.0003,.00015,np.abs(r-.0050))),2.4e-4,G); runeband(f,-a_ if 0 else a_,r-.0079,.0079,.0046,'kragthol',1,.55)
    fo=Pt('foot$'); runeband(fo&(np.abs(X+.884)<.0085),an,X+.884,.0214,.0135,'stormgat',2,.95); engrave(t,fo*(X<-.904)*ss(.14,.05,np.abs((an*16/(2*np.pi)+X/.012)%1-.5)),2e-4,G); t.H+=Pt('foot_claws')*np.sin(X/.0030*2*np.pi)*1.2e-4
    for rx,xc,w_ in(('grip_top$',.188,.0052),('grip_low$',-.074,.0052),('collar_b$',-.590,.0062)):
        b=Pt(rx); h,ma=braid(an*.0245,X-xc,2*np.pi*.0245/10,w_*.62,.00125); f=b*ss(w_,w_-.0004,np.abs(X-xc)); t.H+=f*(h-1)*5e-4; t.lay(f*(1-ma)*.9,(.035,.018,.008),.6,name='patina')
    engrave(t,Pt('(grip_top1|grip_low1|collar_b[12]|foot_ring.*)$')*ss(.18,.07,np.abs((an*40/(2*np.pi))%1-.5)),1.6e-4,G)
    md=np.clip(1-(X+.985)/.20,0,1)*(1-cy); mu=ss(.86,.90,sn(26,5,33)+md*.26+t.crev*.30+(sn(200,2,37)-.5)*.14)*ss(0,.2,md); t.M*=1-mu; t.lay(mu*.95,np.array([.085,.060,.038],f32)*(.6+.8*sn(220,3,34))[:,None],.93,0,name='dried_mud'); t.H+=mu*(sn(260,3,35)-.3)*1.6e-4
mt=(go|si)*1.; scratch(t,mt,.38,None,560,2,6,.80,1,.26,1.2e-5); nicks(t,mt,.30,85,5,3e-4); t.lay(go*ss(.35,.9,t.crev+t.occ*.3+(sn(28,4,41)-.5)*.6)*.75,(.085,.045,.018),.5,.8,name='patina'); t.lay(go*ss(.60,.74,sn(24,4,42)+t.crev*.38)*.55,(.055,.17,.12),.8,.1,name='verdigris'); t.lay(si*ss(.4,.9,t.crev+(sn(24,4,43)-.5)*.7)*.7,(.055,.048,.044),.5,.8,name='tarnish'); t.lay(mt*ss(.5,.85,t.edge+(sn(40,3,44)-.5)*.4)*.6,(.94,.70,.36),.18,1,name='edge_polish')
# soft bounce of the crystal light on what faces it
to=np.array([XC,0,0],f32)-t.P; to[:,0]=np.clip(np.abs(to[:,0])-.07,0,None)*np.sign(to[:,0]); d=np.linalg.norm(to,axis=1); fc=np.clip(np.einsum('ij,ij->i',to,t.N)/np.maximum(d,1e-4),0,1); t.Em+=((1-cy)*fc*np.clip(.0022/(d*d+.0022),0,1)*t.ao*.10)[:,None]*CY*(t.C*1.5+.12)
soft=(cy|M('vial','feather')).astype(f32); cl=1-soft*.85; t.smudges(cl,.09); t.grime(cl*(1-ln),.85,(.017,.012,.008),.72); t.dust(cl*(1-ln),.22,(.27,.23,.17))
t.Em*=(1-.8*np.clip(t.layers.get('dried_mud',0),0,1))[:,None] if 'dried_mud' in t.layers else 1
t.save(out,'MagicStaff_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
