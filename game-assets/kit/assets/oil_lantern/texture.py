import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common'))
from homewear import *
from homewear import _fbm
t=start('OilLantern',419,{'body':2.0,'glass':3.2,'flame':4.0}); setn=t.setn; M=t.mat; Pt=t.part; prep(t); X,Y,Z=t.P.T; rg=np.random.default_rng(21); AN=np.arctan2(Y,X); RR=np.hypot(X,Y); NAME=t.pre+'_'+setn.capitalize()
if setn=='flame':
    h=np.clip((Z-.1085)/.037,0,1); core=Pt('flame_core'); n=t.noise(14,4,3,sq=(1,1,.35))
    c=np.stack([np.interp(h,[0,.10,.25,.6,1],v) for v in((.03,.40,.95,.90,.75),(.08,.18,.52,.32,.09),(.55,.22,.035,.012,.004))],1).astype(f32); c[core]=np.stack([np.interp(h[core],[0,.15,.5,1],v) for v in((1,1,1,1),(.32,.74,.78,.52),(.03,.13,.15,.05))],1)
    c=c*np.array((1.,.80,.22),f32); t.C[:]=c*.12; t.Em[:]=c*(.72+.30*(n[:,None]-.5)); t.R[:]=.9; t.layers['flame_zones']=h.astype(f32); a=np.interp(h,[0,.08,.3,.75,1],[.10,.32,.55,.50,.06]).astype(f32)*(.8+.4*n); a[core]=np.interp(h[core],[0,.2,.8,1],[.25,.85,.85,.35]); t.save(t.out,NAME,masks=t.MK); save_opacity(t,t.out,NAME,a); print('done'); sys.exit()
if setn=='glass':
    t.C[:]=np.array([.80,.86,.84],f32); t.R[:]=.05; al=np.full(t.n,.045,f32); n=t.noise(9,5,2); n2=t.noise(40,4,3); inner=(t.N[:,0]*X+t.N[:,1]*Y)<0
    def put(m,col,r,a,name): 
        global al
        m=np.clip(np.asarray(m,f32),0,1); t.lay(m,col,r,name=name); al=np.maximum(al*(1-m)+a*m,al*0+al*(1-m)+a*m)
    side=ss(-.2,.9,np.cos(AN-2.2))
    soot=ss(.150,.205,Z+(n-.5)*.045+.012*side)*ss(.18,.62,n2+.25); put(soot*inner,(.012,.010,.008),.85,.90,'soot'); put((ss(.128,.200,Z+(n-.5)*.05))*inner*.55*(.5+n2),(.055,.035,.018),.7,.55,'smoke_film')
    put(t.crev*0+(1-ss(.098,.112,Z+(n2-.5)*.012))*.7,(.16,.12,.08),.8,.75,'rim_grime'); dst=ss(.45,.80,n2*.5+n*.5+.25*t.up)*(~inner); put(dst*.40,(.38,.33,.26),.8,.42,'dust'); 
    run=ss(.62,.76,t.noise(60,3,5,sq=(1,1,.05)))*(~inner)*ss(.4,.6,n); put(run*.45,(.34,.30,.24),.7,.40,'rain_streaks')
    sm=np.zeros(t.n,f32)
    for a0,z0,w0 in((-1.9,.150,.012),(-1.25,.135,.010)):
        d=np.abs((Z-z0)-.02*np.sin((AN-a0)*3)); sm=np.maximum(sm,(1-ss(.5,1.,d/w0))*(1-ss(.18,.42,np.abs(AN-a0))))
    al*=1-.6*sm*(~inner); t.layers['wipe_marks']=sm.astype(f32); s=t.scratches(420,3,5,.86)*(~inner); put(s*.5,(.8,.8,.8),.5,.35,'scratches')
    a=img(170,60,ppm=20); a.text(85,16,'GALEHAVEN',12,'#ffffff',f2('Righteous')); a.d.arc([20*20,8*20,150*20,60*20],200,340,fill='#ffffff',width=14); a.text(85,31,'STORM GLASS',7.6,'#ffffff'); a.text(85,43,'No. 2',9,'#ffffff',f2('Righteous')); a.d.arc([30*20,0,140*20,54*20],20,160,fill='#ffffff',width=14)
    v0=t.H.copy(); wrap_im=Image.new('RGBA',(int(345*20),60*20),(0,0,0,0)); wrap_im.paste(a.im,(int((345-170)/2*20),0)); 
    C0=t.C.copy(); wrap(t,'globe',wrap_im,.118,.168,rot=0,nmax=.8,emboss=3.0e-4,color=False,name='glass_lettering'); lt=np.clip((t.H-v0)/3e-4,0,1)*(~inner); t.H[inner]=v0[inner]; al=np.maximum(al,lt*.30); t.R+=lt*.18; t.C+=(np.array([.86,.88,.84],f32)-t.C)*(lt*.8)[:,None]
    cr=np.abs(t.warp(20,.02,2,9).noise(16,2,10)-.5); ck=(1-ss(.0006,.0022,cr))*ss(.0,.010,.020-np.abs(Z-.182))*(np.abs(AN-.9)<.5); put(ck,(.85,.88,.86),.3,.65,'hairline_crack'); prints(t,'globe',[((.056*C_(a_),.056*S_(a_),z_),(C_(a_),S_(a_),0)) for a_,z_ in zip(rg.uniform(-3.0,-.2,9),rg.uniform(.120,.165,9))],4,1.,.0085)
    t.save(t.out,NAME,masks=t.MK); save_opacity(t,t.out,NAME,np.clip(al,.04,.96)); print('done'); sys.exit()
# ======================================================================= body: 1 base
RED=hexc('#8f1a14')
metals(t,tin=((.50,.50,.49),.40,.14,(.36,.34,.30)),solder=((.47,.47,.48),.36,.16,(.30,.30,.30)),brass=((.66,.45,.18),.28,.14,(.34,.21,.08)),steel=((.34,.33,.32),.42,.18,(.22,.18,.14)))
plastics(t,dict(soot=('#050505',.95,0),wick=('#d8ccb0',.95,1e-4),rubber=('#2a1712',.8,4e-5),string=('#b39a6a',.95,8e-5),tag=('#d9c59a',.88,0)))
pr=M('paint_red'); t.paint(pr,RED,.26,peel=3.5e-5,var=.10); t.lay(pr*ss(.45,.75,t.noise(3.5,4,20)+.10*t.up)*.40,RED*1.35+np.array([.02,.012,.006],f32),.42,name='paint_fade')
# hammered and spun metal, pressed tank rings
q,i_=t.cells(26,21); tn=M('tin'); t.R+=tn*(i_-.5)*.20; t.C*=(1+tn*(i_-.5)*.22)[:,None]; so=M('solder'); t.H+=so*(t.noise(130,3,22)-.5)*3.5e-4; sp=np.sin(np.where(np.abs(t.N[:,2])>.7,RR,Z)*2*np.pi/.0007); t.R+=M('brass')*sp*.04; t.H+=M('brass')*sp*5e-6
dents=t.noise(9,2,23); t.H-=Pt('tank_(body|dome)')*ss(.62,.80,dents)*5e-4
wd=M('wood')
if wd.any():
    from texkit import loadtex,_tri
    Q=np.stack([X*2,np.arctan2(Y,Z-.20)*.03,Z*0],1).astype(f32); A=_tri(Q,np.tile(np.array([0,0,1],f32),(t.n,1)),loadtex('dark_wood_diff'),.22,.3); t.lay(wd,A*np.array([1.1,.85,.65],f32),.36); g_=_fbm(np.ascontiguousarray(np.stack([X*30,Y*900,Z*900],1).astype(f32)),1.,1.,1.,2,24,.5); t.lay(wd*ss(.58,.70,g_)*.6,(.05,.025,.012),.5,add_h=-6e-5,name='wood_pores'); t.lay(wd*ss(.40,.75,t.noise(30,3,25))*.5,t.C*1.5+.03,.18,name='hand_polish')
wk=M('wick'); t.H+=wk*np.sin(X*2*np.pi/.0016)*np.sin(Z*2*np.pi/.0016)*2e-4; t.lay(wk*ss(.1035,.1070,Z+(t.noise(200,2,26)-.5)*.002),(.012,.009,.008),.95,name='char'); t.Em+=(wk*ss(.1082,.1096,Z))[:,None]*np.array([1.,.28,.04],f32); t.lay(wk*(1-ss(.096,.104,Z)),(.24,.17,.08),.35,name='oil_soaked')
st=M('string'); t.H+=st*(t.noise(500,2,27,sq=(1,1,.4))-.5)*3e-4
# ======================================================================= 2 art
p=pids(t,'tag_card')
if p:
    c=t.pc[p[0]]; n_=(math.sin(math.radians(-14)),-math.cos(math.radians(-14)),0); nn=t.N[t.pid==p[0]]; nf=nn[(nn@np.array(n_,f32))>.8].mean(0); a=img(26,48,ppm=40); a.rect(1.4,1.4,23.2,45.2,None,'#7a2418',.4,r=1); a.text(13,17,'BARN 3',4.1,'#7a2418',f2('Rye')); a.line([(4,21.5),(22,21.5)],'#7a2418',.3); [a.text(13,26+i*5.2,q,3.9,'#22315f',PEN) for i,q in enumerate(('filled Tues','trim wick!','- Osk'))]; a.text(13,43.4,'GALEHAVEN LAMP CO.',1.9,'#7a2418')
    D(t,'tag_card',a,tuple(c),.026,.048,n=tuple(nf),up=UP,depth=.006,rough=.85,name='tag_print'); tg=M('tag'); paperfibre(t,tg); t.lay(tg*ss(.55,.75,t.noise(26,4,28))*.5,(.24,.15,.07),.7,name='oil_stain'); t.lay(tg*t.edge*.6,(.30,.21,.11),.9,name='edge_polish')
# painted lining and rear maker's transfer on the tank
z0=Pt('tank_body')*(RR>.080); 
for z_ in(.0418,.0160): t.lay(z0*(1-ss(.00035,.0006,np.abs(Z-z_)))*ss(.28,.44,t.noise(40,4,29)),hexc('#d9b35a'),.30,add_h=1e-5,name='gold_lining')
em=Pt('emb_'); t.lay(em*(RR>.0852)*ss(.10,.24,t.noise(60,4,30)),hexc('#e2c06a'),.32,add_h=1e-5,name='gold_letters')
a=img(60,24,ppm=24); a.d.ellipse([24,24,59*24,23*24],fill='#e2c06a',outline='#141008',width=16); a.text(30,7.2,'GALEHAVEN LAMP CO.',4.3,'#141008'); a.text(30,13,'COLD BLAST',6,'#7a1a10',f2('Rye')); a.text(30,18.6,'BURNS 20 HOURS',3.2,'#141008'); D(t,'tank_body',a,(-.040,.0745,.0292),.044,n=(-.47,.88,0),depth=.02,cosmin=.5,rough=.32,height=3e-5,wear=.24,name='transfer')
# ======================================================================= 3 wear
n=t.noise(20,5,50); t.chips(pr&~em,.60,primer=(.30,.29,.27),metal_c=(.44,.43,.41),rust=.95,flat=.02,thick=2.0e-4,bias=.04); t.chips(em,.40,primer=(.30,.29,.27),metal_c=(.44,.43,.41),rust=.7,flat=-.1)
t.lay(t.scratches(330,2,6,.84)*pr*.45,RED*.5+.06,.5,add_h=-2.4e-5,name='scratches'); lowr=pr*(1-ss(.004,.017,Z+(n-.5)*.014)); t.rust(lowr*.85,.05); rusty(t,tn,.60,.85); rusty(t,M('steel'),.50,.8); bleed(t,'ear_rivet','tube_[lr]_',.035,.003,.8)
wear_metal(t,M('brass','tin','steel'),.45,.35,.83); br=M('brass'); t.lay(br*ss(.42,.78,t.noise(46,4,59)+t.crev*.45)*.70,(.19,.11,.045),.52,.6,name='tarnish'); t.lay(br*ss(.70,.80,t.noise(150,3,60)+t.crev*.22)*.75,(.09,.21,.16),.8,.05,add_h=4e-5,name='verdigris')
for s_ in(-1,1): t.runs(pr*Pt('tube_')*(np.sign(X)==s_),(.17,.062,.022),.45,70,.05,name='rust_runs',seed=s_+2)
# ======================================================================= 4 use: heat, soot, lamp oil
heat=np.exp(-((Z-.262)/.022)**2)*Pt('hood_'); hd=pr*ss(.245,.272,Z)*Pt('hood_cap'); t.lay(hd*ss(.32,.62,t.noise(26,4,61)+.15*(1-ss(.0,.045,RR)))*.75,(.035,.018,.014),.75,name='heat_burn'); hue=ss(.3,.7,n); t.lay(Pt('hood_skirt')*(.35+.4*n)*.7,np.stack([.20+.10*hue,.15+.02*hue,.12+.10*(1-hue)],1),.34,.85,name='heat_tint')
sk=Pt('hood_'); hole=sk*(np.abs(Z-.2405)<.016)*(RR>.033); t.lay(hole*ss(.35,.65,t.noise(70,4,62)+.5*t.crev)*.80,(.014,.012,.010),.92,name='soot'); t.lay(Pt('tube_._1')*np.exp(-((RR-.040)/.014)**2)*ss(.4,.7,n)*.6,(.018,.015,.012),.9,name='soot'); t.lay(Pt('(burn_cone|globe_plate|burn_gallery|wick_tube)')*ss(.35,.7,t.noise(60,4,63)+.15*t.up)*.72,(.030,.020,.013),.8,.2,name='soot')
fx,fy=.061*C_(math.radians(-38)),.061*S_(math.radians(-38)); d=np.hypot(X-fx,Y-fy); dm=Pt('tank_dome'); t.lay(dm*(1-ss(.017,.032,d+(n-.5)*.018))*.72,RED*.28,.09,name='oil'); drip(t,'tank_(body|bead)',0,.064,.016,.052,.045,tuple(RED*.22),.85,33,260,.10,'oil',None); 
prints(t,'(tank_|tube_)',[((.0848*C_(a_),.0848*S_(a_),z_),(C_(a_),S_(a_),0)) for a_,z_ in zip(rg.uniform(-3.1,0,12),rg.uniform(.02,.045,12))],5,.9,.009)
spots(t,Pt('tank_dome')*(t.up>.5),90,.90,(.30,.26,.20),.7,.6,3e-5,70,'candle_grit',.14); q,i2=t.cells(150,71); t.lay(Pt('globe_plate')*(1-ss(.10,.30,q))*(i2>.6),(.05,.04,.03),.9,add_h=4e-4,name='dead_midges')
# light from the flame on the parts around it
up=np.exp(-(np.hypot(RR,(Z-.122)*.8)/.050)**2); fd=np.stack([X,Y,Z-.122],1); fd/=np.linalg.norm(fd,axis=1)[:,None]+1e-6; fc=np.clip(-(t.N*fd).sum(1),0,1); g_=Pt('(globe_plate|burn_cone|wick_tube|hood_skirt|guard_)'); t.Em+=t.C*np.array([1.,.48,.14],f32)*(up*fc*.55*g_)[:,None]
finish(t,M('wick'),.62,.44,.012,gcol=(.030,.022,.015),dcol=(.35,.30,.23))
