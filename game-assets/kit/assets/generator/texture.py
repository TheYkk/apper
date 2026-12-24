import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=3); BRAND='TARNFELD'
ORANGE=hexc('#c8420c'); M=t.mat
# 1. base coats --------------------------------------------------------------
t.paint(M('body_paint'),ORANGE,.33,var=.05); fade=ss(.3,1,t.up)*ss(.35,.7,t.noise(4,3,5))*M('body_paint'); t.lay(fade*.28,(.70,.24,.09),.5)
t.paint(M('frame_paint'),(.022,.023,.025),.42,peel=4e-5); t.paint(M('black_paint'),(.025,.025,.026),.36)
t.base(M('panel_dark'),(.030,.032,.036),.46,0,grain=4e-5,grain_f=900)
t.cast(M('cast_alu')); 
t.base(M('zinc'),(.62,.60,.54),.34,1,var=.12,hue=(.66,.56,.36),part_var=.12); t.base(M('aluminium'),(.72,.72,.72),.36,1,var=.05)
t.base(M('steel_dark'),(.23,.23,.24),.44,1,var=.18,grain=5e-5,hue=(.20,.15,.11)); t.base(M('brass'),(.62,.42,.17),.36,1,var=.15,hue=(.30,.18,.07),part_var=.1)
t.base(M('black_plastic'),(.022,.022,.023),.52,0,grain=6e-5,grain_f=1100,part_var=.15); t.base(M('grey_plastic'),(.32,.32,.30),.48); t.base(M('blue_plastic'),hexc('#0f3f8c'),.42,grain=3e-5,grain_f=1000)
t.base(M('red_plastic'),hexc('#a81410'),.40); t.base(M('yellow_plastic'),hexc('#d99a08'),.44,grain=3e-5); t.base(M('rubber'),(.018,.018,.018),.78,0,var=.2,grain=7e-5,grain_f=800); t.base(M('rope'),(.42,.36,.24),.9,grain=2e-4,grain_f=700)
t.base(M('ceramic'),(.80,.78,.72),.14); t.base(M('gauge_face'),(.78,.77,.72),.30)
for n,c in(('green',(.02,.55,.08)),('amber',(.75,.28,.02)),('red',(.55,.02,.015))): t.lay(M('led_'+n),c,.12)
# exhaust: heat tint by distance from the head, then heavy rust
ex=M('exhaust','heat_shield'); t.base(ex,(.42,.40,.38),.42,1,var=.15,grain=5e-5)
d=np.linalg.norm(t.P-np.array([.10,.155,.26],f32),axis=1)+(t.noise(18,3,6)-.5)*.06
for a,b,c in((.0,.07,(.30,.27,.26)),(.05,.11,(.16,.20,.34)),(.09,.15,(.30,.17,.30)),(.13,.22,(.50,.33,.14))): t.lay(ss(a-.02,a+.01,d)*(1-ss(b-.02,b+.02,d))*M('exhaust')*.75,c,.34)
# 2. relief details -----------------------------------------------------------
if setn=='body':
    a=Art(80,16); a.text(40,8,BRAND,11); 
    for y in(-1,1): t.decal(a.im,(-.075,0,.51),(0,0,1),(0,1,0),.17,emboss=6e-4,m=t.part('tank_up')); break
    w=M('frame_paint')&t.part('weld'); t.H+=w*np.sin(np.arctan2(t.P[:,2]-np.where(t.P[:,2]>.2,.415,.037),t.P[:,0]-np.sign(t.P[:,0])*np.where(t.P[:,2]>.2,.335,.300))*26)*2.2e-4
else:
    a=Art(60,60); a.circ(30,30,24,outline='#fff',lw=1.2); a.text(30,30,'TF',20); t.decal(a.im,(.180,-.150,.355),(0,0,1),(0,1,0),.045,emboss=5e-4,m=t.part('airbox'))
    a=Art(70,20); a.text(35,10,'OHV 389',14); c,s_=math.cos(math.radians(58)),math.sin(math.radians(58)); t.decal(a.im,(.140,.055+.141*s_,.225+.141*c),(0,s_,c),(0,-c,s_),.058,emboss=7e-4,m=t.part('valve_cover'),depth=.02)
    # cooling passage discolouration on the cylinder
    t.lay(t.part('(cyl_|head_)')*ss(.4,.7,t.noise(20,4,8))*.35,(.23,.19,.15),.6)
# 3. decals (go under the wear) ----------------------------------------------
if setn=='body':
    a=Art(210,44); a.text(6,18,BRAND,25,'#f4efe4',anchor='lm'); a.rect(6,35,120,2.2,'#f4efe4'); a.text(132,36,'INDUSTRIAL POWER',7.5,'#f4efe4',anchor='lm')
    tu=t.part('tank_up')
    for sg in(-1,1): t.decal(a.im,(sg*.115,sg*.2,.4665),(0,sg,0),(0,0,1),.215,.045,m=tu,rough=.3,height=5e-5,wear=.40,depth=.02)
    a=Art(100,44); a.text(98,16,'TF 6500 E',19,'#f4efe4',anchor='rm'); a.text(98,35,'6.5 kVA  230 / 400 V',8,'#f4efe4',anchor='rm')
    for sg in(-1,1): t.decal(a.im,(-sg*.170,sg*.2,.4665),(0,sg,0),(0,0,1),.100,.045,m=tu,rough=.3,height=5e-5,wear=.40,depth=.02)
    # tank side stripes
    a=Art(200,30)
    for i in range(9): a.poly([(10+i*21,26),(22+i*21,26),(34+i*21,4),(22+i*21,4)],'#15161a')
    for sg in(-1,1): t.decal(a.im,(sg*.28,0,.468),(sg,0,0),(0,0,1),.24,.034,m=tu,rough=.38,wear=.42,depth=.02)
    # warning sticker + fuel label on tank top
    a=Art(92,46,bg='#f0ede2'); a.rect(0,0,92,46,outline='#111',lw=.8); a.rect(0,0,92,11,'#d8690a'); a.text(46,5.7,'WARNING',8,'#111'); a.warn(13,29,11,kind='bolt'); 
    for i,s_ in enumerate(['Never run indoors. Exhaust contains','poisonous carbon monoxide gas.','Stop engine and let it cool before','refuelling. Keep flames away.','Earth the frame before connecting','any load. Read the manual first.']): a.text(27,14.5+i*5,s_,4.2,'#111','BarlowCondensed-Medium','lm')
    t.decal(a.im,(.140,-.115,.51),(0,0,1),(0,1,0),.092,m=tu,rough=.35,height=1.0e-4,wear=.27)
    a=Art(60,60); a.d.arc([4*12,4*12,56*12,56*12],200,340,fill='#f4efe4',width=60); a.text(30,40,'UNLEADED 95 / 98',6.5,'#f4efe4'); a.text(30,49,'MAX 25 L',6.5,'#f4efe4'); t.decal(a.im,(.170,.075,.51),(0,0,1),(0,1,0),.075,m=tu,rough=.3,wear=.38)
    # silk screened control panel: art in panel millimetres, origin top left
    a=Art(354,236,10); px=lambda X:(X+.115+.177)*1000; pz=lambda Z:(.236+.118-Z)*1000; W='#e9e6da'; O='#e2560f'
    a.rect(5,5,344,226,outline=W,lw=.7,r=4); a.rect(px(-.30)+10,pz(.243),208,87,outline=W,lw=.4,r=3); a.rect(px(-.036),pz(.206),94,70,outline=W,lw=.4,r=3)
    T=lambda X,Z,s_,z=4.6,c=W,an='mm':a.text(px(X),pz(Z),s_,z,c,anchor=an)
    T(-.250,.3265,'VOLTAGE',5.2); T(-.170,.3225,'HOURS',5.2); T(-.085,.3225,'CIRCUIT BREAKERS',5.2); [T(-.115+i*.03,.2595,s_,4.4) for i,s_ in enumerate(('16A','16A','32A'))]
    T(.032,.3215,'ENGINE',5.2); T(.010,.303,'OFF',4.2); T(.032,.3125,'ON',4.2); T(.054,.303,'START',4.2)
    for i,s_ in enumerate(('RUN','LOAD','OIL')): T(-.020+i*.018,.2475,s_,3.8)
    T(-.220,.2225,'230 V~  50 Hz',5.4); T(-.100,.2305,'400 V 3N~ 32A',5.0); T(-.009,.198,'12 V  8.3 A',5); T(-.022,.150,'+',8,O); T(.004,.150,'-',8); T(.042,.198,'EARTH',5)
    X=px(.042);Y=pz(.146); [a.line([(X-r,Y+i*1.6),(X+r,Y+i*1.6)],W,.6) for i,r in enumerate((4,2.6,1.2))]; a.line([(X,Y-3),(X,Y)],W,.6)
    a.rect(px(-.215),pz(.2600),92,7.5,O); a.text(px(-.169),pz(.2565),'TARNFELD  TF 6500 E',6,'#111')
    a.warn(px(.032),pz(.232),7,kind='bolt'); 
    t.decal(a.im,(-.115,-.236,.236),(0,-1,0),(0,0,1),.354,.236,m=t.part('panel_face'),rough=.40,height=4e-5,wear=.27,depth=.01)
    # dials
    a=Art(54,54,20,'#e6e2d3'); 
    for i in range(31):
        an=math.radians(225-i*9); r=21; q=16.5 if i%5==0 else 18.6; a.line([(27+q*math.cos(an),27-q*math.sin(an)),(27+r*math.cos(an),27-r*math.sin(an))],'#c01810' if i>=25 else '#151515',.7 if i%5==0 else .35)
        if i%5==0: a.text(27+12.6*math.cos(an),27-12.6*math.sin(an),str(i*10),4.2,'#151515')
    a.text(27,38,'V~',6,'#151515'); a.text(27,44,'CL 2.5',2.6,'#151515'); t.decal(a.im,(-.250,-.2405,.285),(0,-1,0),(0,0,1),.0536,m=t.part('gauge_dial'),rough=.12)
    a=Art(44,44,20,'#e6e2d3'); a.d.arc([5*20,5*20,39*20,39*20],200,340,fill='#151515',width=16); a.d.arc([5*20,5*20,39*20,39*20],200,230,fill='#c01810',width=44); a.text(9,29,'E',6,'#c01810'); a.text(35,29,'F',6,'#151515'); a.text(22,32,'FUEL',4.6,'#151515'); t.decal(a.im,(.045,0,.514),(0,0,1),(0,1,0),.043,m=t.part('fuel_gauge_dial'),rough=.12)
    a=Art(36,14,20,'#08090a'); [a.rect(1.2+i*5.7,2,5.1,10,'#1b1c1e' if i<5 else '#d8d4c6') for i in range(6)]; [a.text(3.8+i*5.7,7.2,c,7,'#efece0' if i<5 else '#c01810','ShareTechMono') for i,c in enumerate('014827')]; t.decal(a.im,(-.170,-.2415,.296),(0,-1,0),(0,0,1),.036,m=t.part('hour_meter'),rough=.1,depth=.006,cosmin=.8)
    a=Art(62,27,24); a.rect(1,1,60,25,outline='#1a1a1a',lw=.5,r=1.5); a.rect(1,1,60,6,'#1a1a1a',r=1.5); a.text(31,4,BRAND+' GENERATING SET',4,'#d8d8d4')
    for i,(k,v) in enumerate((('MODEL','TF 6500 E'),('SERIAL','TF65-204817'),('POWER','6.5 kVA cos 0.8'),('MASS','84 kg   IP23M'))): a.text(10,10+i*4.4,k,3.2,'#1a1a1a','BarlowCondensed-Medium','lm'); a.text(24,10+i*4.4,v,3.3,'#1a1a1a','ShareTechMono','lm')
    t.decal(a.im,(-.018,-.237,.1335),(0,-1,0),(0,0,1),.062,m=t.part('data_plate'),rough=.55,metal=.2,height=-4e-5)
    a=Art(100,42,bg='#15161a'); a.rect(0,0,100,42,outline='#e9e6da',lw=.8); a.text(5,14,'13 HP',18,'#e9e6da',anchor='lm'); a.text(5,31,'389 cc  OHV',10,'#e2560f',anchor='lm'); a.warn(80,24,15,kind='hot'); t.decal(a.im,(.280,.053,.290),(1,0,0),(0,0,1),.100,m=t.part('shroud_neck'),rough=.3,height=1e-4,wear=.36,depth=.01)
    a=Art(60,60); a.d.arc([5*12,5*12,55*12,55*12],-60,200,fill='#e9e6da',width=30); a.poly([(48,8),(58,20),(42,22)],'#e9e6da'); a.text(30,30,'PULL',13,'#e9e6da'); t.decal(a.im,(.319,0,.200),(1,0,0),(0,0,1),.056,m=t.part('recoil_hub$'),rough=.3,wear=.4)
    a=Art(120,30); a.text(60,15,'UNIT 07',26,'#e9e6da','SairaStencilOne'); t.decal(a.im,(-.02,-.205,.367),(0,0,1),(0,1,0),.12,m=t.part('panel_box'),rough=.6,wear=.38); t.decal(a.im,(.075,-.205,.30),(1,0,0),(0,0,1),.055,m=t.part('panel_box'),rough=.6,wear=.38); t.decal(a.im,(-.115,-.170,.250),(0,1,0),(0,0,1),.22,m=t.part('panel_box'),rough=.6,wear=.38)
else:
    a=Art(50,26,20); a.rect(1,1,48,24,outline='#1a1a1a',lw=.5,r=1.5); a.text(25,7,'TF-389 ENGINE',6,'#1a1a1a'); a.text(25,14,'9.6 kW / 3600 rpm',4.4,'#1a1a1a'); a.text(25,20,'No 389-0077431',4.2,'#1a1a1a','ShareTechMono'); t.decal(a.im,(.142,-.1075,.205),(0,-1,0),(0,0,1),.05,m=t.part('eng_plate'),rough=.55,metal=.2,height=-4e-5)
    a=Art(70,34,bg='#f0ede2'); a.rect(0,0,70,34,outline='#111',lw=.7); a.text(35,7,'AIR FILTER',8,'#111'); [a.text(35,15+i*6,s_,4.4,'#111','BarlowCondensed-Medium') for i,s_ in enumerate(('Clean every 50 h, sooner in dust.','Replace every 200 h.','Never run without filter.'))]; t.decal(a.im,(.205,-.135,.356),(0,0,1),(0,1,0),.05,m=t.part('airbox$'),rough=.35,height=1e-4,wear=.4)
    a=Art(60,60); a.warn(30,34,28,kind='hot'); t.decal(a.im,(-.02,.185,.343),(0,0,1),(0,1,0),.035,m=t.part('muffler$'),rough=.5,metal=0,wear=.38)
print('base+decals %.1f'%(time.time()-t0),flush=True)
# 4. wear --------------------------------------------------------------------
z=t.P[:,2]; low=1-ss(.02,.16,z)
hand=np.clip(t.near((.387,0,.404),.12)+t.near((-.387,0,.404),.12)+t.near((.17,0,.52),.09)+t.near((.03,-.24,.29),.06),0,1)
bp=M('body_paint'); t.chips(bp,.56,primer=(.30,.29,.27),rust=.55,flat=.2,bias=hand*.06)
t.chips(M('frame_paint'),.54,primer=(.10,.035,.02),rust=.8,flat=.22,bias=low*.10+ss(.52,.55,z)*.07)
t.chips(M('black_paint','panel_dark'),.40,primer=(.20,.20,.20),rust=.4,flat=.0)
sc=t.scratches(300,1,5,.84); fp=bp|M('panel_dark'); t.lay(sc*fp*.55,t.C*1.35+.05,.55,add_h=-2.5e-5,name='scratches'); t.lay(t.scratches(420,2,4,.84)*M('frame_paint','black_paint')*.6,(.12,.12,.12),.5,add_h=-2e-5,name='scratches')
pl=M('black_plastic','grey_plastic','blue_plastic','red_plastic','yellow_plastic','rubber'); t.lay(pl*t.edge*(.25+.6*t.noise(60,4,20)),t.C*1.5+.045,.36,name='edge_polish'); t.lay(pl*t.scratches(380,4,5,.80)*.5,t.C*1.4+.05,.6,add_h=-2e-5,name='scratches')
mt=M('cast_alu','zinc','steel_dark','aluminium','brass'); t.lay(mt*t.edge*(.3+.6*t.noise(50,3,21)),t.C*1.45+.05,.27,1,name='edge_polish'); t.lay(mt*t.scratches(340,5,5,.79)*.55,t.C*1.35+.04,.30,add_h=-2e-5)
r=ss(.60,.74,t.noise(30,5,22)+t.crev*.16+low*.12+(t.rnd-.5)*.18); t.rust(r*M('zinc')*.8,.08); t.rust(ss(.50,.68,t.noise(26,5,23)+t.crev*.15)*M('steel_dark')*.75,.09)
t.lay(M('cast_alu')*ss(.60,.72,t.noise(34,5,24)+t.crev*.12)*.55,(.62,.61,.58),.8,.25,add_h=3e-5,name='oxide')
xr=ss(.40,.62,t.noise(14,5,25)+t.crev*.2+t.edge*.10+ss(.1,.3,d)*.14); t.rust(xr*M('exhaust')*.92,.10); t.rust(ss(.52,.68,t.noise(20,5,26)+t.edge*.12)*M('heat_shield')*.85,.10)
soot=t.near((-.262,.178,.262),.055); t.lay(soot*(.5+.6*t.noise(60,3,27))*.95,(.006,.006,.006),.95,0,name='soot')
rl=t.part('tank|frame|panel_box|cross'); t.runs(rl,(.13,.052,.02),.42,80,.045,name='rust_runs'); t.runs(bp,(.10,.085,.06),.40,55,.05,.7,seed=9,name='water_runs')
print('wear %.1f'%(time.time()-t0),flush=True)
# 5. dirt --------------------------------------------------------------------
t.smudges(1,.11); t.grime(1-.5*M('gauge_face','panel_dark'),.80)
if setn=='engine': t.oil([((.185,-.133,.150),.035,.10),((.105,-.12,.117),.03,.05),((.14,.17,.27),.05,.13),((.228,0,.12),.05,.05),((.15,-.09,.24),.03,.10),((.10,.0,.11),.06,.04)],1,.85)
else: t.oil([((.195,-.03,.073),.07,.05),((.17,.045,.511),.030,0),((.195,.10,.073),.06,.05)],1,.7)
t.lay(t.near((.17,.0,.511),.11)*ss(.45,.62,t.noise(30,5,28))*t.up*bp*.35,(.16,.10,.05),.25,name='fuel_stain'); t.dust(1-.55*M('gauge_face'),.60,low=.12)
gl=M('gauge_face'); t.R[gl]=np.minimum(t.R[gl],.35)
for n,c in(('green',(.05,1.,.15)),): t.Em[M('led_'+n)]=c
t.save(out,'Generator_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
