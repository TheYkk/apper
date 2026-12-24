import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from streettex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=31,size={'cover':.62,'frame':.70,'road':.95}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; UP=(0,0,1); K='#141414'; Rr=np.hypot(X,Y); AZ=np.arctan2(Y,X); T=.240
mean1=lambda a:a/a.mean(0,keepdims=True)
def paint_line(m,x0,ang,wd,seed,amt=1.):
    "old yellow road marking, thick thermoplastic, worn by tyres. returns mask"
    a=math.radians(ang); u=X*math.cos(a)+Y*math.sin(a)-x0; e=np.abs(u)+(t.noise(60,4,seed)-.5)*.010; ln=(1-ss(wd-.002,wd+.001,e))*m*(t.up>.35)
    w=t.warp(40,.02,2,seed+1); wn=w.noise(30,4,seed+2)+(w.noise(190,3,seed+3)-.5)*.30; cr=np.abs(t.warp(20,.05,3,seed+4).noise(26,3,seed+5)-.5)
    k=ln*ss(.40,.44,wn+.10*amt)*ss(.004,.012,cr); t.lay(k,hexc('#d9a216')*(.72+.5*t.noise(24,4,seed+6))[:,None],.62,0,add_h=6e-4*1,name='road_paint'); t.lay(k*ss(.45,.7,t.noise(12,4,seed+7))*.5,(.22,.17,.09),.8,name='paint_dirt'); return k
def cast_iron(m,polish_top,amt_rust=.55,seed=0,ztop=None):
    "sand cast grain, dark patina, orange rust low down, bright wear on whatever tyres and feet touch"
    m=f(m); t.base(m,(.115,.108,.102),.56,.85,var=.22,grain=2.2e-4,grain_f=560); t.H+=m*((t.noise(70,4,seed+10)-.5)*7e-4+(t.noise(260,3,seed+11)-.5)*2.6e-4); p=ss(.70,.78,t.noise(210,2,seed+12)); t.lay(m*p*.8,(.035,.030,.026),.8,.4,add_h=-3.2e-4,name='cast_pits')
    n=t.noise(17,5,seed+13); fl=t.up>.6; low=1-polish_top
    t.rust(m*ss(.40,.66,n+.16*low*fl+.20*t.crev+(1-amt_rust)*-.12)*(.50+.42*low),.10,h=1.5e-4); t.lay(m*ss(.52,.70,t.noise(40,4,seed+14)+.12*t.crev)*.55,(.060,.032,.018),.72,.3,name='brown_patina')
    b=m*polish_top*ss(.30,.52,t.noise(28,4,seed+15)+.18*t.edge)*(1-.6*p); t.lay(b*.92,(.42,.405,.385),.27,1,name='tyre_polish'); t.lay(m*t.edge*(.25+.9*t.noise(60,3,seed+16))*fl*.9,(.56,.545,.52),.24,1,name='edge_polish')
    t.lay(m*t.scratches(380,seed+1,7,.80,.018)*(.35+.65*polish_top)*fl*.8,(.55,.54,.52),.33,1,add_h=-4e-5,name='scratches')
if setn=='cover':
    m=M('iron','bolt'); top=ss(T+.0016,T+.0030,Z)*(t.up>.5); cast_iron(m,top); und=(Z<.225)&(Rr<.312)
    bo=M('bolt'); t.base(bo,(.40,.39,.37),.36,1,var=.12); t.rust(bo*ss(.42,.60,t.noise(40,4,20)+t.crev*.3)*.8,.07)
    # foundry marks and part number cast between the rings
    a=Art(120,16,14); a.text(60,8,'CLASS D400',13); an=math.radians(23+35); 
    for q,tx in((58,'CLASS D400'),(148,'EN 124'),(238,'NO 04471'),(328,'NON ROCK')):
        a=Art(110,16,14); a.text(55,8,tx,13); an=math.radians(q); t.decal(a.im,(.2405*math.cos(an),.2405*math.sin(an),T),UP,(-math.cos(an)*-1,math.sin(an),0),.062,m=f(pt('cover_plate')),emboss=9e-4,depth=.004)
    # road paint crosses the cover but was painted before someone turned it
    k=paint_line(f(m),.100,-14+38,.050,50,.35)
    t.lay(k*top*ss(.42,.58,t.noise(34,4,60))*.85,(.42,.405,.385),.30,1,name='tyre_polish')
    # utility crew spray marks: arrow and letters
    a=Art(200,120,8); a.text(70,60,'SD',86,'#dfe6ea',MARK); a.line([(120,64),(182,64)],'#dfe6ea',7); a.line([(160,44),(184,64),(160,84)],'#dfe6ea',7); t.decal(a.im,(-.085,-.120,T),UP,(.30,.95,0),.21,m=f(m),depth=.008,rough=.6,opacity=.80,wear=.40)
    # tyre rubber in the wheel track, oil drip, chewing gum
    tr=np.exp(-((Y*.98-X*.17+.03)/.085)**2); t.lay(m*top*tr*ss(.40,.62,t.noise(70,3,61,sq=(.15,1,1)))*.60,(.024,.022,.021),.55,.1,name='tyre_rubber')
    for x,y,s_ in((.115,-.165,.034),(.150,-.150,.012),(.095,-.190,.009)): n=t.noise(60,4,int(s_*1e4)); t.oilfilm(m*(1-ss(.75,1,np.hypot(X-x,Y-y)/s_+(n-.5)*.7))*(t.up>.2),.85)
    for x,y,s_,c in((-.205,.120,.0125,'#8d8580'),(.060,.205,.0105,'#5a5450'),(-.06,-.235,.0115,'#a98f8c')): n=t.noise(120,3,int(abs(x)*1000)+9); d=np.hypot(X-x,Y-y)/s_+(n-.5)*.5; t.lay(m*(1-ss(.82,1,d))*(t.up>.2)*.95,hexc(c)*.8,.7,0,add_h=1.0e-3,name='chewing_gum')
    # dirt packed between the studs, wet mud in the outer groove, moss at the rim
    pk=(t.up>.55)*(1-ss(T+.0002,T+.0024,Z))*(Z>.236); g=ss(.36,.62,t.noise(20,5,62)+.42*t.crev); gr,gi=t.cells(330,63); t.lay(m*pk*g*.80,np.array((.105,.082,.056),f32)*(.6+.8*gi)[:,None],.94,0,add_h=4e-4,name='packed_dirt'); t.H+=m*pk*g*ss(.5,.1,gr)*4e-4
    ms=m*(np.abs(Rr-.318)<.006)*ss(.50,.62,t.noise(12,4,64)); nf=t.noise(300,3,65); t.lay(ms*.85,np.stack([.050+.07*nf,.070+.10*nf,.016+.02*nf],1),.95,0,add_h=6e-4,name='moss')
    t.rust(m*und*ss(.30,.55,t.noise(18,5,66))*.9,.10,h=2e-4); t.streaks(f(m*und),(.20,.13,.07),.5,90,.03)
    t.smudges(1.,.12); t.grime(1.,.75,color=(.030,.024,.018)); t.dust(m*(t.up>.5),.34,color=(.30,.25,.185))
elif setn=='frame':
    ir=M('iron_frame'); top=ss(T+.0035,T+.0052,Z)*(t.up>.5); hi=np.maximum(top,.55*(Z>T+.0022)*(t.up>.5)); cast_iron(ir,hi,.6,seed=100); in_=Rr<.323
    bo=M('bolt'); t.base(bo,(.40,.39,.37),.36,1,var=.12,part_var=.1); t.rust(bo*ss(.36,.56,t.noise(40,4,20)+t.crev*.3)*.9,.07)
    paint_line(f(ir),.100,-14,.050,70,.45); 
    for q,tx in((62,'HALVORN IRON WORKS'),(242,'MERIDIAN WATER')): 
        a=Art(200,18,12); a.text(100,9,tx,15); an=math.radians(q); t.decal(a.im,(.350*math.cos(an),.350*math.sin(an),.2432),UP,(math.cos(an),math.sin(an),0),.12,m=f(pt('frame_ring')),emboss=8e-4,depth=.004)
    # bricks and mortar of the neck
    br=M('brick'); mo=M('mortar'); hue=t.rnd[:,None]; t.base(br,(.30,.095,.055),.84,0,var=.25,part_var=.4,grain=3e-4,grain_f=420); t.lay(br*(t.rnd>.72)*.7,(.10,.050,.038),.8); t.H+=br*((t.noise(60,4,21)-.5)*2.2e-3); t.lay(br*ss(.64,.70,t.noise(120,3,22))*.8,(.12,.05,.035),.9,add_h=-9e-4,name='brick_pits'); t.lay(br*t.edge*.5,(.42,.20,.13),.9)
    t.base(mo,(.24,.225,.195),.92,0,var=.25,grain=8e-4,grain_f=160); t.H+=mo*(t.noise(70,4,23)-.5)*3e-3; w_=f(br|mo); t.lay(w_*ss(.45,.65,t.noise(16,5,24))*.55,(.52,.49,.44),.9,name='efflorescence'); t.lay(w_*ss(.09,.02,Z+(t.noise(18,4,25)-.5)*.05)*.75,(.045,.038,.026),.45,name='damp'); nf=t.noise(300,3,26); t.lay(w_*ss(.54,.66,t.noise(14,4,27)+.2*t.crev)*.75,np.stack([.035+.05*nf,.052+.075*nf,.014+.018*nf],1),.92,0,add_h=6e-4,name='algae'); t.streaks(w_,(.24,.10,.035),.65,100,.03,name='rust_runs')
    ru=M('rung'); t.base(ru,(.30,.28,.26),.55,.9,var=.2); t.rust(ru*ss(.28,.52,t.noise(26,4,28))*.95,.08,h=2.5e-4)
    # stones, leaves, bottle cap, cigarette ends
    st=M('stone'); t.base(st,(.24,.23,.215),.85,0,var=.2,part_var=.6,grain=1.6e-4)
    lf=M('leaf'); cols=[hexc(c) for c in('#b4651a','#8c3a15','#c08a22','#6d4a22','#a34e16')]
    for i in range(7):
        m=pt(f'leaf_{i}$'); ii=np.flatnonzero(m)
        if not len(ii): continue
        P_=t.P[ii,:2]; c0=P_.mean(0); _,v=np.linalg.eigh(np.cov((P_-c0).T)); u=(P_-c0)@v[:,1]; w=(P_-c0)@v[:,0]; L=np.ptp(u); u=u/L; w=w/L; mm=f(m); c=cols[i%5]; t.base(mm,c,.55,0,var=.18,grain=2e-5); full=np.zeros(t.n,f32); vein=np.maximum(1-ss(.006,.014,np.abs(w)),.75*(1-ss(.0,.10,np.abs((((u-np.abs(w)*.9)*9)%1)-.5)))*(np.abs(w)>.01)); full[ii]=vein; t.lay(full*.65,c*1.7+.03,.5,add_h=1.5e-4,name='leaf_veins'); t.H-=full*0; bl=ss(.52,.64,t.noise(60,4,80+i)); t.lay(mm*bl*.7,(.055,.026,.012),.75,name='leaf_spots'); eg=np.zeros(t.n,f32); eg[ii]=ss(.30,.50,np.abs(u)); t.lay(mm*eg*.6,(.09,.045,.018),.7)
    cp=M('cap'); t.base(cp,(.55,.54,.52),.3,1); tp_=cp*(t.up>.5); t.lay(tp_*(np.hypot(X+.435,Y+.230)<.0112),hexc('#1b5a43'),.35,0,name='cap_print'); a=Art(24,24,40); a.circ(12,12,9.5,None,'#e8dfc4',1); a.text(12,12,'OLD',5,'#e8dfc4'); a.text(12,17,'FERRY',3.6,'#e8dfc4'); t.decal(a.im,(-.435,-.230,.247),UP,(.3,1,0),.021,m=f(cp),wear=.24,rough=.35); t.rust(cp*ss(.50,.62,t.noise(50,4,29)+.25*t.edge)*.9,.05)
    t.base(M('cig_filter'),hexc('#b87a3c'),.8,0,var=.25); t.base(M('cig_paper'),(.60,.58,.53),.85,0,var=.15); cg=M('cig_paper'); e=ss(.50,.66,t.noise(90,3,30)); t.lay(cg*e*.6,(.10,.085,.07),.9)
    pk=ir*(t.up>.55)*(Z>.236)*(1-top); g=ss(.38,.62,t.noise(20,5,62)+.42*t.crev); gr,gi=t.cells(330,63); t.lay(pk*g*.75,np.array((.105,.082,.056),f32)*(.6+.8*gi)[:,None],.94,0,add_h=4e-4,name='packed_dirt')
    sl=ir*(Z<.215)*in_; t.lay(sl*ss(.30,.55,t.noise(20,4,64))*.8,(.055,.042,.028),.85,add_h=4e-4,name='seat_sludge')
    t.smudges(1.,.12); t.grime(1.-.6*lf,.75,color=(.030,.024,.018)); t.dust((ir|st)*(t.up>.5),.34,color=(.30,.25,.185))
else:
    asp=M('asphalt'); pa=M('patch'); bi=M('binder'); sb=M('subbase'); fl=t.up>.6
    A=t.tri('asphalt_02_diff',.62,.13); Ad=t.tri('asphalt_02_disp',.62,.13)[:,0]
    def tar(m,bind,stone,f0,lo,hi,h,wear,seed):
        "bitumen binder with individual stones, tops rubbed pale by traffic"
        m=f(m); d,i=t.cells(f0,seed); d2,i2=t.cells(f0*2.1,seed+1); q_=(t.noise(f0*3.2,2,seed+3)-.5)*.45; d=d+q_; d2=d2+q_*.8; s1=ss(hi,hi-.09,d)*(i>.40); s2=ss(hi,hi-.10,d2)*(i2>.35)*(1-s1)
        t.base(m,bind,.80,0,var=.18,grain=2.5e-4,grain_f=700); sc=np.asarray(stone,f32)*(.45+1.1*i)[:,None]; sc2=np.asarray(stone,f32)*(.45+1.1*i2)[:,None]; wr=np.clip(wear+(t.noise(9,4,seed+2)-.5)*1.3,0,1)
        t.lay(m*s1*(.18+.50*wr),sc,.72); t.lay(m*s2*(.15+.50*wr),sc2,.75); t.H+=m*(s1*h+s2*h*.55); t.lay(m*(i>.93)*s1*.7,(.36,.27,.20),.7); return wr
    w1=tar(asp,(.030,.0295,.029),(.215,.210,.200),92,.30,.52,8e-4,.55,5); t.lay(asp*.55,A*np.array((.62,.61,.60),f32),.80); t.H+=asp*(Ad-.5)*1.4e-3
    tar(pa,(.0135,.0133,.0135),(.105,.103,.10),95,.28,.50,7e-4,.22,9); tar(bi,(.018,.0175,.017),(.20,.19,.175),38,.32,.56,2.6e-3,.70,13)
    G=t.tri('gravel_concrete_03_diff',.55,.2); Gd=t.tri('gravel_concrete_03_disp',.55,.2)[:,0]; t.base(sb,(.235,.200,.155),.93,0,var=.22,grain=6e-4,grain_f=300); t.C[sb]*=(mean1(G)**1.1)[sb]; d,i=t.cells(26,17); s1=ss(.52,.36,d)*(i>.35); t.lay(sb*s1*.85,np.stack([.17+.22*i,.155+.19*i,.13+.16*i],1),.82,name='gravel'); t.H+=sb*(s1*4.5e-3+(Gd-.5)*2e-3); d2,i2=t.cells(70,18); s2=ss(.52,.34,d2)*(i2>.4)*(1-s1); t.lay(sb*s2*.8,np.stack([.15+.2*i2,.135+.17*i2,.115+.14*i2],1),.85); t.H+=sb*s2*1.8e-3; t.lay(sb*ss(.45,.65,t.noise(9,4,19))*(1-s1)*.55,(.15,.095,.050),.95,name='clay_soil')
    # road paint, its parked-over middle part, cracks sealed with tar
    k=paint_line(f(asp),.100,-14,.050,70,.55); a_=math.radians(-14)
    sq=np.abs(Rr-.4555+(t.noise(30,3,20)-.5)*.008); seal=(1-ss(.0085,.0125,sq))*(asp|pa)*fl; t.lay(seal*.96,(.0085,.0083,.0085),.36,0,add_h=6e-4,name='tar_seal')
    # cracks run outwards from the frame corners and fork, two of the old ones are sealed with a tar band
    def ray(a0,r0,r1,bend,w,seed,ox=0,oy=0):
        "crack from radius r0 to r1 at angle a0 (degrees), with a jagged wander and a tapering width"
        a_=math.radians(a0); u=(X-ox)*math.cos(a_)+(Y-oy)*math.sin(a_); v=-(X-ox)*math.sin(a_)+(Y-oy)*math.cos(a_); k_=np.clip((u-r0)/(r1-r0),0,1)
        v=v+bend*k_*k_+(t.noise(7,2,seed)-.5)*.070*ss(0,.25,k_)+(t.noise(38,3,seed+1)-.5)*.016; ww=w*(1.15-.8*k_); return (1-ss(ww*.6,ww,np.abs(v)))*(u>r0)*(u<r1)
    far=(asp*fl*ss(.462,.470,Rr)); R_=[(38,.46,.80,.05,.0030),(52,.46,.66,-.05,.0022),(118,.46,.78,-.04,.0028),(163,.46,.70,.03,.0022),(205,.46,.80,.05,.0032),(226,.46,.72,-.06,.0024),(262,.46,.62,.02,.0020),(318,.46,.80,-.05,.0032),(338,.46,.68,.04,.0022),(82,.46,.60,.02,.0018)]
    hair=np.zeros_like(X)
    for n_,(a0,r0,r1,b_,w_) in enumerate(R_): hair=np.maximum(hair,ray(a0,r0,r1,b_,w_,200+n_*7))
    for n_,(a0,x_,y_,l_) in enumerate(((75,.41,.36,.16),(-20,-.46,.34,.13),(175,-.42,-.27,.12),(-70,.43,-.36,.15),(15,.44,-.33,.12),(250,-.38,-.40,.13))): hair=np.maximum(hair,ray(a0,0,l_,.02,.0018,300+n_*7,x_,y_))
    t.lay(hair*far*.95,(.008,.0075,.007),.95,add_h=-2.4e-3,name='cracks')
    sn=np.maximum(ray(294,.455,.80,.05,.0105,401),ray(142,.455,.80,-.05,.0095,411))*asp*fl; t.lay(sn*.94,(.0095,.0092,.0095),.34,0,add_h=6e-4,name='crack_sealer')
    # utility spray, oil, gum, tyre track polish
    a=Art(150,110,8); a.text(62,36,'W 6"',44,'#3f86d6',MARK); a.line([(14,78),(130,78)],'#3f86d6',7); a.line([(106,58),(132,78),(106,98)],'#3f86d6',7); t.decal(a.im,(-.395,.405,T),UP,(.25,1,0),.20,m=f(asp),depth=.012,rough=.62,opacity=.9,wear=.36,height=1e-4)
    for x,y,s_ in((.420,-.120,.075),(.480,-.050,.022),(.390,-.215,.016),(-.300,-.480,.045)): n=t.noise(40,4,int(s_*1e4)); q=1-ss(.65,1,np.hypot(X-x,Y-y)/s_+(n-.5)*.7); t.lay(q*fl*(asp|pa)*.80,t.C*.16+.002,.22,name='oil_stain')
    for x,y,s_,c in((-.470,-.120,.013,'#7d7672'),(.27,.44,.011,'#99908a'),(-.25,.49,.012,'#5a5450'),(.50,.33,.012,'#a88e8c')): n=t.noise(100,3,int(abs(x)*1000)+9); t.lay((asp|pa)*fl*(1-ss(.82,1,np.hypot(X-x,Y-y)/s_+(n-.5)*.5))*.95,hexc(c)*.8,.7,0,add_h=1.2e-3,name='chewing_gum')
    tr=np.exp(-((Y*.98-X*.17+.03)/.085)**2); t.lay((asp|pa)*fl*tr*ss(.40,.62,t.noise(50,3,61,sq=(.12,1,1)))*.55,(.014,.0135,.013),.50,name='tyre_rubber')
    # sand blown into corners, moss in cracks and on the broken edge, rust bleeding out of the frame
    t.lay((asp|pa)*fl*ss(.392,.378,Rr+(t.noise(24,4,28)-.5)*.03)*.60,(.17,.070,.025),.8,name='rust_bleed'); sg_=t.cells(420,35); sd=ss(.50,.74,t.noise(9,5,29)+.35*t.crev)*fl*(asp|pa)*ss(.40,.60,t.noise(150,3,36)+.18*(1-ss(.1,.6,Ad))+.10*(sg_[1]-.5)); t.lay(sd*.55,(.27,.225,.165),.95,name='blown_sand')
    sid=(1-fl); nf=t.noise(300,3,30); ms=ss(.55,.66,t.noise(10,5,31)+.25*t.crev)*(sid*(asp|bi)+.6*hair); t.lay(np.clip(ms,0,1)*.8,np.stack([.045+.07*nf,.062+.09*nf,.015+.018*nf],1),.95,0,add_h=7e-4,name='moss')
    rt=np.abs(t.warp(30,.03,2,32).noise(17,2,33,sq=(1,1,.35))-.5); t.lay(sb*(1-ss(.006,.014,rt))*ss(.5,.6,t.noise(6,2,34))*.85,(.13,.085,.045),.9,add_h=9e-4,name='roots')
    t.smudges(1.,.08); t.grime(1.,.55,color=(.028,.024,.019)); t.dust(1.,.30,color=(.30,.26,.20))
t.lap('done'); t.save(out,'ManholeCover_'+setn.capitalize(),masks='--masks' in sys.argv)
