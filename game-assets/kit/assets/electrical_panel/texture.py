import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
from texkit import _fbm
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=11); K={'cabinet':1.1,'door':1.2,'inside':2.6}[setn]; t.rescale(K)
M=t.mat; Pt=t.part; X,Y,Z=t.P.T; HAND='../../kit/assets/electrical_panel/fonts/Caveat'; PEN='../../kit/assets/electrical_panel/fonts/ReenieBeanie'; MED='BarlowCondensed-Medium'; MONO='ShareTechMono'
B1,B2='KESTRAV','ORBEL'; F=(0,-1,0); UP=(0,0,1); j=lambda i,a:a*math.sin(i*12.9898+1.3)
# hinge transform: D = position of every texel with the door closed
c_,s_=math.cos(math.radians(-100)),math.sin(math.radians(-100)); hx,hy=-.3065,-.240
def dq(x,y,z): return (hx+(x-hx)*c_-(y-hy)*s_, hy+(x-hx)*s_+(y-hy)*c_, z)
DX=(hx+(X-hx)*c_+(Y-hy)*s_).astype(f32); DY=(hy-(X-hx)*s_+(Y-hy)*c_).astype(f32)
OUTN=(s_,-c_,0); INN=(-s_,c_,0)
def dec(im,p,w,m=None,h=None,**k): t.decal(im,p,F,UP,w,h,m=1. if m is None else m,**k)
def dout(im,x,y,z,w,m=None,h=None,**k): t.decal(im,dq(x,y,z),OUTN,UP,w,h,m=1. if m is None else m,**k)
def din(im,x,y,z,w,m=None,h=None,**k): t.decal(im,dq(x,y,z),INN,UP,w,h,m=1. if m is None else m,**k)
def arctext(a,cx,cy,r,txt,size,fill,start,step,f='BarlowCondensed-Bold',flip=0):
    for i,ch in enumerate(txt):
        an=start+i*step; q=int(size*a.k*2.4); g=Image.new('RGBA',(q,q),(0,0,0,0)); ImageDraw.Draw(g).text((q/2,q/2),ch,fill=fill,font=font(f,int(size*a.k*1.35)),anchor='mm')
        g=g.rotate(-an+180*flip,resample=Image.BICUBIC); x=cx+r*math.sin(math.radians(an)); y=cy-r*math.cos(math.radians(an)); a.im.alpha_composite(g,(int(x*a.k-q/2),int(y*a.k-q/2)))
def fit(a,x,y,q,size,fill,f,w,anchor='lm'):
    W=font(f,int(size*a.k*1.35)).getlength(q)/a.k; a.text(x,y,q,size*min(1,w/max(W,.1)),fill,f,anchor)
# per part local centre (screws)
cnt=np.maximum(np.bincount(t.pid,minlength=len(t.parts)+1),1); ctr=np.stack([np.bincount(t.pid,t.P[:,i],minlength=len(t.parts)+1)/cnt for i in range(3)],1)[t.pid]

# 1. base coats ---------------------------------------------------------------
G=hexc('#7f8f7a'); pw=M('powder')
t.paint(pw,G,.44,peel=6e-5,var=.05); t.lay(pw*ss(.35,.75,t.noise(3.2,3,5))*.30,G*np.array([1.12,1.05,.82],f32),.5)      # sun-yellowed patches
t.base(M('galv'),(.56,.57,.57),.42,1,var=.06); cr,cid=t.cells(75,3); t.lay(M('galv')*.55,(np.array([.54,.56,.58],f32)*(.72+.55*cid)[:,None]),.30+.25*cid)
t.base(M('galv_pipe'),(.50,.51,.51),.45,1,var=.14,hue=(.36,.37,.37)); t.base(M('zinc'),(.62,.60,.54),.33,1,var=.12,hue=(.64,.55,.38),part_var=.1)
t.base(M('zinc_dark'),(.34,.335,.32),.42,1,var=.15); t.base(M('screw'),(.60,.59,.55),.32,1,var=.1,part_var=.22); t.base(M('steel_dark'),(.25,.25,.26),.4,1,var=.15)
t.base(M('tinned'),(.68,.67,.64),.34,1,var=.1); t.base(M('brass'),(.66,.45,.18),.34,1,var=.12,hue=(.36,.22,.09),part_var=.12); t.base(M('copper'),(.80,.36,.20),.30,1,var=.12,hue=(.42,.17,.09))
t.cast(M('cast_alu')); t.base(M('alu_grey'),(.50,.51,.52),.42,1,var=.05)
for n,h,r in(('duct','#aeb2b1',.52),('dark_plastic','#26282b',.48),('black_plastic','#161718',.46),('grey_plastic','#9a9e9d',.50),('brk_plastic','#d3d3cc',.42),('cream_plastic','#d6cfb8',.5),('lever','#1c1e22',.38),('lever_blue','#1d5fae',.4),
    ('red_plastic','#b3170f',.36),('yellow_plastic','#e2a80a',.40),('blue_plastic','#2b6fb8',.46),('btn_green','#0e7a35',.35),('relay_case','#4a4338',.16),('coil_tape','#c9a227',.38),('ceramic','#ddd8ca',.30),('rubber','#191919',.75),
    ('gasket','#1d1e1d',.88),('cable_black','#1b1b1c',.55),('paper','#e9e3cf',.86),('tape','#cdbb84',.30),('label_white','#e4e2d8',.40),('gauge_face','#e9e5d6',.30),('sleeve','#e6e3d6',.45),('tag_plastic','#ecebe4',.40),('tie_white','#d9d3bd',.5),
    ('w_black','#1a1a1b',.42),('w_brown','#5d321a',.42),('w_grey','#80848a',.42),('w_blue','#2a78c4',.40),('w_dkblue','#16295e',.40),('w_red','#b01c14',.40),('w_white','#dad7cc',.42),
    ('ferrule_blue','#2d62b0',.42),('ferrule_black','#1c1c1d',.42),('ferrule_red','#b3261c',.42),('ferrule_yellow','#dfb416',.42)):
    t.base(M(n),hexc(h),r,0,var=.06,grain=5e-5 if r>.4 else 1e-5,grain_f=700,part_var=.05)
y1=hexc('#e0b912');g1=hexc('#1c7a34'); st=ss(-.05,.12,t.N@np.array([.76,-.12,.62],f32)); t.base(M('w_gy'),g1,.42); t.lay(M('w_gy')*st,y1)
t.base(M('pe_plastic'),y1,.46,grain=4e-5); t.lay(M('pe_plastic')*(np.abs(Z-.238)<.0125),g1)
t.base(M('lam_steel'),(.30,.31,.33),.46,1,var=.12); t.H+=M('lam_steel')*np.sin(Y*2*np.pi/.0014)*3e-5; t.lay(M('lam_steel')*ss(.3,.9,np.sin(Y*2*np.pi/.0014))*.35,(.12,.11,.11),.6)
t.H+=M('coil_tape')*np.sin(Z*2*np.pi/.009)*5e-5; t.lay(M('relay_case')*(t.N[:,1]<-.5)*.4,(.16,.12,.07))
for n,c,e in(('lens_white',(.86,.86,.78),(1.,.92,.70)),('lens_green',(.02,.5,.10),(.04,1.,.18)),('lens_amber',(.72,.27,.02),None),('lens_red',(.50,.016,.012),None),('led_green',(.05,.8,.1),(.05,1.,.15)),('led_red',(.6,.03,.02),(1.,.04,.02))):
    m=M(n); t.lay(m,c,.13)
    if e and m.any():
        q=t.P-ctr; r=np.linalg.norm(q,axis=1); t.Em[m]=np.asarray(e,f32)*(.55+.45*(1-ss(0,.012,r[m])))[:,None]*(.5 if n.startswith('lens') else 1.)
    t.H+=m*(n.startswith('lens'))*np.sin(DX*2*np.pi/.0018)*2.5e-5
# cross / slot recesses in every small screw
sc=M('screw')
if setn!='cabinet': 
    if setn=='inside': u=X-ctr[:,0]; v=Z-ctr[:,2]; fr=t.N[:,1]<-.6
    else: ci=hx+(ctr[:,0]-hx)*c_+(ctr[:,1]-hy)*s_; u=DX-ci; v=Z-ctr[:,2]; fr=np.abs(t.N@np.array(INN,f32))>.6
    a=t.rnd*3.1416; uu=u*np.cos(a)+v*np.sin(a); vv=-u*np.sin(a)+v*np.cos(a); L=.0019; W_=.00033
    cr=((np.abs(uu)<W_)&(np.abs(vv)<L))|((np.abs(vv)<W_)&(np.abs(uu)<L)&(t.rnd>.35)); t.lay(sc*fr*cr*.92,(.035,.032,.03),.7,.3,add_h=-4e-4); r=np.hypot(u,v); t.lay(sc*fr*ss(.0015,.0022,r)*.3,(.30,.29,.27),.5)

# 2. decals --------------------------------------------------------------------
def label(txt,w,h,bg='#ecebe4',fg='#151515',size=None,f='BarlowCondensed-Bold'):
    a=Art(w,h,24,bg); a.rect(0,0,w,h,outline='#8a8a84',lw=.25); a.text(w/2,h/2,txt,size or h*.62,fg,f); return a.im
def hv(w,txt,sub=None):
    a=Art(100,100); a.warn(50,56,54,kind='bolt'); return a.im
def sticker_round(year,mon):
    a=Art(40,40,24); a.circ(20,20,19.5,'#1f7d3c'); a.circ(20,20,12.5,'#eeede4'); arctext(a,20,20,15.8,'INSPECTED',4.2,'#f3f2ea',-62,15.5); arctext(a,20,20,15.8,'PASSED',4.2,'#f3f2ea',216,-14.5,flip=1)
    a.text(20,16.5,year,7,'#151515'); a.text(20,23,mon,4.2,'#151515',MED); a.text(20.5,27.5,'R. Holm',5,'#1b2f7a',HAND); return a.im
if setn=='cabinet':
    ld=t.part('lid_')
    a=Art(90,26); a.text(45,13,'DO NOT OVERFILL  max 60%',5.5,'#5b5f5e'); t.decal(a.im,(.242,-.0852,.56),F,(1,0,0),.12,m=ld,rough=.5,depth=.004,wear=.2)
    # sides
    sh=Pt('shell$')
    for sg in(-1,1):
        t.decal(hv(1,''),(sg*.3,-.115,.565),(sg,0,0),UP,.085,m=sh,rough=.33,height=9e-5,wear=.33,depth=.006)
        a=Art(130,34); a.text(65,17,'MCC-04',27,'#20241f','SairaStencilOne'); t.decal(a.im,(sg*.3,-.115,.455),(sg,0,0),UP,.165,m=sh,rough=.55,wear=.42,depth=.006)
        a=Art(96,60,bg='#efeee6'); a.rect(0,0,96,60,outline='#141414',lw=.8); a.rect(0,0,96,13,'#c9200f'); a.text(48,6.7,'DANGER',9.5,'#ffffff'); a.text(48,22,'400 V AC',12,'#141414'); a.text(48,34,'Isolate and lock off supply',5.6,'#141414',MED); a.text(48,41,'before opening this enclosure.',5.6,'#141414',MED); a.text(48,51,'Authorised electricians only',5.6,'#141414')
        t.decal(a.im,(sg*.3,-.115,.335),(sg,0,0),UP,.110,m=sh,rough=.32,height=1e-4,wear=.27,depth=.006)
    a=Art(70,40,24,'#c8c9c6'); a.rect(1,1,68,38,outline='#1a1a1a',lw=.5,r=1.5); a.rect(1,1,68,8,'#1a1a1a',r=1.5); a.text(35,5,B1+' SWITCHGEAR',5.4,'#dcdcd6')
    for i,(k,v) in enumerate((('TYPE','KV-ME 860/25'),('SERIAL','0418-22713'),('Un / In','400 V / 63 A'),('Icw','10 kA  1 s'),('IP','54   50 kg'))): a.text(5,13.5+i*5.4,k,4,'#1a1a1a',MED,'lm'); a.text(26,13.5+i*5.4,v,4.2,'#1a1a1a',MONO,'lm')
    t.decal(a.im,(.3,-.115,.205),(1,0,0),UP,.085,m=sh,rough=.4,metal=.7,height=2.5e-4,depth=.006)
    pl=Pt('plate$'); a=Art(20,20,24); a.circ(10,10,9.5,'#e6e4da'); a.circ(10,10,8.6,None,'#12803a',.8); a.line([(10,4),(10,10)],'#12803a',1); [a.line([(10-r,10+i*2),(10+r,10+i*2)],'#12803a',1) for i,r in enumerate((5,3.2,1.5))]; t.decal(a.im,(.170,-.0276,.163),F,UP,.028,m=pl,rough=.4,height=8e-5,wear=.15,depth=.003)
    # cut cable ends on top: coloured cores with copper
    for i,x in enumerate((.010,.080,.155)):
        a=Art(14,14,30); a.circ(7,7,7,'#1b1b1c'); a.circ(7,7,5.6,'#3a3936')
        for q,cc in enumerate(('#5d321a','#1a1a1b','#8a8e94','#2a78c4','#1c7a34')): an=q*1.2566; px,py=7+3.2*math.cos(an),7+3.2*math.sin(an); a.circ(px,py,1.75,cc); a.circ(px,py,.95,'#c26a3c')
        t.decal(a.im,(x+j(i+4,.012),-.108,.982-.008*i),(0,0,1),(0,1,0),.0142,m=Pt('cables_top$'),rough=.5,depth=.006,cosmin=.6)
if setn=='door':
    dr=Pt('door$'); O=dict(m=dr,rough=.33,height=9e-5,depth=.006)
    dout(hv(1,''),-.165,-.250,.470,.125,wear=.31,**O)
    a=Art(170,100,bg='#efeee6'); a.rect(0,0,170,100,outline='#141414',lw=1.2); a.rect(0,0,170,24,'#c9200f'); a.text(85,12.4,'DANGER',18,'#ffffff'); a.text(85,40,'HIGH VOLTAGE 400 V',14.5,'#141414')
    for i,q in enumerate(('Authorised electrical personnel only.','Switch main isolator OFF and lock','before opening the door. Wait 60 s.')): a.text(85,57+i*10.5,q,8,'#141414',MED)
    a.text(85,92,'EN 60204-1   REF KV-114',5,'#141414',MED); dout(a.im,.025,-.250,.470,.175,wear=.275,**O)
    a=Art(130,34); a.text(65,17,'MCC-04',27,'#20241f','SairaStencilOne'); dout(a.im,-.045,-.250,.335,.300,m=dr,rough=.55,wear=.43,depth=.006)
    a=Art(200,22); a.text(2,11,B1,17,'#1c211c',anchor='lm'); a.rect(72,3,1,16,'#1c211c'); a.text(77,7,'LOW VOLTAGE',6.5,'#1c211c',anchor='lm'); a.text(77,15.5,'SWITCHGEAR',6.5,'#1c211c',anchor='lm'); dout(a.im,.09,-.250,.852,.22,m=dr,rough=.3,wear=.33,depth=.006)
    dout(sticker_round('2024','NOV'),.185,-.250,.640,.044,wear=.18,**O); dout(sticker_round('2022','MAY'),.183,-.250,.592,.044,wear=.45,**O)
    a=Art(60,30,bg='#f0d235'); a.rect(0,0,60,30,outline='#141414',lw=.7); a.text(30,8,'FED FROM',6,'#141414'); a.text(30,20,'MDB-1 / F12',9.5,'#141414'); dout(a.im,.185,-.250,.330,.075,wear=.24,**O)
    for x,z,q in((-.06,.809,'SUPPLY'),(0,.809,'RUN'),(.06,.809,'WARNING'),(.12,.809,'TRIP'),(-.06,.744,'START'),(0,.744,'STOP'),(.06,.744,'MAN  0  AUTO'),(.12,.744,'LOCAL')): dout(label(q,40,11,'#e4e2d8',size=6.4),x,-.251,z,.040,m=Pt('label_plates'),rough=.4,depth=.004,h=.011)
    a=Art(88,88,20); a.text(44,6.5,'I  ON',8.5,'#141414'); g=Art(40,12,20); g.text(20,6,'O  OFF',8.5,'#141414'); g=g.im.rotate(90,expand=True); a.im.alpha_composite(g,(int(1*20),int(24*20))); a.text(44,82.5,'MAIN SWITCH',6.6,'#141414'); dout(a.im,.060,-.2545,.615,.088,m=Pt('iso_plate'),rough=.4,depth=.004,wear=.12)
    a=Art(76,76,20); arctext(a,38,38,30,'EMERGENCY',9.5,'#141414',-52,13); arctext(a,38,38,30,'STOP',9.5,'#141414',200,-13.4,flip=1); dout(a.im,-.160,-.2527,.625,.076,m=Pt('estop_plate'),rough=.4,depth=.003,wear=.12)
    a=Art(40,40,20); 
    for q in(0,120,240):
        pts=[(20+10.5*math.sin(math.radians(q+v)),20-10.5*math.cos(math.radians(q+v))) for v in range(0,75,8)]; a.line(pts,'#f1ede2',1.3); e=math.radians(q+86); b=math.radians(q+72); a.poly([(20+10.5*math.sin(e),20-10.5*math.cos(e)),(20+13*math.sin(b),20-13*math.cos(b)),(20+8*math.sin(b),20-8*math.cos(b))],'#f1ede2')
    dout(a.im,-.160,-.2815,.625,.040,m=Pt('estop_head'),rough=.4,depth=.006,wear=.36)
    # voltmeter dial, quarter scale, pivot low right
    a=Art(78.5,78.5,24,'#e9e5d6'); cx,cy=67.25,70.25
    for i in range(51):
        an=math.radians(180-i*1.8+0); r=54; q=46 if i%10==0 else 49 if i%5==0 else 51; a.line([(cx+q*math.cos(an),cy-q*math.sin(an)),(cx+r*math.cos(an),cy-r*math.sin(an))],'#c01810' if i>=42 else '#151515',.8 if i%10==0 else .35)
        if i%10==0: a.text(cx+39.5*math.cos(an),cy-39.5*math.sin(an)-(2 if i==0 else 0),str(i*10),6.5,'#151515')
    a.text(40,48,'V',13,'#151515'); a.text(41,56.5,'~ 50 Hz',4,'#151515',MED); a.text(12,8,B2,5,'#151515'); a.text(13,14,'CL 1.5',3.6,'#151515',MED); dout(a.im,-.160,-.2575,.765,.0785,m=Pt('vm_dial'),rough=.22,depth=.004)
    dout(label('0 - 500 V',30,8,'#161718','#d8d6cc',4.6),-.160,-.260,.7315,.03,m=Pt('vm_cover'),rough=.4,depth=.003)
    # ----- inside of the door
    a=Art(210,294,10,'#ece6d2'); ink='#20242c'; rngh=np.random.default_rng(6)
    a.rect(6,6,198,282,outline=ink,lw=.8); a.rect(6,6,198,20,'#2c4a3c'); a.text(24,16,B1,11,'#ece6d2',anchor='lm'); a.text(186,16,'CIRCUIT CHART',11,'#ece6d2',anchor='rm')
    a.text(12,33,'PANEL',6,ink,MED,'lm'); a.text(34,33,'MCC-04',11,'#1b2f7a',HAND,'lm'); a.text(84,33,'LOCATION',6,ink,MED,'lm'); a.text(113,33,'Pump hall, bay 3',11,'#1b2f7a',HAND,'lm'); a.line([(6,40),(204,40)],ink,.5)
    cols=(6,24,46,68,141,204); 
    for x,q in zip((15,35,57,105,172),('No.','RATING','mm2','CIRCUIT','NOTES')): a.text(x,45.5,q,6.5,ink)
    rows=[('F1','C16','2.5','Lighting hall N','ok'),('F2','C16','2.5','Lighting hall S','ok'),('F3','C10','1.5','Exit signs','spare lamp in store'),('F4','B10','1.5','Control room','off! see log'),('F5','C16','2.5','Sockets bench 1-4',''),('F6','C16','2.5','Sockets bench 5-8','RCD tested 3/11'),('F7','C16','2.5','Heater drain pit','trips when wet'),('F8','C20','4','Compressor','BURNT - do not reset!'),('F9','C16','2.5','Roller door',''),('F10','C16','2.5','Dosing pump','new 14/6'),('F11','C16','2.5','spare','spare'),('F12','C10','1.5','Panel heater','winter only')]
    for i,rw in enumerate(rows):
        y=51+i*13.2; a.line([(6,y),(204,y)],ink,.35); yy=y+6.6; a.text(15,yy,rw[0],7,ink); a.text(35,yy,rw[1],7,ink,MONO); a.text(57,yy,rw[2],7,ink,MONO); red=i==7
        fit(a,71,yy+rngh.uniform(-1,1),rw[3],10.5,'#1b2f7a' if not red else '#a8180e',HAND,68); fit(a,144,yy+rngh.uniform(-1,1),rw[4],10,'#a8180e' if red or i==3 else '#17171c',PEN if not red else HAND,57)
    y=51+12*13.2; a.line([(6,y),(204,y)],ink,.5); [a.line([(x,40),(x,y)],ink,.35) for x in cols]
    a.d.ellipse([28*10,(51+7*13.2-1)*10,200*10,(51+8*13.2+2)*10],outline='#a8180e',width=9); a.line([(68,y-13.2*2+7.5),(112,y-13.2*2+6)],'#2b2b2e',.5)
    a.text(12,y+7,'INSPECTION RECORD',7,ink,anchor='lm')
    for i,(d,n,sg) in enumerate((('12.05.22','insulation 2.1 M ohm','R. Holm'),('03.11.23','terminals retightened','A. Vik'),('08.11.24','KM2 contacts worn, order new','R. Holm'))):
        yy=y+17+i*12; a.line([(12,yy+5),(198,yy+5)],'#8b8776',.3); fit(a,12,yy,d,9.5,'#1b2f7a',HAND,38); fit(a,55,yy,n,9.5,'#1b2f7a',HAND,100); a.text(162,yy-1,sg,12,'#1b2f7a',PEN,'lm')
    a.text(12,y+56,'Tel. dispatch  4471',11,'#2b2b2e',PEN,'lm'); a.d.arc([1500,2250,2050,2800],20,340,fill='#a98a55',width=16)
    a.text(198,283,'FORM KV-22 rev C',4.4,ink,MED,'rm'); din(a.im,-.0998,-.2465,.442,.2104,m=Pt('chart_sheet'),h=.294,rough=.85,depth=.022,cosmin=.2)
    ch=Pt('chart_sheet')
    for q in(.368,.442,.516): t.lay(ch*(1-ss(0,.0012,np.abs(Z-q)))*.35,(.42,.36,.24),.9,add_h=-1.2e-4)
    t.lay(ch*(1-ss(0,.0010,np.abs(DX+.0998)))*.3,(.42,.36,.24),.9,add_h=-1.2e-4)
    st_=ss(.50,.62,t.noise(9,4,60)); t.lay(ch*st_*.35,(.50,.36,.17),.9); e=np.minimum(np.minimum(DX+.205,.0054-DX),np.minimum(Z-.295,.589-Z)); t.lay(ch*(1-ss(0,.022,e+.012*t.noise(30,4,61)))*.5,(.42,.29,.14),.9)
    t.lay(ch*(1-ss(.0,.03,np.hypot(DX+.03,Z-.33)*(.7+.6*t.noise(35,3,62))))*.35,(.05,.045,.04),.7)   # greasy thumb marks
    a=Art(142,56,bg='#f0c419'); a.rect(1.5,1.5,139,53,outline='#141414',lw=.9); a.warn(20,30,17,'#f0c419',kind='bolt'); 
    for i,q in enumerate(('LIVE PARTS INSIDE','Terminals L1 L2 L3 stay live','with main switch OFF.','Test before touch.')): a.text(41,12+i*11.2,q,9.5 if i==0 else 7.4,'#141414','BarlowCondensed-Bold' if i==0 else MED,'lm')
    din(a.im,.125,-.248,.505,.140,m=dr,rough=.35,height=1e-4,wear=.24,depth=.006)
    a=Art(150,60); a.text(75,20,'DOCUMENTS',18,'#5d594b'); a.text(75,42,'return after use',12,'#1b2f7a',HAND); din(a.im,.115,-.227,.335,.13,m=Pt('pocket$'),rough=.5,depth=.004,wear=.2)
    a=Art(150,150,10); a.rect(4,4,142,142,outline='#2a2f38',lw=.6); a.text(75,14,'WIRING DIAGRAM  KV-ME 860  SHEET 1/4',7,'#2a2f38')
    for i in range(9): a.line([(12,24+i*12),(60+17*(i%5),24+i*12),(60+17*(i%5),30+i*12),(138,30+i*12)],'#2a2f38',.4); a.rect(62+17*((i+2)%4),21+i*12,8,6,'#e9e3cf','#2a2f38',.4)
    din(a.im,.113,-.241,.366,.148,m=Pt('pocket_docs'),rough=.85,depth=.008)
    for i in range(27): 
        z=.143+i*.025
        for x in(-.244,.222): q=np.hypot(DX-x,Z-z); t.lay(Pt('stiff')*(DY>-.2385)*(1-ss(.0027,.0031,q)),(.008,.008,.008),.95,0,add_h=-6e-4)
    a=Art(24,42,24); a.text(12,8,B2,5,'#c9c9c4'); a.text(12,18,'ZB-10',4.4,'#c9c9c4',MED); a.text(5,36,'13',4,'#c9c9c4',MONO); a.text(19,36,'14',4,'#c9c9c4',MONO)
    for x in(-.06,0,.06,.12):
        for z in(.785,.72): din(a.im,x,-.214,z,.024,m=Pt('backs'),rough=.5,depth=.004)
    a=Art(60,60,24); a.text(30,14,B2+' LS63',7,'#c9c9c4'); a.text(30,30,'63 A  690 V~',6,'#c9c9c4',MED); a.text(30,46,'L1    L2    L3',6,'#c9c9c4',MONO); din(a.im,.06,-.2035,.615,.06,m=Pt('iso_back'),rough=.5,depth=.004)
    a=Art(66,66,24); a.circ(33,33,28,'#d8d2bd'); a.text(33,16,'VM96-500',6,'#151515'); a.text(33,46,'No 88213',5.4,'#151515',MONO); a.text(33,53,'+           -',7,'#151515'); din(a.im,-.16,-.206,.765,.066,m=Pt('vm_back'),rough=.6,depth=.004,wear=.12)
if setn=='inside':
    ld=t.part('tags_'); LK=dict(m=ld,rough=.35,height=0,depth=.004,wear=.16)
    mx=[-.124+i*.018 for i in range(12)]
    def lab(s,x,z,w=.015,bg='#ecebe4'): t.decal(label(s,w*1000,9,bg),(x,-.0861,z),F,UP,w,.009,**LK)
    lab('Q1',-.170,.816,.03,'#f0d235')
    for i,x in enumerate(mx): lab(f'F{i+1}',x,.816,.0155)
    for i in range(3): lab(f'FU{i+1}',.100+i*.018,.816,.0155)
    lab('OVP',.171,.816,.03,'#e8b3a6')
    for i in range(4): lab(f'KM{i+1}',-.193+i*.052,.648,.026); lab(f'KA{i+1}',.014+i*.030,.648,.018)
    lab('KT1',.142,.648,.018); lab('KS1',.178,.648,.024,'#f0d235'); lab('XD1',.1675,.470,.032); lab('X1   1 - 44',-.07,.300,.075); lab('X2  POWER',.125,.300,.05,'#f0d235')
    zc=.725; mx=[-.124+i*.018 for i in range(12)]; rt=['C16','C16','C10','B10','C16','C16','C16','C20','C16','C16','C16','C10']
    for i,x in enumerate(mx):
        a=Art(17.4,45,40); a.text(8.7,3.2,B2,3.0,'#c02a12'); a.text(8.7,8.2,rt[i],5.6,'#141414'); a.text(8.7,33.2,'230/400V~',2.5,'#141414',MED); a.rect(2.6,35.2,8,3.6,None,'#141414',.25); a.text(6.6,37.1,'6000',2.6,'#141414',MED); a.rect(11.4,35.2,3.2,3.6,None,'#141414',.25); a.text(13,37.1,'3',2.6,'#141414',MED); a.line([(3,42),(7,42),(10,40.3)],'#141414',.25); a.line([(10.5,42),(14.5,42)],'#141414',.25); a.text(2.7,18.5,'I' if i not in(3,7) else 'O',4,'#b3170f' if i not in(3,7) else '#0e7a35')
        dec(a.im,(x,-.104,zc),.0174,Pt(f'mcb_{i}$'),h=.045,rough=.38,depth=.003,cosmin=.8)
    a=Art(71,45,30); a.text(47,6,B2+'  RD4',5,'#c02a12'); a.text(44,14,'63A  30mA',6.2,'#141414'); a.text(40,21,'type A   400V~',3.6,'#141414',MED); a.rect(33,26,20,12,None,'#141414',.3); a.line([(36,36),(36,32),(40,28)],'#141414',.3); a.line([(44,36),(44,32),(48,28)],'#141414',.3); a.text(62,27,'TEST',3.6,'#141414'); a.text(62,41,'monthly',3,'#141414',MED); a.text(16,7,'I-ON',4,'#b3170f'); a.text(16,39,'O-OFF',4,'#0e7a35')
    dec(a.im,(-.170,-.104,zc),.071,Pt('rcd$'),h=.045,rough=.38,depth=.003,cosmin=.8)
    for i in range(3): a=Art(14,20,40); a.text(7,5,'32A',5,'#141414'); a.text(7,10.5,'gG 10x38',2.7,'#141414',MED); a.text(7,15,B2,2.8,'#c02a12'); dec(a.im,(.100+i*.018,-.100,zc-.004),.013,Pt('fuse_holder'),rough=.4,depth=.012,cosmin=.7)
    for i in range(2): a=Art(17.4,58,40); a.text(8.7,8,'SPD',5.5,'#f3efe4'); a.text(8.7,15,'T2',5,'#f3efe4'); a.rect(5,21,7.4,5,'#22b14c' if i==0 else '#d8d2c4','#1a1a1a',.4); a.text(8.7,34,'Uc 275V',3,'#f3efe4',MED); a.text(8.7,39,'In 20kA',3,'#f3efe4',MED); a.text(8.7,50,B2,3,'#f3efe4'); dec(a.im,(.162+i*.018,-.096,zc),.0174,Pt('surge'),h=.058,rough=.36,depth=.003,cosmin=.8)
    dec(label('L1   L2   L3   L1   L2   L3   L1   L2   L3',200,8,'#9a9e9d','#2a2c2c',4.4,MED),(-.025,-.0685,zc-.048),.2,Pt('busbar_comb'),h=.008,rough=.5,depth=.003)
    cx=[-.193+i*.052 for i in range(4)]
    for i,x in enumerate(cx):
        a=Art(44,40,30); a.text(22,5,B2,5,'#d9d8d2'); a.rect(3,25,38,12.5,'#d9d8d2'); a.text(22,28.6,f'KM{i+1}  C32',4.4,'#141414'); a.text(22,34,'AC-3 15kW 400V',3.4,'#141414',MED); a.text(6,11,'1L1',2.7,'#d9d8d2',MED); a.text(38,11,'A1',2.7,'#d9d8d2',MED); dec(a.im,(x,-.108,.582),.044,Pt(f'contactor_{i}$'),h=.040,rough=.42,depth=.003,cosmin=.8)
    a=Art(40,34,30); a.text(20,5,'13  21  31  43',4.2,'#141414',MONO); a.text(20,29,'14  22  32  44',4.2,'#141414',MONO); a.rect(8,10,24,13,'#26282b'); a.text(20,16.5,B2+' AX22',4.6,'#d9d8d2')
    for x in(cx[0],cx[3]): dec(a.im,(x,-.133,.582),.040,Pt('aux'),rough=.42,depth=.003,cosmin=.8)
    a=Art(42,26,30); [a.text(12+8.2*math.sin(math.radians(q)),12.5-8.2*math.cos(math.radians(q)),s,2.7,'#d9d8d2',MED) for q,s in((-110,'20'),(-55,'24'),(0,'28'),(55,'32'),(110,'36'))]; a.text(32,20,'RESET',3.2,'#d9d8d2',MED); a.text(32,4.5,'TEST',3,'#d9d8d2',MED)
    for x in cx[:3]: dec(a.im,(x,-.093,.536),.042,Pt('overload_\\d'),rough=.42,depth=.003,cosmin=.8)
    a=Art(12.4,3,40); a.line([(6.2,.6),(6.2,2.4)],'#ffffff',.6); 
    for x in cx[:3]: dec(a.im,(x-.009,-.0965,.5385),.0124,Pt('overload_dial'),rough=.4,depth=.003)
    for i in range(4):
        a=Art(21.5,28.5,40,'#5a5140'); a.rect(1.2,1.2,19.1,26.1,'#3b342a',r=1); a.rect(4,13,13.5,11,'#a7541f',r=.6); [a.line([(4,14+k*1.1),(17.5,14+k*1.1)],'#6f3310',.35) for k in range(10)]; a.rect(4,5,13.5,1.3,'#c9c6bd'); a.rect(6,7,2.2,4.6,'#c98f45'); a.rect(13,7,2.2,4.6,'#c98f45'); a.rect(3,24.6,15.5,2.6,'#e6e3d6'); a.text(10.75,25.9,'RM2 24VDC',2.2,'#141414',MED); a.poly([(1.2,1.2),(8,1.2),(1.2,16)],(255,255,255,46)); dec(a.im,(.014+i*.030,-.103,.566),.0215,Pt(f'relay_{i}$'),h=.0285,rough=.12,depth=.003,cosmin=.8)
        a=Art(27,10,30); a.text(13.5,5,'12  14   A1  A2',3,'#141414',MED); dec(a.im,(.014+i*.030,-.060,.5325),.026,Pt('relay_socket'),rough=.5,depth=.003)
    a=Art(22.5,76,30); a.text(11.2,5,B2,4,'#141414'); a.text(11.2,10,'TR10',4.4,'#c02a12')
    for zz,q in((25,'t1  0.1-10 s'),(45,'t2  1-100 s')): [a.line([(11.2+7*math.cos(v),zz+7*math.sin(v)+0),(11.2+8.6*math.cos(v),zz+8.6*math.sin(v))],'#141414',.3) for v in np.linspace(2.4,7,11)]; a.text(11.2,zz+11,q,2.8,'#141414',MED)
    a.text(11.2,63,'24-240V AC/DC',2.5,'#141414',MED); a.text(11.2,71,'15 16 18',3.2,'#141414',MONO); dec(a.im,(.142,-.1005,.565),.0225,Pt('timer$'),h=.076,rough=.42,depth=.003,cosmin=.8)
    a=Art(38,50,30); a.text(19,6,'SR-2 SAFETY',5.4,'#141414'); a.text(22,12,'K1',3.6,'#141414',MED,'mm'); a.text(22,17,'K2',3.6,'#141414',MED); a.rect(4,22,30,17,'#ecebe4','#141414',.3); a.text(19,26.5,'24V DC 3NO+1NC',3.6,'#141414',MED); a.text(19,31,'Cat 4  PL e',3.6,'#141414',MED); a.text(19,35.5,'SN 7741-09',3.2,'#141414',MONO); a.text(19,45,B2,4.6,'#c02a12'); dec(a.im,(.178,-.1065,.565),.038,Pt('safety_relay'),rough=.4,depth=.003,cosmin=.8)
    a=Art(60,46,24,'#e6e2d2'); a.rect(.8,.8,58.4,44.4,outline='#141414',lw=.5); a.text(30,7,'T1 CONTROL TRANSFORMER',3.9,'#141414'); a.text(30,15.5,'160 VA  50/60 Hz',5,'#141414',MED); a.text(30,23,'PRI 400 V   SEC 230 V',4.6,'#141414',MED); a.text(30,30,'ta 40C / B   IP00',4.4,'#141414',MED); a.warn(12,39,5.4,kind='hot'); a.text(38,39,'No 55120-8',4.6,'#141414',MONO); dec(a.im,(-.150,-.123,.385),.044,Pt('tr_coil'),rough=.4,height=8e-5,depth=.004,wear=.14,cosmin=.8)
    a=Art(54,70,24); a.text(27,8,B2+' PS-5',7,'#c02a12'); a.text(27,17,'24 V DC  5 A',7,'#141414'); a.text(48,3.4,'ON',2.6,'#141414',MED); [a.text(27,27+i*5.6,q,4,'#141414',MED) for i,q in enumerate(('IN 100-240 V~ 1.6 A','50/60 Hz','OUT 24-28 V adj.','Efficiency 89 %'))]; a.warn(12,60,6.5,kind='bolt'); a.text(35,60,'SN 22-10488',4.4,'#141414',MONO); dec(a.im,(-.048,-.1225,.385),.054,Pt('psu_face'),rough=.45,depth=.004,cosmin=.8)
    for y,s0 in((.0425,'L  N  PE  -  +'),(-.0425,'+  +   -   -  DC')): pass
    for i in range(3): a=Art(26,46,24); a.text(13,6,B2,5.4,'#1a3f8c'); a.text(13,16,'63A',9.5,'#141414'); a.text(13,25,'gG  500V~',4.6,'#141414',MED); a.text(13,31,'120 kA',4.6,'#141414',MED); a.circ(13,39.5,2.2,'#c01810','#141414',.4); dec(a.im,(.018+i*.036,-.087,.385),.022,Pt('nh_fuse'),rough=.3,depth=.004,cosmin=.8,wear=.08)
    a=Art(80,10,24); a.text(40,5,'1    2    3    4    5    6',5.4,'#d9d8d2',MED); dec(a.im,(.1675,-.080,.400),.074,Pt('dist_base'),rough=.45,depth=.004,cosmin=.8)
    for i in range(3): dec(label(('L3','L2','L1')[i],7,7,'#e6e3d6','#141414',5),(.1310,-.048-.016*i,.364+.026*i),.006,Pt('dist_base'),rough=.45,depth=.004)
    for i in range(44): 
        x=-.205+i*.0063; dec(label(str(i+1),5.4,11.6,'#efede4','#141414',5.2 if i<9 else 4.3,MED),(x,-.073,.238),.0050,Pt('term_(grey|blue|pe)'),h=.0108,rough=.42,depth=.0025,cosmin=.8)
    for i,q in enumerate(('L1','L2','L3','PE','U','V','W','PE','N')): dec(label(q,10,11.6,'#efede4','#141414',6.5),(.078+i*.0124,-.073,.238),.0100,Pt('term_big'),h=.0110,rough=.42,depth=.0025,cosmin=.8)
    def wl(s): a=Art(8,5,50); a.text(4,2.5,s,3.4,'#101010',MONO); return a.im
    sl=M('sleeve')
    for i,x in enumerate(mx): t.decal(wl(str(101+i)),(x,-.067,.778),F,(1,0,0),.0078,.0048,m=sl*Pt('sleeves_a'),rough=.45,depth=.005,cosmin=.25)
    for c in range(4):
        for k in(1,3,5,8): x=-.205+(c*11+k)*.0063; t.decal(wl(str(c*11+k+1).zfill(2)),(x,-.0570,.2005),F,(1,0,0),.0074,.0046,m=sl*Pt('sleeves_fan'),rough=.45,depth=.005,cosmin=.25)
    for i in range(4):
        for s in(-1,1):
            for zz in(.516,.612): t.decal(wl(f'{i+2}{1 if s<0 else 4}'),(.014+i*.030+s*.007,-.058,zz),F,(1,0,0),.0068,.0036,m=sl*Pt('sleeves_b'),rough=.45,depth=.005,cosmin=.25)
    for z in(.725,.565,.238):
        for i in range(18): q=np.maximum(np.abs(X+.2125+(-i)*.025)-.0065,0); r=np.hypot(q,Z-z); t.lay(Pt('rail_')*(t.N[:,1]<-.8)*(Y>-.030)*(1-ss(.0028,.0032,r)),(.02,.02,.02),.9,0,add_h=-5e-4)
    a=Art(300,16,12); a.text(150,8,'PE    '*9,9); dec(a.im,(-.03,-.0566,.1505),.30,Pt('earth_bar'),emboss=-2.5e-4,depth=.003)
print('base+decals %.1f'%(time.time()-t0),flush=True)

# 3. wear ------------------------------------------------------------------------
low=1-ss(.10,.24,Z)
if setn=='door': grip=np.clip(np.exp(-(((DX-.262)/.05)**2+((Z-.49)/.13)**2))+np.exp(-(((DX-.30)/.02)**2)),0,1)*(DY<.0); 
else: grip=np.exp(-(((X-.30)/.03)**2+((Y+.225)/.03)**2))
t.chips(pw,.56,primer=(.44,.40,.33),metal_c=(.46,.45,.43),rust=.75,flat=.18,bias=grip*.05+low*.07)
t.chips(M('zinc_dark'),.42,primer=(.30,.29,.27),rust=.7,flat=.1)
s1=t.scratches(300,1,5,.84); t.lay(s1*pw*.5,t.C*1.30+.05,.58,add_h=-2.5e-5,name='scratches')
if setn=='door':      # swipe marks around the handle, key and isolator
    s2=t.scratches(420,9,6,.70,mask_f=5); hot=np.clip(np.exp(-(((DX-.25)/.045)**2+((Z-.45)/.10)**2))+np.exp(-(((DX-.12)/.03)**2+((Z-.70)/.035)**2)),0,1)*(DY<-.247); t.lay(s2*pw*hot*.8,(.42,.41,.38),.5,add_h=-3e-5,name='scratches')
pl=M('.*plastic','lever.*','duct','cable_black','rubber','w_.*','btn_green','ferrule.*','sleeve'); t.lay(pl*t.edge*(.18+.5*t.noise(60,4,20)),t.C*1.35+.035,.36,name='edge_polish'); t.lay(pl*t.scratches(360,4,5,.82)*.40,t.C*1.25+.03,.6,add_h=-1.5e-5,name='scratches')
lt=M('duct','brk_plastic','grey_plastic','cream_plastic','tie_white','label_white'); t.lay(lt*ss(.40,.70,t.noise(7,4,30))*.42,t.C*np.array([1.0,.88,.62],f32),name='yellowing')
mt=M('cast_alu','zinc.*','steel_dark','brass','copper','tinned','alu_grey','galv.*','screw'); t.lay(mt*t.edge*(.3+.6*t.noise(50,3,21)),t.C*1.4+.05,.26,1,name='edge_polish'); t.lay(mt*t.scratches(340,5,5,.80)*.5,t.C*1.3+.04,.30,add_h=-1.5e-5)
r=ss(.60,.74,t.noise(30,5,22)+t.crev*.16+low*.10+(t.rnd-.5)*.22); t.rust(r*M('zinc','zinc_dark')*.85,.08); t.rust(ss(.62,.74,t.noise(24,5,23)+t.crev*.12+(t.rnd-.5)*.30)*M('screw','steel_dark')*.8,.05)
t.lay(M('galv','galv_pipe')*ss(.56,.70,t.noise(20,5,24)+t.crev*.12+low*.08)*.55,(.70,.70,.67),.85,.15,add_h=2e-5,name='white_rust'); t.rust(ss(.64,.76,t.noise(17,5,25)+t.crev*.14+low*.10)*M('galv','galv_pipe')*.8,.10)
# copper and brass oxidation
cu=M('copper','brass'); n=t.noise(26,5,26); t.lay(cu*ss(.45,.68,n+t.crev*.1)*.62,(.17,.075,.045),.55,.75,name='oxide_brown'); n2=t.noise(34,5,27); t.lay(cu*ss(.60,.72,n2+t.crev*.22-t.edge*.15)*.75,np.array([.13,.36,.27],f32)*(.7+.6*t.noise(120,3,28))[:,None],.88,0,add_h=6e-5,name='verdigris')
# drips --------------------------------------------------------------------------
def drip(m,U,u0,hw,z0,ln,col,amt=.8,seed=0,f=230,rough=.65,name='streaks'):
    q=(U*f+seed*17.3).astype(f32); Q=np.stack([q,np.full(t.n,seed*3.1,f32),Z*7],1); v=_fbm(np.ascontiguousarray(Q),1.,1.,1.,3,seed+200,.6)
    L=ln*(.25+1.1*v); d=(z0-Z)/L; k=ss(.38,.62,v)*(d>0)*(1-ss(.15,1,d))*(1-ss(hw*.88,hw*1.05,np.abs(U-u0)))*m; t.lay(np.clip(k,0,1)*amt,col,rough,name=name)
RU=(.17,.062,.02); GR=(.085,.075,.055)
if setn=='cabinet':
    for sg in(-1,1):
        m=Pt('shell$')*(t.N[:,0]*sg>.7)*(np.abs(X)>.2985)
        for i in range(7): z=.690+i*.019-.002; drip(m,Y,-.115,.060,z,.05 if i else .26,GR,.75,i+sg*20,260); drip(m,Y,-.115,.060,z,.03 if i else .17,RU,.8,i+40+sg*20,300)
        for i,(y,h) in enumerate(((-.17,.02),(-.06,.02),(-.21,.03))): drip(m,Y,y,h,.876,.20,GR,.45,60+i,180)
    m=Pt('shell$')*(t.N[:,0]<-.7)
    for i,z in enumerate((.152,.452,.752)): drip(m,Y,-.215,.022,z,.13,RU,.9,70+i,300)
    fl=Pt('shell$')*(t.N[:,1]<-.7)
    pl=Pt('plate$')
    for i in range(8): drip(pl,X,-.2+i*.055,.012,.145 if i%2 else .85,.05,GR,.5,80+i,300)
    t.rust(Pt('shell$')*(t.up>.8)*(Z<.09)*ss(.50,.64,t.noise(11,5,33)+t.crev*.15)*.9,.10); 
    tp=Pt('(shell$|gland_plate_t|rain)')*(t.up>.7)*(Z>.87); t.rust(tp*ss(.60,.72,t.noise(12,5,34)+t.crev*.25)*.9,.10)
    for x in(-.18,-.10,.01,.08,.155): q=np.hypot(X-x,Y+.115); t.rust(tp*(1-ss(.018,.036,q*(.7+.6*t.noise(40,4,35))))*.8,.08)
    t.lay(M('galv')*ss(.45,.7,t.noise(6,3,36))*.25,(.30,.28,.24),.6)
if setn=='door':
    ofc=Pt('door$')*(DY<-.2495)
    for x in(-.075,.065):
        for i in range(6): z=.130+i*.019-.002; drip(ofc,DX,x,.060,z,.05 if i else .10,GR,.7,i+3,260); drip(ofc,DX,x,.060,z,.035 if i else .08,RU,.8,i+30,300)
    for i,z in enumerate((.152,.452,.752)): drip(ofc,DX,-.287,.020,z,.16,RU,.95,50+i,300); q=np.abs(np.maximum(np.abs(DX+.286)-.018,0))+np.maximum(np.abs(Z-z-.028)-.028,0); t.rust(ofc*(1-ss(.0,.010,q*(.4+1.2*t.noise(40,4,37)))) *.75,.08)
    drip(ofc,DX,.258,.014,.402,.16,RU,.6,60,320); drip(ofc,DX,-.160,.044,.720,.055,GR,.5,61,250); drip(ofc,DX,.06,.042,.571,.05,GR,.5,62,250); drip(ofc,DX,-.16,.032,.587,.05,GR,.45,63,250)
    for i in range(5): drip(ofc,DX,-.24+i*.12,.045,.878,.28,GR,.42,64+i,150)
    ifc=Pt('door$')*(DY>-.249); drip(ifc,DX,0,.27,.86,.25,GR,.25,90,120); t.rust(ifc*(Z<.105)*ss(.45,.60,t.noise(16,5,38))*.8,.10)
    hd=np.exp(-(((DX-.262)/.045)**2+((Z-.49)/.10)**2))*ofc; t.lay(hd*ss(.35,.65,t.noise(30,4,39))*.55,(.05,.045,.035),.45,name='hand_grease')
# ---- burnt breaker F8 (4 in from the right of the row) and its soot plume
bx=.002; d=np.hypot((X-bx)/1.0,np.where(Z>.735,(Z-.735)/3.4,(Z-.735)/1.1)); wob=.65+.7*t.noise(30,5,40); front=(Y<-.02)
pre_=(setn!='door')*front; brn=(1-ss(.03,.090,d*wob))*pre_; t.lay(brn*.55,np.minimum(t.C,np.array([.05,.034,.02],f32)),.85,name='soot')
print('wear %.1f'%(time.time()-t0),flush=True)

# 4. dirt ------------------------------------------------------------------------
keep=M('gauge_face','lens.*','led.*','paper'); t.smudges(1-.7*keep,.10); t.grime(1-.65*keep,.62 if setn!='inside' else .55)
if setn=='cabinet': t.lay(Pt('(lid|duct)')*ss(.5,.7,t.noise(22,4,46))*(t.N[:,1]<-.5)*.28,(.10,.085,.06),.7,name='finger_dirt')
t.dust((1-.5*keep)*(1-.45*(Z>.87)),.50)
# settled dust on every ledge, also under cover (sky mask is black inside the box)
nn=t.noise(15,5,47); n3=t.noise(140,3,48); led=t.up**1.5*ss(.10,.55,.30+.55*nn+.30*t.crev)*(.70+.6*(n3-.5)); inn=(1. if setn=='inside' else np.where((np.abs(X)<.298)&(Z<.87),1.,.16))
led=led*(1-.6*M('w_.*')); t.lay(np.clip(led*inn*1.0,0,.90)*(1-.7*keep),(.33,.285,.215),.93,name='dust'); t.M*=1-.7*np.clip(led*inn,0,1); t.H+=led*(n3-.3)*3e-5
if setn=='cabinet': q=Pt('shell$')*(t.up>.7)*(Z<.10); t.lay(q*ss(.35,.6,t.noise(9,5,49)+.25*ss(-.09,-.01,Y))*.65,(.27,.23,.17),.95,name='dust')
if setn=='inside':
    b=Pt('mcb_7$'); hot=1-ss(.016,.050,np.sqrt((Z-.752)**2+(Y+.095)**2)*(.55+.9*t.noise(26,4,41)))
    t.lay(b*ss(.05,.5,hot),(.17,.075,.022),.5); t.lay(b*ss(.35,.75,hot),(.012,.010,.009),.88,name='burn'); bl,_=t.cells(230,42); t.H+=b*ss(.3,.8,hot)*(.5-bl)*9e-4
    w=Pt('wire_a_burnt'); t.lay(w*1.,(.012,.011,.010),.92); t.H+=w*(t.noise(260,3,43)-.5)*9e-4; t.lay(Pt('(sleeves_a|ferrules_a)')*(np.abs(X-bx)<.006)*.9,(.03,.022,.014),.8)
    nb=Pt('mcb_(6|8)$')*(1-ss(.009,.017,np.abs(X-bx)*(.7+.6*t.noise(40,4,50))))*(1-ss(.0,.05,np.abs(Z-.745))); t.lay(nb,(.10,.045,.016),.6); t.lay(ss(.4,.8,nb),(.012,.010,.009),.9)
halo=(1-ss(.012,.050,d*wob))*pre_*(1-.45*t.up*(t.noise(60,3,51)>.5)); t.lay(halo*.95,np.minimum(t.C,np.array([.007,.0065,.006],f32)),.93,0,name='soot')
if setn=='inside': t.lay(b*ss(.55,.70,t.noise(70,4,52))*ss(.55,.95,hot)*.55,(.20,.19,.175),.96,0,name='ash'); t.lay(b*ss(.58,.68,t.noise(45,3,53))*ss(.3,.6,hot)*(1-ss(.75,.95,hot))*.8,(.03,.012,.005),.16,name='melt')
t.R=np.where(M('relay_case')&(t.N[:,1]<-.8),np.minimum(t.R,.32),t.R)
t.save(out,'ElectricalPanel_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
