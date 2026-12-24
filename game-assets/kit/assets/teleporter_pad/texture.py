import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *; from texkit import _fbm
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=101); t.rescale(.85 if setn!='aux' else 1.1); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
W='#e4e1d5'; INK='#1b1f22'; YE='#e0a80c'; OG='#cf4d0c'; VI=hexc('#8f5cff'); CC=hexc('#39c8ec'); WH=np.array([.85,.92,1.],f32)
def rz(v,a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return np.array([v[0]*c-v[1]*s,v[0]*s+v[1]*c,v[2]])
r=np.hypot(X,Y); an=np.degrees(np.arctan2(Y,X)); PY=(90,205,335)
if setn=='beam':
    ca,sa=np.cos(np.radians(an)),np.sin(np.radians(an)); u=np.clip((Z-.2)/2.13,0,1); mix=lambda q:VI*(1-q)[:,None]+CC*q[:,None]; fade=(.25+.75*np.clip(np.abs(u-.5)*2,0,1)**1.4)
    def cyl(fr,fz,sd,o=3): return _fbm(np.stack([ca*fr,sa*fr,Z*fz],1).astype(f32),1.,1.,1.,o,sd,.55)
    t.C[:]=0; a=np.zeros(t.n,f32); o_=Pt('e1_'); i_=Pt('e2_')
    st=ss(.55,.70,cyl(26,.9,3)); fine=ss(.62,.74,cyl(60,1.6,5,2)); band=ss(.10,.02,np.abs(((Z+.004*np.sin(an*.2))/.18)%1-.5)); dash=((an+np.floor(Z/.18)*37)%30<17)
    t.C+=(mix(u)*(.30+.55*st+.8*fine+.7*band*dash)[:,None])*o_[:,None]; a+=o_*np.clip(.035+.13*st*fade+.20*fine*fade+.34*band*dash,0,.6)
    hel=((an/360+Z*.9)%.5)/.5; h=np.exp(-((hel-.5)/.05)**2)+.45*np.exp(-((hel-.5)/.16)**2); h2=((an/360-Z*1.7)%.3333)/.3333; hh=np.exp(-((h2-.5)/.03)**2)
    t.C+=(mix(1-u)*(.3+.8*h)[:,None]+WH*(hh*.7)[:,None])*i_[:,None]; a+=i_*np.clip(.03+.40*h*(.5+.5*ss(.35,.6,cyl(14,3,9)))+.5*hh*ss(.42,.6,cyl(9,5,12)),0,.8)
    # code columns drifting through the outer shell
    for k in range(12):
        ar=Art(60,700,5); rg=np.random.default_rng(k); [ar.text(30,20+i*22,''.join(rg.choice(list('0123456789ABCDEF'),4)),17,'#fff',MONO) for i in range(30) if rg.random()<.62]; d=k*30+9; m=amask(t,ar.im,rz((.54,0,1.0+(k%3)*.45),d),rz((1,0,0),d),UP,.050,.58,m=o_,depth=.012); t.C+=(WH*.8-t.C)*m[:,None]; a=np.maximum(a,m*.55)
    ri=Pt('e3_'); e=np.minimum.reduce([np.abs(r-q) for q in(.5,.47,.46,.43,.4)]); t.C+=(CC*.7+WH*.5*ss(.004,.001,e)[:,None])*ri[:,None]; a+=ri*np.clip(.22+.7*ss(.004,.001,e)+.4*((an%6)<1.2),0,1)
    sp=Pt('e4_'); t.C+=(WH*.9)*sp[:,None]; a+=sp*.55
    a=np.clip(a,0,1); t.Em=np.clip(t.C,0,1)*.75; t.C=t.C*.10; t.R[:]=.9; t.M[:]=0; t.H[:]=0; name='TeleporterPad_Beam'; t.layers['beam_opacity']=a; t.save(out,name,masks='--masks' in sys.argv); save_opacity(t,a,out,name); print('done beam'); sys.exit()
bases(t,dict(bottle=('#1c5a60',.36))); lit=M('strip.*','lens.*','screen.*','lamp.*','tile_glow','gauge')
if setn=='pad':
    # glass tiles: etched hexagon circuit lit from below, brighter towards the centre
    tl=M('tile_glow'); hx=np.array([(.196*(q+k*.5),.196*k*.8660) for q in range(-2,3) for k in range(-2,3) if (q+k)**2<5],f32); D=np.stack([(X-h[0])**2+(Y-h[1])**2 for h in hx],1); i=D.argmin(1); lx,ly=X-hx[i,0],Y-hx[i,1]; ap=np.max([lx*math.cos(math.radians(k*60))+ly*math.sin(math.radians(k*60)) for k in range(6)],0); q=ap/.0875
    line=ss(.05,.02,np.abs(q-.86))+ss(.04,.015,np.abs(q-.55))+ss(.04,.015,np.abs(q-.22)); la=np.degrees(np.arctan2(ly,lx)); spoke=ss(.0022,.0008,np.minimum.reduce([np.abs(lx*math.sin(math.radians(k*60+30))-ly*math.cos(math.radians(k*60+30))) for k in range(3)]))*(q>.25)*(q<.84); c0=1-.45*r/.6
    t.lay(tl,(.03,.02,.07),.12); t.Em+=tl[:,None]*(VI*(.20*c0*(1.1-q)+.10)[:,None]+(CC*.45+WH*.45)*(np.clip(line+spoke,0,1)*(.45+.55*c0))[:,None]); t.H-=tl*np.clip(line+spoke,0,1)*2e-4
    for k,h in enumerate(hx): ar=Art(40,16,16); ar.text(20,8,f'T-{k+1:02d}',11,'#fff',MONO); m=amask(t,ar.im,(h[0],h[1]-.060,.195),TOP,(0,1,0),.030,m=tl,depth=.006); t.Em+=WH*(m*.7)[:,None]
    glow(t,M('strip_plasma'),VI*1.15,.95,.2); glow(t,M('strip_cyan'),hexc(CY),.85,.3); glow(t,M('lamp_amber'),hexc('#ff9a1a'),.85,.2)
    # tread plate relief on the deck sectors and the ramp
    sc=Pt('b_sect|b_ramp$')*(t.N[:,2]>.6); u_,v_=(X+Y)*.7071/.034,(X-Y)*.7071/.034; cu,cv=u_%1-.5,v_%1-.5; odd=(np.floor(u_)+np.floor(v_))%2; bar=np.where(odd<.5,(np.abs(cu)<.36)&(np.abs(cv)<.11),(np.abs(cv)<.36)&(np.abs(cu)<.11)); ed=Pt('b_ramp$')|((r>.745)&(r<1.045)); br=bar*sc*ed; t.H+=br*8e-4; t.lay(br*ss(.35,.6,t.noise(14,4,33))*.75,(.42,.42,.42),.32,1,name='tread_wear')
    st=Pt('b_sect')*(t.N[:,2]>.6); w=ss(.62,.0,np.abs(X))*(Y<0); foot=t.noise(6,4,34); t.lay(st*w*ss(.50,.70,foot)*.45,(.20,.19,.17),.55,name='foot_traffic')
    # sector stencils, hazard ring, foot plate marks
    for k in range(8):
        d=k*45+22.5; tx=('SECTOR','CLEAR')[k%2]; ar=Art(420,150,6); ar.text(210,50,f'{k+1:02d}',74,W,STEN); ar.text(210,112,('PAD 475','STAND CLEAR','NO METAL','STAND CLEAR','PAD 475','STAND CLEAR','ENTRY','STAND CLEAR')[k],26,W); t.decal(ar.im,rz((.895,0,.176),d),TOP,rz((-1,0,0),d),.42,.15,m=Pt('b_sect'),rough=.55,wear=.40,depth=.006,cosmin=.6)
        ar=Art(300,260,5); ar.line([(20,40),(280,40)],'#fff',2); ar.line([(20,220),(280,220)],'#fff',2); engrave(t,ar.im,rz((.895,0,.176),d),TOP,rz((-1,0,0),d),.55,.30,m=Pt('b_sect'),cut=6e-4,depth=.006,cosmin=.6)
    hz=st*(r>1.048); t.lay(hz,hexc(YE),.46,name='decals'); t.lay(hz*(((an+0)/3)%2<1),(.013,.014,.014),.5,name='decals')
    ft=Pt('b_foot$')*(t.N[:,2]>.6); t.lay(ft*(((an+11.25)%22.5>9)&((an+11.25)%22.5<13.5))*(r>1.205)*0,hexc(YE),.5)
    for k in range(16):
        d=k*22.5+22.5*.5*0; ar=Art(300,46,10); s=('HALVORN','EXIT','GRID A','473 kg MAX','HV-TP 475','GRID B','HALVORN','LIFT HERE')[k%8]; ar.text(150,23,s,24,INK if 1 else W); t.decal(ar.im,rz((1.1485,0,.128 if k%2 else .128),d),rz((1,0,.6),d),UP,.24,m=Pt('b_skirt'),rough=.5,wear=.28,depth=.03,cosmin=.6) if k%2==0 and k!=12 else None
    hs=M('hazard_side'); t.base(hs,hexc(YE),.44,0,var=.06); t.lay(hs*(((Y+Z*.9)/.07)%2<1),(.014,.015,.016),.5,name='decals')
    ar=Art(700,120,8); ar.text(350,60,'<<  ONE PERSON AT A TIME  >>',40,W,BOLD); t.decal(ar.im,(0,-1.44,.090),(0,-.22,.975),(0,1,0),.62,.106,m=Pt('b_ramp$'),rough=.55,wear=.42,depth=.03,cosmin=.6)
    # deck glow falling on the ring next to the groove
    t.Em+=VI*(Pt('b_pad_ring|b_deck|b_sect|b_tile_fr|b_pad$')*np.exp(-np.abs(r-.69)/.035)*.12)[:,None]
elif setn=='pylons':
    for k,d in enumerate(PY):
        for s in(-1,1):
            n_=rz((0,s,0),d); q=lambda x,z,s=s:(300+(x-.95)*1000*(1 if s<0 else -1),1200-(z-1.30)*1000); m=Pt('y_body')*((t.N@n_.astype(f32))>.6); ar=Art(600,2400,3); L=lambda *p:ar.line([q(*v) for v in p],'#fff',3); L((.84,.46),(1.16,.46)); L((.86,2.05),(1.04,2.05)); L((.93,.50),(1.092,.50),(1.05,1.06),(1.012,1.62),(.975,1.985),(.905,1.985),(.928,1.40),(.923,.90),(.93,.50)); L((.80,2.30),(.88,2.42)); [ar.rect(q(1.03,.22)[0]-40,q(1.03,.22)[1]+i*12,80,5,'#fff',r=2) for i in range(4)]
            engrave(t,ar.im,rz((.95,s*.075,1.30),d),n_,UP,.6,2.4,m=m,cut=7e-4,depth=.012)
            ar=Art(300,260,8); ar.text(150,70,'ABC'[k],110,INK,STEN); ar.text(150,165,'PYLON',34,INK); ar.rect(80,195,140,8,OG); ar.text(150,226,'FIELD COIL 6.2 T',17,INK,MED); t.decal(ar.im,rz((.985,s*.075,.352),d),n_,UP,.20,m=m,rough=.5,wear=.32,depth=.012)
            ar=Art(200,60,12); ar.text(100,30,BRAND,34,W); t.decal(ar.im,rz((.966,s*.083,2.08),d),n_,UP,.13,m=Pt('y_band'),rough=.5,wear=.28,depth=.01)
        nb=rz((1,0,.12),d); ar=Art(100,560,8); ar.warn(50,60,34,kind='bolt'); g=Image.new('RGBA',(420*8,90*8),(0,0,0,0)); G=ImageDraw.Draw(g); G.text((210*8,28*8),'HV-TP 475',fill=W,font=font(STEN,int(40*8*1.2)),anchor='mm'); G.text((210*8,68*8),'DO NOT TOUCH WHILE CHARGING',fill='#ffb060',font=font(BOLD,int(17*8*1.3)),anchor='mm'); ar.im.alpha_composite(g.rotate(90,expand=True),(5*8,110*8)); t.decal(ar.im,rz((1.132,0,.700),d),nb,UP,.098,.55,m=Pt('y_back'),rough=.5,wear=.25,depth=.05)
        ar=Art(96,146,12,'#b3170f'); ar.text(48,30,'BREAK',20,'#fff'); ar.text(48,54,'GLASS',20,'#fff'); ar.circ(48,98,26,'#7d0d08','#fff',2); ar.text(48,98,'OFF',18,'#fff'); t.decal(ar.im,rz((1.182,0,.30),d),rz((1,0,0),d),UP,.094,m=Pt('y_disp'),rough=.4,depth=.006,wear=.12)
    sp=M('strip_plasma'); glow(t,sp,VI*1.15,.95,.2,ss(-.7,.4,np.sin(Z*52))); cl=Pt('y_(coils|coil_brk|body)'); inn=np.exp(-np.maximum(r-.88,0)/.022)*(Z>.3)*(Z<2.3); t.Em+=VI*(cl*inn*.16)[:,None]*(t.C*.7+.3)
    co=Pt('y_coils'); t.lay(co*ss(.4,.6,t.noise(22,3,14))*(1-t.edge)*.45,(.30,.085,.035),.30,.35)
elif setn=='ring':
    rg=Pt('r_ring'); ou=rg*(t.N[:,2]<.5)*(r>.74)
    for k in range(6):
        d=(k*60+0)%360; ar=Art(420,70,8); ar.text(210,35,(BRAND+' TRANSIT','HV-TP 475')[k%2],31 if k%2==0 else 34,INK,BOLD if k%2==0 else STEN); t.decal(ar.im,rz((.770,0,.0),d-4)+np.array([0,0,2.467]),rz((1,0,0),d-4),UP,.30,.050,m=rg,rough=.5,wear=.25,depth=.05,cosmin=.5)
    t.lay(rg*(np.abs(Z-2.415)<.008)*(r>.75),hexc(OG),.44,name='decals'); sm=((an/15)%1); ln=rg*(np.abs(sm-.5)*15*math.pi/180*.77<.0016); t.H-=ln*7e-4; t.lay(ln*.7,(.02,.02,.02),.8,name='panel_lines')
    bn=Pt('r_bands'); u=np.abs(((an/6)%1)-.5); hz=Pt('q_rotor')*(t.N[:,2]>.6)*(r>.475)*(r<.505); t.lay(hz,hexc(YE),.45,name='decals'); t.lay(hz*(((an/5)%2)<1),(.013,.014,.014),.5,name='decals')
    for k in range(8):
        d=k*45; ar=Art(60,24,16); ar.text(30,12,f'E{k+1}',20,W,STEN); t.decal(ar.im,rz((.452,0,2.44),d+22),rz((-1,0,0),d+22),UP,.055,m=Pt('q_rotor'),rough=.45,depth=.03,wear=.15)
    glow(t,M('strip_plasma'),VI*1.15,.95,.2); glow(t,M('strip_cyan'),hexc(CY),.85,.3); glow(t,M('lens_cyan'),np.array([.45,.9,1.],f32),.95,.08)
    L=M('lens_main'); q=r/.066; t.lay(L,(.03,.02,.08),.05); t.Em+=L[:,None]*(VI*(.25+.35*(.5+.5*np.sin(q*38)))[:,None]+WH*(1-ss(.0,.45,q))[:,None]*.9)
    dn=t.dn*np.exp(-np.abs(r-.665)/.05)+t.dn*np.exp(-r/.10); t.Em+=VI*(Pt('r_ring|r_bands|q_hub$|q_rotor|q_heads')*dn*.14)[:,None]*(t.C*.7+.3)
    ar=Art(300,300,5); ar.circ(150,150,140,None,'#fff',2); ar.circ(150,150,95,None,'#fff',2); [ar.line([(150+95*math.cos(k*math.pi/3),150+95*math.sin(k*math.pi/3)),(150+140*math.cos(k*math.pi/3),150+140*math.sin(k*math.pi/3))],'#fff',2) for k in range(6)]; engrave(t,ar.im,(0,0,2.48),TOP,(0,1,0),.3,m=Pt('q_hub$'),cut=5e-4,depth=.08,cosmin=.3)
else:
    c,s=math.cos(math.radians(-52)),math.sin(math.radians(-52)); C0=np.array([1.2,-1.48,0]); T=lambda x,y,z:rz((x,y*c-z*s-.040,y*s+z*c+1.060),24)+C0; Tn=rz((0,-c,-s),24); Tu=rz((0,-s,c),24)
    b=M('btn_lit'); cols=[hexc(q) for q in('#e8e4d2','#2fb8c9','#d8761a','#36b45c','#8f5cff','#2fb8c9','#e8e4d2','#c9291c')]
    lx=(t.P-T(0,0,0).astype(f32))@rz((1,0,0),24).astype(f32)
    for k in range(8): m=b&(np.abs(lx-(-.216+k*.0415))<.018); t.lay(m,cols[k]*.55+.03,.32); t.Em+=cols[k]*(m*(.30 if k%3!=1 else .05)*np.clip(t.N@Tn,0,1))[:,None]
    V='#a88bff'; a=scr(336,236,9); a.rect(0,0,336,17,'#1a1040'); a.text(6,9,BRAND+' TRANSIT CONTROL',9,V,BOLD,'lm'); a.text(330,9,'PAD 475   READY',9,GR,MONO,'rm')
    box(a,5,22,150,140,'TARGET  KEPLER-9 C',V,7); cx,cy=80,100; a.circ(cx,cy,48,'#0d1440',V,.9); [a.d.arc([(cx-48)*9,(cy-48*abs(math.sin(k*.45)))*9,(cx+48)*9,(cy+48*abs(math.sin(k*.45)))*9],0,360,fill='#3d2f80',width=4) for k in range(1,4)]; [a.d.arc([(cx-48*abs(math.sin(k*.45)))*9,(cy-48)*9,(cx+48*abs(math.sin(k*.45)))*9,(cy+48)*9],0,360,fill='#3d2f80',width=4) for k in range(1,4)]
    a.circ(cx+18,cy-14,7,None,OR,1.2); a.circ(cx+18,cy-14,2,OR); a.line([(cx+18,cy-14),(142,46)],OR,.7); a.text(142,40,'LZ-04',7,OR,MONO,'rm')
    box(a,161,22,170,84,'BUFFER',V,7); wave(a,165,36,162,34,5,CY,.9,fill=True); wave(a,165,70,162,32,9,V,.9,(3,8,17),True)
    box(a,161,111,170,51,'SUBJECT',V,7); table(a,166,130,160,[('MASS','82.4 kg',CY),('PATTERN','99.98 %',GR)],8.5); box(a,5,167,150,64,'FIELD',V,7); bars(a,10,181,140,46,14,8,V); box(a,161,167,104,64,'LOG',V,7); log(a,165,183,[('14:27 SYNC ok',GR),('14:26 COIL 6.2T',CY),('14:25 PAD CLEAR',GR),('14:21 DRIFT .02',OR)],6.6,1.6); a.rect(271,169,60,60,'#2a1a66',V,1.2,4); a.text(301,192,'SEND',16,'#f0eaff'); a.text(301,212,'HOLD 2 s',7,V); t.decal(a.im,T(-.070,-.025,.032),Tn,Tu,.336,.236,m=Pt('c_screen'),depth=.006)
    a=scr(106,118,10,'#070414'); a.text(53,9,'OPERATOR',8,V); 
    for fx,fy,hh,aa in((30,46,30,-14),(45,36,36,-4),(60,37,35,5),(74,46,29,14)):
        dx,dy=math.sin(math.radians(aa)),-math.cos(math.radians(aa)); a.line([(fx-dx*2,76),(fx+dx*hh*.9,76+dy*hh*1.05)],'#5b3fd0',10); a.circ(fx+dx*hh*.9,76+dy*hh*1.05,5,'#5b3fd0')
    a.circ(52,86,21,'#5b3fd0'); a.line([(70,92),(88,74)],'#5b3fd0',10); a.circ(88,74,5,'#5b3fd0'); [a.line([(6,22+k*4),(100,22+k*4)],'#120a30',.7) for k in range(23)]; a.line([(4,70),(102,70)],'#d7caff',1.2); a.text(53,113,'PLACE HAND',7,GR); t.decal(a.im,T(.183,-.0355,.068),Tn,Tu,.106,.118,m=Pt('c_palm_f'),depth=.004)
    a=Art(520,340,8); [a.text(260-216+k*41.5,170+144,q,9,W) for k,q in enumerate(('SCAN','LOCK','HOLD','SYNC','SEND','RECV','LOG','ABORT'))]; a.text(190,14+3,'HV-TP 475   CONTROL',11,W); a.text(260+150,170+78,'ENABLE',8,W); a.text(260+212,170+88,'STOP',8,'#ff6a50'); t.decal(a.im,T(0,-.030,0),Tn,Tu,.52,.34,m=Pt('c_head'),rough=.45,depth=.006,wear=.1)
    a=Art(60,60,14,YE); a.d.arc([4*14,4*14,56*14,56*14],0,360,fill=INK,width=18); t.decal(a.im,T(.212,-.040,-.046),Tn,Tu,.060,m=Pt('c_estop_b'),rough=.42,depth=.005)
    for sd in(-1,1): a=Art(100,560,8); g=Image.new('RGBA',(500*8,80*8),(0,0,0,0)); ImageDraw.Draw(g).text((250*8,40*8),'TRANSIT CONTROL',fill=W,font=font(BOLD,int(44*8*1.2)),anchor='mm'); a.im.alpha_composite(g.rotate(90*(1 if sd<0 else -1),expand=True),(10*8,30*8)); t.decal(a.im,rz((sd*.082,.018,.48),24)+C0,rz((sd,0,0),24),UP,.075,.44,m=Pt('c_post_pl'),rough=.5,wear=.22,depth=.006)
    # power unit
    a=Art(460,300,8); a.text(230,22,'POWER UNIT  475-P',22,W); [a.text(50+k*50,86,q,9,W) for k,q in enumerate(('MAIN','BUS','COIL','ERR'))]; [a.text(270+k*52,120,q,9,W) for k,q in enumerate(('B1','B2','B3','B4','B5'))]; a.rect(14,140,432,146,None,'#59636a',1,5); a.text(230,160,'480 kW PEAK',22,'#ffb060'); a.text(230,190,'CHARGE 38 s   /   HOLD 6 s',14,W,MED); a.warn(70,235,34,kind='bolt'); a.text(265,225,'WAIT FOR GREEN LAMP',16,W); a.text(265,250,'BEFORE OPENING THE CABINET',14,W,MED); t.decal(a.im,(-.15,1.385,.52),FRONT,UP,.46,.30,m=Pt('u_front'),rough=.45,depth=.005,wear=.2)
    for k,cc in enumerate((GR,GR,CY,'#5a1410')): glow(t,M('lamp')&(np.abs(X-(-.33+k*.05))<.02)&(Y>1),hexc(cc),.95 if k<3 else .15,.2)
    t.lay(Pt('u_brk')*(Z>.622),hexc(OG),.42)
    a=Art(480,250,8); a.text(240,100,'SERVICE',60,W,STEN); a.text(240,160,'TURN OFF BREAKERS B1 TO B5 FIRST',20,W,MED); rim(a,10,10,460,230,lw=2,c=16); g=a.im.rotate(90,expand=True); t.decal(g,(-.442,1.56,.41),LEFT,UP,.25,.48,m=Pt('u_door'),rough=.5,wear=.28,depth=.01)
    a=Art(560,670,4); a.line([(10,120),(550,120)],'#fff',2); a.line([(10,560),(550,560)],'#fff',2); [engrave(t,a.im,(-.15,1.56+sd*.165,.385),(0,sd,0),UP,.56,.67,m=Pt('u_body'),cut=6e-4,depth=.01) for sd in(-1,1)]
    for y_ in(1.470,1.650):
        for d in(0,-90,90,-45): n_=rz((1,0,0),d); a=Art(120,260,8); a.text(60,40,'He',52,W,STEN); a.text(60,85,'COOLANT',20,W); a.text(60,112,'20 MPa',18,W,MED); a.rect(20,130,80,5,YE); a.warn(60,170,22,kind='!'); t.decal(a.im,np.array([.33,y_,.40])+n_*.08,n_,UP,.055,.12,m=Pt('u_tank$'),rough=.42,wear=.25,depth=.012) if d in(0,-90) else None
    bt=Pt('u_tank$'); t.lay(bt*(np.abs(Z-.625)<.018),hexc(YE),.42,name='decals')
    a=Art(45,45,24,'#e9e5d6'); [a.line([(22.5+(15 if k%5 else 13)*math.sin(q),22.5-(15 if k%5 else 13)*math.cos(q)),(22.5+18*math.sin(q),22.5-18*math.cos(q))],'#111' if k<24 else '#c2200f',.7) for k in range(31) for q in(math.radians(-135+k*9),)]; q=math.radians(50); a.line([(22.5,22.5),(22.5+15*math.sin(q),22.5-15*math.cos(q))],'#c2200f',1.2); a.circ(22.5,22.5,2.6,'#222'); a.text(22.5,33,'MPa',5,'#111',MED); t.decal(a.im,(.33,1.416,.78),FRONT,UP,.045,m=M('gauge'),rough=.12,depth=.005)
    glow(t,M('strip_cyan'),hexc(CY),.85,.3); q=Pt('c_cable_b'); t.lay(q*((Y/.07)%1<.14),(.02,.02,.02),.5); q=Pt('u_hose$'); t.lay(q*ss(.35,.7,t.noise(12,3,18))*.4,(.06,.058,.055),.75)
print('base+decals %.1f'%(time.time()-t0),flush=True)
low=1-ss(.02,.30,Z)
wear(t,dict(pad=.60,pylons=.52,ring=.42,aux=.54)[setn],rust=.28,bias=low*(.07 if setn in('pad','aux') else 0),streak=dict(pad=.20,pylons=.34,ring=.18,aux=.30)[setn],flat=.10)
if setn=='aux': handgrease(t,[(T(-.07,-.03,0),.16),(T(.18,-.03,.05),.10),(T(-.31,0,0),.10),(T(.31,0,0),.10),((-.44,1.45,.45),.10),((.33,1.47,.79),.07)],1-lit,.42); t.oil([((x,1.39,.17),.04,.10) for x in(-.3,-.15,0)]+[((-.15,1.75,.22),.08,.12)],1,.55)
elif setn=='pylons': t.oil([(rz((.92,s*.07,.84),d),.03,.18) for d in PY for s in(-1,1)],1,.45); handgrease(t,[(rz((1.16,0,.3),d),.12) for d in PY],1,.4)
elif setn=='pad': t.oil([((.55,.75,.176),.09,.0),((-.62,.60,.176),.07,.0),((-.12,-1.3,.12),.05,.0)],1-lit,.55)
dirt(t,lit*.92,.80,.50 if setn!='ring' else .60,low=.10 if setn in('pad','aux') else 0)
if setn=='pad': tl=M('tile_glow'); t.lay(tl*t.scratches(300,5,4,.80)*.35,(.10,.09,.14),.5); t.R+=tl*ss(.45,.7,t.noise(9,4,40))*.25
if setn=='aux': screen(t,M('screen.*'),.12)
finish(t,out,'TeleporterPad_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
