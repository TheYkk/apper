import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common'))
from homewear import *
t=start('Laptop',307,{'lid':2.2,'base':2.2}); setn=t.setn; M=t.mat; Pt=t.part; prep(t); X,Y,Z=t.P.T; rg=np.random.default_rng(12)
W=.312; HW=W/2; F=-.1275; B=.1275; ZT=.0290; HY,HZ=B-.0115,.0300; OP=math.radians(-112); OR='#e0741c'; INKW='#cfd0cc'
# closed-lid frame: turn a closed-pose point or direction into the modelled pose
def RD(v): x,y,z=v; return (x,y*C_(OP)-z*S_(OP),y*S_(OP)+z*C_(OP))
def RP(x,y,z): a=RD((x,y-HY,z-HZ)); return (a[0],a[1]+HY,a[2]+HZ)
yy=(Y-HY)*C_(OP)+(Z-HZ)*S_(OP)+HY; zz=-(Y-HY)*S_(OP)+(Z-HZ)*C_(OP)+HZ      # texel position with the lid closed
OUT=RD((0,0,1)); INN=RD((0,0,-1))
def LO(im,x,y,w,h=None,rx='lid_shell',z=.0440,rot=0,upd=-1,**k): D(t,rx,im,RP(x,y,z),w,h,n=OUT,up=RD((0,upd,0)),rot=rot,**k)      # on the outside, readable for people opposite (top edge of the open lid is up)
def LI(im,x,y,w,h=None,rx='lid_bezel',z=.0302,**k): D(t,rx,im,RP(x,y,z),w,h,n=INN,up=RD((0,-1,0)),**k)
# ======================================================================= 1 base
metals(t,badge=((.64,.65,.67),.24,.04,None),hinge_steel=((.33,.33,.35),.36,.10,(.24,.22,.20)),card_steel=((.62,.62,.62),.30,.05,None),screw_black=((.10,.10,.105),.40,.12,None))
plastics(t,dict(mag_black=('#26282b',.50,0),mag_dark=('#1f2023',.56,0),lid_black=('#24262a',.44,0),bezel_black=('#1d1e21',.52,0),black=('#060606',.9),black_gloss=('#0a0b0c',.10,0),key_black=('#1b1c1f',.46,0),key_enter=('#23454f',.44,0),grille_dark=('#121214',.7,0),touchpad=('#2a2c30',.38,0),nub_red=('#c22a20',.72,5e-5),accent_orange=(OR,.42,2e-5),accent_yellow=('#e0b01c',.40,2e-5),rubber=('#161616',.82,6e-5),lcd=('#0a0b0d',.34,0),
    led_green=('#0d4a1c',.14,0),led_amber=('#5a3206',.14,0),led_off=('#23282a',.16,0),led_blue=('#0c2a5a',.14,0),led_white=('#d9dde0',.14,0),tongue_white=('#d6d4cc',.4,0),port_blue=('#2b4d9b',.45,2e-5),label_dark=('#17181a',.42,0),label_green=('#b9cfae',.42,0),stick_shell=('#c9cdd2',.30,2e-5),cord_black=('#141416',.5,4e-5),brick=('#1a1b1d',.50,0)))
mg=M('mag_black','mag_dark','lid_black','bezel_black','brick'); t.H+=mg*(t.noise(900,2,20)-.5)*5.5e-5; t.R+=mg*(t.noise(500,3,21)-.5)*.14; q,i_=t.cells(1500,22); t.lay(mg*(1-ss(.12,.24,q))*.30,t.C*1.7+.012,.42,name='soft_touch_speckle')
sm=M('key_black','key_enter'); t.H+=sm*(t.noise(900,2,23)-.5)*2.5e-5; tp=M('touchpad'); q,i_=t.cells(1250,24); t.H+=tp*(1-ss(.18,.34,q))*3.5e-5; screws(t,'uscr',.0012,.0004,'cross')
hc=M('grille_dark')
if hc.any(): gx=np.sin(X*2*np.pi/.0019); gy=np.sin(Y*2*np.pi/.0019); h_=hc*(t.up>.5)*ss(.30,.62,gx*gy); t.lay(h_,(.002,.002,.002),.95,add_h=-3e-4,name='speaker_holes')
if setn=='lid':
    # ================================================================== the screen: field survey software
    W_,H_=1360,860; im=Image.new('RGB',(W_,H_),'#11181d'); d=ImageDraw.Draw(im); T_=lambda s:font('ShareTechMono',s); BC=lambda s:font('BarlowCondensed-Bold',s); BM=lambda s:font('BarlowCondensed-Medium',s)
    d.rectangle([0,0,W_,40],fill='#e0741c'); d.text((18,20),'TERRAPIN FIELD SURVEY  4.2',font=BC(30),fill='#15100a',anchor='lm'); d.text((W_-18,20),'SITE 14 / RIDGE STATION      BATT 37%      06:52',font=BM(28),fill='#15100a',anchor='rm')
    # terrain contours from noise
    gy,gx=np.mgrid[0:700,0:880].astype(f32); Pn=np.ascontiguousarray(np.stack([gx.ravel()/260,gy.ravel()/260,np.zeros(gx.size,f32)],1).astype(f32)); from propkit import _fbm
    hf=_fbm(Pn,1.,1.,1.,4,91,.45).reshape(700,880); hf=(hf-hf.min())/(np.ptp(hf)); hy,hx=np.gradient(hf); sh=np.clip(.62+(hx-hy)*60,.25,1.15)
    pal=np.array([[24,58,66],[38,92,84],[92,130,78],[176,164,96],[190,126,74],[226,214,196]],f32); k=hf*4.999; i=k.astype(int); fr=(k-i)[...,None]; tm=(pal[i]*(1-fr)+pal[np.minimum(i+1,5)]*fr)*sh[...,None]*.82
    lv=hf*22; gr=np.hypot(hx,hy)*22+1e-5; ln=np.clip(1.2-np.abs(lv-np.round(lv))/gr,0,1); mj=(np.round(lv)%5==0); tm=tm*(1-ln[...,None]*np.where(mj,.75,.38)[...,None]); im.paste(Image.fromarray(np.clip(tm,0,255).astype(np.uint8)),(20,60))
    for k in range(1,9): d.line([(20+k*98,60),(20+k*98,760)],fill='#20303a',width=1)
    for k in range(1,7): d.line([(20,60+k*100),(900,60+k*100)],fill='#20303a',width=1)
    rt_=[(120,690),(190,610),(260,590),(330,500),(430,470),(500,380),(610,350),(690,260),(790,210)]; d.line(rt_,fill='#fff2d8',width=9,joint='curve'); d.line(rt_,fill='#e0401c',width=5,joint='curve')
    for j,(x,y) in enumerate(rt_[::2]): d.ellipse([x-13,y-13,x+13,y+13],fill='#15100a',outline='#fff2d8',width=3); d.text((x,y),str(j+1),font=BC(22),fill='#fff2d8',anchor='mm')
    x,y=rt_[-1]; d.polygon([(x,y-10),(x-18,y-46),(x+18,y-46)],fill='#e0401c',outline='#fff2d8'); d.text((x-26,y-34),'RELAY MAST',font=BC(26),fill='#ffffff',anchor='rm'); d.text((40,742),'0        250        500 m',font=BM(22),fill='#ffffff',anchor='lm')
    d.rectangle([20,60,900,760],outline='#4a5a62',width=2); d.rectangle([920,60,1340,320],fill='#18232a',outline='#4a5a62',width=2); d.text((936,82),'ELEVATION PROFILE',font=BC(26),fill='#e0a35a',anchor='lm')
    pr=[(936+i*8,290-150*float(hf[min(699,690-int(i*9.6)),min(879,100+i*14)])) for i in range(50)]; d.polygon([(936,300)]+pr+[(1328,300)],fill='#2c5a5e'); d.line(pr,fill='#7fd6cc',width=4)
    d.rectangle([920,336,1340,760],fill='#0c1216',outline='#4a5a62',width=2)
    for j,(q,c) in enumerate((('> link gps0','#7fd6cc'),('  11 satellites, fix 3D','#9fb0b6'),('> ping relay-14','#7fd6cc'),('  no answer','#f0693a'),('  no answer','#f0693a'),('  no answer','#f0693a'),('> log "mast is down.','#7fd6cc'),('  walking up to look."','#7fd6cc'),('  saved 06:52','#9fb0b6'),('> _','#7fd6cc'))): d.text((938,366+j*40),q,font=T_(28),fill=c,anchor='lm')
    for j,q in enumerate(('MAP','TRACK','SAMPLES','PHOTOS','RADIO','EXPORT')): x=20+j*221; d.rectangle([x,780,x+205,838],fill='#e0741c' if j==0 else '#22313a',outline='#4a5a62',width=2); d.text((x+102,809),q,font=BC(30),fill='#15100a' if j==0 else '#c9d3d6',anchor='mm')
    g=srgb2lin(np.asarray(im,f32)/255); yy_,xx_=np.mgrid[0:H_,0:W_]; g*=(1.04-.30*(np.abs(xx_/W_-.5)**2+np.abs(yy_/H_-.5)**2)*1.8)[...,None]; sc_=Image.fromarray((lin2srgb(np.clip(g,0,1))*255).astype(np.uint8)).convert('RGBA'); SY=(F+B-.0165)/2-.0010
    LI(sc_,0,SY,.2720,.1720,'lid_panel',.0324,rough=.30,emis=.80,name='screen')
    # bezel prints
    a=img(42,8,'#0000',30); fit(a,21,4.3,'TAMARACK',5.2,'#15161a',AUD,38,'mm'); LI(a,-.1040,B-.0265,.042,.008,'lid_brand',.0300,rough=.4,metal=.3,height=-8e-5,name='badge_engraving'); a=img(60,8,ppm=28); a.text(58,4,'T7 Fieldbook',5.4,INKW,MED,'rm'); LI(a,.036,B-.0262,.060,rough=.5,height=1.5e-5,wear=.10,name='print')
    # ---- outside: logo, stickers
    a=img(56,13,'#0000',30); a.poly([(6.5,1.6),(9.2,5.6),(7.9,5.6),(10.6,9.2),(7.2,9.2),(7.2,11.4),(5.8,11.4),(5.8,9.2),(2.4,9.2),(5.1,5.6),(3.8,5.6)],'#15161a'); fit(a,14,6.7,'TAMARACK',6.4,'#15161a',AUD,39); LO(a,-.1000,B-.0420,.056,.013,'lid_logo',rough=.4,metal=.3,height=-8e-5,name='badge_engraving',upd=1) if 0 else LO(a,-.1000,B-.0420,.056,.013,'lid_logo',rough=.4,metal=.3,height=-8e-5,name='badge_engraving')
    S=dict(rough=.34,height=1.1e-4,wear=.13,name='stickers')
    a=img(90,90,ppm=16); a.circ(45,45,44,'#f3ead6'); a.circ(45,45,41,'#1f4f5a'); a.circ(58,30,9,'#f2c46a'); a.poly([(6,62),(26,34),(38,48),(52,26),(84,62)],'#2f7a78'); a.poly([(52,26),(60,37),(54,38),(48,34)],'#f3ead6'); a.poly([(26,34),(32,41),(27,42),(21,41)],'#f3ead6'); a.d.pieslice([4*16,4*16,86*16,86*16],22,158,fill='#143239'); a.rect(5,57,80,13,'#e0741c'); a.text(45,63.6,'RIDGE STATION',9,'#fff6e2'); a.text(45,76,'elev. 2,914 m',6.4,'#f3ead6'); LO(a,-.080,-.050,.080,rot=-9,**S)
    a=img(120,34,'#f2c21c',16); a.rect(1.4,1.4,117.2,31.2,None,'#111',1.2,r=2); a.text(60,12,'GEOLOGISTS MAKE',7.6,'#111',f2('Bungee')); a.text(60,24,'THE BEDROCK',10,'#b3241c',f2('Bungee')); LO(a,.050,-.090,.105,rot=4,**S)
    a=img(70,70,ppm=18); h6=[(35+34*C_(q*math.pi/3),35+34*S_(q*math.pi/3)) for q in range(6)]; a.poly(h6,'#efe9da'); a.poly([(35+30*C_(q*math.pi/3),35+30*S_(q*math.pi/3)) for q in range(6)],'#8d2f4f'); [a.d.ellipse([(35-r)*18,(35-r*.8)*18,(35+r)*18,(35+r*.8)*18],outline='#efe9da',width=16) for r in(20,15,10,5)]; a.text(35,56,'AMMONITE CLUB',4.3,'#efe9da'); LO(a,.040,-.020,.058,rot=14,**S)
    a=img(80,56,'#e9eef0',18); a.rect(0,0,80,13,'#24508f'); a.text(40,6.8,'HELLO I AM A',7,'#fff'); a.text(40,28,'LAPTOP',18,'#1a1a1e',PEN); a.text(40,46,'(property of Ines)',8.6,'#1a1a1e',PEN); LO(a,.085,.040,.066,rot=-5,**S)
    a=img(60,60,ppm=18); a.poly([(30,2),(58,54),(2,54)],'#111'); a.poly([(30,8),(52.5,51),(7.5,51)],'#f2c21c'); a.poly([(30,20),(35,30),(31,30),(37,40),(27,32),(31,31),(26,24)],'#111'); a.text(30,46.6,'FALLING ROCK',5.2,'#111'); LO(a,-.010,.050,.046,rot=6,**S)
    a=img(64,30,'#c9352b',18); a.text(32,10,'I SURVIVED',9,'#fff'); a.text(32,21,'SITE 9',12,'#fff',f2('Bangers')); LO(a,-.105,.022,.056,rot=11,**S)
    a=img(54,22,'#dfe2e0',22); a.text(27,4.4,'ASSET 004417',4.6,'#17181a'); barcode(a,3,7,48,13,9); LO(a,.098,-.052,.044,.018,rot=0,rough=.3,metal=.5,height=7e-5,wear=.08,name='labels')
    # a torn sticker, only the glue and paper backing left
    r_=np.hypot((X-.004)/.030,(yy-.006+.02)/.022); tn=t.noise(40,4,70); sh_=Pt('lid_shell')*(t.N@np.array(OUT,f32)>.8); pa=(1-ss(.92,1.0,r_+(tn-.5)*.5))*sh_*0; r2=np.hypot((X-.118)/.026,(yy-.092)/.018); pb=(1-ss(.95,1.0,r2+(tn-.5)*.15))*sh_; t.lay(pb*.55,(.10,.095,.085),.30,name='sticker_glue'); t.lay(pb*ss(.50,.56,t.noise(26,4,71)),(.62,.60,.55),.88,add_h=7e-5,name='sticker_backing')
    t.Em[Pt('lid_lamps')&(t.N@np.array(OUT,f32)>.3)]=(.10,.9,.16)
else:
    L=json.load(open(HERE+'/keys.json')); a=img(300,130,ppm=30); WK='#d5d6d1'; CX0,CY0=0,.0450
    def arrow(x,y,dx,dy): p,q=-dy,dx; a.poly([(x+dx*1.8,y+dy*1.8),(x-dx*1.3+p*1.7,y-dy*1.3+q*1.7),(x-dx*1.3-p*1.7,y-dy*1.3-q*1.7)],WK)
    FN={'F2':'LOCK','F3':'BATT','F4':'SLEEP','F5':'RADIO','F7':'DISP','F8':'PAD','F9':'EJECT','F12':'DISK'}
    for cx,cy,w,q,r,h in L:
        x=(cx-CX0)*1000+150; y=65-(cy-CY0)*1000; hw=w*18.6/2; l=x-hw+3.2
        if q in('\u2191','\u2193','\u2190','\u2192'): arrow(x,y,*{'\u2191':(0,-1),'\u2193':(0,1),'\u2190':(-1,0),'\u2192':(1,0)}[q])
        elif q=='': pass
        elif ' ' in q and len(q)<=3: u,v=q.split(' '); a.text(l+1.4,y-3,u,3.3,WK); a.text(l+1.4,y+2.7,v,3.3,WK)
        elif len(q)==1: a.text(l+1.9,y-2.5,q,4.2,WK)
        elif r<2: a.text(l-.2,y-1.2,q,2.7,WK,anchor='lm'); q in FN and a.text(l-.2,y+2.2,FN[q],1.8,'#e0741c',anchor='lm')
        else: a.text(l-.2,y-(2.4 if r!=6 else .3),q,2.8,WK if q!='Fn' else '#e0741c',anchor='lm')
        if q in('F','J'): a.rect(x-1.8,y+4,3.6,.6,WK)
    D(t,'key_',a,(CX0,CY0,.0268),.300,.130,n=(0,0,1),up=(0,1,0),depth=.006,cosmin=.80,rough=.40,wear=.13,name='key_print')
    kp=Pt('key_')*(t.up>.80); wk=dict(E=1,T=.9,A=1,S=1,N=.8,O=.9,I=.8,R=.8,W=1,D=.9,L=.6)
    for cx,cy,w,q,r,h in L:
        j=np.flatnonzero(kp&(np.abs(X-cx)<w*.0093-.0006)&(np.abs(Y-cy)<h/2))
        if not len(j): continue
        wv=wk.get(q,.4 if len(q)==1 else .2); wv=1. if q in('','Enter','Shift','Bksp','Ctrl') else wv; u=np.clip(np.abs(X[j]-cx)-(w-1)*.0093*.6,0,1)/.0060; v=(Y[j]-cy)/.0056; k=np.exp(-(u*u+v*v)*.8)*wv*(.6+.8*t.noise(60,3,25)[j]); k=np.clip(k,0,1); t.R[j]+=(.17-t.R[j])*k*.85; t.C[j]+=(t.C[j]*1.5+.008-t.C[j])*(k*.6)[:,None]; t.H[j]-=k*2e-5
    U_=dict(n=(0,0,1),up=(0,1,0))
    a=img(52,12,'#0000',30); fit(a,26,6.4,'TAMARACK T7',6.6,'#15161a',AUD,47,'mm'); D(t,'palm_badge',a,(.114,-.108,ZT+.0007),.052,.012,rough=.4,metal=.3,height=-8e-5,name='badge_engraving',**U_)
    a=img(72,7.5,ppm=30); [a.text(8.7+i*10.5,6.0,q,1.7,INKW) for i,q in enumerate(('PWR','AC','DISK','CAPS','RADIO'))]; D(t,'status_strip',a,(-.106,.107,ZT+.0003),.072,.0075,rough=.2,name='print',**U_); a=img(80,6,ppm=30); [a.text(x,3,q,2.4,INKW) for x,q in((13,'FIELD MODE'),(41,'VOL -'),(57,'VOL +'),(73,'MUTE'))]; D(t,'base_top',a,(.046,.1012,ZT),.080,rough=.45,name='print',**U_); a=img(20,5,ppm=30); a.text(10,2.5,'POWER',2.6,INKW); D(t,'base_top',a,(.129,.0962,ZT) if 0 else (.1075,.1070,ZT),.020,rough=.45,name='print',**U_)
    S=dict(rough=.34,height=8e-5,wear=.10,**U_); a=img(26,26,'#e8ecee',26); a.rect(0,0,26,8,OR); a.text(13,4.2,'FIELD READY',4.0,'#fff'); a.text(13,14,'-20 C  +60 C',3.6,'#17181a'); a.text(13,20,'drop tested 1.2 m',2.9,'#17181a',MED); D(t,'base_top',a,(-.128,-.103,ZT),.026,name='stickers',**S); a=img(20,26,'#17324a',26); a.poly([(10,3),(16,13),(12,13),(14,20),(5,10.5),(9.4,10.5)],'#f2c21c'); a.text(10,23,'4 HOUR CELL',2.7,'#fff'); D(t,'base_top',a,(-.101,-.103,ZT),.020,name='stickers',**S)
    a=img(60,16,'#f1ecdc',24); a.text(30,5,'radio check 07:00',6.6,'#1b2f7a',PEN); a.text(30,11.5,'ch 14, NOT 41',6.6,'#b01818',PEN); D(t,'base_top',a,(-.1000,-.0400,ZT),.055,rough=.8,height=9e-5,rot=2,name='tape_note',**U_)
    # side pictograms
    a=img(60,5,ppm=30); a.text(6,2.5,'USB',2.6,INKW); D(t,'base_top',a,(-HW,.067,.0215),.060,n=(-1,0,0),name='print',rough=.5)
    # underside
    N_=dict(n=(0,0,-1),up=(0,1,0)); D(t,'plate_rating',plate_art(78,50,'TAMARACK FIELD COMPUTERS',(('MODEL','T7 Fieldbook'),('SERIAL','T7-05-118204'),('INPUT','19 V DC 4.7 A'),('MADE IN','Port Alder')),bg='#0000',ppm=20) if 0 else plate_art(78,50,'TAMARACK FIELD COMPUTERS',(('MODEL','T7 Fieldbook'),('SERIAL','T7-05-118204'),('INPUT','19 V DC  4.7 A'),('RATING','drop 1.2 m, dust')),bg='#c9cac6',ppm=20),(.010,.060,.0035),.078,.050,rough=.4,wear=.09,name='labels',**N_)
    a=img(56,26,'#b9cfae',24); a.rect(1,1,54,24,None,'#2f5a3a',.6); a.text(28,6,'LODESTAR OS  PRO',4.8,'#1d3f28'); a.text(28,13,'8KQ2-DUCK-77VX-PL4M',4.2,'#17181a',MONO); barcode(a,6,16,44,8,3); D(t,'plate_licence',a,(-.055,.022,.0035),.056,.026,rough=.36,wear=.12,name='labels',**N_)
    for q,x,y in(('RAM',-.055,-.030),('DISK',.095,-.030)): a=img(24,10,ppm=30); a.text(12,5,q,6,'#7c7e80'); D(t,'hatch_',a,(x,y,.0035),.022,rough=.5,height=-6e-5,name='moulded_text',**N_)
    a=img(90,11,'#17181a',22); a.text(45,5.5,'Li-Ion 10.8 V  7800 mAh   TAMARACK  T7-B9',4.6,'#c9cac6',MED); D(t,'batt_label',a,(.030,B+.0147,.0150),.090,.011,n=BK,rough=.4,wear=.12,name='labels')
    r8=math.radians(8); a=img(44,80,'#17181a',20); W2='#c9cac6'; a.text(22,7,'TAMARACK',7,W2,AUD); [a.text(22,17+i*6.4,q,4.4,W2,MED) for i,q in enumerate(('AC ADAPTER','MODEL TA-90','IN 100-240 V~ 1.5 A','OUT 19 V  4.7 A','For indoor use only'))]; a.circ(12,58,5,None,W2,.6); a.text(12,58,'II',5,W2); a.rect(24,53,10,10,None,W2,.6); a.line([(22,51),(36,65)],W2,.8); a.text(22,73,'SN 0504-22871',4.2,W2,MONO); D(t,'brick_label',a,(-.270,B+.098,.0308),.044,.080,n=(0,0,1),up=(-S_(r8),C_(r8),0),rough=.42,wear=.10,name='labels')
    a=img(30,8,ppm=30); a.text(15,4,'2 GB',5.6,'#24508f',AUD); D(t,'stick_body',a,(-.189,.077,.0196),.028,n=(0,0,1),up=(0,1,0),rough=.35,wear=.1,name='print')
    for rx,c in(('led_[01]$',(.10,1.,.16)),('led_2',(1.,.45,.04)),('led_4',(.12,.35,1.)),('stick_led',(.12,.35,1.)),('brick_led',(.10,1.,.16)),('odd_led',(.10,.8,.16))): t.Em[Pt(rx)]=c
# ======================================================================= 3 wear: soft coating rubbed to magnesium on the corners
n=t.noise(20,5,50); case_=M('mag_black','mag_dark','lid_black','bezel_black'); e=t.edge*(.35+1.0*t.noise(34,4,51))+(t.noise(7,3,52)-.5)*.55; mg1=ss(.55,.63,e)*case_; t.lay(mg1,(.085,.085,.09),.40,.0,add_h=-3e-5,name='coat_primer'); mg2=ss(.66,.73,e)*case_; t.lay(mg2,np.array([.52,.52,.53],f32),.30,1,add_h=-3e-5,name='bare_magnesium')
t.lay(t.scratches(620,2,6,.84)*case_*.34,(.13,.13,.135),.42,.2,add_h=-2.4e-5,name='scratches'); t.lay(t.scratches(480,7,3,.885)*case_*.38,(.40,.40,.41),.34,.8,add_h=-4e-5,name='deep_scratches')
wear_plastic(t,M('key_black','key_enter','rubber','accent_orange','accent_yellow','stick_shell','cord_black','brick','touchpad','nub_red'),.35,.25); wear_metal(t,M('badge','hinge_steel','card_steel','steel','nickel','gold','screw_black','copper'),.4,.30,.84)
# ======================================================================= 4 use: skin oil, dust, dried mud from the field
HG=(.050,.040,.030); MUD=(.27,.19,.115)
if setn=='base':
    bt=Pt('base_top')*(t.up>.8); pal=np.exp(-(((np.abs(X)-.088)/.045)**2+((Y+.078)/.040)**2)); t.R-=bt*np.clip(pal*ss(.25,.6,n),0,1)*.24; t.C*=(1+bt*np.clip(pal*ss(.3,.65,n),0,1)*.45)[:,None]; pd=np.exp(-((X/.026)**2+((Y+.074)/.017)**2)); t.R-=tp*pd*.16; t.C*=(1+tp*pd*.35)[:,None]
    tr=Pt('kb_tray'); q,i2=t.cells(170,64); t.lay(tr*(1-ss(.12,.32,q))*(i2>.55),(.36,.27,.16),.9,add_h=4e-4,name='crumbs'); t.lay(tr*ss(.4,.7,n)*.5,(.20,.17,.13),.95,name='lint'); prints(t,'(base_top|tp_pad)',[((rg.uniform(-.13,.13),rg.uniform(-.115,-.03),ZT),(0,0,1)) for _ in range(16)],3,.7,.0075)
    un_=Pt('(base_bottom|hatch|batt|foot)'); t.lay(un_*ss(.62,.78,t.noise(24,5,66)+.22*t.crev)*.62,MUD,.93,add_h=1.1e-4,name='dried_mud'); sd=Pt('(base_|odd|pc_|batt|usb|vga)')*(t.up<.5); t.lay(sd*ss(.66,.82,t.noise(30,5,67)+.35*t.crev-1.5*np.clip(Z-.012,0,1)*8)*.75,MUD,.93,add_h=1e-4,name='dried_mud')
    t.lay(Pt('(heatsink|deck_vent|rear_vent)')*ss(.35,.6,n)*.6,(.24,.21,.17),.95,name='lint')
    ck=np.abs(np.hypot(X-.105,Y+.050)-.034); t.lay(bt*(1-ss(.0010,.0030,ck))*ss(.36,.56,t.noise(44,3,68))*.55,(.050,.032,.018),.30,name='coffee_ring')
else:
    pn=Pt('lid_panel'); prints(t,'lid_panel',[(RP(rg.uniform(-.12,.12),rg.uniform(-.09,.07),.0324),INN) for _ in range(9)],3,.8,.0075); spots(t,pn,75,.93,(.10,.09,.08),.6,.45,1e-5,69,'screen_specks',.14); kg=np.zeros(t.n,f32)
    for r0,y0,h0 in((.0935,.0,1),(.0336,.0,1),(.0004,.0,1)): kg=np.maximum(kg,np.exp(-((yy-r0-.0070)/.0012)**2)*(np.abs(X)<.13))
    t.lay(pn*kg*ss(.45,.7,t.noise(40,3,72))*.20,(.10,.10,.10),.55,name='key_marks_on_screen'); bz=Pt('lid_bezel'); c0=np.exp(-((X/.05)**2+((yy-F)/.016)**2)); t.lay(bz*c0*ss(.3,.62,n)*.5,(.10,.08,.06),.32,name='hand_grease')
    sh_=Pt('lid_(shell|chin)'); d0=np.exp(-((yy-F)/.05)**2); t.lay(sh_*ss(.70,.84,t.noise(26,5,66)+.17*d0)*.55,MUD,.93,add_h=1e-4,name='dried_mud'); q,i2=t.cells(95,73); t.lay(sh_*(1-ss(.10,.16+.2*i2,q))*(i2>.88)*.7,MUD,.93,add_h=9e-5,name='mud_specks'); prints(t,'lid_shell',[(RP(rg.uniform(-.13,.13),rg.uniform(-.12,.0),.0440),OUT) for _ in range(16)],5,.9,.0085); t.R+=sh_*(t.noise(12,4,74)-.45)*.20
keep=M('lcd','badge','led_green','led_amber','led_blue','led_white','black_gloss'); finish(t,keep,.55,.34,0.,gcol=(.050,.040,.030),dcol=(.33,.29,.23))
