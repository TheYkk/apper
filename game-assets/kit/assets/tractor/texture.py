import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vehlib import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=52); t.rescale(.66); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
BR='HARROWMERE'; RED=hexc('#9c1f12'); IV=(.66,.60,.46); IVH='#ece3c8'; DK='#17181a'
bases(t)
# 1. coats ---------------------------------------------------------------
bp=M('body_paint'); t.paint(bp,RED,.30,var=.06); fade=ss(.25,1,t.up)*ss(.32,.68,t.noise(4,3,5)); t.lay(bp*fade*.38,(.42,.105,.060),.55,name='sun_fade')
cp=M('cast_paint'); t.paint(cp,(.055,.062,.068),.47,peel=2.4e-4,var=.08); ep=M('engine_paint'); t.paint(ep,(.085,.100,.105),.42,peel=1.6e-4,var=.08); cs=cp|ep; t.H+=cs*((t.noise(120,3,6)-.5)*4.5e-4+(t.noise(26,3,7)-.5)*7e-4); t.H-=cs*ss(.70,.80,t.noise(170,2,8))*3.5e-4
rp=M('rim_paint'); t.paint(rp,IV,.38,var=.06); ro=M('rops_paint'); t.paint(ro,(.034,.036,.039),.42,peel=5e-5); cn=M('canopy_paint'); t.paint(cn,(.62,.57,.45),.42,var=.06); t.lay(cn*ss(.3,1,t.up)*ss(.35,.7,t.noise(3,3,15))*.35,(.55,.47,.32),.6,name='sun_fade')
t.paint(M('grille_paint'),IV,.36); t.base(M('mesh_dark'),(.06,.06,.06),.5,.7); mm=M('mesh_dark'); t.H+=mm*np.maximum(np.sin(X*1600),np.sin(Z*1600))*2e-4
t.base(M('tread_plate'),(.30,.30,.295),.46,1,var=.14,hue=(.22,.16,.11)); t.base(M('filter_white'),(.62,.60,.54),.38); t.base(M('blue_plastic'),hexc('#1c4f9c'),.40); t.base(M('bowl'),(.34,.30,.20),.12); bw=M('bowl'); t.lay(bw*ss(1.555,1.535,Z+(t.noise(30,3,16)-.5)*.02) if False else bw*(1-ss(1.530,1.548,Z+(t.noise(30,3,16)-.5)*.02)),(.10,.065,.032),.55,name='bowl_dust')
vinyl(t,M('vinyl'),(.030,.028,.026)); low=1-ss(.1,.85,Z); tp=np.zeros(t.n,f32)
def D(a,p,n,up,w,m,**k): t.decal(a.im if isinstance(a,Art) else a,p,n,up,w,m=m,**k)
# 2. relief + decals -----------------------------------------------------
if setn=='body':
    sm=M('smv')
    if sm.any():
        t.lay(sm,hexc('#8d0f0c'),.35); u=np.abs(X); zz=Z-1.72; ins=np.minimum(zz,(.320-zz-u*1.92)/2.16); t.lay(sm*ss(.030,.032,ins),hexc('#e8481a'),.45); t.H+=sm*np.sin(X*2100)*np.sin(Z*2100)*3e-5; back=sm&(t.N[:,1]<-.5); t.lay(back,(.45,.45,.44),.4,.9)
    for s in(-1,1):
        n=(s,0,0); up=(0,0,1); H=Pt('hood_shell')
        a=Art(520,60); a.rect(0,4,520,40,IVH); a.rect(0,48,520,5,IVH); a.text(66 if s<0 else 66,24.5,BR,34,'#8c1a0f',anchor='lm'); a.text(438,24.5,'504',36,'#8c1a0f',anchor='rm'); D(a,(s*.27,-.690,1.108),n,up,1.04,H,rough=.30,height=8e-5,wear=.30,depth=.03)
        a=Art(150,60); a.text(75,20,'504',42,IVH); a.text(75,48,'DIESEL  52 HP',14,IVH); D(a,(s*.258,-1.40,.93),n,up,.17,Pt('nose_shell'),rough=.32,height=8e-5,wear=.30,depth=.04)
        a=warning('DANGER',('Moving fan and belts.','Stop engine and remove key','before opening side panels.','Keep hands, hair and loose','clothing clear.'),band='#c01810',kind='!'); D(a,(s*.265,-1.33,.80),n,up,.10,Pt('nose_shell'),rough=.34,height=1e-4,wear=.26,depth=.03)
        a=Art(110,80); a.text(55,30,'SWMD 8',20,IVH); a.text(55,58,'1.6 bar',22,IVH); a=Art(90,34); a.text(45,11,'1.6 bar / 23 psi',11,IVH); a.text(45,24,'CHECK TYRES COLD',8,IVH); D(a,(s*.72,.02+.0,1.17),(0,-.85,.5),(0,.5,.85),.12,Pt('fender_r'),rough=.4,wear=.3,depth=.09)
        a=warning('WARNING',('No riders on fender or drawbar.','Keep ROPS upright, wear belt.','Drive slowly on slopes.','Never start across terminals.','Read the operator manual.')); D(a,(s*.548,.62,1.36),(-s,0,0),up,.15,Pt('fender_wall'),rough=.34,height=1e-4,wear=.26,depth=.03)
        r=np.hypot(Y-.75,Z-.75); t.lay(Pt('fender_r')*(1-ss(.0115,.013,np.abs(np.abs(X)-.905)))*(t.N[:,1]*(Y-.75)+t.N[:,2]*(Z-.75)>0),IV,.32,name='pinstripe')
    a=Art(60,60); D(a,(0,-1.686,1.262),(0,-1,0),(0,0,1),.05,Pt('badge')); a.text(30,31,'H',52); D(a,(0,-1.686,1.262),(0,-1,0),(0,0,1),.060,Pt('badge'),emboss=-1.2e-3,color=False,depth=.02); b=Image.composite(Image.new('RGBA',a.im.size,'#8c1a0f'),a.im,a.im.split()[3]); D(b,(0,-1.686,1.262),(0,-1,0),(0,0,1),.060,Pt('badge'),rough=.3,metal=0,depth=.02,wear=.15)
    a=Art(300,70); a.text(150,35,BR,56); D(a,(0,1.0,2.29),(0,0,1),(0,-1,0),.55,cn,emboss=1.4e-3,color=False,depth=.08)
    a=Art(70,30); a.text(35,10,'DIESEL ONLY',10,'#e9e6da'); a.text(35,22,'68 L',10,'#e2560f'); D(a,(0,-.23,1.408),(0,0,1),(0,1,0),.075,H if False else Pt('hood_(shell|rib)'),rough=.35,wear=.28,depth=.03)
    c,s_=math.cos(math.radians(26)),math.sin(math.radians(26)); n=(0,c,s_); up=(0,-s_,c); nv=np.array(n,f32)
    def face(m): q=m&((t.N@nv)>.93); return np.median(t.P[q],0) if q.any() else None
    mb=Pt('gauge_face_big'); p=face(mb)
    if p is not None: D(dial(25,5,'rpm x100',22,bg='#121315',fg='#ece6d2'),tuple(p),n,up,.079,mb,rough=.10,depth=.01)
    for (x,z),A in zip(((-.155,.030),(-.155,-.033),(-.092,0),(.092,0)),(dial(120,40,'WATER C',100),dial(6,2,'OIL bar'),dial(4,1,'FUEL'),dial(16,4,'VOLT'))):
        m=Pt('gauge_face_sm')&(np.abs(X-x)<.024)&(np.hypot(Y+.063-(.0128*c-z*s_),Z-1.328-(z*c+.0128*s_))<.026); p=face(m)
        if p is not None: D(A,tuple(p),n,up,.046,m,rough=.10,depth=.01)
    ds=Pt('dash$'); o=np.array((0,-.063,1.328))+.006*nv; q=lambda x,z: tuple(o+np.array((x,0,0))+z*np.array(up))
    a=Art(440,142,6); a.d.rectangle([0,0,0,0]); 
    for x,z,q_,h in((-.150,.030,'START',8),(-.132,-.056,'LIGHT',7),(-.170,-.056,'STOP',7),(.092,-.034,'VOLT',7),(-.0,-.066,'OIL  CHG  AIR  TEMP',6.5)): a.text(220-x*-1000 if False else 220-x*1000*1.0*(-1)*(-1),71-z*1000,q_,h,'#ddd8c8')
    a.text(330,132,BR+' 504',8,'#ddd8c8'); D(a,q(0,0),n,up,.44,ds,rough=.45,depth=.006,wear=.14)
    v=Pt('seat_cushion'); st=np.zeros(t.n,f32)
    for x in(-.12,-.06,0,.06,.12): st=np.maximum(st,1-ss(0,.0042,np.abs(X-x)))
    st*=(np.abs(X)<.165)*(t.N[:,2]>.05); t.H-=st*v*2.2e-3; t.H+=v*(np.abs(X)<.15)*(.5+.5*np.cos((X%.06-.03)/.03*np.pi))*1e-3; t.lay(st*v*.6,(.008,.008,.008),.7,name='seat_seams')
    cr=t.warp(20,.03,2,51); f=(1-ss(0,.045,np.abs(cr.noise(16,3,52)-.5)))*ss(.52,.66,t.noise(7,3,53)); t.lay(v*f*.8,(.11,.095,.07),.85,add_h=-3e-4,name='seat_cracks')
    a=Art(100,26); a.text(50,13,'TOOLS',20,IVH,'SairaStencilOne'); D(a,(-.345,.70,1.06),(1,0,0),up if False else (0,0,1),.12,Pt('toolbox'),rough=.4,wear=.4,depth=.03)
elif setn=='wheels':
    for s in(-1,1):
        k='r' if s>0 else 'l'
        tyre_text(t,Pt('tyre_r'+k),(s*.940,.75,.75),.592,[('GRIPLOCK FIELDMASTER',90),('14.9 - 28  8PR',270),('AGRI R-1',180),('MADE FOR SOIL',0)],s,.050,h=3.2e-3); tyre_text(t,Pt('tyre_f'+k),(s*.782,-1.30,.40),.318,[('GRIPLOCK 3-RIB',90),('6.50 - 16  6PR',270)],s,.032,h=2.2e-3)
        r=np.hypot(Y-.75,Z-.75); t.H+=Pt('tyre_r'+k)*(1-ss(.0,.0022,np.abs(r-.632)))*1.2e-3; rf=np.hypot(Y+1.3,Z-.4); t.H+=Pt('tyre_f'+k)*((1-ss(0,.0018,np.abs(rf-.345)))+(1-ss(0,.0018,np.abs(rf-.290))))*9e-4
        a=Art(130,40); a.text(65,20,'65 KG',30); [D(a,(s*.765,.75+.262*math.cos(q),.75+.262*math.sin(q)),(s,0,0),(0,math.cos(q),math.sin(q)),.12,Pt('weight_'),emboss=2e-3,color=False,depth=.03) for q in(math.pi*.5+.55,math.pi*1.5+.5)]
elif setn=='engine':
    tint_heat(t,M('exhaust'),(.13,-.66,1.06),2.6)
    for i in range(6): 
        a=Art(60,90); a.text(30,36,'35',42); a.text(30,70,'KG',24); D(a,(-.1475+.059*i,-1.866,.65),(0,-1,0),(0,0,1),.040,Pt('weights'),emboss=1.6e-3,color=False,depth=.02)
    for s in(-1,1): a=Art(200,60); a.text(100,30,BR,34); D(a,(s*.17,-1.78,.66),(s,0,0),(0,0,1),.15,Pt('weights'),emboss=1.8e-3,color=False,depth=.05)
    a=Art(200,40); a.text(100,20,BR+' D4.236',22); D(a,(0,-.66,1.178),(0,0,1),(1,0,0),.32,Pt('rocker_cover'),emboss=1.4e-3,color=False,depth=.03); [D(a,(s*.16,-.66,.83),(s,0,0),(0,0,1),.20,Pt('block$'),emboss=1.6e-3,color=False,depth=.03) for s in(-1,1)]
    a=Art(100,110,bg='#f0ede2'); a.rect(0,0,100,34,'#8c1a0f'); a.text(50,17,'CLARO',25,'#f0ede2'); a.text(50,48,'OIL FILTER',13,'#111'); a.text(50,64,'F-504 / 20 um',10,'#111','BarlowCondensed-Medium'); a.text(50,80,'HAND TIGHTEN ONLY',7.5,'#a01810'); a.text(50,96,'CHANGE EVERY 250 H',7.5,'#111'); D(a,(.254,-.70,.765),(1,0,0),(0,0,1),.085,Pt('oil_filter$'),rough=.35,wear=.22,depth=.03)
    for i in range(2): a=Art(60,60,bg='#dfe6ee'); a.text(30,16,'CLARO',16,'#1c4f9c'); a.text(30,36,'FUEL',14,'#111'); a.text(30,50,'DRAIN WATER WEEKLY',5.5,'#111'); D(a,(-.245,-.49+.09*i,.89),(-1,0,0),(0,0,1),.055,Pt('fuel_filters'),rough=.35,wear=.2,depth=.03)
    a=warning('BATTERY 12V',('88 Ah   720 A','Corrosive. Wear eye protection.','No sparks or flames.'),110,50,band='#e8b008',kind='hot'); D(a,(0,-1.576,.87),(0,-1,0),(0,0,1),.15,Pt('battery'),rough=.35,wear=.2,depth=.03)
    a=Art(90,90,bg='#f0ede2'); a.rect(0,0,90,20,'#111'); a.text(45,10.5,'AIR CLEANER',13,'#f0ede2'); [a.text(6,30+11*i,q,7.5,'#111','BarlowCondensed-Medium','lm') for i,q in enumerate(('Oil bath type','Fill to mark, SAE 30','Clean every 50 h','Daily in dusty work','Part AC-2207'))]; D(a,(-.276,-1.09,1.02),(-1,-.2,0),(0,0,1),.085,Pt('air_cleaner'),rough=.35,wear=.26,depth=.035)
    a=dataplate(BR+' ENGINE',(('TYPE','D4.236'),('SERIAL','2207-51914'),('POWER','38 kW / 2200'),('FIRING','1-3-4-2'),('YEAR','1974')),66,36); D(a,(-.1680,-.565,.760),(-1,0,0),(0,0,1),.108,Pt('plate_engine'),rough=.45,metal=.3,height=-5e-5,depth=.004,wear=.1)
    q=(1-ss(.0,.35,np.abs(((X*380+Z*0)%1)-.5))); rd=Pt('radiator$'); t.H+=rd*np.sin(Z*2200)*2.5e-4; t.H+=rd*np.sin(X*700)*3e-4
elif setn=='chassis':
    tp=tread_plate(t,M('tread_plate')); a=dataplate(BR+' TRACTOR',(('MODEL','504'),('CHASSIS','HM504-10418'),('MASS','2460 KG'),('PTO','540 RPM'),('YEAR','1974')),66,36); D(a,(-.1525,.275,.830),(-1,0,0),(0,0,1),.108,Pt('serial_plate'),rough=.45,metal=.3,height=-5e-5,depth=.004,wear=.1)
    a=warning('PTO 540 RPM',('Rotating shaft can kill.','Keep guard fitted.','Stop engine before hookup.'),110,54,band='#c01810',kind='!'); D(a,(0,1.12,.7505),(0,.2,1),(0,-1,.2),.085,Pt('pto_guard'),rough=.34,height=1e-4,wear=.24,depth=.03)
    a=Art(160,50); a.text(80,25,BR,34); D(a,(0,1.017,.845),(0,1,0),(0,0,1),.22,Pt('rear_cover'),emboss=2e-3,color=False,depth=.02); [D(a,(s*.155,.26,.72),(s,0,0),(0,0,1),.24,Pt('gearbox$'),emboss=2e-3,color=False,depth=.02) for s in(-1,1)]
    for s in(-1,1): a=Art(80,60); a.rect(0,0,80,60,'#f0ede2',r=2); a.text(40,11,'ROPS CERTIFIED',10,'#a01810'); [a.text(40,25+9*i,q,7,'#111','BarlowCondensed-Medium') for i,q in enumerate(('Model RB-504  2460 kg','Do not weld, drill or bend.','Replace after any roll.'))]; D(a,(s*.44,1.052,1.80),(0,1,0),(0,0,1),.058,Pt('rops_post'),rough=.35,height=1e-4,wear=.24,depth=.02)
    a=Art(100,60); [a.text(50+38*math.cos(k*1.05),30+22*math.sin(k*1.05),str(k+1),12,IVH) for k in range(4)]
    a=Art(60,90); a.text(20,16,'UP',12,IVH); a.text(20,76,'DOWN',12,IVH); a.line([(44,10),(44,80)],IVH,2); [a.line([(38,12+i*11),(50,12+i*11)],IVH,1.2) for i in range(7)]; D(a,(.3025,.63,1.125),(1,0,0),(0,0,1),.055,Pt('hyd_quad'),rough=.4,wear=.2,depth=.005)
print('base+decals %.1f'%(time.time()-t0),flush=True)
# 3. wear ----------------------------------------------------------------
steps=Pt('seat|wall|fender_r')*ss(.5,1,t.up)*.02; rub=Pt('hood_shell')*0.; t.chips(bp,.53,primer=(.20,.085,.05),rust=.70,flat=.13,bias=low*.05+steps)
t.chips(cs,.52,primer=(.12,.055,.035),rust=.75,flat=.15,bias=low*.05); t.chips(rp,.56,primer=(.16,.075,.05),rust=.85,flat=.15,bias=t.crev*.05); t.chips(ro|M('black_paint','grille_paint'),.55,primer=(.15,.07,.05),rust=.7,flat=.15,bias=low*.05); t.chips(cn,.44,primer=(.20,.10,.07),rust=.8,flat=.10)
pr=bp|cn|rp|ro; t.lay(t.scratches(280,1,7,.80)*pr*.5,t.C*1.25+.05,.55,add_h=-3e-5,name='scratches')
metal_wear(t,.85,low); trd=(Pt('lugs')|Pt('tyre_f')&(np.hypot(Y+1.3,Z-.4)>.375)); rubber_wear(t,trd*1.,low)
if setn=='engine':
    ex=M('exhaust'); t.rust(ex*ss(.36,.60,t.noise(9,5,60)+.10)*.75,.12)
if setn=='chassis': t.lay(tp*.75*ss(.2,.6,t.noise(9,3,61)+.2),(.62,.62,.60),.28,1,name='tread_polish'); t.lay(Pt('pedal_pads')*ss(.5,1,t.up)*ss(.4,.7,t.noise(20,3,62))*.6,(.07,.068,.065),.5)
if setn=='body': b_=ss(.45,.8,t.noise(9,3,63)); t.lay(Pt('wheel_ring|wheel_grips')*b_*.5,(.045,.044,.043),.28,name='hand_polish')
t.runs(bp|cn|ro,(.20,.075,.030),.42,70,.07,.65,'rust_runs',3)
print('wear %.1f'%(time.time()-t0),flush=True)
# 4. dirt ----------------------------------------------------------------
clean=1-.75*M('gauge_face','mirror','lens_clear'); t.smudges(1,.10); t.grime(clean,.85)
if setn=='engine': t.oil([((0,-.66,1.10),.30,.45),((-.20,-.78,.80),.12,.8),((.2,-.70,.80),.12,.7),((0,-.66,.62),.35,.75),((0,-1.06,.70),.12,.6),((-.2,-.45,.86),.09,.6)],1,.8)
if setn=='chassis': t.oil([((0,.95,1.05),.16,.7),((0,1.02,.64),.12,.8),((.16,1.04,1.12),.12,.7),((0,.26,.95),.14,.5),((0,.75,.56),.20,.6),((-.05,.05,.58),.0001,.0)],1,.8)
SO=(.150,.092,.050)
if setn=='wheels':
    mud(t,1.,.95,.62,SO,1.4e-3); cl=ss(.22,.62,t.crev+.5*t.noise(28,4,74)); t.lay((Pt('lugs')*.55+(Pt('tyre_r')&(np.hypot(Y-.75,Z-.75)>.675))*.95)*cl,(.165,.105,.060),.95,add_h=1.6e-3,name='packed_soil')
elif setn=='body':
    un=Pt('fender')*np.clip(-(t.N[:,1]*(Y-.75)+t.N[:,2]*(Z-.75)),0,1); t.lay(un*ss(.30,.52,t.noise(22,4,73)),SO,.95,add_h=1.4e-3,name='mud'); w=np.clip(1-np.hypot(Y-.75,Z-.75)/1.0,0,1)*Pt('fender|tail')
    fl=(1-ss(.10,.24,t.cells(60,130)[0]))*ss(.50,.72,(1-ss(.7,1.35,Z))+(t.noise(8,4,131)-.5)*.9)*clean; t.lay(fl*.85,(.17,.110,.062),.93,add_h=5e-4,name='mud_splatter')
else: mud(t,1.,.78,.66,SO,9e-4)
hay=(1-ss(.0,.0010,np.abs(((X*.6+Y*.8)%.05)-.025)))*0
t.dust(clean,.62,(.40,.30,.19),low=.45)
finish(t,out,'Tractor_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
