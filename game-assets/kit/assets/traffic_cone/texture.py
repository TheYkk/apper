import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from streettex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=23,size={'cone':.52,'lamp':.36}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; F=(0,-1,0); BK=(0,1,0); UP=(0,0,1); K='#141414'
Rz=lambda z:.1420+(z-.046)/.696*(.0300-.1420)
sh=np.clip((Z-.10)/.64,0,1.6); cx=.020*sh**2; cy=-.008*sh**1.6; Rxy=np.hypot(X-cx,Y-cy); TH=np.degrees(np.arctan2(X-cx,-(Y-cy)))
mean1=lambda a:a/a.mean(0,keepdims=True)
def hexgrid(u,v,p):
    b0=np.round(v/(p*.866)); best=None
    for b in(b0,b0+np.sign(v-b0*p*.866)):
        a=np.round(u/p-(b%2)*.5)+(b%2)*.5; d=np.hypot(u-a*p,v-b*p*.866)
        if best is None: best=d; ia=a;ib=b
        else: s=d<best; best=np.where(s,d,best); ia=np.where(s,a,ia); ib=np.where(s,b,ib)
    return best,ia,ib
if setn=='cone':
    or_=M('pvc_orange'); rb=M('rubber'); rf=M('reflective'); ORG=hexc('#f2500f')
    # PVC body: pigment swirl from the mould, sun fade on one side, thumb-smooth sheen
    sw=t.warp(5,.10,3,3).noise(9,4,4); t.base(or_,ORG,.36,0,var=.07,grain=5e-5,grain_f=520); t.lay(or_*ss(.50,.72,sw)*.35,hexc('#d93c06'),.40)
    sun=np.clip((X*.6-Y*.35)/.10,-1,1)*.5+.5; t.lay(or_*np.clip(sun*.55+ss(.40,.72,t.noise(4,4,5))*.45,0,1)*.55,hexc('#ef8a56'),.54,name='sun_fade')
    t.H+=or_*(t.noise(26,3,6)-.5)*3.5e-4
    ml=or_*np.minimum(np.abs(((TH-52+90)%180)-90)*np.pi/180*Rxy,1); t.H+=or_*np.where(ml<.0011,3e-4,0); t.lay(or_*(ml<.0011)*.35,hexc('#ffa070'),.5,name='mould_line')
    # rubber: ground tyre crumb with coloured flecks
    d,ci=t.cells(260,7); d2,ci2=t.cells(520,8); t.base(rb,(.018,.0175,.017),.82,0,var=.25,grain=1.1e-4,grain_f=700); t.lay(rb*.75,(.012+.026*ci)[:,None]*np.array((1,.98,.95),f32),.84,name='rubber_crumb'); t.H+=rb*(ss(.6,.1,d)*4.2e-4+(ci2-.5)*1.3e-4)
    for i,c in enumerate(('#7d2a1c','#38577a','#8a8a84')): t.lay(rb*(np.abs(ci2-.12-.3*i)<.010)*ss(.55,.35,d2)*.9,hexc(c),.8,name='crumb_flecks')
    # prismatic sheeting: honeycomb cells sealed at the borders
    s_=np.radians(TH)*Rxy; D,ia,ib=hexgrid(s_,Z,.0056); hid=(np.sin(ia*12.9898+ib*78.233)*43758.5453)%1; wall=ss(.00225,.00265,D)
    t.base(rf,(.70,.71,.70),.24,.0,var=.03,grain=0); t.lay(rf*.9,((.62+.18*hid)[:,None]*np.array((1,1.,.985),f32)),.20,.25); t.lay(rf*wall*.8,(.80,.81,.80),.38,0,add_h=9e-5,name='prism_cells'); mi=np.sin(s_*2*np.pi/.0011)*np.sin((Z+s_*.6)*2*np.pi/.0011); t.H+=rf*(1-wall)*mi*9e-6
    # printed code strip on the sheeting, seam overlap at the back
    a=Art(260,7,14); [a.text(20+i*64,3.5,'HALVORN  RT-2  CLASS IV',4.6,'#8b9298',MED) for i in range(4)]
    for z in(.3655,.5400): t.cyl(a.im,-10,z,float(Rz(z)),.26,c=(.004 if z<.4 else .010,-.002 if z<.4 else -.004),m=f(rf),rough=.3,opacity=.75,depth=.02)
    sm=rf*(np.abs(((TH-148+180)%360)-180)<.55); t.lay(sm*.85,(.12,.11,.10),.7,add_h=-2.5e-4,name='sheeting_seam')
    # ---- stencils, stamps, stickers
    P=f(or_); C_=lambda im,az,z,w,**k:t.cyl(im,az,z,float(Rz(z)),w,c=(float(.020*max(0,(z-.1)/.64)**2),float(-.008*max(0,(z-.1)/.64)**1.6)),m=P,**{**dict(depth=.05,cosmin=.2),**k})
    a=Art(220,70,12); a.text(110,22,'MERIDIAN',38,'#17171a',STEN); a.text(110,54,'ROADS DEPT',23,'#17171a',STEN); C_(a.im,-8,.238,.170,rough=.62,wear=.36,height=2.5e-5)
    a=Art(90,60,12); a.text(45,30,'C-118',30,'#f1efe6',STEN); C_(a.im,150,.215,.110,rough=.6,wear=.37,height=2.5e-5)
    a=Art(74,44,16,'#eceadf'); a.rect(1,1,72,42,outline='#222',lw=.6); a.rect(1,1,72,10,'#22303a'); a.text(37,6,'HALVORN SAFETY PRODUCTS',5.4,'#fff'); [a.text(4,16+i*6.4,q,4.6,K,MONO,'lm') for i,q in enumerate(('MODEL  TC-750  4.8 KG','PVC / RECYCLED RUBBER','EN 13422   LOT 0621'))]; barcode(a,4,34,48,6,3); C_(a.im,82,.140,.070,rough=.35,height=1.3e-4,wear=.27)
    a=Art(50,50,16); a.circ(25,25,24,'#161718'); a.circ(25,25,21.5,'#f2c21a'); a.text(25,19,'SLOW',12,K); a.text(25,32,'DOWN',12,K); C_(a.im.rotate(-11,resample=Image.BICUBIC),-78,.265,.052,rough=.35,height=1.3e-4,wear=.26)
    a=Art(120,60,9); a.text(60,30,'zebo',42,'#141416',MARK); C_(a.im.rotate(7,expand=True,resample=Image.BICUBIC),-142,.290,.110,rough=.3,opacity=.88)
    # raised text on the base
    for ang_,q in((0,'HALVORN 7.3 KG'),(180,'RECYCLED TYRE')):
        a=Art(150,20,14); a.text(75,10,q,14); an=math.radians(ang_); n=(math.sin(an),-math.cos(an),0); c=(n[0]*.2025,n[1]*.2025,.0220); t.decal(a.im,c,n,UP,.120,m=f(rb),emboss=8e-4,depth=.012)
    for ang_ in(90,270):
        a=Art(120,20,14); a.text(60,10,'THIS SIDE UP',13); an=math.radians(ang_); n=(math.sin(an),-math.cos(an),0); t.decal(a.im,(n[0]*.2025,n[1]*.2025,.0200),n,UP,.10,m=f(rb),emboss=7e-4,depth=.012)
    # ---- wear. PVC does not chip: it creases white, gouges and drags black rubber
    cr=np.zeros(t.n,f32)
    for A,Z0,w,l,tw in((-30,.20,.060,.055,.5),(75,.33,.05,.045,-.4),(170,.26,.07,.06,.2),(-110,.50,.035,.05,0),(20,.60,.03,.03,0)):
        u=((TH-A+180)%360-180)*np.pi/180*.09; v=Z-Z0; p=u*math.cos(tw)+v*math.sin(tw); q=-u*math.sin(tw)+v*math.cos(tw); k=np.sqrt((p/w)**2+(q/l)**2)+(t.noise(30,4,20)-.5)*.35; cr=np.maximum(cr,np.exp(-((k-1.02)/.10)**2)*ss(.42,.60,t.noise(45,3,21)))
    fine=np.abs(t.warp(60,.010,2,22).noise(90,2,23)-.5); t.lay(or_*cr*.40,hexc('#ffc6a4'),.62,name='stress_whitening'); t.lay(or_*cr*(1-ss(.008,.03,fine))*.9,hexc('#fff0e4'),.7,add_h=-9e-5,name='crease_lines')
    t.lay(or_*t.edge*ss(.40,.62,t.noise(40,3,24))*.65,hexc('#ff9d6d'),.62,name='edge_whitening')
    ti=t.warp(18,.02,2,25); rub=ss(.60,.72,ti.noise(95,3,26,sq=(.10,.10,1))+(t.noise(7,3,27)-.5)*.6); t.lay((or_|rf)*rub*ss(.45,.10,Z)*.55,(.030,.028,.027),.55,name='tyre_scuffs')
    # two clear tyre swipes across the front dent and the base
    for A,Z0,sl,wd in((-38,.175,.35,.020),(128,.13,-.2,.016)):
        u=((TH-A+180)%360-180)*np.pi/180*.12; v=Z-Z0-sl*u; tr=(1-ss(wd*.8,wd,np.abs(v)+(t.noise(60,3,28)-.5)*.010))*(1-ss(.05,.085,np.abs(u)))*ss(.35,.55,t.noise(120,3,29,sq=(.2,.2,1))); rib=ss(-.2,.3,np.sin(v*2*np.pi/.0062)); t.lay(or_*tr*rib*.85,(.022,.021,.020),.6,name='tyre_scuffs')
    t.lay(t.scratches(430,1,7,.815,.020)*or_*.65,hexc('#ffb48c'),.62,add_h=-5e-5,name='scratches'); t.lay(t.scratches(300,7,4,.850,.016)*or_*.8,hexc('#a62c05'),.6,add_h=-1.8e-4,name='gouges')
    # sheeting: peeled chips to the orange, scuffs, dirty borders
    pn=t.warp(50,.01,2,30).noise(38,4,31); bz=np.minimum(np.minimum(np.abs(Z-.358),np.abs(Z-.467)),np.minimum(np.abs(Z-.535),np.abs(Z-.605))); pe=ss(.665,.685,pn+ss(.010,0,bz)*.13); t.lay(rf*ss(.625,.66,pn+ss(.010,0,bz)*.13)*.5,(.50,.49,.46),.6); t.lay(rf*pe,ORG*.92,.5,0,add_h=-2.6e-4,name='sheeting_peel')
    t.lay(rf*t.scratches(420,3,6,.81,.02)*.7,(.33,.32,.30),.6,.1,add_h=-4e-5,name='scratches'); t.lay(rf*ss(.012,.0,bz)*ss(.35,.65,t.noise(50,4,32))*.6,(.16,.14,.11),.8,name='border_dirt')
    # rubber wear: grey scuffed corners, nicks
    t.lay(rb*t.edge*ss(.35,.60,t.noise(45,3,33))*.7,(.105,.10,.095),.92,name='rubber_scuff'); nk=ss(.70,.75,t.warp(60,.01,2,34).noise(55,3,35)+t.edge*.12); t.lay(rb*nk*.8,(.045,.043,.040),.95,add_h=-7e-4,name='rubber_nicks')
    # a car went over one corner
    q=(X*.707-Y*.707); v=(X*.707+Y*.707); td=rb*(t.up>.4)*(np.abs(v-.005)<.048)*(q>.14); blk=(np.sin(v*2*np.pi/.019)>-.45)&(np.sin((q+.4*np.abs(v))*2*np.pi/.017)>-.35); t.lay(td*blk*ss(.30,.5,t.noise(40,4,36))*.8,(.17,.145,.11),.93,add_h=1.2e-4,name='tread_print')
    # ---- dirt
    t.streaks(f(or_|rf),(.055,.044,.032),.60,90,.030,.50,.70); t.streaks(f(or_),(.72,.52,.38),.16,120,.03,.6,.78,.8,seed=8,name='mineral_streaks')
    n2=t.noise(14,5,40); sp=(1-ss(.05,.33,Z+(n2-.5)*.22))*ss(.42,.62,.6*t.noise(150,3,41)+.4*n2); t.lay((or_|rf)*sp*.72,(.20,.155,.105),.92,add_h=6e-5,name='splash_mud')
    dr,di=t.cells(130,42); t.lay((or_|rf)*(dr<.13+.13*di)*(di>.60)*ss(.55,.12,Z)*.85,(.15,.115,.08),.92,add_h=1.6e-4,name='mud_spatter')
    t.lay(rb*ss(.35,.66,t.noise(16,5,43)+.18*t.up+.2*t.crev)*.62,(.150,.122,.088),.94,add_h=8e-5,name='dried_mud'); t.lay(or_*ss(.2,.7,t.noise(12,4,44))*(1-ss(0,.05,Z-.040))*.55,(.12,.095,.068),.9,name='splash_mud')
    # hand grease around the grip, tar spots
    t.lay(or_*ss(.62,.72,Z)*ss(.35,.65,t.noise(26,4,45))*.55,(.060,.034,.020),.40,name='hand_grease'); tr_,tj=t.cells(60,46); t.lay((or_|rb)*(tr_<.10+.10*tj)*(tj>.72)*(Z<.36)*.95,(.010,.0095,.009),.28,add_h=3e-4,name='tar_spots')
    t.smudges(1.,.12); t.grime(1.,.80,color=(.034,.027,.020)); t.dust(1.,.40)
else:
    ye=M('lamp_yellow'); rb=M('rubber'); ln=M('lens'); tp=M('tape'); zn=M('zinc'); a_=math.radians(-14); c0=np.array((.020*((.742-.10)/.64)**2,-.008*((.742-.10)/.64)**1.6)); LZ=.689
    n_=np.array((math.sin(a_),-math.cos(a_),0)); r_=np.array((math.cos(a_),math.sin(a_),0)); loc=lambda x,y,z:tuple(np.array((c0[0],c0[1],LZ+z))+r_*x-n_*y)
    u=(X-c0[0])*r_[0]+(Y-c0[1])*r_[1]; dep=(X-c0[0])*n_[0]+(Y-c0[1])*n_[1]; w=Z-LZ-.306
    t.base(ye,hexc('#efab0c'),.42,0,var=.06,grain=7e-5,grain_f=600); t.lay(ye*ss(.38,.72,t.noise(4,4,5)+.22*t.up)*.55,hexc('#f0ca6c'),.60,name='sun_fade')
    t.base(rb,(.021,.020,.020),.78,0,var=.15,grain=8e-5); t.base(zn,(.55,.53,.49),.33,1,var=.14,part_var=.1); t.base(M('sensor'),(.10,.02,.015),.08,0,grain=0)
    # ---- amber lens: outer fresnel rings, inner square prisms, lamp glow behind
    rr=np.hypot(u,w); fr=pt('lamp_lens_front'); LEDx=np.zeros(t.n,f32)
    ring=(rr*1000/2.6)%1; pri=np.maximum(np.abs(((u*1000/4.2)%1)-.5),np.abs(((w*1000/4.2)%1)-.5))*2; inner=rr<.046
    t.base(ln,(.52,.135,.006),.13,0,var=.04,grain=0); tone=np.where(inner,.62+.62*(1-pri),.55+.70*np.abs(ring-.5)*2); t.C[ln]*=tone[ln,None]
    t.H+=ln*np.where(inner,(1-pri)*7e-4,np.where(ring<.75,ring/.75,(1-ring)/.25)*5.5e-4)*(rr<.0775); t.lay(ln*(np.abs(rr-.0465)<.0009)*.7,(.20,.045,.003),.2); t.lay(ln*(rr>.0775)*.6,(.25,.06,.004),.3)
    for g,am in((fr,1.),(ln&~fr,.75)): gl=np.exp(-(rr/.034)**2)*1.25+np.exp(-(rr/.070)**2)*.42; t.Em[g]=(np.array((1.,.36,.028),f32)[None]*(gl*(.45+.75*np.where(inner,1-pri*.8,.35+.65*np.abs(ring-.5)*2))*am)[:,None])[g]
    t.lay(ln*ss(.48,.74,t.noise(8,4,20)+ss(-.02,-.08,w)*.22)*.50,(.13,.095,.055),.60,name='lens_dirt'); t.lay(ln*t.scratches(480,21,5,.82,.02)*.55,(.78,.42,.16),.40,name='scratches'); ck=np.zeros(t.n,f32)
    # stone hit with star crack at the lower right of the front lens
    du,dw=u-.034,w+.030; q=np.hypot(du,dw); an=np.arctan2(dw,du)+(t.noise(70,3,22)-.5)*.5; star=np.abs((an*7/(2*np.pi)+.5)%1-.5)*2*np.pi/7*q; ck=fr*np.maximum((1-ss(.0002,.0007,star))*(1-ss(.012,.030,q)),(1-ss(.0016,.0028,q))); t.lay(ck*.9,(.80,.55,.30),.6,add_h=-5e-4,name='stone_crack')
    # ---- prints and labels
    D=lambda im,x,z,w_,s=1,**k:t.decal(im,loc(x,-.0445*s,z),tuple(n_*s),UP,w_,m=f(ye),**{**dict(depth=.010,rough=.36,height=1.1e-4,wear=.24),**k})
    a=Art(120,34,16); a.text(60,11,'BLINKA 180',15); a.text(60,26,'HALVORN SAFETY',8.5); D(a.im,0,.1700,.088,emboss=6e-4,wear=0)
    a=Art(100,66,16,'#ecebe2'); a.rect(.6,.6,98.8,64.8,outline='#222',lw=.8); a.rect(.6,.6,98.8,12,'#c8231c'); a.text(50,7,'WARNING LAMP  TYPE A',7.4,'#fff'); [a.text(5,20+i*8,q,5.4,K,MONO,'lm') for i,q in enumerate(('2 x 6 V 4R25  7 Ah','FLASH 60/min  AMBER L8H','SERIAL  BL 04471-22'))]; barcode(a,5,45,56,12,6); a.warn(82,48,11,'#f1c216',K,'bolt'); D(a.im,0,.128,.062,-1)
    a=Art(30,10,20); a.text(8,5,'0',7,K); a.text(22,5,'I',7,K); D(a.im,.0,.153,.028,opacity=.9)
    a=Art(60,24,14); a.text(30,12,'C-118',18,'#1a1a1d',STEN); D(a.im,.0,.0975,.050,rough=.6,wear=.33,height=2e-5)
    sd=lambda im,s,z,w_:t.decal(im,tuple(np.array((c0[0],c0[1],LZ+z))+r_*s*.064),tuple(r_*s),UP,w_,m=f(ye),depth=.010,rough=.36,height=1.1e-4,wear=.27)
    a=Art(60,60,14,'#f4f3ec'); a.rect(1,1,58,58,outline=K,lw=1); a.warn(30,22,15,'#f1c216',K); a.text(30,44,'DO NOT',8,K); a.text(30,52,'INCINERATE',7,K); sd(a.im,1,.128,.046); a=Art(60,40,14,'#2c5f8f'); a.text(30,13,'RETURN TO',9,'#fff'); a.text(30,27,'DEPOT 7',12,'#fff'); sd(a.im,-1,.125,.052)
    # ---- barrier tape: printed diagonal stripes, repeated text, wrinkles and stretch marks
    lp=pt('tape_loop'); s_=np.where(lp,np.radians(TH)*.062,Z*1.0); v_=np.where(lp,Z-.503,(X-.03)*.7+Y*.7); st=(np.sin((s_+v_*.9)*2*np.pi/.058)>0); t.base(tp,(.80,.79,.75),.30,0,var=.05,grain=0); t.lay(tp*st,hexc('#c81a16'),.28); wr=t.warp(30,.03,2,50); t.H+=tp*((wr.noise(75,3,51,sq=(1,1,.25))-.5)*9e-4+(np.abs(wr.noise(120,2,52)-.5))*6e-4)
    t.lay(tp*(1-ss(.006,.03,np.abs(wr.noise(120,2,52)-.5)))*.45,(.86,.72,.68),.5,name='tape_creases'); t.lay(tp*ss(.50,.72,t.noise(30,5,53))*.55,(.20,.165,.12),.85,name='tape_dirt')
    # ---- wear
    t.lay(ye*t.edge*ss(.38,.60,t.noise(42,3,40))*.70,hexc('#f7e0a4'),.62,name='edge_whitening'); t.lay(ye*t.scratches(470,1,7,.815,.020)*.65,hexc('#f8dc98'),.62,add_h=-4e-5,name='scratches'); t.lay(ye*t.scratches(320,7,4,.85,.016)*.8,(.24,.13,.01),.6,add_h=-1.3e-4,name='gouges')
    ti=t.warp(18,.02,2,25); t.lay(ye*ss(.60,.72,ti.noise(100,3,26,sq=(.10,.10,1))+(t.noise(7,3,27)-.5)*.6)*.30,(.032,.030,.028),.55,name='rubber_scuffs'); op=ss(.62,.67,t.warp(30,.02,2,41).noise(22,4,42)); hl=ss(.56,.62,t.warp(30,.02,2,41).noise(22,4,42))*(1-op); t.lay(ye*op*ss(.12,.02,Z-LZ-.19)*.45,hexc('#c98b0a'),.6,add_h=-8e-5,name='paint_loss')
    t.lay(rb*t.edge*ss(.35,.60,t.noise(45,3,33))*.6,(.11,.105,.10),.9,name='rubber_scuff'); t.rust(ss(.46,.64,t.noise(30,5,45)+t.crev*.30+(t.rnd-.5)*.16)*zn*.90,.07); t.edgewear(zn,amt=.6)
    B=f(ye); t.bleed([loc(sx*.0440,s*.0405,.0800) for s in(-1,1) for sx in(-1,1)]+[loc(sx*.0675,0,.195) for sx in(-1,1)]+[loc(.087*math.cos(math.radians(k)),s*.026,.306+.087*math.sin(math.radians(k))) for s in(-1,1) for k in(225,315)],.0035,.040,.85,seed=1,m=B,blob=.006)
    t.lay((ye|rb)*np.clip(t.near(loc(0,-.046,.133),.030),0,1)*ss(.40,.65,t.noise(40,4,46))*.55,(.050,.038,.024),.4,name='hand_grease')
    t.streaks(f(ye),(.040,.034,.025),.65,95,.028,.50,.70); t.lay(ye*ss(.35,.9,t.up)*ss(.30,.6,t.noise(14,5,47))*.70,(.085,.072,.052),.92,add_h=5e-5,name='top_soot')
    d_,di=t.cells(110,48); t.lay((ye|ln|tp)*(d_<.12+.12*di)*(di>.72)*.75,(.16,.125,.085),.92,add_h=1.2e-4,name='mud_spatter')
    t.smudges(~ln,.12); t.grime(1-.9*ln,.85,color=(.032,.027,.020)); t.dust(1-.8*ln,.42)
t.lap('done'); t.save(out,'TrafficCone_'+setn.capitalize(),masks='--masks' in sys.argv)
