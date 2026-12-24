import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=11); t.rescale(1.6)      # the power head is only 0.25 m, so wear is scaled to that rather than to the bar length
M=t.mat; X,Y,Z=t.P.T; ZC=.083; BRAND='GRIMVED'; W='#efece2'; K='#131417'; RD='#c2160f'; F='BarlowCondensed-Medium'
RED=hexc('#b5120c'); CHAR=(.030,.031,.034)
FY=((0,-1,0),(0,0,1)); BY=((0,1,0),(0,0,1))
sn=t.noise
class Art(Art):
    "Art with an optional maximum text width in millimetres"
    def text(s,x,y,t,size,fill='#fff',f='BarlowCondensed-Bold',anchor='mm',mw=0):
        if mw: size*=min(1,mw/(font(f,int(size*s.k*1.35)).getlength(t)/s.k))
        super().text(x,y,t,size,fill,f,anchor)
def tubecoord(pts):
    "arc length and angle around a polyline tube"
    pts=np.asarray(pts,f32); best=np.full(t.n,9,f32); S=np.zeros(t.n,f32); A=np.zeros(t.n,f32); L=0
    for a,b in zip(pts[:-1],pts[1:]):
        d=b-a; l=np.linalg.norm(d); d=d/l; q=t.P-a; u=np.clip(q@d,0,l); r=q-u[:,None]*d; h=np.linalg.norm(r,axis=1); c=h<best
        e=np.array([1,0,0],f32); e=e-d*(e@d); e/=np.linalg.norm(e); g=np.cross(d,e); best[c]=h[c]; S[c]=L+u[c]; A[c]=np.arctan2(r[c]@g,r[c]@e); L+=l
    return S,A
# 1. base materials ----------------------------------------------------------------
t.base(M('red_plastic'),RED,.40,var=.05,grain=5e-5,grain_f=1300,rvar=.07); t.lay(M('red_plastic')*ss(.4,1,t.up)*ss(.35,.7,sn(4,3,5))*.30,(.52,.07,.035),.55)
t.paint(M('red_paint'),RED*.95,.34,var=.05,peel=5e-5)
t.base(M('char_plastic'),CHAR,.55,var=.10,grain=8e-5,grain_f=1500,part_var=.12); t.lay(M('char_plastic')*ss(.5,1,t.up)*ss(.4,.75,sn(5,4,6))*.35,(.085,.083,.078),.66)
t.base(M('black_plastic'),(.017,.017,.018),.46,grain=5e-5,grain_f=1500,part_var=.15)
t.base(M('rubber'),(.016,.016,.016),.80,var=.2,grain=9e-5,grain_f=1100)
t.cast(M('magnesium'),(.42,.42,.41),.55,1.5e-4); t.cast(M('fin_alu'),(.30,.30,.29),.6)
t.base(M('zinc'),(.60,.58,.54),.33,1,var=.12,hue=(.62,.53,.34),part_var=.10); t.base(M('nut_steel'),(.50,.49,.47),.32,1,var=.15,grain=3e-5,hue=(.34,.31,.28))
t.base(M('alu'),(.70,.70,.70),.34,1,var=.05,grain=2e-5,grain_f=900); t.base(M('steel_dark','spring'),(.20,.20,.21),.40,1,var=.18,grain=4e-5,hue=(.18,.13,.10)); t.base(M('brass'),(.62,.42,.17),.34,1)
t.base(M('spike_steel'),(.33,.33,.34),.40,1,var=.15,grain=5e-5,hue=(.24,.22,.20)); t.paint(M('handle_paint'),(.020,.021,.023),.40,peel=6e-5)
t.base(M('blue_plastic'),hexc('#0d53a0'),.38,grain=3e-5,grain_f=1300); t.base(M('red_switch'),hexc('#d8280c'),.38); t.base(M('rope'),(.40,.36,.28),.9)
t.base(M('primer'),(.40,.27,.10),.16,var=.12); t.base(M('tank_clear'),(.50,.46,.36),.28,var=.06); t.lay(M('tank_clear')*ss(.0585,.0575,Z)*.85,(.20,.085,.022),.2)
t.base(M('soot_core'),(.004,.004,.004),.95)
rp=M('rope'); t.H+=rp*np.sin(Z*2*np.pi/.0024+np.arctan2(X+.138,Y-.07)*2)*1.2e-4
ex=M('muffler','screen'); t.base(ex,(.36,.34,.32),.44,1,var=.15,grain=6e-5); d=np.linalg.norm((t.P-np.array([.036,-.008,.078],f32))*[.6,1,1],axis=1)+(sn(18,3,6)-.5)*.03
if ex.any():
    for a,b,c in((.0,.024,(.22,.20,.19)),(.018,.034,(.14,.17,.30)),(.028,.044,(.28,.15,.27)),(.038,.07,(.30,.20,.11))): t.lay(ss(a-.01,a+.004,d)*(1-ss(b-.01,b+.01,d))*M('muffler')*.75,c,.36)
if setn=='cut':
    B=M('bar'); xx=X; hx=.0275+.006*(1-((xx-.13)/.255)**2); de=np.where(xx<.385,hx-np.abs(Z-ZC),.0275-np.hypot(xx-.385,Z-ZC)); side=np.abs(t.N[:,1])>.7
    br=t.noise(1500,2,60,sq=(.018,1,1)); br2=t.noise(420,3,61,sq=(.02,1,1))
    t.base(B,(.46,.45,.43),.33,1,var=.12,hue=(.36,.33,.29)); t.lay(B,t.C*(.72+.38*br+.18*br2)[:,None],t.R+(br-.5)*.24); t.H+=B*(br-.5)*4e-5; t.lay(B*side*ss(.35,.75,n0:=t.noise(14,5,59))*.35,(.30,.285,.26),.44)
    # painted panel, stopped short of the rails and ground away where the chain and the wood rub
    n=t.noise(30,5,62); nl=t.noise(150,4,63,sq=(.10,1,1)); nf=t.noise(120,3,64)
    f=(de-.0066)/.0066+(n-.5)*2.1+(nl-.5)*2.0+(nf-.5)*.55 - 1.1*ss(.30,.40,xx)*(.35+n) -.45*ss(.62,.74,t.noise(9,3,65))
    pm=ss(.02,.12,f)*B*side; edge_ring=ss(-.16,-.02,f)*(1-ss(.02,.10,f))*B*side
    t.lay(edge_ring*.55,(.20,.19,.18),.5); t.lay(pm,(.024,.025,.028),.40,0,add_h=4.5e-5,name='bar_paint'); t.H+=pm*(t.noise(900,2,66)-.5)*3e-5
    a=Art(190,46,14); a.rect(0,5,120,27,RD); a.poly([(120,5),(134,5),(122,32),(108,32)],RD); a.text(6,18.5,BRAND,23,W,anchor='lm')
    for i in range(5): a.poly([(138+i*9,5),(143.5+i*9,5),(131.5+i*9,32),(126+i*9,32)],W)
    a.text(0,39.5,'SPROCKET NOSE  16" / 40 cm   3/8"  1.5 mm   60 DL',7.2,W,F,'lm')
    for s_,o in((-1,FY),(1,BY)): t.decal(a.im,(.138,-.075+s_*.00235,ZC-.001),*o,.178,m=pm>.5,rough=.36,wear=.36,opacity=1,depth=.002,height=2e-5)
    a=Art(26,16,24); a.line([(3,8),(20,8)],W,1.6); a.poly([(17,3),(25,8),(17,13)],W); 
    for s_,o in((-1,FY),(1,BY)):
        im=a.im if s_<0 else a.im.transpose(Image.FLIP_LEFT_RIGHT); t.decal(im,(.0215,-.075+s_*.00235,ZC+.016),*o,.018,m=pm>.5,rough=.4,wear=.36,depth=.002)
    a=Art(60,30,20); a.text(30,8,'LOW KICKBACK',7,'#2a2622'); a.text(30,17,'GRB 40-3/8-60',7,'#2a2622','ShareTechMono'); a.text(30,25,'MADE FOR GV 62',5,'#2a2622',F)
    for s_,o in((-1,FY),(1,BY)): t.decal(a.im,(.375-.0,-.075+s_*.00235,ZC+.0),*o,.001,m=B,opacity=0.) if 0 else None
    # long abrasion lines and arcs from the kerf
    s1=ss(.70,.80,t.noise(700,1,70,sq=(.012,1,1)))*ss(.45,.62,t.noise(12,2,71)); t.lay(s1*pm*.85,(.30,.29,.28),.36,.85,add_h=-3e-5,name='scratches')
    c0=np.stack([np.hypot(X-.18,Z-.42),Y,np.arctan2(Z-.42,X-.18)*.02],1).astype(f32); arc=_fb=None
    from texkit import _fbm
    arc=ss(.70,.79,_fbm(c0,620,620,620,1,72,.5))*ss(.50,.64,t.noise(10,2,73)); t.lay(arc*pm*.7,(.26,.25,.24),.38,.8,add_h=-2.5e-5,name='scratches'); t.lay(arc*B*(1-pm)*.5,(.62,.61,.58),.25,1)
    # polished rails, heat bluing on the nose, burrs
    rail=B*side*(1-ss(.0012,.0045,de+(nl-.5)*.003)); t.lay(rail*.75,(.66,.65,.63),.20,1,name='edge_polish'); t.lay(B*side*ss(.375,.405,xx+(n-.5)*.02)*.45*ss(.35,.6,n),(.24,.20,.26),.30,1)
    # laminated sprocket nose outline
    r=np.hypot(X-.385,Z-ZC); t.H-=B*side*ss(.0010,.0004,np.abs(r-.0125))*6e-5
    ru=ss(.60,.72,t.noise(22,5,74)+t.crev*.15)*B*side*(1-pm)*(1-rail); t.rust(ru*.55,.07)
    # chain
    t.base(M('chain'),(.105,.112,.135),.32,1,var=.22,grain=3e-5,part_var=.30,hue=(.085,.070,.060)); t.base(M('chain_rivet'),(.34,.34,.34),.30,1,var=.2,part_var=.3); t.base(M('cutter'),(.40,.40,.41),.24,1,var=.12,part_var=.14,grain=2e-5)
    cu=M('cutter'); t.lay(cu*ss(.5,.62,t.noise(60,3,75))*.35,(.17,.15,.14),.42)
    t.base(M('bar_core'),(.10,.09,.08),.6,.6)
# 2. relief ------------------------------------------------------------------------
else:
    w=t.part('handle_wrap')
    if w.any():
        g=[(-.0535,.1142,.19),(-.056,.112,.215)]+[(-.056-.006*i/6,.072+.04*math.cos(i*math.pi/12),.23+.04*math.sin(i*math.pi/12)) for i in range(1,7)]+[(-.062-.007*i/12,.072-.117*i/12,.2704) for i in range(1,13)]+[(-.069-.006*i/6,-.058-.036*math.sin(i*math.pi/12),.234+.036*math.cos(i*math.pi/12)) for i in range(1,6)]
        S,A=tubecoord(g); u=S*2*np.pi/.0125; p=np.abs(np.sin(A*7+u))*np.abs(np.sin(A*7-u)); ends=ss(.004,.007,S)*(1-ss(S[w].max()-.007,S[w].max()-.004,S)); t.H+=w*ends*(ss(.05,.40,p)-1)*7e-4; t.lay(w*ends*(1-ss(.05,.35,p))*.6,(.008,.008,.008),.9)
    w=t.part('handle_grip'); t.H+=w*(np.sin((X+Z)*2*np.pi/.0032)*np.sin((X-Z)*2*np.pi/.0032)*(np.abs(t.N[:,1])>.55))*1.6e-4
    E=lambda art,c,o,wd,rx,h=3.5e-4,**k:t.decal(art.im,c,*o,wd,emboss=h,m=t.part(rx),**k)
    a=Art(46,14); a.text(23,7,'3/8"  1.5',11); E(a,(-.068,-.1092,.0385),FY,.032,'cover_text_pad')
    a=Art(60,60); a.circ(30,30,27,outline='#fff',lw=2); a.poly([(30,8),(44,40),(30,32),(16,40)],'#fff'); a.text(30,48,'GV',9); E(a,(SPX:=-.1389,-.1131,.0785),FY,.026,'cover_cap')
    a=Art(44,30); a.text(22,8,'62.1 cm',11); a.text(22,21,'2-STROKE',9); E(a,(-.070,-.005,.210),((0,0,1),(-1,0,0)),.026,'shroud_spine')
    # oil and fuel symbols moulded in the caps' neighbourhood
    a=Art(20,20); a.poly([(10,2),(15,11),(14,15),(10,17),(6,15),(5,11)],'#fff'); E(a,(-.0065,.0520,.100),BY,.013,'crankcase',depth=.004)
    a=Art(20,20); a.rect(4,4,8,14,'#fff',r=1); a.rect(5.5,5.5,5,4,(0,0,0,0)); a.line([(12,8),(16,8),(16,15)],'#fff',1.3); E(a,(-.2005,.0560,.0450),BY,.014,'fuel_tank',depth=.004)
    a=Art(64,10); a.text(32,5,'>PA6-GF30<  GV62-1104',6); E(a,(-.262,-.0560,.008),FY,.040,'handle_plate',2.5e-4)
# 3. printed graphics and stickers -------------------------------------------------
    D=lambda art,c,o,wd,rx,**k:t.decal(art.im,c,*o,wd,m=t.part(rx),**{**dict(rough=.32,metal=0,height=5e-5,wear=.33),**k})
    a=Art(56,15,24,K); a.rect(.6,.6,54.8,13.8,outline='#b9b7b0',lw=.4,r=1); a.rect(9.5,2.2,5.5,10.6,RD); a.poly([(12.2,3.4),(14.2,11),(12.2,9.4),(10.3,11)],W); a.text(33,7.7,BRAND,9.5,W,mw=33); D(a,(-.142,-.0680,.1860),FY,.056,'filter_badge$',wear=.24,rough=.3)
    a=Art(40,15,24,K); a.rect(.6,.6,38.8,13.8,outline='#b9b7b0',lw=.4,r=1); a.text(20,4.9,'GV 62',5.6,W); a.text(20,11,'62.1 cm³  3.4 kW',3.2,W,F,mw=28); D(a,(-.145,.0580,.1920),BY,.040,'filter_badge_l',wear=.24)
    a=Art(60,14,20); a.text(1,7,'GV 62',12.5,W,anchor='lm'); a.rect(37,2.2,21,9.6,W,r=1); a.text(47.5,7.2,'PRO',9,RD); D(a,(-.1385,-.0665,.1708),FY,.050,'filter_cover',wear=.34)
    a=Art(100,13,20); a.text(1,6.5,BRAND,11.5,W,anchor='lm'); [a.poly([(68+i*6,2),(71.4+i*6,2),(67.4+i*6,11),(64+i*6,11)],W) for i in range(5)]; D(a,(-.0545,-.108,.1052),FY,.080,'clutch_cover',wear=.37,depth=.002)
    a=Art(34,24,24,'#f1c012'); a.rect(.4,.4,33.2,23.2,outline=K,lw=.7,r=1); a.warn(8.2,13.5,7,bg='#f1c012'); a.text(24.3,5.5,'KICKBACK',4.4,K,mw=16.5); [a.text(24.3,11+i*4.2,s_,3,K,F,mw=16.5) for i,s_ in enumerate(('Keep nose clear.','Two hands on','the saw.'))]; D(a,(-.0935,-.108,.0605),FY,.034,'clutch_cover',height=1.1e-4,wear=.30,depth=.002)
    # pictogram strip on the tank
    a=Art(17,56,30,'#0f4f9e'); 
    for i in range(3):
        y=9.5+i*18.3; a.circ(8.5,y,7.6,'#f4f2ea'); a.circ(8.5,y,6.7,'#0f4f9e')
        if i==0: a.d.pieslice([4.4*30,(y-4.6)*30,12.6*30,(y+3.6)*30],180,360,fill='#f4f2ea'); a.rect(3.6,y-.7,9.8,1.2,'#f4f2ea'); a.rect(6.2,y+1.1,4.6,2.6,'#f4f2ea',r=1)
        if i==1: a.circ(8.5,y,3,'#f4f2ea'); a.rect(4,y-1.8,2.2,3.8,'#f4f2ea',r=.8); a.rect(10.8,y-1.8,2.2,3.8,'#f4f2ea',r=.8); a.d.arc([4.8*30,(y-4.6)*30,12.2*30,(y+3)*30],190,350,fill='#f4f2ea',width=22)
        if i==2: a.rect(5.6,y-3.8,5.8,5.8,'#f4f2ea',r=.6); a.line([(6.4,y+3.6),(10.6,y+3.6)],'#f4f2ea',.9); a.line([(7,y-2.3),(10,y-2.3)],'#0f4f9e',.5); a.line([(7,y-.8),(10,y-.8)],'#0f4f9e',.5)
    D(a,(-.2462,-.0596,.0475),FY,.0148,'tank_panel',height=1e-4,wear=.27)
    a=Art(48,14,24,'#f1c012'); a.rect(.4,.4,47.2,13.2,outline=K,lw=.6,r=.8); a.warn(8,8.2,6.6,bg='#f1c012',kind='hot'); a.text(31,5,'HOT SURFACE',5,K,mw=30); a.text(31,10.2,'Do not touch the exhaust',3.2,K,F,mw=30); D(a,(.0140,-.005,.1475),((1,0,.12),(0,0,1)),.046,'shroud$',height=1e-4,wear=.30,depth=.004)
    c,s=math.cos(math.radians(13)),math.sin(math.radians(13)); gp=lambda x,z:(-.012+x*c+z*s,.142-x*s+z*c)
    x,z=gp(-.0028,.1165); a=Art(110,18,18,'#f1c012'); a.rect(.4,.4,109.2,17.2,outline=K,lw=.7,r=1); a.warn(10,10.5,8.5,bg='#f1c012'); a.text(21,5,'WARNING',7,K,anchor='lm'); a.text(21,11,'Push guard forward to lock the chain. Wear helmet, visor',3.2,K,F,'lm',mw=60); a.text(21,14.7,'and ear protection. Read the manual before use.',3.2,K,F,'lm',mw=60); a.text(96,9,'STOP',8,RD,mw=22); D(a,(x,-.003,z),((-c,0,s),(s,0,c)),.108,'hand_guard',height=1e-4,wear=.29,depth=.003)
    x,z=gp(.0028,.1290); a=Art(80,9,18); a.text(40,4.5,'G R I M V E D',8.5,W); D(a,(x,-.003,z),((c,0,-s),(s,0,c)),.062,'hand_guard',wear=.35,depth=.003)
    a=Art(60,10,20); a.text(16,5,'START',7.5,W); a.poly([(31,4),(48,4),(48,1),(57,5),(48,9),(48,6),(31,6)],W); D(a,(-.108,.082,.0200),BY,.034,'starter_housing',wear=.36,depth=.003)
    a=Art(60,60,16); a.circ(30,30,29,K); a.circ(30,30,26.5,RD); a.poly([(30,7),(40,29),(30,23.5),(20,29)],W); a.text(30,36,BRAND,10.5,W); a.text(30,46,'EASY START',5,W,F); D(a,(-.1085,.0925,.086),BY,.043,'starter_hub',wear=.30)
    a=Art(26,20,30); a.text(5,5,'I',6,W); a.text(5,14,'O',6,RD); a.text(20.3,16.8,'STOP',3,W,mw=8); D(a,(-.2440,.0252,.1590),BY,.025,'kill_plate',wear=.22,depth=.003)
    a=Art(20,20,24); a.circ(10,10,8,outline=W,lw=1); a.line([(5,10),(15,10)],W,1.2); D(a,(-.2387,-.036,.152),((-1,0,0),(0,0,1)),.013,'choke_lever',wear=.3)
    a=Art(24,8,24); [a.text(4+i*7.9,4,c_,6.2,W) for i,c_ in enumerate('HLT')]; D(a,(-.2115,-.058,.0868),FY,.0225,'fuel_tank',wear=.25,depth=.003)
    a=Art(60,22,20,'#c9c8c2'); a.rect(.5,.5,59,21,outline=K,lw=.4,r=.8); a.text(3,4.5,'GRIMVED FOREST AB',4,K,anchor='lm',mw=54); [a.text(3,9.6+i*4.2,s_,3,K,'ShareTechMono','lm',mw=54) for i,s_ in enumerate(('TYPE GV62  S/N 62-0417739','n max 13500/min  LwA 116 dB','5.9 kg  FUEL 50:1'))]; D(a,(-.227,.056,.0195),BY,.044,'fuel_tank',rough=.4,height=1e-4,wear=.28,depth=.003)
print('base+decals %.1f'%(time.time()-t0),flush=True)
# 4. wear ----------------------------------------------------------------------------
pl=M('red_plastic','char_plastic','black_plastic','blue_plastic','red_switch'); nk=sn(45,4,20); n6=sn(160,3,19)
if setn=='saw':
    hand=np.clip(t.near((-.36,0,.17),.09)+t.near((-.065,.02,.27),.12)+t.near((-.138,.07,.176),.05)+t.near((-.245,.026,.159),.03),0,1)
    front=ss(-.05,.02,X)
    t.chips(M('red_paint'),.62,primer=(.26,.27,.25),metal_c=(.50,.50,.49),rust=.0,flat=.20,bias=front*.09)
    t.chips(M('handle_paint'),.56,primer=(.16,.16,.16),metal_c=(.56,.56,.55),rust=.0,flat=.18,bias=t.near((-.04,.115,.05),.06)*.12)
    # plastic: stress whitening, nicked edges, scuffs that lighten the grain
    e=t.edge*(.45+.9*nk)+(n6-.5)*.35; t.lay(pl*ss(.42,.75,e)*.55,t.C*1.55+.035,.40,name='edge_polish'); ch=pl*ss(.86,.93,e+hand*.04); t.lay(ch*.85,t.C*1.9+.09,.72,add_h=-1.6e-4,name='plastic_nicks')
    sc=np.maximum(t.scratches(340,1,6,.80),.8*t.scratches(620,2,5,.82,mask_f=14)); t.lay(sc*pl*.62,t.C*1.7+.055,.62,add_h=-3.5e-5,name='scratches'); t.lay(sc*M('red_paint','handle_paint')*.6,t.C*1.4+.06,.5,add_h=-3e-5,name='scratches')
    scf=ss(.62,.76,sn(22,4,17)+(sn(170,3,18,sq=(.25,1,1))-.5)*.5)*pl; t.lay(scf*.32,t.C*1.35+.04,.70,name='scuffs')
    t.lay(M('rubber')*t.edge*.4,(.05,.048,.045),.6); t.lay(M('rubber','char_plastic')*hand*.6,rough=.36,name='hand_polish')
    sp=M('spike_steel'); t.lay(sp*ss(.008,.024,X)*(.4+.6*nk),(.56,.55,.53),.26,1,name='edge_polish'); t.rust(ss(.55,.72,sn(26,5,16)+t.crev*.2)*sp*(1-ss(.012,.022,X))*.7,.07)
    mu=M('muffler'); t.lay(mu*ss(.35,.7,sn(12,5,29))*.55,(.13,.11,.10),.62,.6); t.rust(ss(.40,.58,sn(24,5,25)+t.crev*.25+t.edge*.12)*mu*.85,.08); t.rust(ss(.6,.75,sn(30,4,26))*M('screen','spring','steel_dark')*.6,.07)
    r=ss(.60,.74,sn(30,5,22)+t.crev*.18+(t.rnd-.5)*.2); t.rust(r*M('zinc','nut_steel')*.7,.07)
    t.lay(M('magnesium')*ss(.60,.74,sn(34,5,24)+t.crev*.1)*.45,(.60,.60,.57),.8,.3,add_h=3e-5,name='oxide')
    # wrench marks on the bar nuts
    t.lay(M('nut_steel')*ss(.5,.7,t.edge+nk*.4)*.8,(.70,.69,.67),.22,1)
mt=M('magnesium','zinc','nut_steel','spike_steel','alu','brass','steel_dark','chain','chain_rivet','cutter'); t.lay(mt*t.edge*(.25+.75*nk),t.C*1.5+.06,.24,1,name='edge_polish'); t.lay(mt*t.scratches(420,5,5,.79)*.5,t.C*1.4+.04,.30,add_h=-2e-5)
print('wear %.1f'%(time.time()-t0),flush=True)
# 5. dirt ----------------------------------------------------------------------------
t.smudges(1,.13); t.grime(1,.85,(.022,.017,.012))
near_bar=np.exp(-((np.clip(-.150-X,0,1)+np.clip(X-.05,0,1))/.05)**2)*np.exp(-(np.clip(np.abs(Y+.082)-.030,0,1)/.022)**2)*np.exp(-(np.clip(Z-.135,0,1)/.022)**2)
if setn=='saw':
    # soot: exhaust plume on the muffler face, hood, lip and front of the shroud
    so=np.exp(-(np.linalg.norm((t.P-np.array([.045,-.008,.082],f32))*np.array([.8,.9,.62],f32),axis=1)/.044)**2)*(.75+.75*sn(35,4,27)); so=np.maximum(so,t.part('muffler_(hood|frame|screen)')*(.62+.4*sn(40,3,28))); t.lay(np.clip(so,0,.97)*(X>-.02),(.0065,.006,.0055),.93,0,name='soot')
    t.oil([((-.0185,.064,.052),.022,.05),((-.227,.058,.036),.018,.035),((-.040,-.111,.066),.030,.045),((-.139,-.109,.040),.030,.02),((-.02,-.09,.03),.040,.03),((.0,.0,.02),.05,.03)],1,.80)
    t.runs(M('red_paint','red_plastic','char_plastic'),(.035,.022,.012),.42,90,.05,.42,seed=4,name='oil_runs')
else:
    # chain oil: dark wet film on the lower bar edge, fling lines, and in every link gap
    bo=ss(.47,.68,t.noise(16,4,30,sq=(.45,1,1))+ss(.02,-.03,Z-ZC)*.16+(1-ss(.0,.010,de))*.16+(1-ss(.0,.09,X))*.20); t.lay(M('bar')*bo*.62,(.020,.014,.008),.19,name='oil'); t.M*=1-.45*M('bar')*bo
    ch=M('chain','chain_rivet','cutter'); t.lay(ch*ss(.38,.62,t.noise(70,3,31)+t.crev*.30)*.55,(.022,.016,.011),.17,name='oil')
# sawdust: packed cakes in the crevices, darker where oil soaked it, loose flakes on top
c1,i1=t.cells(620,3); c2,i2=t.cells(1150,7); fl=np.maximum(ss(.42,.26,c1)*(i1>.45),ss(.42,.26,c2)*(i2>.40))
big=sn(20,4,33); pk=np.clip(t.crev*1.25+t.occ*.62-.18,0,1)*(.45+1.0*big)
reg=near_bar if setn=='saw' else ss(.09,.0,X)*1.0+.38
ex_=1-.95*M('muffler','screen','soot_core','primer','tank_clear')
soft=pk*(.36+1.25*reg)+(sn(300,3,34)-.5)*.22; cake=ss(.44,.60,soft)*ex_
wood=(.47,.29,.115); dark=(.105,.055,.020); tone=ss(.38,.66,sn(28,4,35)+reg*.10-.02)[:,None]; g=(.62+.62*sn(900,2,36)+.35*fl*i1)[:,None]
col=(np.array(wood,f32)*(1-tone)+np.array(dark,f32)*tone)*g
t.lay(np.clip(cake,0,.96),col,.93-.35*tone[:,0],0,name='sawdust'); t.H+=cake*(1.6e-4+(sn(700,2,37)-.5)*2.6e-4+fl*1.2e-4)
cl=ss(.50,.72,sn(17,5,38)); upf=ss(.25,.85,t.up)
c3,i3=t.cells(1700,9); fine=np.maximum(ss(.40,.24,c3)*(i3>.35),fl*(i1>.72))
where=upf*(.25+.9*cl)*(.35+.65*reg)+ss(.05,.45,t.crev+.5*t.occ)*(.20+.8*cl)*(.4+.6*reg)+(.20*cl*reg if setn=='saw' else .42*cl*ss(.16,.0,X)+.16*cl+.22*ss(.012,.002,de)*cl)
loose=fine*ss(.30,.55,where+(sn(120,3,39)-.5)*.35)*ex_*(1-cake)
t.lay(loose*.88,np.array((.55,.35,.15),f32)*(.55+.8*i3)[:,None],.92,0,name='sawdust'); t.H+=loose*1.0e-4
# powder haze that fades out of the packed corners
hz=ss(.10,.60,t.crev*.8+t.occ*.75)*(.3+.9*big)*(.35+.65*reg)*ex_*(1-cake); t.lay(np.clip(hz,0,.62),(.26,.155,.062),.92,name='sawdust')
t.dust(ex_,.42 if setn=='saw' else .18,color=(.33,.235,.13),low=.02 if setn=='saw' else 0)
t.save(out,'Chainsaw_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
