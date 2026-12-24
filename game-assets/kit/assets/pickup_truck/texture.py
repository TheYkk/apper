import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vehlib import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=64); t.rescale({'glass':1.0,'interior':.8}.get(setn,.60)); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; MK='--masks' in sys.argv
BR='OAKSTAG'; BLU=hexc('#1f4a68'); CRM=(.66,.60,.47); CH='#ece4cc'; BH='#1b3f59'; UP=(0,0,1); DUST=(.42,.33,.23); SO=(.175,.118,.070)
def D(a,p,n,up,w,m,**k): t.decal(a.im if isinstance(a,Art) else a,p,n,up,w,m=m,**k)
if setn=='glass':
    g=M('glass'); t.base(g,(.030,.040,.042),.035,0,var=.02,rvar=.01); al=np.full(t.n,.13,f32); w=Pt('glass_wind'); d=Pt('glass_door'); r=Pt('glass_rear')
    tb=w*ss(1.60,1.74,Z); t.lay(tb,(.012,.030,.045),.04,name='tint_band'); al=np.maximum(al,.13+.55*tb); al=np.maximum(al,r*.24)
    n1=t.noise(5,5,3); n2=t.noise(60,3,4); film=.05+.20*ss(.42,.78,n1)+.12*(n2-.5); film+=.22*(1-ss(0,.10,Z-1.21))*(w|d)+.18*(1-ss(0,.06,Z-1.25))*d
    for px,a0,a1,r0,r1 in((.52,8,172,.10,.445),(-.04,8,172,.10,.445)):
        q=np.hypot(X-px,(Z-1.215)*1.28); an=np.degrees(np.arctan2(Z-1.215,-(X-px))); s=ss(r0,r0+.006,q)*(1-ss(r1-.004,r1+.004,q))*ss(a0,a0+2,an)*(1-ss(a1-2,a1,an))*w; st=np.sin(q*900+3*n1)*.5+.5; film=film*(1-s*.90)+s*.05*ss(.8,1,st); e=(1-ss(.0,.007,np.abs(q-r1)))*ss(a0,a0+4,an)*w; film=np.maximum(film,e*.55)
    film=np.clip(film,0,.8); t.lay(film,DUST,.55,name='dust_film'); al=np.maximum(al,film*.80); fl=(1-ss(.08,.22,t.cells(70,9)[0]))*ss(.52,.70,t.noise(9,3,10))*(d|r); t.lay(fl,(.20,.14,.085),.9,name='mud_flecks'); al=np.maximum(al,fl*.9)
    dr=ss(.62,.78,t.noise(70,3,12,sq=(1,1,.06)))*(d|r)*.35; t.lay(dr,DUST,.6,name='streaks'); al=np.maximum(al,dr*.7)
    def print_(a,p,n,w_,m,o=.95): 
        global al
        D(a,p,n,UP,w_,m,rough=.3,wear=.10,name=None) if False else D(a,p,n,UP,w_,m,rough=.3,wear=.10); im=np.zeros(0)
    def stick(a,p,n,w_,m):
        global al
        c0=t.C.copy(); D(a,p,n,UP,w_,m,rough=.35,wear=.08); ch=np.abs(t.C-c0).max(1)>1e-5; h=w_*a.im.height/a.im.width; box_=m&(np.abs(X-p[0])<w_/2+.001)&(np.abs(Z-p[2])<h/2+.001); al=np.where(ch&box_,.95,al)
    a=Art(70,50,16,bg='#f0ead8'); a.rect(0,0,70,13,'#a81410'); a.text(35,7,'MILLBROOK FEED CO.',7,'#f0ead8'); a.text(35,24,'EST. 1948',10,BH); a.text(35,39,'SEED  FENCE  HAY',7,'#222'); stick(a,(-.50,.65,1.375),(0,1,0),.115,r)
    a=Art(60,60,16); a.circ(30,30,29,'#e2a312'); a.circ(30,30,24,'#1b3f59'); a.text(30,26,'TRAIL',13,'#ece4cc'); a.text(30,39,'NO. 9',11,'#e2a312'); stick(a,(.50,.65,1.375),(0,1,0),.085,r)
    a=Art(40,50,16,bg='#e8f0ea'); a.rect(0,0,40,12,'#1d6b3a'); a.text(20,6.5,'INSPECT',7,'#fff'); a.text(20,24,'08',18,'#111'); a.text(20,42,'2027',9,'#111'); stick(a,(-.76,-.72,1.265),(0,-1,.8),.045,w)
    t.save(out,'PickupTruck_Glass',masks=MK); sys.path.insert(0,os.path.expanduser('~/kit/glass')); from propkit import save_opacity; save_opacity(t,out,'PickupTruck_Glass',np.clip(al,0,1)); print('glass done'); sys.exit()
bases(t)
bp=M('body_paint'); t.paint(bp,BLU,.27,var=.05); fr=M('frame_black'); t.paint(fr,(.024,.024,.024),.52,peel=1.2e-4,var=.1); rp=M('rim_paint'); t.paint(rp,(.68,.66,.60),.34); t.paint(M('shock_paint'),hexc('#c9a21a'),.35); t.paint(M('engine_dark'),(.05,.05,.052),.6)
t.paint(M('jerry_paint'),hexc('#4a5230'),.48,peel=5e-5); t.paint(M('jerry_red'),hexc('#8c1712'),.42,peel=5e-5); t.base(M('mesh_dark'),(.03,.03,.03),.6); t.base(M('liner'),(.022,.021,.020),.85,grain=2e-4)
bl=M('bed_liner'); t.base(bl,(.030,.030,.031),.78,var=.1); t.H+=bl*(t.noise(320,2,5)-.5)*7e-4; t.base(M('tread_alu'),(.60,.60,.60),.34,1,var=.06); t.base(M('tread_plate'),(.42,.42,.41),.42,1,var=.1); t.base(M('plate_base'),(.70,.69,.64),.38,.2)
t.base(M('floor_carpet'),(.03,.03,.03),.9); t.base(M('headliner'),(.36,.32,.25),.88,var=.08,grain=1.2e-4,grain_f=900); t.base(M('door_card'),(.105,.155,.185),.55); vinyl(t,M('door_card','dash_pad'),(.060,.095,.118)); vinyl(t,M('seat_vinyl'),(.075,.125,.155))
wd=M('dash_wood','wood_handle','wood_crate'); g_=t.warp(6,.02,2,40).noise(26,4,41,sq=(.12,1,1)); t.base(wd,(.20,.095,.040),.42,var=.1); t.lay(wd*ss(.35,.65,g_),(.10,.042,.018),.45); wc=M('wood_crate'); t.lay(wc,(.36,.23,.12),.8); t.lay(wc*ss(.45,.65,t.noise(60,4,42,sq=(.1,1,1))),(.22,.13,.065),.85,add_h=-1.2e-4); wh=M('wood_handle'); t.lay(wh,(.40,.26,.13),.55); t.lay(wh*ss(.4,.6,t.noise(70,3,43,sq=(1,.08,1))),(.28,.165,.08),.6)
t.base(M('radio_face'),(.025,.045,.040),.12); t.base(M('cup'),(.72,.70,.64),.42); t.base(M('clipboard'),(.74,.72,.66),.7); t.base(M('freshener'),hexc('#1f7a36'),.75); t.base(M('bottle'),(.12,.055,.015),.10); t.base(M('rope_syn'),hexc('#b8862a'),.85,var=.2); rs=M('rope_syn'); t.H+=rs*np.sin((np.arctan2(Y-1.36,X+.16)*.12+Z*.6)*1400)*6e-4
rw=M('rope_steel'); t.base(rw,(.42,.42,.42),.42,1,var=.1); t.H+=rw*Pt('winch')*(np.abs(np.sin(X*520))*1.6e-3); t.base(M('lens_fog'),hexc('#d9a21a'),.07); t.lay(M('lens_fog')*ss(0,.4,np.abs(np.sin(X*300)))*.4,hexc('#8a5a08'),.08); low=1-ss(.35,.95,Z); tp=0
ext=np.zeros(t.n,f32)
if setn=='body':
    out_=Pt('fender_front|door_skin|cab_corner|bed_side|rocker|door_hinges'); c=ss(.640,.6415,Z)*(1-ss(.9235,.925,Z))*out_; t.lay(c,CRM,.28,name='two_tone'); t.lay(out_*(1-ss(.0032,.0042,np.abs(Z-.628))),CRM,.28,name='pinstripe'); t.lay(Pt('roof|drip|cab_lights')*bp*1.,CRM,.30,name='two_tone'); t.lay(Pt('cab_pillar|a_pillar|door_frame')*bp*1.,CRM,.30,name='two_tone'); t.lay((Pt('cab_back')&(Z>1.2))*1.,CRM,.30,name='two_tone')
    t.lay(Pt('fuel_door')*1.,BLU,.28); tg=Pt('tailgate$'); ins=(np.abs(X)<.712)&(np.abs(Z-.930)<.162)&(Y>2.545); t.lay(tg*ins*1.,CRM,.28,name='two_tone')
    a=Art(420,70); a.text(210,36,BR,66); D(a,(0,2.551,.930),(0,1,0),UP,1.22,tg,emboss=2.6e-3,color=False,depth=.02); b=Image.composite(Image.new('RGBA',a.im.size,BH),a.im,a.im.split()[3]); D(b,(0,2.551,.930),(0,1,0),UP,1.22,tg,rough=.3,depth=.02,wear=.22)
    for s in(-1,1):
        n=(s,0,0); a=Art(150,34); a.text(75,17,BR,27,'#15161a'); D(a,(s*.977,-.880,1.040),n,UP,.215,Pt('fender_badge'),rough=.3,metal=.2,depth=.012,wear=.1)
        a=Art(250,40); a.text(125,22,'RANCHLINE 250',30,CH); D(a,(s*.97,2.27,1.055),n,UP,.42,Pt('bed_side'),rough=.3,height=7e-5,wear=.26,depth=.04)
        a=Art(360,130); a.text(180,30,'HOLLOW CREEK',34,BH,'SairaStencilOne'); a.text(180,68,'RANCH & FENCING',22,BH); a.rect(60,86,240,2.5,BH); a.text(180,104,'EST. 1962    UNIT 7',17,BH); D(a,(s*.974,-.17,.785),n,UP,.60,Pt('door_skin'),rough=.42,wear=.40,depth=.04)
    a=Art(90,30); a.text(45,10,'UNLEADED FUEL ONLY',9,CH); a.text(45,22,'95 L',9,CH); D(a,(-.975,.885,.985),(-1,0,0),UP,.11,Pt('fuel_door'),rough=.35,wear=.25,depth=.012)
elif setn=='wheels':
    for s in(-1,1):
        for y,k in((-1.62,'f'),(1.58,'r')): tyre_text(t,Pt('tyre_'+k+('r' if s>0 else 'l')),(s*.948,y,.41),.300,[('GRIPLOCK TRAILGUARD A/T',90),('LT 265/75 R16  10PR',270)],s,.030,h=1.6e-3); r=np.hypot(Y-y,Z-.41); t.H+=Pt('tyre_'+k+('r' if s>0 else 'l'))*(1-ss(0,.0016,np.abs(r-.262))+1-ss(0,.0016,np.abs(r-.336)))*8e-4
    r=np.minimum(np.hypot(Y+1.62,Z-.41),np.hypot(Y-1.58,Z-.41)); r=np.where(Pt('spare'),np.hypot(X-.27,Y-1.88),r); t.lay(rp*(1-ss(.0022,.0032,np.abs(r-.156))),hexc('#a01810'),.32,name='pinstripe'); t.lay(rp*(1-ss(.0014,.0022,np.abs(r-.149))),BLU,.32,name='pinstripe')
elif setn in('chassis','gear'):
    tp=tread_plate(t,M('tread_alu','tread_plate'),.034,1.0e-3); tint_heat(t,M('exhaust'),(.26,-1.2,.6),4.)
    a=Art(220,40); a.text(110,20,BR,34,'#15161a'); D(a,(0,-2.469,1.010),(0,-1,0),UP,.36,Pt('grille_logo'),rough=.3,metal=.1,depth=.01,wear=.08)
    a=Art(310,155,8,bg='#e9e4d2'); a.rect(3,3,304,149,outline=BH,lw=2.5,r=8); a.rect(3,3,304,30,BH,r=8); a.text(155,19,'NORTH  VALLEY',21,'#e9e4d2'); a.text(155,87,'HCR 0718',72,BH); a.text(155,139,'FARM VEHICLE',13,BH); [a.circ(x,y,5,'#777') for x in(28,282) for y in(19,139)]
    for p,n in(((-.62,-2.597,.668),(0,-1,0)),((0,2.686,.548),(0,1,0))): D(a,p,n,UP,.31,Pt('plate_(front|rear)'),rough=.38,metal=0,height=5e-4,depth=.008,wear=.08)
    a=Art(200,36); a.text(100,18,'LUMEQ',24,'#e9e6da'); [D(a,(x,.835 if False else .795,2.045),(0,1,0),UP,.10,Pt('spot_body'),rough=.4,depth=.02) for x in(-.51,-.17,.17,.51)]
    a=Art(130,36); a.text(65,12,'TORQ+ 9000',15,'#e9e6da'); a.text(65,27,'ELECTRIC WINCH',9,'#e2a312'); [D(a,(s*.185,-2.665,.686),(0,0,1),(0,1,0),.095,Pt('winch_body'),rough=.4,depth=.02,wear=.25) for s in(-1,1)]
    a=Art(200,60); a.text(100,24,'KEEPSAFE',38,'#a01810'); a.text(100,50,'TRUCK STORAGE',14,'#222'); D(a,(0,1.201,1.06),(0,1,0),UP,.34,Pt('toolbox$'),rough=.35,metal=0,depth=.01,wear=.3)
    for x,m,c in((-.70,'jerry_a','#e9e6da'),(-.52,'jerry_b','#f0dfae')): a=Art(140,60); a.text(70,20,'WATER' if m=='jerry_a' else 'DIESEL',30,c,'SairaStencilOne'); a.text(70,48,'20 L',18,c,'SairaStencilOne'); [D(a,(x+sx*.082,1.48,.90),(sx,0,0),UP,.20,Pt(m),rough=.55,depth=.03,wear=.34) for sx in(-1,1)]
    j=M('jerry_paint','jerry_red'); yy=Y-1.48; zz=Z-.915; t.H-=j*(np.abs(t.N[:,0])>.8)*((1-ss(.004,.009,np.abs(np.abs(yy)-np.abs(zz)*.75)))*(np.abs(zz)<.17))*2.2e-3
    a=Art(200,50); a.text(100,25,'MILLBROOK COLA',24,'#8c1712','SairaStencilOne'); [D(a,(-.30,2.10+s*.158,.825),(0,s,0),UP,.32,Pt('crate'),rough=.7,depth=.02,wear=.4) for s in(-1,1)]
    a=Art(200,60); a.text(100,30,BR,46); [D(a,(s*.835,2.086,.42),(0,1,0),UP,.24,Pt('mudflaps'),emboss=1.6e-3,color=False,depth=.02) for s in(-1,1)]
else:
    # gauges, radio, glovebox script, stitched seat, paper
    c,s_=math.cos(math.radians(14)),math.sin(math.radians(14)); n=(0,c,s_) if False else (0,c,-s_); nv=np.array(n,f32); up=(0,s_,c)
    def face(m):
        q=m&(t.N@nv>.9); 
        if not q.any(): return None
        return (t.P[q].min(0)+t.P[q].max(0))/2
    q0=Pt('gauge_face_big'); n=(0,c,-s_); nv=np.array(n,f32); up=(0,s_,c)
    for x,A in((-.53,dial(160,20,'km/h',bg='#101214',fg='#ece4cc')),(-.41,dial(6,1,'rpm x1000',5,bg='#101214',fg='#ece4cc'))): m=q0&(np.abs(X-x)<.05); p=face(m); p is not None and D(A,(x,p[1],p[2]),n,up,.089,m,rough=.10,depth=.01)
    for x,A in((-.635,dial(4,1,'FUEL',bg='#101214',fg='#ece4cc')),(-.315,dial(120,40,'TEMP C',100,bg='#101214',fg='#ece4cc')),(-.245,dial(6,2,'OIL bar',bg='#101214',fg='#ece4cc'))): m=Pt('gauge_face_sm')&(np.abs(X-x)<.03); p=face(m); p is not None and D(A,(x,p[1],p[2]),n,up,.052,m,rough=.10,depth=.01)
    m=Pt('radio_face'); p=face(m); a=Art(104,40,10,bg='#0b1411'); a.text(52,9,'FM  88   92   96  100  104',7,'#8fd6a8'); a.text(52,19,'AM  55  70  90  120  160',7,'#8fd6a8'); a.line([(6,14),(98,14)],'#2d5a40',.5); a.rect(61,3,1.6,20,'#e2560f'); a.text(52,32,'TIDEWELL STEREO',7,'#cfc8b4'); 
    if p is not None: D(a,(0,p[1],p[2]),n,up,.104,m,rough=.12,depth=.006); t.Em[m]=t.C[m]*.6
    m=Pt('glovebox'); p=face(m); a=Art(200,40); a.text(100,20,'Ranchline 250',26); p is not None and D(a,(.60,p[1],p[2]),n,up,.18,m,emboss=1.2e-3,color=False,depth=.03)
    m=Pt('heater'); p=face(m); a=Art(150,54,10); [a.text(x,y,q_,5.5,'#ddd8c8') for x,y,q_ in((20,14,'COLD'),(130,14,'HOT'),(20,31,'OFF'),(130,31,'FAN'),(20,46,'VENT'),(130,46,'DEF'))]; [a.line([(34,y),(116,y)],'#888',.7) for y in(14,31,46)]; p is not None and D(a,(.215,p[1],p[2]),n,up,.15,m,rough=.4,depth=.012)
    v=M('seat_vinyl'); ph=np.abs(np.sin(X/.74*math.pi*8)); seam=(1-ss(.0,.10,ph))*(np.abs(X)<.70); t.H-=seam*v*1.4e-3; t.lay(seam*v*.6,(.012,.02,.026),.7,name='seat_seams'); band=v*(np.abs(X)>.55)*0; t.lay(v*(np.abs(np.abs(X)-.37)<.18)*1.*(np.abs(X)<.70)*0,CRM,.5); pi_=v*(np.abs(X)<.70)*(np.floor(X/.74*8)%2==0); t.lay(pi_*1.,(.40,.36,.28),.52,name='seat_stripes'); 
    cr=t.warp(20,.03,2,51); f=(1-ss(0,.045,np.abs(cr.noise(16,3,52)-.5)))*ss(.55,.66,t.noise(5,3,53)+(X<0)*.05); t.lay(v*f*.8,(.16,.14,.105),.85,add_h=-3e-4,name='seat_cracks'); rp_=v*(np.abs(X+.42)<.09)*(np.abs(Y-.02)<.07)*(Z>.87); t.lay(rp_*1.,(.33,.33,.34),.4,name='tape'); t.H+=rp_*3e-4
    a=Art(230,310,8,bg='#ece6d6'); a.rect(12,40,206,1.2,'#333'); a.text(115,26,'WORK ORDER 0718',17,'#222'); [a.line([(14,60+i*17),(14+rng_,60+i*17)],'#1c3f8a' if i%3 else '#555',1.1) for i,rng_ in enumerate((180,150,195,90,170,185,120,160,60,140,175,110,165))]; m=Pt('clipboard$'); p=np.median(t.P[m&(t.N[:,2]>.8)],0) if m.any() else None; r14=math.radians(14); p is not None and D(a,tuple(p),UP,(math.sin(r14),-math.cos(r14),0),.225,m,rough=.7,depth=.03)
    a=Art(150,50); a.text(75,18,"DOTTIE'S",24,'#a01810','SairaStencilOne'); a.text(75,38,'DINER',16,'#a01810'); D(a,(.30,-.46,1.265),(0,1,.1),UP,.052,Pt('cup'),rough=.4,depth=.02)
    a=warning('CAUTION',('Vehicle handles differently','with raised suspension.','Avoid sharp turns.','Fasten seat belts.'),90,46); m=Pt('visors'); D(a,(-.34,-.235,1.7628),(0,0,-1),(0,-1,0),.13,m,rough=.4,depth=.01,wear=.15)
print('base+decals %.1f'%(time.time()-t0),flush=True)
under=bp*0.; arch=np.clip(np.maximum(1-np.hypot(Y+1.62,Z-.43)/.72,1-np.hypot(Y-1.58,Z-.43)/.72),0,1)
bias=low*.05+arch*.07+Pt('tailgate|bed_(walls|front)|rear_posts')*.045+Pt('hood')*ss(-2.2,-2.43,Y)*.05 if False else low*.05+arch*.07+Pt('tailgate|bed_(walls|front)|rear_posts')*.045
t.chips(bp,.50,primer=(.23,.13,.09),rust=.75,flat=.10,bias=bias); t.chips(fr|M('black_paint','shock_paint','jerry_paint','jerry_red','red_paint','rim_paint'),.53,primer=(.16,.09,.07),rust=.75,flat=.15,bias=low*.05)
if setn=='body':
    fd=ss(.3,1,t.up)*ss(.34,.68,t.noise(3.5,4,5))*bp*Pt('hood|roof|fender|cab_l|door_sill'); t.lay(fd*.34,t.C*1.25+.07,.52,name='sun_fade')
    rr=ss(.50,.72,t.noise(9,5,70)+arch*.42+(1-ss(.50,.60,Z))*.22-.10)*Pt('fender_front|bed_side|rocker|cab_corner|door_skin'); t.rust(rr*.95,.10); t.H+=rr*(t.noise(90,3,71)-.4)*6e-4
    t.runs(bp,(.20,.085,.035),.22,70,.06,.65,'rust_runs',3)
sc=t.scratches(260,1,7,.80); t.lay(sc*bp*.5,t.C*1.25+.06,.52,add_h=-3e-5,name='scratches'); t.lay(t.scratches(300,2,5,.82)*(fr|rp|M('black_paint','jerry_paint','jerry_red'))*.55,t.C*1.3+.06,.5,add_h=-2e-5,name='scratches')
if setn in('chassis','gear'): t.lay(bl*t.scratches(120,8,5,.74)*.7,(.11,.11,.11),.62,add_h=-1.2e-4,name='scratches'); t.lay(tp*.6*ss(.2,.6,t.noise(8,3,61)+.2),(.78,.78,.77),.24,1,name='tread_polish'); t.rust(ss(.45,.66,t.noise(14,5,72)+t.crev*.15)*(fr|M('engine_dark'))*.7,.10)
metal_wear(t,.6,low); rubber_wear(t,Pt('knobs|spare_k')*1.,low)
if setn=='interior': b_=ss(.40,.75,t.noise(10,3,63)); t.lay(Pt('wheel_ring')*b_*.6,(.05,.048,.046),.26,name='hand_polish'); t.lay(M('dash_pad')*ss(.6,1,t.up)*ss(.35,.65,t.noise(4,4,64))*.45,(.16,.19,.20),.7,name='sun_fade'); f=(1-ss(0,.03,np.abs(t.noise(9,4,65)-.5)))*M('dash_pad')*ss(.7,1,t.up)*ss(.55,.65,t.noise(3,3,66)); t.lay(f,(.20,.17,.11),.9,add_h=-6e-4,name='dash_cracks')
print('wear %.1f'%(time.time()-t0),flush=True)
clean=1-.8*M('gauge_face','mirror','lens_clear','radio_face','lens_fog')-.3*M('lens_red','lens_amber'); t.smudges(1,.10); t.grime(clean,.75 if setn!='interior' else .5)
if setn in('chassis','gear'): t.oil([((0,-1.4,.45),.25,.6),((0,1.70,.41),.12,.6),((0,-.6,.5),.25,.5),((-.52,1.48,.70),.18,.5)],1,.75)
if setn=='body':
    mud(t,clean,.62,.55,SO,5e-4); sp=ss(.18,.62,arch+(t.noise(12,5,131)-.5)*.75)*out_; t.lay(sp*.72,SO,.92,add_h=4e-4,name='mud_spray'); fl=(1-ss(.10,.24,t.cells(75,130)[0]))*ss(.40,.62,arch+low*.35+(t.noise(9,4,132)-.5)*.8)*Pt('fender|door|bed_side|rocker|cab_c|flare|strip'); t.lay(fl*.9,SO,.93,add_h=5e-4,name='mud_splatter')
elif setn=='wheels': k=1-Pt('spare')*.85; mud(t,k,.95,.55,SO,9e-4); t.lay((Pt('knobs')*.5+Pt('tyre')*(np.minimum(np.hypot(Y+1.62,Z-.41),np.hypot(Y-1.58,Z-.41))>.375))*ss(.25,.65,t.crev+.45*t.noise(36,3,74))*.85,(.20,.14,.085),.95,add_h=6e-4,name='packed_soil')
elif setn in('chassis','gear'): mud(t,clean*(1-Pt('toolbox|jerry|crate|bottles|rope|gloves|roll|spot|shovel')*.8)*(1-bl*.6),.78,.62,SO,8e-4); t.lay(M('liner')*ss(.3,.6,t.noise(16,4,75))*.85,SO,.95,add_h=1e-3,name='mud'); b_=bl*ss(.4,1,t.up)*ss(.45,.65,t.noise(7,5,76)+t.crev*.2); t.lay(b_*.8,(.23,.17,.11),.95,add_h=3e-4,name='bed_dirt')
else: mud(t,Pt('floor|pedals')*1.,.72,.75,SO,6e-4)
t.dust(clean,.52 if setn!='interior' else .30,(.42,.32,.21),low=.5)
finish(t,out,'PickupTruck_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
