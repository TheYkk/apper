import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=6); t.rescale(.7/.26); M=t.mat; P=t.part; mm=1e-3
BRAND='HALVORN'; WHT='#d9d6c8'; ORG='#e0641a'
X,Y,Z=t.P[:,0]/mm,t.P[:,1]/mm,t.P[:,2]/mm
F=((0,-1,0),(0,0,1)); B=((0,1,0),(0,0,1)); R=((1,0,0),(0,0,1)); L=((-1,0,0),(0,0,1)); U=((0,0,1),(0,1,0))
def dec(a,c,fr,w,**k): t.decal(a.im,tuple(v*mm for v in c),fr[0],fr[1],w*mm,depth=k.pop('depth',.0022),**k)
# spots a hand keeps touching: (centre mm, radius mm)
def spots(l): return np.clip(sum(t.near(np.array(c)*mm,r*mm) for c,r in l),0,1)
HAND=spots([((-34,-4,106),20),((-33,-4,72),10),((1,-4,156),11),((19,-4,154),10),((34,-4,78),8),((-32,-8,40),26),((32,-8,40),26),((-18,-18,72),6),((6,-18,55),9),((0,33,140),12),((-30,21,84),9),((30,21,84),9)])
NS=lambda f,o=4,s=0:t.noise(f,o,s)
# 1. moulded base coats ------------------------------------------------------
# spark-eroded mould texture: two grain sizes, pits not bumps
VDI=lambda m,h,f=1500:t.lay(m,add_h=(ss(.35,.62,NS(f,2,61))-.5)*h+(NS(f*.45,2,62)-.5)*h*.22)
OL=hexc('#4d5236'); ol=M('housing_olive'); hb=M('housing_black','battery_black'); fb=M('face_black')
t.base(ol,OL,.56,0,var=.06,rvar=.05); VDI(ol,4.2e-5,1750); sun=ss(.42,.72,NS(5,3,5))*ss(-.1,.6,t.up+.35*t.sky); t.lay(ol*sun*.35,hexc('#7b7a58'),.64,name='sun_fade')
t.base(hb,(.020,.021,.022),.60,0,var=.08,part_var=.12,rvar=.05); VDI(hb,5e-5,1750); t.lay(M('battery_black')*.6,(.027,.026,.025),.62)
t.base(fb,(.014,.0145,.016),.44,0,var=.05,rvar=.05,part_var=.12); VDI(fb,1.6e-5,1900)
for n,c,r,g in(('rubber',(.019,.019,.019),.80,7e-5),('seal_rubber',(.012,.012,.012),.85,3e-5),('ptt_rubber',(.024,.024,.025),.74,4e-5),('knob_rubber',(.021,.021,.022),.70,3e-5),('antenna_rubber',(.017,.017,.018),.66,3.5e-5)): t.base(M(n),c,r,0,var=.16,rvar=.06,grain=g,grain_f=1300,part_var=.08)
t.lay(M('rubber','antenna_rubber')*ss(.48,.75,NS(9,4,7))*.45,(.055,.053,.050),.88,name='rubber_bloom')
t.base(M('key_rubber'),(.060,.061,.064),.62,0,var=.05,grain=2e-5,grain_f=1500,part_var=.07); t.base(M('key_func'),(.135,.135,.128),.60,0,var=.05,grain=2e-5,grain_f=1500,part_var=.06)
t.lay(P('key_exit'),hexc('#8f2c14'),.60); t.lay(P('key_menu|side_key_2'),hexc('#c25a17'),.60)
t.base(M('orange_plastic'),hexc('#d4540f'),.46,0,var=.07,grain=2.5e-5,grain_f=1500,part_var=.05)
t.base(M('steel'),(.50,.49,.47),.33,1,var=.15,part_var=.16,hue=(.36,.33,.28)); t.base(M('aluminium'),(.66,.66,.66),.30,1,var=.05); t.base(M('brass'),(.60,.42,.19),.32,1,var=.15,hue=(.30,.19,.08)); t.base(M('gold'),(.86,.60,.24),.24,1,var=.08,hue=(.55,.32,.12))
for (cx,cy) in((1,-4.5),(18.8,-4.5)):          # turned finish on the knob caps
    r=np.hypot(X-cx,Y-cy); w=M('aluminium')&(r<8); t.lay(w,add_h=np.sin(r*26)*7e-6)
gm=M('grille_metal'); t.base(gm,(.030,.031,.033),.50,0,var=.06,grain=3e-5,grain_f=1100); t.base(M('cloth'),(.010,.010,.011),.95)
t.lay(M('cloth'),add_h=np.sin(X*9)*np.sin(Z*9)*4e-5)
cp=M('clip_paint'); t.base(cp,(.026,.027,.029),.40,0,var=.05,grain=5e-5,grain_f=700)
cord=M('cord'); t.base(cord,(.030,.031,.028),.85,0,var=.12); br=np.sin(Z*5.2+np.arctan2(Y-10,X-37.6)*2)*np.sin(Z*5.2-np.arctan2(Y-10,X-37.6)*2); t.lay(cord,add_h=br*1.4e-4); t.lay(cord*ss(.35,.6,br)*ss(.0,.3,np.sin(Z*1.3)),hexc('#c8581a'),.85)
t.lay(M('lcd_frame'),(.012,.012,.013),.35)
for n,c in(('green',(.02,.42,.06)),('amber',(.62,.22,.02)),('red',(.40,.015,.012))): t.lay(M('led_'+n),c,.12)
# 2. moulded relief ----------------------------------------------------------
a=Art(24,10,30); a.text(12,5,'MIC / SP',5.6); dec(a,(31+1.8,-4,105.6),((1,0,0),(0,1,0)),13.5,emboss=2.6e-4,m=P('port_cover'))
a=Art(30,9,30); a.text(15,4.5,'IP67',6); dec(a,(24,14.2,107.8),B,11,emboss=2.6e-4,m=P('housing_rear'))
a=Art(40,10,30); a.text(20,5,BRAND,7.6); dec(a,(0,29,99-6),B,30,emboss=2.6e-4,m=P('battery_outer')); 
a=Art(16,16,30); a.circ(8,8,7,outline='#fff',lw=.7); a.text(8,8.2,'H',9.5); 
for s in(-1,1): dec(a,(s*32.6,-4,135),R if s>0 else L,11,emboss=5e-4,m=P('bumper_top'))
for (x,z,s) in((-22.5,90.6,'+'),(-22.5,77.0,'-')): pass
a=Art(12,20,30); a.poly([(6,3),(10,9),(2,9)],'#fff'); a.rect(4.6,9,2.8,7,'#fff')
for s in(-1,1): dec(a,(s*31.0,21.4,81.6),R if s>0 else L,4,emboss=2e-4,m=P('latch_slide'))
# speaker plate: pressed ring around the hole field; ejector pin marks on the housing back
for x,z in((-22,105.6),(-22,137.0),(8,107)): 
    d=np.hypot(X-x,Z-z); t.H+=P('housing_rear')*(Y>13)*ss(2.0,2.2,d)*(1-ss(2.3,2.5,d))*-6e-5
# 3. printing ----------------------------------------------------------------
pr=dict(rough=.42,height=1.6e-5)
# faceplate legends, 52 x 115 mm, origin top left (z=142)
a=Art(52,115,40); px=lambda x:x+26; pz=lambda z:142-z
T=lambda x,z,s,sz,c=WHT,an='mm',f='BarlowCondensed-Bold':a.text(px(x),pz(z),s,sz,c,f,an)
T(-23.4,139.1,BRAND,4.0,an='lm'); T(23.4,139.1,'FM-620',3.0,ORG,an='rm'); a.rect(px(-3.6),pz(139.35),13.5,.55,ORG)
T(21.4,128.6,'TX',2.0); T(21.4,121.2,'RX',2.0); T(21.4,117.0,'VOX',1.6,'#8d8b80'); 
T(0,30.4,'VHF / UHF  FIELD TRANSCEIVER',1.9,'#b9b6a8'); a.line([(px(-23),pz(30.4)),(px(-16.4),pz(30.4))],ORG,.35); a.line([(px(16.4),pz(30.4)),(px(23),pz(30.4))],ORG,.35)
a.rect(px(-24.6),pz(77.4),49.2,45.0,outline='#5d5c55',lw=.22,r=2.4)
T(-19.8,111.3,'SPK',1.7,'#8d8b80'); T(19.8,111.3,'0.5 W',1.7,'#8d8b80')
dec(a,(0,-16.5,84.5),F,52,h=115*mm,m=P('faceplate'),wear=.25,**pr)
# LCD bezel legends
a=Art(41.4,22.4,40); a.text(20.7,1.55,'DUAL WATCH',1.5,'#9a978a'); a.text(3.4,1.55,'A/B',1.5,'#9a978a'); a.text(37.6,1.55,'LOCK',1.5,'#9a978a'); dec(a,(-3,-17.7,124.6),F,41.4,m=P('lcd_bezel'),wear=.22,**pr)
# keys
lab=dict(menu=('MENU',''),up=('^',''),down=('v',''),exit=('EXIT',''),a=('A','SCAN'),b=('B','VFO'),c=('C','PWR'),d=('D','CALL'),star=('*','LOCK'),hash=('#','CODE'))
lab.update({'0':('0','SQL'),'1':('1','STEP'),'2':('2','TXP'),'3':('3','SAVE'),'4':('4','VOX'),'5':('5','W/N'),'6':('6','ABR'),'7':('7','TDR'),'8':('8','BEEP'),'9':('9','TOT')})
rows=[['menu','up','down','exit'],['1','2','3','a'],['4','5','6','b'],['7','8','9','c'],['star','0','hash','d']]; heavy={'2','5','menu','up'}
for r,row in enumerate(rows):
    for c,k in enumerate(row):
        a=Art(10.2,6.6,60); q,s=lab[k]; K='#e6e3d6'
        if q=='^': a.poly([(5.1,1.7),(7.3,4.8),(2.9,4.8)],K)
        elif q=='v': a.poly([(5.1,4.9),(7.3,1.8),(2.9,1.8)],K)
        elif not s: a.text(5.1,3.3,q,2.7,K)
        else: a.text(3.1,3.35 if q!='*' else 4.2,q,4.3 if q!='*' else 6,K); a.text(6.9,3.45,s,1.75,'#e98a3c' if k not in 'abcd' else '#1a1a1a')
        dec(a,(-18+c*12,-17.9,72-r*8.6),F,10.2,m=P(f'key_{k}$'),rough=.5,height=1.5e-5,wear=.41 if k in heavy else .29)
# side keys and PTT
a=Art(10,7,60); a.text(5,3.5,'MONI',2.6,'#e6e3d6'); dec(a,(-32.6,-4,77),L,10,m=P('side_key_1'),rough=.5,wear=.33)
a=Art(10,7,60); a.circ(5,3.5,1.1,'#1a1a1a'); [a.line([(5+1.6*math.cos(i*math.pi/4),3.5+1.6*math.sin(i*math.pi/4)),(5+2.5*math.cos(i*math.pi/4),3.5+2.5*math.sin(i*math.pi/4))],'#1a1a1a',.35) for i in range(8)]; dec(a,(-32.6,-4,68),L,10,m=P('side_key_2'),rough=.5,wear=.30)
a=Art(12,8,60); a.text(6,4,'PTT',4.6,ORG); dec(a,(-34,-4,118.6),L,10,m=P('ptt_button'),rough=.5,wear=.34)
a=Art(20,5,50); a.text(10,2.5,'EMERGENCY',2.9,WHT); dec(a,(31,-4,87.0),R,14,m=ol,rough=.45,wear=.30)
# top deck: channel numbers round the knob, volume arc, antenna warning
a=Art(56,20,60); cx=lambda x:x+28; cy=lambda y:10-(y+4.6)
for i in range(16):
    an=math.radians(90+34-(i-6)*22.5); xx,yy=1+8.75*math.cos(an),-4.5+8.75*math.sin(an); a.text(cx(xx),cy(yy),str(i+1),2.0,ORG if i in(0,15) else WHT)
for i in range(11):
    an=math.radians(232-i*27.7); xx,yy=18.8+7.2*math.cos(an),-4.5+7.2*math.sin(an); w=.22+.05*i; a.circ(cx(xx),cy(yy),w,WHT)
a.text(cx(12.9),cy(-12.7),'OFF',1.7,ORG); a.text(cx(23.2),cy(-12.8),'VOL',1.7,WHT); a.text(cx(-9.6),cy(3.6),'CH',1.9,WHT)
dec(a,(0,-4.6,147),U,56,h=20*mm,m=P('top_deck'),wear=.23,**pr)
# lower front legends + tape
a=Art(20,4,50); a.text(10,2,'MIC',2.4,WHT); dec(a,(21,-17,8.8),F,12,m=ol,rough=.45,wear=.30)
tape=Art(41,11,40); rng=np.random.default_rng(3)
top=[(1+i*.65,1+rng.random()*.35) for i in range(61)]; rt_=[(40+(i%2)*.5-rng.random()*.3,1.2+i*.62) for i in range(15)]; bot=[(40-i*.65,10-rng.random()*.35) for i in range(61)]; lf_=[(1-(i%2)*.55+rng.random()*.3,9.8-i*.62) for i in range(15)]
tape.poly(top+rt_+bot+lf_,'#c9b98a'); tape.text(20.5,5.6,'TEAM 4 - MARA',3.5,'#1b2036','PermanentMarker'); tape.im=tape.im.rotate(1.6,resample=Image.BICUBIC,expand=False)
m0=t.part('housing_front'); dec(tape,(-6,-17,15.2),F,39,m=m0,rough=.78,height=1.7e-4,wear=0,depth=.0011); tz=(np.abs(X+6)<18.6)&(np.abs(Z-15.2)<4.4)&m0&(Y<-16)
t.lay(tz,add_h=(NS(420,3,71)-.5)*7e-5+ss(.62,.70,t.noise(70,2,72,sq=(1,1,.12)))*5e-5); t.lay(tz*ss(.5,.72,NS(40,4,73))*.45,(.24,.17,.09),.7,name='tape_stain')
tape_m=tz
# battery data label (recess 49.4 x 33.4 mm)
a=Art(48.4,32.4,40,bg='#b9bab6'); K='#17181a'; a.rect(.6,.6,47.2,31.2,outline=K,lw=.25,r=1); a.rect(.6,.6,47.2,6,K,r=1); a.text(2.2,3.7,BRAND,4.2,'#d9d9d4',anchor='lm'); a.text(46.4,3.7,'Li-ion BATTERY PACK',2.1,'#d9d9d4',anchor='rm')
for i,(k,v) in enumerate((('MODEL','HB-74L'),('RATING','7.4 V  2800 mAh'),('ENERGY','20.7 Wh'),('CHARGE','8.4 V MAX  1.4 A'),('SERIAL','74L-0619-20385'))): a.text(2.2,9+i*2.75,k,1.9,K,'BarlowCondensed-Medium','lm'); a.text(10.6,9+i*2.75,v,2.1,K,'ShareTechMono','lm')
for i,s in enumerate(('CAUTION: do not open, crush, short circuit','or heat above 60 C. Use only HC-9 charger.')): a.text(2.2,23.2+i*2.2,s,1.75,K,'BarlowCondensed-Medium','lm')
x=2.2; rr=np.random.default_rng(8)
while x<27: w=.18*rr.integers(1,4); a.rect(x,27.2,w,3.4,K); x+=w+.18*rr.integers(1,3)
a.warn(41.5,13,4.2,kind='!'); a.circ(36.8,28.6,1.9,outline=K,lw=.3); a.text(36.8,28.7,'Li',2.2,K); a.rect(40,25.4,5.2,5.2,outline=K,lw=.3); a.line([(40.2,25.6),(45,30.4)],K,.3); a.line([(45,25.6),(40.2,30.4)],K,.3)
dec(a,(0,28.6,22),B,48.4,m=P('battery_outer'),rough=.36,height=8e-5,wear=.27,depth=.0008)
# faded inspection sticker on the rear shell, asset tag on the olive side
a=Art(11,20,50,bg='#c9a53a'); a.rect(.4,.4,10.2,19.2,outline='#222',lw=.25); a.rect(.4,.4,10.2,4,'#222'); a.text(5.5,2.5,'CHECKED',2.3,'#c9a53a'); a.text(5.5,6.4,'RADIO SHOP',1.7,'#222'); a.text(5.5,11,'11-24',2.7,'#22305c','PermanentMarker'); a.line([(1.5,13.4),(9.5,13.4)],'#222',.18); a.text(5.5,16.6,'R.O.',3.2,'#22305c','PermanentMarker')
dec(a,(22.9,14,121.4),B,10.4,m=P('housing_rear'),rough=.45,height=9e-5,wear=.30,depth=.0008)
a=Art(19,8,50,bg='#d5d2c6'); a.rect(0,0,19,2.2,'#a63a1c'); a.text(9.5,1.2,'ASSET',1.7,'#eee'); x=1.4
while x<17.4: w=.14*rr.integers(1,4); a.rect(x,2.8,w,2.8,'#222'); x+=w+.14*rr.integers(1,3)
a.text(9.5,6.9,'FR-00417',1.8,'#222','ShareTechMono'); dec(a,(31,-4,64),R,14.6,m=ol,rough=.42,height=8e-5,wear=.26,depth=.001)
# LCD content ------------------------------------------------------------
lcd=M('lcd'); G='#11200f'; a=Art(35,16,50); a.rect(0,0,35,16,'#8fc25a')
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
def seg(a,x,y,w,h,s,c,ghost='#84b552',lw=.16):
    k=h*lw; g=.18*k; sl=.10
    pt=lambda u,v:(x+u+(h-v)*sl,y+v)
    H=lambda v:[pt(g+k/2,v),pt(g+k,v-k/2),pt(w-g-k,v-k/2),pt(w-g-k/2,v),pt(w-g-k,v+k/2),pt(g+k,v+k/2)]
    V=lambda u,v0,v1:[pt(u,v0+g),pt(u+k/2,v0+g+k/2),pt(u+k/2,v1-g-k/2),pt(u,v1-g),pt(u-k/2,v1-g-k/2),pt(u-k/2,v0+g+k/2)]
    P_={'a':H(k/2),'g':H(h/2),'d':H(h-k/2),'f':V(k/2,k/2,h/2),'e':V(k/2,h/2,h-k/2),'b':V(w-k/2,k/2,h/2),'c':V(w-k/2,h/2,h-k/2)}
    for q,poly in P_.items(): a.poly(poly,c if q in SEG.get(s,'') else ghost)
def num(a,x,y,w,h,s,gap):
    for ch in s:
        if ch=='.': a.rect(x-.25*gap,y+h*.86,h*.13,h*.13,G); x+=h*.16; continue
        seg(a,x,y,w,h,ch,G); x+=w+gap
a.text(2.3,1.9,'A',1.9,G); a.poly([(1.5,3.9),(3.1,4.7),(1.5,5.5)],G); num(a,4.2,2.9,3.0,5.4,'446.050',.62); num(a,27.6,4.9,1.8,3.4,'07',.5)
a.line([(1.2,9.2),(33.8,9.2)],G,.14); num(a,4.2,10,2.05,3.7,'145.225',.5); a.text(2.3,11.9,'B',1.9,G); num(a,27.6,10.3,1.8,3.4,'12',.5)
for i in range(6): a.rect(20.4+i*.85,13.6-i*.45,.6,.55+i*.45,G if i<5 else '#84b552')
a.text(8.2,1.7,'CTCSS',1.35,G); a.text(13.4,1.7,'VOX',1.35,G); a.text(17.4,1.7,'DW',1.35,G); a.text(21,1.7,'FM',1.35,G,anchor='mm')
a.rect(28.6,.95,4.2,1.7,outline=G,lw=.2); a.rect(32.8,1.4,.4,.8,G); [a.rect(29+i*1.2,1.3,.9,1.0,G) for i in range(2)]
a.im=a.im.convert('RGBA'); dec(a,(-3,-15.3,124.6),F,35,h=16*mm,m=lcd,rough=.09,depth=.001)
lc=t.C.copy(); vig=1-ss(.55,1.15,np.hypot((X+3)/17.5,(Z-124.6)/8)); 
print('base+decals %.1f'%(time.time()-t0),flush=True)
# 4. wear --------------------------------------------------------------------
nl=1-lcd.astype(f32)
soft=M('rubber','ptt_rubber','knob_rubber','key_rubber','key_func','antenna_rubber'); hard=ol|hb|fb|M('orange_plastic')
t.lay(soft*HAND*(.35+.5*NS(24,4,19))*.75,t.C*1.15+.006,.34,name='finger_polish'); t.lay(hard*HAND*(.3+.6*NS(24,4,18))*.75,t.C*1.08+.004,.32,name='finger_polish')
ed=t.edge*(.25+.75*NS(50,4,20)); t.lay(hard*ss(.18,.62,ed)*.60,t.C*1.5+.035,.38,name='edge_polish'); t.lay(soft*ed*.42,t.C*1.4+.022,.55,name='edge_polish')
# knocks: crushed plastic on proud corners
kn=ss(.50,.58,t.edge*(.35+.75*NS(34,4,29))+(NS(130,3,30)-.5)*.35)*(ol|hb|M('rubber')); t.lay(kn*.7,t.C*1.7+.05,.72,add_h=-6e-5,name='knocks')
for f,seed,thr,amt,dh in((520,1,.83,.55,-2.0e-5),(300,2,.875,.8,-4.5e-5),(800,4,.80,.35,-1.0e-5)):
    sc=t.scratches(f,seed,5,thr,mask_f=11)*(1-tape_m); t.lay(sc*hard*amt,t.C*1.7+.045,.60,add_h=dh,name='scratches')
t.lay(t.scratches(330,6,4,.84)*lcd*.5,t.C*1.1+.03,.42,name='lcd_scratches')
rub=ss(.40,.58,t.edge*(.20+.85*ss(.35,.65,NS(11,4,50)))+(NS(60,4,51)-.5)*.5+spots([((-9,33,42),9),((9,34,40),8),((0,33,139),10)])*.62*(Y>30)*ss(.25,.6,NS(22,4,57)))*cp   # long bare stretches where the clip rides on belts
t.lay(rub,(.052,.030,.022),.6,0,add_h=-3e-5,name='clip_primer'); rb=ss(.25,.75,rub+(NS(110,3,52)-.5)*.5)*rub; t.lay(rb,(.46,.45,.43),.30,1,add_h=-4e-5,name='clip_bare')
t.chips(cp,.56,primer=(.20,.19,.175),metal_c=(.48,.47,.45),rust=.45,flat=.15,thick=9e-5,bias=spots([((0,34,42),14),((0,34,138),12)])*.14); t.lay(cp*t.scratches(260,8,5,.83)*.7,(.40,.39,.37),.36,1,add_h=-2e-5,name='scratches')
gw=ss(.50,.66,t.edge*(.15+.35*NS(60,3,53))+ss(.35,.8,NS(7,3,54))*.42+(NS(90,3,55)-.5)*.3)*gm; t.lay(gw,(.40,.39,.37),.36,1,add_h=-3e-5,name='grille_wear')
mt=M('steel','aluminium','brass','gold'); t.lay(mt*t.edge*(.3+.6*NS(50,3,21)),t.C*1.35+.04,.24,1,name='edge_polish'); t.lay(mt*t.scratches(340,5,5,.79)*.55,t.C*.7,.45,add_h=-1.2e-5,name='scratches')
t.rust(ss(.56,.72,NS(26,5,23)+t.crev*.18+(t.rnd-.5)*.16)*M('steel')*.8,.08); t.lay(M('brass','gold')*ss(.55,.75,NS(30,4,24)+t.crev*.2)*.5,(.10,.075,.035),.6,name='tarnish')
print('wear %.1f'%(time.time()-t0),flush=True)
# 5. dirt --------------------------------------------------------------------
t.smudges(1,.10); t.grime(nl,.85,color=(.040,.031,.021))
hole=P('speaker_cloth|key_bed'); t.lay(hole*ss(.35,.7,NS(30,4,31))*.6,(.10,.080,.055),.95,name='packed_dust')
seam=t.crev*(ol|hb|fb|M('seal_rubber','rubber'))*ss(.40,.66,NS(20,4,32)); t.lay(seam*.50,(.17,.13,.085),.92,name='seam_dust')
gd=(gm|P('mic_insert'))*np.clip(t.occ*1.3+t.crev*.6,0,1)*ss(.3,.6,NS(28,4,33)); t.lay(gd*.6,(.19,.15,.10),.93,name='grille_dust')
t.runs(hard|soft,(.075,.058,.038),.30,60,.06,.72,seed=9,name='water_runs')
low=1-ss(2,34,Z+(NS(12,4,34)-.5)*34); t.lay(low*ss(.42,.66,NS(48,5,35))*.55*(1-.65*tape_m)*(1-.5*P('battery_outer')),(.20,.155,.10),.92,name='mud',add_h=1.5e-5)
t.dust((1-.75*lcd)*(1-.62*M('antenna_rubber')*(1-.6*ss(.4,.7,NS(8,4,56)))),.50,color=(.33,.28,.21))
# fingerprints: greasy arcs on LCD and glossy plate
for i,(x,z) in enumerate(((3,127),(-10,121),(12,36),(-14,111.5))):
    d=np.hypot((X-x)/5,(Z-z)/6.5); w=(Y<-14)*(1-ss(.6,1,d)); t.R+=w*(np.sin(np.hypot(X-x+2,Z-z-2)*13+NS(20,2,40+i)*5)*.5+.5)*.16
t.R[lcd]=np.clip(t.R[lcd],.07,.36)
# 6. light -------------------------------------------------------------------
t.Em[lcd]=(lc*(.42+.58*vig[:,None])*.16)[lcd]; t.Em[M('led_green')]=(.04,.9,.10)
t.save(out,'WalkieTalkie_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
