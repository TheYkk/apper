import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=67); t.rescale(2.6); M=t.mat; Pt=t.part; X,Y,Z=t.P.T*1000        # millimetres here
bases(t,dict(paint_light=('#c4c2b6',.44),paint_dark=('#23282c',.50),accent=('#cf4d0c',.40),bottle=('#1c5a60',.36)))
t.base(M('polymer'),hexc('#25282b'),.60,0,var=.08,grain=9e-5,grain_f=800); t.base(M('btn_grey'),hexc('#7d8486'),.5)
pm=lambda x,y,z:(x/1000,y/1000,z/1000); HOT=hexc('#22f0c0'); COOL=hexc('#0a8f9e'); W='#e6e3d6'; INK='#1b1d1e'; S=lambda s:(0,s,0)
def dec(im,x,z,s,y,w,m,**k): t.decal(im,pm(x,s*y,z),S(s),UP,w/1000,m=m,depth=k.pop('depth',.0025),**k)
# plasma: turbulent filaments around a white hot core
pl=M('plasma','plasma_soft'); n=t.noise(75,4,4,sq=(.30,1,1)); fil=ss(.50,.64,n); fil2=ss(.56,.66,t.noise(130,3,8,sq=(.4,1,1))); pulse=.5+.5*np.sin(X/62*6.283*3+n*5)
t.lay(pl,HOT*.45,.12); t.Em+=((COOL*.22+HOT*(.16+.34*pulse)[:,None])+np.array([.42,.95,.78],f32)*(fil*.42+fil2*.25)[:,None])*pl[:,None]*np.where(M('plasma'),1.,.8)[:,None]
lens=Pt('muz_lens'); r_=np.hypot(Y,Z-148)/9; t.Em+=lens[:,None]*np.array([.7,1.,.9],f32)*(1-ss(0,.6,r_))[:,None]
# ---- shell drawings, both sides
for s in(-1,1):
    sh=Pt('shell_[lr]')*(t.N[:,1]*s>.6); fx=lambda x,s=s:(100+s*0+(x+20) if s<0 else 100-(x+20)); q=lambda x,z:(fx(x),178-z); a=Art(200,56,36); L=lambda p,lw=.42:a.line([q(*v) for v in p],'#fff',lw)
    L([(-54,120),(-54,132),(-49.5,136.5),(-49.5,163),(-54,167.5),(-54,174)]); L([(-118,162),(-108,162),(-104,166),(-70,166),(-66,170),(-66,174)]); L([(-49.5,166),(-10,166),(-6,170),(66,170)]); L([(66,140),(76,140)]); L([(66,156),(76,156)])
    [a.rect(q(69,152)[0]-2,q(69,152)[1]+i*3.2,4,1.3,'#fff',r=.6) for i in range(4)]; [a.circ(*q(x,z),.8,'#fff') for x,z in((-58,126.5),(-114,157),(70,166))]
    engrave(t,a.im,pm(-20,s*17,150),S(s),UP,.200,.056,m=sh,cut=3.6e-4,depth=.003)
    a=Art(116,8,60); a.text(1,4,'HPP-4',6.2,INK,STEN,'lm'); a.text(35,4,BRAND+' ARMS   PLASMA PISTOL   CAL 9 kJ',3.2,INK,MED,'lm'); a.rect(32,1,.6,6,'#cf4d0c'); dec(a.im,8,126.3,s,17,104,sh,rough=.55,wear=.20)
    a=Art(60,5,70); a.text(1,2.5,'CONTAINMENT  2.4 T',2.6,INK,BOLD,'lm'); a.text(59,2.5,'DO NOT OPEN',2.6,'#b03a08',BOLD,'rm'); dec(a.im,30,168,s,17,54,sh,rough=.55,wear=.20)
    if s>0:
        dec(warnlabel(30,13,'PLASMA CLASS 3',['Vent before','changing the cell'],'hot',bar='#d9b01a',ppm=60),-74,165.0,s,17,13,sh,rough=.34,height=5e-5,wear=.18); a=Art(26,10,70); a.text(13,3,'SN 167-20418',3.6,INK,MONO); barcode(a,2,5.2,22,4,11,INK); dec(a.im,-88,127.5,s,17,25,sh,rough=.55,wear=.18)
    else:
        a=Art(46,5,70); [a.text(3+i*5.2+.8,2.5,q_,1.9,INK) for i,q_ in enumerate(('PWR','ARM','VNT','SET'))]; dec(a.im,-79.8,128.0,s,17,46,sh,rough=.55)
        a=Art(30,4,70); a.text(15,2,'HV-OS 2.1',2.6,W); dec(a.im,-82,159.3,s,20.2,26,Pt('scr_frame'),rough=.45,cosmin=.6)
    # dark plate, frame, selector marks
    p_=Pt('frame_plate'); a=Art(120,14,50); x=lambda v,s=s:(60+(v-7) if s<0 else 60-(v-7))
    if s>0: a.text(68,7.6,'VOLTA',8.2,W,STEN); a.text(92,7.6,'IX',5.6,'#ff7a28',STEN); a.poly([(6,12),(10,3),(13,3),(9,12)],'#ff7a28'); a.poly([(12,12),(16,3),(19,3),(15,12)],'#ff7a28'); dec(a.im,7,114.2,s,14.8,96,p_,rough=.5,wear=.22)
    
    fr=Pt('frame$'); a=Art(40,22,60); [a.text(20+(12.5 if s<0 else -12.5)*math.cos(an),11-9.2*math.sin(an),c,3.6,col) for an,c,col in((.62,'2',W),(0.0-.62,'S',GR),)]; dec(a.im,-64,114,s,13,40,fr,rough=.5)
    a=Art(60,20,50); [a.line([(4+i*5,17),(9+i*5,3)],'#fff',.7) for i in range(8)]; engrave(t,a.im,pm(-94,s*13,113),S(s),UP,.034,.011,m=fr,cut=3.5e-4,depth=.003)
    # rubber grip panels: diamond checkering with a clean border and logo field
    g=Pt('grip_panels')*(t.N[:,1]*s>.6); u=(X+97)-(Z-50)*.245; in_=ss(11.0,10.2,np.abs(u))*ss(16.5,18,Z)*ss(86,84,Z)*ss(8.4,9.4,np.hypot(X+89,Z-78))*ss(5,6,np.hypot(X+106,Z-22)); A_,B_=(u*.8+Z*.6)/2.3,(-u*.8+Z*.6)/2.3; dia=np.minimum(np.abs(A_%1-.5),np.abs(B_%1-.5)); t.H-=g*in_*(1-ss(.0,.24,dia))*5.5e-4; t.lay(g*in_*ss(.25,.42,dia)*.5,(.035,.036,.036),.55)
    a=Art(12,12,90,'#a9814a'); a.circ(6,6,5.6,'#12282b','#d9b46a',.5); a.text(6,6.1,'H',6.6,'#e8c885',STEN); dec(a.im,-89,78,s,15.4,10.8,Pt('grip_badge'),rough=.32,metal=.6)
# base LEDs: four lit, one amber
for i in range(5): glow(t,Pt('base_leds')&(np.abs(X-(-122+i*7.4))<3),HOT if i<4 else hexc('#ff8a2b'),.95 if i<4 else .5,.2)
a=Art(56,8,50); a.text(28,4,'CAPACITOR  /  5 CELLS',3.2,W); dec(a.im,-107,2.6,-1,15,34,Pt('grip_base'),rough=.6)
# ---- displays
a=scr(39,17,80,'#02090a'); C_='#3df0c8'; a.text(1.5,2.4,'CHAMBER',2.5,C_,BOLD,'lm'); a.text(37.5,2.4,'SAFE',2.6,'#ff9a3a',BOLD,'rm'); a.line([(0,4.4),(39,4.4)],'#14564c',.25); a.text(1.2,9.2,'87',8.2,'#d8fff4',MONO,'lm'); a.text(12.0,11.0,'%',3.4,C_,MONO,'lm'); [a.rect(1.5+i*1.55,14,1.1,2,(C_ if i<8 else '#0d2c28')) for i in range(9)]
a.circ(22.5,10.6,4.9,None,'#14564c',.3); a.d.arc([(22.5-4.4)*80,(10.6-4.4)*80,(22.5+4.4)*80,(10.6+4.4)*80],-90,190,fill=C_,width=70); a.text(22.5,10.6,'9.1',2.3,'#d8fff4',MONO)
for i,(k_,v_,c_) in enumerate((('T','412K',C_),('B','2.4T',C_),('SHOT','26',C_),('GAS','61%','#ff9a3a'))): a.text(29,6.4+i*2.9,k_,2.1,'#6fbfae',MED,'lm'); a.text(38,6.4+i*2.9,v_,2.3,c_,MONO,'rm')
t.decal(a.im,pm(-82,-19,149),S(-1),UP,.0385,.0168,m=Pt('scr_face'),depth=.003)
on=np.array([-.555,0,.832]); a=scr(15,21,80,'#02090a'); a.text(7.5,9.5,'26',9.6,'#d8fff4',MONO); a.text(7.5,2.5,'READY',2.5,'#3df0c8'); [a.rect(1.6+i*2.05,15.6,1.4,3.6,('#3df0c8' if i<5 else '#0d2c28')) for i in range(6)]; t.decal(a.im,pm(-102.3,0,178.4),on,(.832,0,.555),.0150,.0212,m=Pt('oled_face'),depth=.003)
# coolant gauge
a=Art(14,14,90,'#e9e5d6'); a.circ(7,7,6.6,None,'#111',.25)
for i in range(31): an=math.radians(-135+i*9); r0=5.0 if i%5 else 4.4; a.line([(7+r0*math.sin(an),7-r0*math.cos(an)),(7+5.8*math.sin(an),7-5.8*math.cos(an))],'#111' if i<24 else '#c2200f',.22)
[a.text(7+3.5*math.sin(math.radians(-135+i*54)),7-3.5*math.cos(math.radians(-135+i*54)),str(i*4),1.7,'#111',MED) for i in range(6)]; a.text(7,10.6,'MPa',1.5,'#111',MED); an=math.radians(42); a.poly([(7-.35*math.cos(an),7-.35*math.sin(an)),(7+4.9*math.sin(an),7-4.9*math.cos(an)),(7+.35*math.cos(an),7+.35*math.sin(an))],'#c2200f'); a.circ(7,7,.9,'#222'); t.decal(a.im,pm(116,-14.8,106),S(-1),UP,.0137,m=M('gauge'),rough=.12,depth=.003)
# bottle: hazard ring and wrapped lettering seen from both sides
b=Pt('bottle$'); t.lay(b*(np.abs(X-131)<2.4),hexc('#e0a80c'),.4,name='decals'); 
for s in(-1,1): a=Art(36,14,60); a.text(18,4.6,'Ar / H2',5.4,W); a.text(18,10,'COOLANT 20 MPa',3.4,W,MED); t.decal(a.im,pm(109 if s>0 else 100.5,s*10,106),S(s),UP,.025 if s>0 else .012,m=b,rough=.4,depth=.004,wear=.2)
# hazard stripe on the muzzle ring, cell cap legends, knob marks
an=np.degrees(np.arctan2(Y,Z-148)); t.lay(Pt('muz_ring')*((an/15)%2<1),(.012,.013,.014),.5,name='decals'); an2=np.degrees(np.arctan2(Y,Z-138))
a=Art(32,32,50); a.d.arc([4*50,4*50,28*50,28*50],-60,200,fill=W,width=35); a.text(16,8.2,'TURN  PULL',2.8,W); a.text(16,24.4,'EC-9',4.4,W,STEN); t.decal(a.im,pm(-156,0,138),(-1,0,0),UP,.031,m=Pt('cell_cap'),rough=.45,depth=.003,wear=.2)
t.lay(Pt('cell_ring')*(np.abs(an2)<4),hexc(OR),.4)
g_=Pt('selector_lever'); a=Art(10,4,80); a.line([(1,2),(8,2)],'#fff',.7); [dec(a.im,-52,114.4,s,18,8,g_,rough=.4) for s in(-1,1)]
glow(t,M('led_green'),hexc('#58ff9c'),1.); 
# light spill from the plasma on the parts next to it
d1=np.hypot(Y,Z-148); near=np.exp(-np.maximum(d1-8,0)/5.5)*((X>0)&(X<60)|(X>80)&(X<176)); spill=Pt('chamber_(coils|rods|caps)|barrel_coils|shell_core|win_frame|win_bars|shroud$|muz_body|muz_prongs')*near; rad=t.N[:,1]*Y+t.N[:,2]*(Z-148)
t.Em+=(HOT*(spill*np.where(rad>0,.10,.55))[:,None])*(t.C*.7+.3)
t.Em+=HOT*(Pt('cell_cage|cell_ring')*np.where((t.N[:,1]*Y+t.N[:,2]*(Z-138))>0,.0,.35))[:,None]
# heat tint towards the muzzle
mz=Pt('muz_body|muz_prongs'); d=(X-164)/36+(t.noise(26,3,6)-.5)*.5
for a_,b_,c in((-.1,.25,(.42,.28,.12)),(.18,.5,(.30,.14,.22)),(.42,.8,(.12,.16,.36)),(.75,1.2,(.24,.23,.24))): t.lay(ss(a_-.12,a_,d)*(1-ss(b_-.08,b_+.08,d))*mz*.45,c,.30)
t.lay(Pt('muz_body')*ss(170,176,X)*(.4+.6*t.noise(60,3,27))*.75,(.012,.011,.010),.9,0,name='soot'); t.lay(Pt('muz_tips')*ss(.35,.65,t.noise(60,3,28))*.7,(.02,.018,.016),.7,0,name='soot')
print('base+decals %.1f'%(time.time()-t0),flush=True)
bias=Pt('grip|charge|frame|cell_cap|selector')*.04+ss(120,170,X)*.05
wear(t,.60,rust=.10,primer=(.13,.145,.15),bias=bias,sc=.42,flat=.04,streak=.0)
po=M('polymer'); t.lay(po*t.edge*(.15+.5*t.noise(60,4,20)),(.11,.115,.12),.42,name='edge_polish'); t.lay(po*t.scratches(380,4,5,.81)*.5,(.13,.135,.14),.6,add_h=-1.6e-5,name='scratches')
gm=M('gunmetal','steel_dark'); t.lay(gm*ss(.50,.85,t.edge*(.5+.8*t.noise(38,4,65)))*.85,(.46,.45,.44),.27,1,name='edge_polish')
handgrease(t,[(pm(-98,0,55),.045),(pm(-64,0,114),.02),(pm(-140,0,138),.03),(pm(20,0,125),.03)],1-pl,.40)
lit=M('plasma','plasma_soft','screen','screen2','led_green','charge_led','gauge'); dirt(t,lit*.95,.80,.26,dcol=(.34,.31,.26),sm=.09)
low=1-ss(2,16,Z+(t.noise(60,4,83)-.5)*16); t.lay(low*.45*ss(.35,.65,t.noise(90,4,84)),(.30,.25,.19),.93,name='mud')
screen(t,M('screen','screen2'),.12)
finish(t,out,'PlasmaPistol_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
