import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../home_common'))
from homewear import *
t=start('Printer',113,{'shell':2.0,'parts':2.6}); setn=t.setn; M=t.mat; Pt=t.part; prep(t); X,Y,Z=t.P.T; rg=np.random.default_rng(6)
F=-.21; B=.22; NAVY='#1d2f4f'; INKG='#3a3c42'; an=math.atan2(.3715-.317,.070); ca,sa=math.cos(an),math.sin(an); MX,MZ=F-.031,(.317+.3715)/2
PNN=(0,-sa,ca); PU=(0,ca,sa); PP=lambda x,s,n=.003:(x,MX+s*ca-n*sa,MZ+s*sa+n*ca); PS=(Y-MX)*ca+(Z-MZ)*sa
def PD(rx,im,x,s,w,h,n=.004,**k): D(t,rx,im,PP(x,s,n),w,h,n=PNN,up=PU,**k)
# ======================================================================= 1 base
metals(t,galv=((.56,.58,.59),.40,.10,(.44,.46,.48)),badge=((.62,.62,.62),.26,.04,None),accent_wire=((.10,.30,.62),.25,.03,None))
plastics(t,dict(abs_beige=('#cbc3ae',.46,0),abs_dark=('#55534e',.48,0),abs_grey=('#8f8d86',.42,0),black=('#080808',.9),black_plastic=('#17171a',.40,4e-5),rubber=('#1a1918',.8,6e-5),accent_blue=('#2d6ea8',.34,2e-5),accent_green=('#3f9a5e',.34,2e-5),key_light=('#d9d4c4',.36,2e-5),key_lit=('#cfe8c8',.36,2e-5),key_green=('#2f9a52',.30,2e-5),key_red=('#c2352a',.30,2e-5),
    lcd=('#18241c',.08,0),led_green=('#0c3a16',.12,0),led_amber=('#5a3206',.12,0),led_off=('#23301f',.14,0),label=('#efece2',.42,0),sheet=('#f3f1ea',.88,0),paper_ream=('#efede6',.90,0),note_yellow=('#f1d95a',.86,0),stapler_red=('#a81d1a',.20,2e-5),window_dark=('#17181a',.10,0),cord_black=('#171718',.5,4e-5),plug_black=('#141415',.35,3e-5),cable_blue=('#2a5fa8',.45,3e-5),plug_clear=('#b9bfbf',.14,0)))
ab=M('abs_beige','abs_dark','abs_grey'); abs_grain(t,ab,6.5e-5,560); q,i_=t.cells(900,20); t.H-=ab*(1-ss(.18,.36,q))*3.2e-5; brush(t,M('galv'),0,.4); screws(t,'side_scr',.0028,.0005,'cross'); screws(t,'back_scr',.0022,.0005,'hex'); screws(t,'port_scr',.0013,.0003,'cross')
# subtle moulding marks: gate spots and parting line on long shells
be=M('abs_beige'); yellowing(t,be,.62,(.58,.46,.27)); yellowing(t,M('abs_grey','key_light'),.35)
rm=M('paper_ream'); 
if rm.any(): t.C*=(1-rm*(t.up<.5)*.30*t.noise(3000,1,21,sq=(.01,.01,1)))[:,None]; t.H+=rm*(t.up<.5)*(t.noise(3000,1,21,sq=(.01,.01,1))-.5)*1.4e-4
if setn=='parts':
    # =================================================================== 2 art: panel
    a=img(464,80,(0,0,0,0),16); x_=lambda x:(x+.232)*1000; y_=lambda s:40-s*1000; W='#f1eee2'
    a.rect(2,2,460,76,None,'#e8e4d6',.35,r=4); a.rect(x_(.036),3.5,64,73,'#6f6d67',r=3); a.rect(x_(.112),3.5,117,73,'#7b7972',r=3)
    for i,q in enumerate(('COPY','SCAN','FAX')): a.text(x_(-.190+i*.0275),y_(.0235)-8.9,q,4.2,W)
    for i,q in enumerate(('2-SIDED','ZOOM','DARKER')): a.text(x_(-.190+i*.0275),y_(-.003)+9.2,q,4.0,W)
    for x,q in((-.190,'READY'),(-.170,'JAM'),(-.150,'DATA')): a.text(x_(x),y_(-.0270)+5.6,q,3.6,W)
    a.text(x_(.172),y_(.0245)-13.5,'STOP',4.4,W); a.text(x_(.172),y_(-.0110)+21.4,'START',5,W); a.text(x_(.133),y_(.022)-8.2,'CLEAR',3.8,W); a.text(x_(.133),y_(0)+8.6,'TONER',3.8,W); a.text(x_(.023),y_(.004)-21,'MENU',4,W); a.text(x_(.023),y_(.004)+21.5,'SELECT',4,W)
    outline(a,x_(-.060),y_(.0360),'PaperMule 3200',6.6,W,AUD,W,.05); [a.line([(x_(.205)+k*3,8),(x_(.205)+k*3+6,72)],'#e07b1c' if k%3==0 else '#5d5b55',1.3) for k in range(6)]
    PD('panel_face',a,0,0,.464,.080,.0012,rough=.42,height=2e-5,wear=.08,depth=.004,name='panel_print')
    a=img(96,38,'#b9d6a4',26); G='#1b2a16'; a.rect(0,0,96,7.4,G); a.text(3,3.8,'! PAPER JAM  E-13',5,'#b9d6a4',MONO,'lm'); a.text(93,3.8,'14:52',4.6,'#b9d6a4',MONO,'rm'); [a.text(3,12.4+i*5.6,q,4.3,G,MONO,'lm') for i,q in enumerate(('Open front door.','Pull sheet out','slowly. No kicking.'))]; a.line([(1,29.6),(95,29.6)],G,.35); [a.text(12+i*24,33.8,q,3.9,G,MONO) for i,q in enumerate(('HELP','RETRY','COPIES','MORE'))]
    a.rect(66,12,24,13,None,G,.6); a.rect(64,8.8,28,3.2,None,G,.6); a.line([(70,17),(74,20),(70,22),(76,24)],G,1); a.poly([(82,17),(88,20),(82,23)],G); g=np.asarray(a.im).copy(); s=a.k; g[::3,:,:3]=(g[::3,:,:3]*.90).astype(np.uint8); g[:,::3,:3]=(g[:,::3,:3]*.90).astype(np.uint8); PD('lcd$',Image.fromarray(g),-.060,.004,.094,.036,.0026,rough=.08,depth=.006,emis=.40,name='lcd')
    for i in range(12): q='123456789*0#'[i]; a=img(15,11.2,ppm=34); a.text(7.5,4.6 if q not in'*#' else 5.6,q,6.6,INKG); q in'23456789' and a.text(7.5,9.1,('ABC','DEF','GHI','JKL','MNO','PQRS','TUV','WXYZ')[int(q)-2],2.5,INKG,MED); PD(f'num_{i:02d}',a,.050+(i%3)*.0190,.0265-(i//3)*.0165,.015,.0112,.005,rough=.38,wear={4:.3,1:.26,9:.3}.get(i,.12),name='key_print')
    ic=img(15.5,15.5,ppm=34); a=ic; a.poly([(6.2,4.4),(11.2,7.75),(6.2,11.1)],W); PD('key_start$',a,.172,-.0110,.022,.022,.007,rough=.32,name='key_print'); a=img(12,12,ppm=34); a.rect(3.8,3.8,4.4,4.4,W); PD('key_stop$',a,.172,.0245,.014,.014,.007,rough=.32,name='key_print')
    a=img(33,33,ppm=30); [a.poly([(16.5+13.8*C_(q),16.5+13.8*S_(q)),(16.5+10.8*C_(q+.13),16.5+10.8*S_(q+.13)),(16.5+10.8*C_(q-.13),16.5+10.8*S_(q-.13))],INKG) for q in(0,1.5708,3.1416,4.712)]; a.text(16.5,16.8,'OK',5,INKG); PD('nav_',a,.023,.004,.033,.033,.005,rough=.36,name='key_print')
    for i,k in enumerate(('A','S','F')):
        a=img(23.5,12,ppm=30); 
        if i==0: a.rect(8,2.4,5.6,7,None,INKG,.6); a.rect(10,3.6,5.6,7,'#cfe8c8',INKG,.6)
        elif i==1: a.rect(6,5,11.5,4,None,INKG,.6); a.line([(6,4),(17.5,2.6)],INKG,.7)
        else: a.rect(7,4,9.5,5.5,None,INKG,.6); a.line([(8.6,4),(8.6,2.2),(14.8,2.2),(14.8,4)],INKG,.6)
        PD(f'mode_{i}',a,-.190+i*.0275,.0235,.0235,.012,.005,rough=.36,name='key_print')
    for i,q in enumerate(('1 > 2','100%','+ / -')): a=img(23.5,12,ppm=30); a.text(11.7,6.2,q,5.4,INKG); PD(f'fn_{i}',a,-.190+i*.0275,-.003,.0235,.012,.005,rough=.36,name='key_print',wear=.1)
    for i,q in enumerate(('C','T')): a=img(18,11,ppm=30); a.text(9,5.7,q,6,INKG); PD(f'aux_{i}',a,.133,.022-i*.022,.018,.011,.005,rough=.36,name='key_print')
    t.Em[M('led_amber')]=(1.,.42,.03); t.Em[Pt('mode_0')&(t.N[:,2]>.3)]=(.10,.32,.10)
    # ---- badge, note, plates, tray labels
    a=img(90,18,ppm=24); fit(a,45,9.2,'PaperMule',11.5,NAVY,AUD,76,'mm'); a.rect(1,1,88,16,None,NAVY,.45,r=2.4); D(t,'front_logo',a,(-.198,F-.0008,.148),.090,.018,rough=.4,metal=.3,height=-1.2e-4,wear=.07,name='badge_engraving')
    a=img(76,76,'#f1d95a',18); a.text(38,15,'if it JAMS:',15,'#1b2f7a',PEN); a.text(38,31,'1. breathe',14,'#1b2f7a',PEN); a.text(38,45,'2. open door',14,'#1b2f7a',PEN); a.text(38,59,'3. do NOT kick',14,'#b01818',PEN); a.text(58,70,'- Priya, IT',10,'#1b2f7a',PEN); a.rect(0,0,76,10,(205,175,45,80)); D(t,'note_a',a,(.212,F-.0002,.233),.078,.078,up=(-.07,0,1),rough=.86,name='note')
    for k,(z,dy,q) in enumerate(((.020,0,'2  LETTER'),(.072,.075,'1  A4'))): a=img(52,16,'#efece2',22); fit(a,26,8.3,q,9.5,INKG,w=46,anchor='mm'); a.rect(1,1,50,14,None,INKG,.4,r=1.2); D(t,f'tray{k}_label',a,(-.168,F-dy-.0085,z+.026),.052,.016,rough=.4,wear=.06,name='labels')
    D(t,'back_rating',plate_art(90,58,'PAPERMULE OFFICE SYSTEMS',(('MODEL','PM 3200 MFP'),('SERIAL','PM32-98-021774'),('INPUT','120 V~ 60 Hz 8.5 A'),('LASER','CLASS 1'),('MASS','31 kg')),bg='#efece2'),(-.140,B+.002,.245),.090,.058,n=BK,rough=.42,wear=.06,name='labels')
    D(t,'back_warn',warnlabel('HOT FUSER 190 C',('Let it cool 30 minutes.','Unplug before service.'),80,40,kind='hot'),(.040,B+.002,.262),.080,.040,n=BK,rough=.4,wear=.08,name='labels'); a=img(110,60,ppm=16); [a.text(x,y,q,4.6,'#17171a') for x,y,q in((55,6,'PARALLEL'),(85,54,'10BASE-T'),(30,54,'USB'))]; D(t,'port_plate',a,(-.010,B+.0024,.190),.110,.060,n=BK,rough=.4,wear=.06)
    a=img(60,10,ppm=24); a.text(30,5,'STRONGARM 26/6',6.2,'#e9dcc0',AUD); an2=math.radians(-62); sd=np.array([C_(an2),S_(an2),0]); [D(t,'stapler_top',a,tuple(np.array([-.176,.020,.4680+.030])+sg*sd*.0125),.055,n=tuple(sg*sd),rough=.3,metal=.2,wear=.12) for sg in(-1,1)]
    # ---- printed pages
    def body(a,x,y,w,n,step,col='#4a4a50',seed=0):
        r=np.random.default_rng(seed)
        for i in range(n):
            q=x
            while q<x+w*(1 if i%5!=4 else .6): l=r.uniform(2,8.5); a.rect(q,y+i*step,min(l,x+w-q),step*.36,col); q+=l+1.3
    a=img(210,205,'#f3f1ea',12); a.rect(12,10,186,12,NAVY); a.text(18,16.2,'WEEKLY OUTPUT REPORT',9,'#f3f1ea',anchor='lm'); body(a,12,30,186,9,5.2,seed=1); a.rect(12,84,88,62,None,'#4a4a50',.4); [a.rect(18+i*13,142-h,8.5,h,c) for i,(h,c) in enumerate(((22,NAVY),(31,NAVY),(28,NAVY),(44,NAVY),(39,NAVY),(8,'#c2352a')))]; a.text(56,89,'pages per day',5.6,'#222'); body(a,108,86,90,11,5.4,seed=2); a.text(150,152,'week 6 = the jam',12,'#b01818',PEN); body(a,12,160,186,7,5.4,seed=3)
    im=np.asarray(a.im).copy(); im[:,int(148*12):int(150*12),:3]=(im[:,int(148*12):int(150*12),:3]*.80).astype(np.uint8); a4=Image.fromarray(im); r_=math.radians(-2.6); D(t,'out_sheet_4',a4,(-.002,-.0925,.245),.208,.203,n=(0,-.15,.99),up=(math.sin(-r_),math.cos(r_),0),depth=.05,rough=.86,name='print')
    a=img(210,205,'#f3f1ea',10); body(a,12,14,186,33,5.4,seed=5); [D(t,f'out_sheet_{i}',a,(0,-.082,.24),.208,.203,n=(0,-.15,.99),up=(0,1,0),depth=.05,rough=.86,name='print') for i in range(4)]
    a=img(135,60,'#f3f1ea',14); body(a,8,8,119,9,5.6,seed=8); a.rect(8,4,52,3.4,'#26262a'); [a.line([(rg.uniform(0,135),0),(rg.uniform(0,135),60)],(60,60,64,90),rg.uniform(.5,1.4)) for _ in range(3)]; D(t,'jam_page',a,(.0985,F-.030,.178),.135,.060,depth=.06,cosmin=.05,rough=.86,name='print'); jp=Pt('jam_page'); t.lay(jp*ss(.45,.62,t.noise(26,4,22,sq=(3,1,.2)))*.6,(.05,.05,.055),.9,name='toner_smear')
    ta=math.radians(9); n9=(-math.sin(ta),0,math.cos(ta)); cA=np.array([-.100,.015,.416])+np.array([C_(ta),0,S_(ta)])*.150+np.array(n9)*.013; a=img(205,297,'#f3f1ea',10); a.text(16,22,'Lost: grey office cat',15,'#1a1a1e',anchor='lm'); a.text(16,36,'answers to TONER',10,'#1a1a1e',MED,'lm'); a.rect(38,48,130,112,'#d9d7cf','#1a1a1e',.8)
    a.poly([(66,100),(70,62),(88,80),(118,80),(136,62),(140,100)],'#4a4a50'); a.circ(103,106,37,'#4a4a50'); [a.circ(x,102,7,'#e9e4c0') or a.circ(x,102,3,'#111') for x in(89,117)]; a.poly([(98,114),(108,114),(103,120)],'#c98f8f'); [a.line([(103+s*10,118+k*3),(103+s*46,113+k*7)],'#e8e6df',.6) for s in(-1,1) for k in range(3)]; a.d.arc([95*10,116*10,103*10,128*10],0,180,fill='#111',width=6); a.d.arc([103*10,116*10,111*10,128*10],0,180,fill='#111',width=6)
    body(a,16,172,172,10,7,seed=9); a.text(102,254,'REWARD: 1 box of donuts',14,'#1a1a1e'); a.text(118,278,'40 copies pls!!',19,'#b01818',PEN); D(t,'adf_sheet_4',a,tuple(cA),.205,.297,n=n9,up=(-C_(ta),0,-S_(ta)),depth=.02,rough=.86,name='print')
    paperfibre(t,M('sheet','paper_ream','note_yellow'))
if setn=='shell':
    a=img(120,120,ppm=14); K='#5d5a52'; a.rect(20,30,34,46,None,K,1.2,r=2); [a.line([(26,40+i*7),(48,40+i*7)],K,1) for i in range(4)]; a.poly([(66,46),(86,56),(66,66)],K); a.rect(92,34,8,44,None,K,1.2); a.text(60,96,'FACE UP   MAX 50',9,K); D(t,'adf_cover$',a,(.085-.0,.100,.468) if 0 else (-.172,.108,.468),.075,n=(0,0,1),up=(0,1,0),rough=.5,height=-6e-5,wear=.12,name='pictogram')
    a=img(70,34,'#efece2',16); a.rect(0,0,70,8.5,NAVY); a.text(35,4.5,'ASSET TAG',6,'#efece2'); barcode(a,5,11,60,20,7); D(t,'engine_shell',a,(.250,-.130,.272),.060,n=(1,0,0),rough=.35,height=1e-4,wear=.14,name='labels'); D(t,'engine_shell',warnlabel('MOVING PARTS',('Keep ties, hair and','lanyards clear.'),80,40),(-.250,-.060,.270),.070,n=(-1,0,0),rough=.36,height=1e-4,wear=.17,name='labels')
    a=img(80,46,'#2c7a4c',14); a.text(40,14,'THINK',15,'#f3f1ea',f2('Bungee')); a.text(40,30,'before you print',8.5,'#f3f1ea'); a.rect(1.6,1.6,76.8,42.8,None,'#f3f1ea',.7,r=2); D(t,'scan_bed',a,(.110,F+.001,.352),.050,rough=.35,height=1e-4,wear=.2,name='labels') if 0 else D(t,'side_door_r',a,(.2525,.075,.196),.058,n=(1,0,0),rough=.35,height=1e-4,wear=.18,rot=2,name='labels')
    a=img(200,40,ppm=12); a.text(100,20,'PULL SHEET THIS WAY',11,'#5d5a52'); a.poly([(24,28),(32,14),(40,28)],'#5d5a52'); D(t,'front_door',a,(-.070,F-.004,.160),.110,rough=.5,height=-4e-5,wear=.12,name='pictogram')
    a=img(60,60,ppm=16); a.circ(30,30,28,'#e07b1c'); a.text(30,26,'HELLO',13,'#fff',f2('Bangers')); a.text(30,41,'my name is JAMMY',6.2,'#fff'); D(t,'lid_plate',a,(.205,-.165,.394),.050,n=(0,0,1),up=(.2,1,0),rough=.35,height=1.2e-4,wear=.12,name='labels')
# ======================================================================= 3 wear
n=t.noise(20,5,50); t.lay(ab*ss(.80,.95,t.edge*(.55+.8*t.noise(40,4,51)))*.8,t.C*1.25+.05,.34,name='edge_polish'); sg_=t.scratches(300,2,6,.82); t.lay(sg_*ab*.42,t.C*1.3+.03,.55,add_h=-2.4e-5,name='scratches'); t.lay(t.scratches(210,7,4,.86)*ab*.45,(.10,.095,.09),.6,name='scuffs')
wear_plastic(t,M('black_plastic','rubber','accent_blue','accent_green','key_light','key_green','key_red','stapler_red','cord_black','cable_blue','plug_black'),.4,.35); wear_metal(t,M('galv','zinc','screw','steel','nickel','badge'),.35,.35,.84); rusty(t,M('galv','zinc','screw','steel'),.66,.7); st=M('stapler_red'); t.chips(st,.42,primer=(.20,.19,.18),metal_c=(.5,.5,.49),rust=.3,flat=-.10)
# ======================================================================= 4 use: hands, toner, dust
HG=(.17,.125,.075); TN=(.018,.018,.021)
if setn=='shell':
    lid=Pt('(lid_|scan_bed)'); hz=np.exp(-((X+.14)/.10)**2)*np.exp(-((Y-F)/.045)**2); t.lay(lid*hz*ss(.3,.65,n)*.55,HG,.42,name='hand_grease'); tr=Pt('tray._front'); hz=np.exp(-(X/.10)**2); t.lay(tr*hz*ss(.3,.62,n)*.55,HG,.42,name='hand_grease'); ac=Pt('adf_(body|cover)'); t.lay(ac*np.exp(-((X+.115)/.03)**2)*np.exp(-((Y-.02)/.09)**2)*ss(.3,.65,n)*.45,HG,.42,name='hand_grease')
    tn=t.noise(34,5,60); bay=Pt('(bay_|front_door|engine_shell)'); near=np.exp(-(np.maximum(np.abs(X)-.13,0)/.05)**2)*np.exp(-((Z-.205)/.045)**2)*(Y<.14); t.lay(bay*near*ss(.45,.76,tn)*.48,TN,.75,name='toner'); drip(t,'front_door',0,.03,.05,.196,.045,TN,.7,31,240,.8,'toner',FR); t.lay(Pt('tray._box')*ss(.5,.75,tn)*.5,TN,.8,name='toner')
    for k in range(5): p=(rg.uniform(-.12,.14),F-.004,rg.uniform(.150,.200)); q=t.near(p,.011); t.lay(bay*q*ss(.35,.6,t.noise(170,3,61+k))*.55,TN,.7,name='toner_fingerprints')
    top=(t.N[:,2]>.9); lp=Pt('(lid_plate|adf_cover$)')*top
    ring=np.abs(np.hypot(X-.120,Y+.150)-.041); t.lay(Pt('lid_plate')*top*(1-ss(.0012,.0036,ring))*ss(.30,.55,t.noise(40,3,66))*.8,(.17,.085,.035),.5,name='coffee_ring'); ring=np.abs(np.hypot(X-.142,Y+.138)-.041); t.lay(Pt('lid_plate')*top*(1-ss(.001,.003,ring))*ss(.40,.6,t.noise(40,3,67))*.6,(.17,.085,.035),.5,name='coffee_ring'); spots(t,lp,70,.86,(.16,.08,.03),.4,.75,2e-5,68,'coffee_drops',.18)
    pen=np.abs(Y+.012+.10*np.sin(X*7+1)-.05); t.lay(Pt('lid_plate')*top*(1-ss(.0004,.0009,pen))*(X>-.05)*(X<.16)*ss(.3,.5,n)*.8,(.03,.05,.22),.5,name='pen_marks')
    for sgn in(-1,1): vt=Pt('engine_shell')*(np.sign(X)==sgn)*np.exp(-((Y-.115)/.075)**2)*np.exp(-((Z-.25)/.04)**2)*(np.abs(X)>.24); t.lay(vt*ss(.3,.62,n)*.5,(.085,.075,.065),.75,name='vent_grime')
    bleed(t,'side_scr','(engine_shell|base_frame)',.03,.004,.4,GR); scuffs(t,Pt('base_frame')*(Z<.06),.8,(.04,.038,.038)); kick=np.exp(-((X+.02)/.05)**2-((Z-.05)/.02)**2); t.lay(Pt('(tray0_front|base_frame)')*kick*ss(.45,.6,t.noise(80,4,69,sq=(.3,1,1)))*.8,(.03,.028,.028),.6,name='shoe_scuffs')
    prints(t,'(scan_bed|lid_plate)',[((rg.uniform(-.22,.0),F+.001,rg.uniform(.34,.37)),FR) for _ in range(9)],3,.6)
else:
    pf=Pt('panel_face'); dd=np.minimum(np.hypot(X-.172,PS+.011)/.035,np.hypot(X-.069,PS)/.05); t.lay(pf*(1-ss(.5,1.3,dd*(.6+.8*n)))*.38,HG,.44,name='hand_grease'); ky=M('key_light','key_green','key_red'); t.lay(ky*ss(.42,.72,t.noise(70,4,62)+t.crev*.4)*.45,(.20,.14,.08),.42,name='hand_grease'); prints(t,'(lcd$|panel_face)',[(PP(rg.uniform(-.1,-.02),rg.uniform(-.02,.03),.002),PNN) for _ in range(7)],3,.7,.008)
    bk_=Pt('(back_|port|inlet)'); lint=ss(.42,.64,t.noise(34,5,65)+.3*t.crev)*bk_; t.lay(lint*.55,(.34,.31,.27),.96,add_h=1.2e-4,name='lint'); fan=np.exp(-((np.hypot(X-.140,Z-.230)-.04)/.02)**2)*Pt('back_panel'); t.lay(fan*ss(.3,.6,n)*.65,(.07,.062,.055),.8,name='vent_grime'); bleed(t,'back_scr','back_panel',.04,.005,.7); ex_=M('rubber')&Pt('exit'); t.lay(ex_*ss(.4,.65,t.noise(90,3,66))*.6,(.45,.44,.42),.8,name='paper_dust')
keep=M('sheet','paper_ream','lcd','note_yellow','led_amber','led_green','label'); finish(t,keep,.66,.34 if setn=='shell' else .16,.05 if setn=='shell' else 0.,gcol=(.040,.034,.027),dcol=(.36,.34,.31))
