import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from art import *
from propkit import _fbm
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=51); prep(t); t.rescale({'brass':2.3,'parts':2.6,'glass':2.5}[setn]); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; MK='--masks' in sys.argv; BK=(0,1,0)
def D(rx,im,p,w,h=None,n=FR,up=UP,**k): dec(t,rx,im,p,n,up,w,h,**k)
BR='Thornquist'
# ======================================================================= glass
if setn=='glass':
    f=t.N[:,1]*np.where(Y<0,-1,1)>.5; b=t.N[:,1]*np.where(Y<0,-1,1)<-.5; t.lay(np.ones(t.n,f32),(.50,.56,.50),.05); al=np.full(t.n,.04,f32); al[~(f|b)]=.6
    e=np.minimum(.168-np.abs(X),np.minimum(Z-.403,.467-Z)); n=t.noise(14,5,1); g=(1-ss(0,.012,e*(.5+n)))*f; t.lay(g,(.12,.09,.05),.7,name='grime'); al=np.maximum(al,g*.6); d=f*(ss(.4,.8,n)*.035+ss(.62,.72,t.noise(70,4,2))*.03); t.lay(ss(.02,.08,d),(.62,.58,.50),.5,name='dust_film'); al=np.maximum(al,d)
    # old wavy glass and gold leaf lettering
    t.H+=(t.noise(7,2,3)-.5)*1.6e-3; a=img(320,60,ppm=14); a.text(160,55,'AMOUNT  PURCHASED',6.2,'#d8a83a',f2('Limelight')); a.rect(3,3,314,54,None,'#d8a83a',.6,r=2); D('glass_front',a.im,(0,-.0705,.435),.332,.062,rough=.3,metal=.9,wear=.24,name='gold_leaf'); D('glass_back',a.im,(0,.1255,.435),.332,.062,n=BK,rough=.3,metal=.9,wear=.24,name='gold_leaf'); al=np.maximum(al,t.layers['gold_leaf'])
    s=t.scratches(330,4,4,.84); t.lay(s*f,(.8,.8,.76),.4,add_h=-1.5e-5,name='scratches'); al=np.maximum(al,s*f*.2); al[b]=.03; t.save(out,'CashRegister_Glass',masks=MK); save_opacity(t,out,'CashRegister_Glass',np.clip(al,0,1)); print('glass done'); sys.exit()
# ======================================================================= 1 base
metals(t,brass=((.84,.60,.24),.15,.07,(.62,.40,.14)),brass_cast=((.80,.55,.20),.20,.08,(.55,.34,.12)),screw_brass=((.70,.50,.22),.28,.12,None),nickel=((.72,.69,.62),.17,.06,(.62,.52,.36)),coin_gold=((.86,.62,.24),.26,.12,None),coin_silver=((.72,.71,.68),.28,.12,None),coin_copper=((.62,.29,.15),.32,.16,(.30,.13,.07)))
plastics(t,dict(black=('#0c0b0a',.8,0),key_face=('#ece4cc',.16,0),key_black=('#141210',.16,0),flag_white=('#e9e2cd',.32,1e-5),flag_red=('#a3161a',.28,1e-5),enamel_sign=('#0e2f52',.12,1e-5),paper=('#e4d8b8',.88,2e-5),string=('#b9a67c',.9,0),wheel_white=('#e6dfca',.35,1e-5),note_green=('#a9b78c',.85,2e-5),note_red=('#c89a86',.85,2e-5),note_blue=('#93a9bd',.85,2e-5)))
wo=M('oak','grip_wood')
if wo.any():
    A=t.tri('dark_wood_diff',.85); B=t.tri('dark_wood_disp',.85)[:,0]; g=t.noise(700,2,20,sq=(.03,1,1)); side=np.abs(t.N[:,0])>.7; g=np.where(side,t.noise(700,2,21,sq=(1,.03,1)),g); c=A*np.array([1.05,.92,.80],f32)*(.80+.4*g)[:,None]*(.85+.3*t.rnd)[:,None]; t.lay(wo,c,.24+.22*(1-B)); t.H+=wo*((B-.5)*1.2e-4-ss(.60,.72,g)*7e-5)
rw=M('oak_raw'); 
if rw.any(): A=t.tri('oak_veneer_01_diff',.8); t.lay(rw,A*np.array([.80,.70,.55],f32)*(.7+.6*t.noise(12,4,22))[:,None],.72); t.H+=rw*(t.noise(500,2,23,sq=(.04,1,1))-.5)*8e-5
mb=M('marble')
if mb.any():
    w=t.warp(5,.10,4,24); v1=1-np.abs(w.noise(4.2,4,25)*2-1); v2=1-np.abs(t.warp(9,.06,3,26).noise(9,4,27)*2-1); cl=t.noise(5,5,28); t.lay(mb,np.array([.72,.70,.66],f32)*(.86+.24*cl)[:,None],.10); t.lay(mb*ss(.90,.985,v1)*.85,(.16,.155,.16),.14,name='marble_veins'); t.lay(mb*ss(.93,.99,v2)*.45,(.36,.31,.25),.14,name='marble_veins'); t.lay(mb*ss(.55,.8,cl)*.22,(.45,.44,.44))
screws(t,'(end_screws|back_screws)',.0040,.00045,'slot',5e-4); screws(t,'(name_pins|pull_screws)',.0025,.0003,'slot',4e-4)
# ======================================================================= 2 cast relief: scrolls stand proud of a punched ground
if setn=='brass':
    h0=t.H.copy(); HT=9e-4; E=dict(emboss=HT,color=False)
    cd=candelabra(220,215); [D(f'end_{q}$',cd,(sg*.206,.058,.262),.215,.210,n=(sg,0,0),**E) for q,sg in(('l',-1),('r',1))]
    sm=candelabra(100,90,rows=((.72,.26),(.36,.18))); [D(f'end_{q}$',sm,(sg*.206,-.1185,.195),.088,.078,n=(sg,0,0),**E) for q,sg in(('l',-1),('r',1))]
    D('front_panel',rinceau(352,46,gap=184),(0,-.0804,.340),.352,.046,**E); hb=rinceau(330,13,pad=.06,ppm=20,rnd=.6)
    for ry,nn in((-.076,FR),(.139,BK)):
        for z in(.3962,.4738): D('hood_frame',hb,(0,ry,z),.350,.0135,n=nn,**E)
        for sg in(-1,1): D('hood_frame',rinceau(62,13,pad=.06,ppm=20,rnd=.6).rotate(90,expand=True),(sg*.1737,ry,.435),.0135,.062,n=nn,**E)
    for sg in(-1,1): D('hood_ends',candelabra(170,78,rows=((.74,.24),(.38,.17))),(sg*.189,.0265,.4365),.170,.074,n=(sg,0,0),**E)
    rf=rinceau(370,52); D('hood_roof',rf,(0,-.034,.492),.372,.052,n=(0,-.38,.92),up=(0,.92,.38),depth=.02,**E); D('hood_roof',rf,(0,.087,.492),.372,.052,n=(0,.38,.92),up=(0,-.92,.38),depth=.02,**E); eg=eggdart(376,9); D('body$',eg,(0,-.082,.385),.384,.0095,**E)
    # keyboard bed: fine scrolls between the key rows, developed along the curve
    s_=np.array([-.185,-.176,-.164,-.145,-.121,-.098,-.084,-.078]); z_=np.array([.168,.190,.213,.237,.259,.275,.287,.301]); L=np.r_[0,np.cumsum(np.hypot(np.diff(s_),np.diff(z_)))]; bd=Pt('body$')&(Y<-.0765)&(Z>.168)&(Z<.3015); arc=np.interp(Z,z_,L)
    im=rinceau(372,42); a=np.asarray(im.getchannel('A')).astype(f32)/255
    for lo,hi in((.0,.040),(.040,.082),(.082,.124),(.124,.166)): i=np.flatnonzero(bd&(arc>lo)&(arc<hi)); 
    n_=4; ph=(arc/L[-1]*n_)%1; i=np.flatnonzero(bd&(np.abs(X)<.186)); t.H[i]+=ndi.map_coordinates(a,[(1-ph[i])*a.shape[0]-.5,((X[i])/.372+.5)*a.shape[1]-.5],order=1,mode='nearest')*HT*.75
    D('back_door',candelabra(280,175,rows=((.80,.20),(.50,.16),(.26,.11))),(0,.1805,.265),.285,.176,n=BK,**E)
    for nn,y in((FR,.0205),(BK,.0325)): D('crown$',candelabra(290,80,rows=((.80,.18),(.5,.14)),rnd=.8),(0,y,.541),.290,.078,n=nn,**E); D('crown$',rinceau(296,22,gap=150,rnd=.7),(0,y,.5145),.296,.022,n=nn,**E)
    a=Orn(60,60); [a.leaf(30,30,j*math.pi/4,26,9,.0) for j in range(8)]; a.cut(30,30,5); a.dot(30,30,3.6); D('printer',a.out(1.),(-.150,.183,.405),.026,n=BK,**E)
    rel=np.clip((t.H-h0)/HT,0,1.2); ct=M('brass_cast'); orn_zone=np.zeros(t.n,f32)
    # punched ground behind the scrolls
    near_=np.zeros(t.n,bool); 
    for rx in('end_[lr]$','front_panel','hood_(frame|ends|roof)','back_door','crown$'): near_|=Pt(rx)
    near_|=bd; gd=near_*(1-ss(.02,.22,rel)); cel,_=t.cells(300,30); t.H-=gd*(1-ss(.15,.42,cel))*2.2e-4; t.lay(gd*.62,(.24,.125,.045),.52,.8,name='dark_ground'); t.lay(near_*ss(.55,1.,rel)*.85,(.90,.66,.28),.15,1,name='relief_polish')
    t.lay(near_*np.clip(ss(.02,.12,rel)*(1-ss(.12,.45,rel)),0,1)*.7,(.055,.030,.014),.6,.5,name='relief_shadow')
    # nickel name plate, oval enamel sign
    a=img(176,34,ppm=20); a.text(88,14.5,BR,20,'#2a1c0c',f2('Rye')); a.text(88,28,'REGISTER WORKS     No. 4417',5,'#2a1c0c',f2('PlayfairDisplaySC')); a.rect(2,2,172,30,None,'#2a1c0c',.5,r=13); D('name_plate',a.im,(0,-.0826,.340),.176,.034,rough=.5,metal=.4,height=-2.4e-4,wear=.06,name='engraving')
    for nn,y in((FR,.0180),(BK,.0350)):
        a=img(164,39,'#0e2f52',18); a.d.ellipse([3*18,2.2*18,161*18,36.8*18],outline='#d8b04a',width=12); outline(a,82,19.6,BR,17,'#f3e6bf',f2('Rye'),'#07182c',.5); a.poly([(20,19.5),(26,17),(32,19.5),(26,22)],'#d8b04a'); a.poly([(132,19.5),(138,17),(144,19.5),(138,22)],'#d8b04a'); D('crown_oval$',a.im,(0,y,.532),.164,.039,n=nn,rough=.12,height=3e-5,wear=.20,name='enamel_art')
    a=img(90,40,ppm=20); a.text(45,9,'THORNQUIST REGISTER WORKS',5.2,'#2a1c0c',f2('PlayfairDisplaySC')); a.text(45,18,'STYLE 32  EXTENDED BASE',4.6,'#2a1c0c'); a.text(45,26,'SERIAL 208 814',5.4,'#2a1c0c',MONO); a.text(45,34,'PATENTED IN 9 COUNTRIES',3.8,'#2a1c0c'); D('back_plate',a.im,(0,.1817,.265),.090,.040,n=BK,rough=.5,metal=.4,height=-2e-4,wear=.08,name='engraving')
else:
    sa,ca=math.sin(math.radians(38)),math.cos(math.radians(38)); NN,NU=(0,-sa,ca),(0,ca,sa); lab=['1','2','3','4','5','6','7','8','9','10','20','25','30','40','50','60','70','80','90','1.00','2.00']; blk=[('NO','SALE'),('CASH',''),('CHARGE',''),('PAID','OUT'),('REC\'D','ACCT'),('A',''),('B',''),('C',''),('H',''),('R',''),('TOTAL','')]
    for i,s in enumerate(lab):
        a=img(22,22,'#ece4cc',40); a.circ(11,11,9.7,None,'#1a1410',.35); a.text(11,10 if len(s)<3 else 11,s,{1:11,2:9.5,4:6}[len(s)],'#1a1410',f2('AbrilFatface')); 
        if len(s)<3: a.text(11,17,'CENTS',2.8,'#8a1a14')
        D(f'key_faces_{i}$',a.im,tuple(t.pc[pids(t,f'key_faces_{i}$')[0]]),.0216,n=NN,up=NU,rough=.14,depth=.006,cosmin=.5,wear=(.24 if s in('1','5','10','25','50') else 0),name='key_print')
    for i,(p,q) in enumerate(blk):
        c='#8a1014' if i==0 else '#141210'; a=img(22,22,c,40); a.circ(11,11,9.7,None,'#efe6cc',.35); sz=4.4 if len(p)>1 else 11; a.text(11,8.6 if q else 11,p,sz,'#efe6cc',BOLD if len(p)>1 else f2('AbrilFatface')); a.text(11,14,q,4.4,'#efe6cc'); D(f'key_black_{i}$',a.im,tuple(t.pc[pids(t,f'key_black_{i}$')[0]]),.0216,n=NN,up=NU,rough=.14,depth=.006,cosmin=.5,wear=.2 if i in(0,1) else 0,name='key_print')
    for i,(s,x) in enumerate(zip(('2','50','5','C'),(-.124,-.070,-.016,.038))):
        for nn in(FR,BK): a=img(48,40,'#e9e2cd',30); a.rect(1.2,1.2,45.6,37.6,None,'#1a1410',.6); a.text(24,21 if s!='C' else 20,{'2':'2','50':'50','5':'5','C':'c'}[s],27,'#141010',f2('AbrilFatface')); D(f'flags_{i}$',a.im,(x,float(t.pc[pids(t,f'flags_{i}$')[0]][1]),.440),.048,.040,n=nn,rough=.3,depth=.004,wear=.1)
    for nn in(FR,BK): a=img(74,32,'#a3161a',30); a.rect(1.2,1.2,71.6,29.6,None,'#efe6cc',.7); a.text(37,16.5,'NO SALE',12.5,'#efe6cc',f2('Rye')); D('flag_sale',a.im,(.113,-.017,.456),.074,.032,n=nn,rough=.26,depth=.004,wear=.14)
    for sg in(-1,1):       # counter wheels
        for i,c in enumerate('0417' if sg<0 else '2688'): a=img(8,12,'#e6dfca',40); a.text(4,6.2,c,9,'#161210',f2('AbrilFatface')); D('count_wheels',a.im,(sg*.132-.015+i*.010,-.0815,.340),.0080,.0125,rough=.35,depth=.006,cosmin=.5)
    a=img(56,18,ppm=30); a.text(28,9.2,'CHANGE',9,'#2a1c0c',f2('PlayfairDisplaySC')); a.rect(1,1,54,16,None,'#2a1c0c',.4,r=1.5); D('drawer_label',a.im,(-.130,-.3764,.068),.056,.018,rough=.5,metal=.4,height=-2e-4,name='engraving')
    a=Orn(80,34,20); [a.spiral(40+s*24,17,10,math.pi/2+(0 if s>0 else math.pi)*0,s,1.4,leaves=4) for s in(-1,1)]; D('pull_back',a.out(.6),(0,-.3769,.068),.080,.034,emboss=5e-4,color=False)
    # notes, receipt, tag
    def bill(v,c0,c1,nm):
        a=img(74,190,c0,14); a.rect(3,3,68,184,None,c1,.8); a.im.alpha_composite(rinceau(180,14,ppm=14,rnd=.5).rotate(90,expand=True).resize((14*14,180*14)).convert('RGBA').point(lambda q:q),(5*14,5*14)) if False else None
        r=np.random.default_rng(3)
        for k in range(26): q=k/26; a.line([(37+30*C_(u*2*math.pi)*(.35+.65*q)*(1+.10*C_(9*u*2*math.pi+q*6)),95+44*S_(u*2*math.pi)*(.35+.65*q)*(1+.10*C_(9*u*2*math.pi+q*6))) for u in np.linspace(0,1,90)],c1+'90',.22)
        a.circ(37,95,17,c0,c1,.7); a.text(37,95,v,22,c1,f2('AbrilFatface')); 
        for y in(14,176): a.text(14,y,v,9,c1,f2('AbrilFatface')); a.text(60,y,v,9,c1,f2('AbrilFatface')); a.text(37,y,nm,5,c1,f2('PlayfairDisplaySC'))
        a.text(37,34,'BANK OF ORRELAND',5.4,c1,f2('PlayfairDisplaySC')); a.text(37,150,'payable to the bearer',5,c1,HAND); a.text(20,163,'K 04417 B',4.4,'#8a1a14',MONO); return a.im
    for rx,x,q in(('notes_a',-.1455,('1','#a9b78c','#2c4a28','ONE CROWN')),('notes_b',-.0485,('5','#c89a86','#5e1f16','FIVE CROWNS')),('notes_c',.0485,('10','#93a9bd','#1d3557','TEN CROWNS'))): D(rx,bill(*q),(x,-.1635,.048),.074,.190,n=UP,up=(0,1,0),rough=.86,depth=.02,cosmin=.2,name='note_print')
    a=img(46,110,'#eee6cc',16); a.text(23,8,BR,6,'#2b2440',f2('Rye')); [a.text(5,18+i*8,q,4.6,'#3a2f6a',MONO,'lm') or a.text(41,18+i*8,p,4.6,'#3a2f6a',MONO,'rm') for i,(q,p) in enumerate((('SOAP','.15'),('TEA 1/4','.40'),('NAILS','.22'),('LAMP OIL','.65'),('ROPE 6 Y','.90'),('THREAD','.18'),('TOTAL','2.50')))]; a.line([(5,62),(41,62)],'#3a2f6a',.3); a.text(23,80,'THANK YOU',5,'#3a2f6a',MONO); 
    for nn in(UP,FR,BK): D('receipt$',a.im,(-.150,.130,.440),.046,.110,n=(0,-.75,.66) if nn==FR else (0,.75,-.66) if nn==BK else UP,up=(0,.6,.8),rough=.85,depth=.06,cosmin=.25)
    a=img(24,40,'#d9c79a',24); a.circ(12,4,1.6,'#3a2a14'); a.text(12,14,'TILL 2',7,'#1b2440',HAND); a.text(12,23,'do not',6,'#1b2440',HAND); a.text(12,30,'lend out!',6,'#1b2440',HAND); 
    for sg in(-1,1): D('key_tag',a.im,tuple(t.pc[pids(t,'key_tag')[0]]),.024,.040,n=(sg,0,0),rough=.85,depth=.01)
    a=img(44,30,'#e9dfc0',20); [a.line([(4,7+i*5),(40,7+i*5)],'#8b9ab8',.2) for i in range(5)]; a.text(22,9,'paid 12/4',7,'#1b2f7a',HAND); a.text(22,19,'0.85  Mrs Voss',6,'#1b2f7a',HAND); q=t.pc[pids(t,'spike_papers')[0]]; D('spike_papers',a.im,(-.196,-.196,.163),.044,.030,n=UP,up=(0,1,0),rough=.9,depth=.004,rot=-30)
    # coin faces: milled ring, bust or value, per coin orientation
    for rx,rr,g,v in(('coins_[ace]_',None,0,'1'),('coins_[bd]_',None,0,'5'),('coins_loose_',None,0,'10')):
        for p in pids(t,rx):
            s=t.order[t.starts[p]:t.starts[p+1]]
            if len(s)<4: continue
            nm=t.parts[p-1].split('.')[0]; R_={'a':.0095,'e':.0095,'b':.0125,'d':.0125}.get(nm.split('_')[1],.0110); nv=t.N[s]; k=np.argmax(np.abs(nv@nv[len(nv)//2])); upn=nv[nv[:,2]>.6]; n=upn.mean(0) if len(upn) else np.array([0,0,1.]); n=n/np.linalg.norm(n); u=np.cross((0,1.,0),n); u/=np.linalg.norm(u); w=np.cross(n,u); d=t.P[s]-t.pc[p]; x=d@u/R_; y=d@w/R_; r=np.hypot(x,y); fc=np.abs(nv@n)>.8; an=np.arctan2(y,x)
            hh=ss(.86,.92,r)*1.+.5*(np.hypot(((an/(2*np.pi)*28)%1-.5)*.18,r-.78)<.045); a_=p*1.7; xx=x*C_(a_)+y*S_(a_); yy=-x*S_(a_)+y*C_(a_); bust=((np.hypot((xx+.02)/.26,(yy-.16)/.30)<1)|(np.hypot(xx/.42,(yy+.46)/.26)<1)|(np.hypot((xx-.24)/.10,(yy-.12)/.07)<1))*.9; hh=np.maximum(hh,bust); t.H[s]+=fc*hh*2.6e-4; t.H[s]+=(~fc)*np.sin(an*60)*1e-4; g_=fc*(1-ss(.1,.6,hh))*.4; t.C[s]*=(1-g_)[:,None]
print('base+art %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 3 wear and patina
br=M('brass','brass_cast','screw_brass'); al_=M('brass','brass_cast','screw_brass','nickel','coin_.*','steel'); n=t.noise(14,5,40); n2=t.noise(60,4,41)
hold=np.clip(np.exp(-((X/.05)**2+((Z-.067)/.03)**2))*(Y<-.36)+np.exp(-(((np.abs(X)-.20)/.02)**2+((Z-.28)/.10)**2))*(Y<-.05)*.7,0,1)
t.lay(br*ss(.42,.70,n+t.crev*.30-t.edge*.25-hold*.2)*.50,(.34,.170,.052),.36,.9,name='brown_patina'); t.lay(br*ss(.60,.74,t.noise(30,5,42)+t.crev*.22)*.55,(.13,.062,.026),.55,.7,name='dark_tarnish'); t.lay(br*ss(.64,.76,t.noise(24,5,43)+t.crev*.34-t.edge*.2)*.60,np.array([.10,.27,.19],f32)*(.7+.6*n2)[:,None],.88,0,add_h=4e-5,name='verdigris')
nk=M('nickel'); w=ss(.655,.70,t.warp(40,.01,2,44).noise(26,4,45)+t.edge*.22-.03); t.lay(nk*w*.9,(.74,.50,.20),.28,1,add_h=-2.5e-5,name='nickel_worn_to_brass'); t.lay(nk*ss(.55,.75,n2+t.crev*.3)*.35,(.18,.14,.09),.45,.8,name='dark_tarnish')
wear_metal(t,al_,.45,.42,.82); t.R+=br*(t.noise(26,4,46)-.45)*.14
st=t.tri('brown',1) if False else None; r=ss(.58,.74,t.noise(30,5,47)+t.crev*.2+(t.rnd-.5)*.2); t.rust(r*M('steel')*.75,.05)
wd=M('oak','grip_wood')
if wd.any():
    f=t.edge*.62+(t.noise(40,4,48)-.5)*.8+hold*.12; t.lay(wd*ss(.38,.52,f)*.8,t.C*1.9+np.array([.05,.028,.012],f32),.55,name='varnish_wear'); t.lay(wd*ss(.52,.60,f)*.8,(.30,.18,.09),.78,add_h=-1.2e-4,name='bare_wood'); cz=t.warp(30,.02,2,49).cells(46,50)[0]; t.R+=wd*ss(.50,.72,cz)*.12; t.lay(wd*ss(.66,.72,cz)*ss(.45,.6,t.noise(8,3,51))*.45,t.C*.45,.4,add_h=-2e-5,name='varnish_crackle'); t.lay(t.scratches(300,1,5,.80)*wd*.6,t.C*1.7+.05,.6,add_h=-4e-5,name='scratches'); dn,di=t.cells(16,52); t.H-=wd*(1-ss(.05,.12,dn))*(di>.7)*4e-4; t.lay(wd*hold*.6,t.C*.45,.18,name='hand_grease')
if setn=='parts':
    q=np.hypot(X-.115,Y+.150); m=Pt('marble$')*(t.up>.6); t.lay(m*(1-ss(.001,.003,np.abs(q-.034)*(.6+.8*t.noise(40,3,53))))*ss(.35,.6,t.noise(20,3,54))*.0,(0,0,0)); t.lay(m*ss(.55,.72,t.noise(18,5,55)+t.crev*.2)*.35,(.50,.38,.22),.35,name='marble_stain'); ch=t.edge*.6+(t.noise(34,4,56)-.5)*1.0; t.lay(Pt('marble$')*ss(.50,.53,ch),(.80,.79,.77),.7,add_h=-6e-4,name='marble_chips')
    cr=1-np.abs(t.warp(10,.05,3,57).noise(5,2,58)*2-1); t.lay(Pt('marble$')*ss(.988,.996,cr)*(X>.02)*.9,(.14,.11,.08),.6,add_h=-1.5e-4,name='marble_crack')
    t.lay(M('key_face','flag_white','wheel_white')*ss(.35,.75,t.noise(30,4,59)+(t.rnd-.5)*.4)*.42,t.C*np.array([.90,.74,.46],f32),name='yellowing'); cz=1-np.abs(t.warp(60,.01,2,60).noise(50,2,61)*2-1); t.lay(M('key_face')*ss(.97,.992,cz)*(t.rnd>.55)*.7,(.25,.17,.09),.4,name='celluloid_cracks')
    t.lay(M('oak_raw')*ss(.45,.7,t.noise(16,4,62))*.45,(.10,.065,.035),.6,name='hand_grease'); t.lay(M('oak_raw')*(t.up>.7)*ss(.62,.72,t.noise(26,4,63))*.6,(.035,.030,.045),.5,name='ink_stains'); pp=M('paper','note_.*'); t.lay(pp*ss(.45,.7,t.noise(20,4,64))*.4,t.C*np.array([.85,.70,.45],f32),name='foxing'); t.lay(pp*ss(.66,.72,t.noise(90,3,65))*.5,(.30,.17,.06),name='foxing')
en=M('enamel_sign'); t.lay(en*ss(.70,.73,t.noise(24,4,66)+t.edge*.3),(.05,.045,.04),.6,.4,add_h=-2e-4,name='enamel_chips') if en.any() else None
print('wear %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 4 dirt
keep=M('key_face','key_black','flag.*','enamel_sign','paper','note.*'); t.smudges(1-.5*keep,.08); t.grime(1-.70*keep-.25*br,.72,color=(.030,.022,.013),rough=.72); led=t.up**2*ss(.35,.6,t.noise(14,5,70)+t.crev*.2); t.dust(1-.6*keep,.42 if setn=='brass' else .30,color=(.38,.32,.24))
rg=np.random.default_rng(8)
if setn=='brass': fingerprints(t,[((sg*.206,rg.uniform(-.1,.15),rg.uniform(.17,.36)),(sg,0,0)) for sg in(-1,1) for i in range(8)]+[((rg.uniform(-.15,.15),-.0804,rg.uniform(.325,.355)),FR) for i in range(5)],'(end_|front_panel|name_plate)',3,.6,.0095)
if setn=='parts':  # bounce light so the raised flags stay readable inside the dark hood
    m=M('flag_white','flag_red')&(Z>.418); t.Em[m]=(t.C*.16)[m]
t.save(out,'CashRegister_'+setn.capitalize(),masks=MK); print('done %.1f'%(time.time()-t0))
