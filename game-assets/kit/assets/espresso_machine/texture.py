import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from propkit import *
from propkit import _fbm
bk,out,setn=sys.argv[1:4]; t0=time.time()
t=Tex(bk,setn,seed=41); prep(t); t.rescale(1.7 if setn=='body' else 2.4); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; MK='--masks' in sys.argv; C_,S_=math.cos,math.sin
RU=(.17,.062,.02); COF=(.055,.022,.008); LIME=(.78,.76,.70); BK=(0,1,0)
def D(rx,im,p,w,h=None,n=FR,up=UP,**k): dec(t,rx,im,p,n,up,w,h,**k)
# ======================================================================= 1 base
metals(t,steel=((.64,.64,.63),.21,.04,None),tray_steel=((.45,.44,.43),.36,.10,None),wand_steel=((.66,.65,.64),.16,.05,None),braid=((.62,.62,.61),.34,.08,None),badge=((.70,.49,.20),.26,.08,None))
GRN=hexc('#0c4a3a'); t.paint(M('enamel'),GRN,.16,peel=2.5e-5,var=.03)
plastics(t,dict(black_plastic=('#141416',.40,3e-5),rubber=('#151515',.75,5e-5),cable_black=('#161617',.5),bakelite=('#120f0e',.20,1e-5),btn_grey=('#c9c8c2',.38),gauge_face=('#ece7d6',.22,0),needle=('#b3170f',.35,0),lamp_green=('#18b850',.12,0),led_green=('#20e060',.2,0),led_amber=('#5a3208',.25,0),
    hose_grey=('#8d9092',.5),porcelain=('#e9e5da',.08,1e-5),coffee=('#160703',.05,0),crema=('#9a5a22',.30,0),milk=('#efe7d6',.22,0),towel=('#d8d3c4',.95,0),tumbler=('#9fb4ae',.06,0)))
brush(t,M('steel'),0,.55); brush(t,M('tray_steel'),0,.6)
t.Em[M('lamp_green')]=(.05,.9,.25); t.Em[M('led_green')]=(.05,1.,.25)
screws(t,'(back_screws|base_screws|badge_pins)',.0022,.0004,'mix'); 
w=M('braid'); an=np.arctan2(Z-np.where(True,0,0),X+.23); wv=np.sin((X+Z)*2*np.pi/.0032)*np.sin((X-Z+Y)*2*np.pi/.0032); t.H+=w*wv*2.2e-4; t.lay(w*ss(.2,-.6,wv)*.5,(.10,.10,.10),.6)
# walnut grips with grain along the handle
wn=M('walnut')
if wn.any():
    g=t.noise(60,4,20,sq=(1,.10,1)); g2=t.noise(420,3,21,sq=(1,.05,1)); g=np.where(Z>.5,t.noise(60,4,20,sq=(1,1,.12)),g); g2=np.where(Z>.5,t.noise(420,3,21,sq=(1,1,.05)),g2); c=np.array([.17,.075,.030],f32)*(.55+1.0*g)[:,None]*(.75+.5*g2)[:,None]; t.lay(wn,c,.30+.2*(g2-.5)); t.H-=wn*ss(.62,.72,g2)*4e-5
# towel weave, stripes, stains
tw=M('towel')
if tw.any():
    fr=np.where(Y>-.165,Y,-.165-(.56-Z)*1.0); u=X; we=np.sin(u*2*np.pi/.0020)*np.sin(fr*2*np.pi/.0020); t.H+=tw*we*1.1e-4; t.C*=(1+tw*we*.10)[:,None]
    for x0,wd,c in((.205,.0035,'#1d5a86'),(.213,.0012,'#1d5a86'),(.305,.0035,'#1d5a86'),(.297,.0012,'#1d5a86')): t.lay(tw*(np.abs(X-x0)<wd),hexc(c)*(1+.2*we)[:,None],.95)
    t.lay(tw*ss(.50,.64,t.noise(16,4,22))*.55,(.36,.19,.07),.95,name='towel_stains'); t.lay(tw*ss(.62,.70,t.noise(30,4,23))*.75,(.12,.05,.02),.9,name='towel_stains')
# ======================================================================= 2 art
def script(w,h,txt,size,fill,f=f2('Lobster'),ppm=20,**k): a=img(w,h,ppm=ppm); a.text(w/2,h/2,txt,size,fill,f); return a.im
if setn=='body':
    for sg in(-1,1):
        a=img(150,60,ppm=16); a.text(75,24,'Corvano',30,'#d9b25a',f2('Lobster')); a.line([(18,43),(56,43)],'#d9b25a',.8); a.line([(94,43),(132,43)],'#d9b25a',.8); a.text(75,43,'DAL 1958',6,'#d9b25a'); D('side_inlay',a.im,(sg*.3885,.115,.400),.160,n=(sg,0,0),rough=.3,metal=.6,height=4e-5,wear=.24,name='gold_script')
        D('side_inlay',a.im,(sg*.3885,.115,.400),.160,n=(sg,0,0),emboss=1.2e-4,color=False)
    # gold pinstripes on the fascia band
    for z in(.4300,.4920): t.lay(Pt('fascia_band')*(np.abs(Z-z)<.0006),(.70,.49,.20),.28,.9,add_h=3e-5,name='pinstripe')
    a=img(160,60,ppm=16); outline(a,80,30,'2 GR',26,'#e8e2d0',f2('Limelight'),'#0c4a3a',.1)
    BKP=dict(n=BK)
    a=img(100,70,'#c8c9c6',18); a.rect(1,1,98,68,outline='#1a1a1a',lw=.6,r=1.5); a.rect(1,1,98,12,'#1a1a1a',r=1.5); a.text(50,7,'CORVANO S.r.l.  MACCHINE CAFFE',6,'#dcdcd6')
    for i,(k,v) in enumerate((('MODEL','TEMPESTA 2 GR'),('SERIAL','T2-20418'),('SUPPLY','230 V~ 50 Hz 3.6 kW'),('BOILER','11 l  1.9 bar max'),('PUMP','9 bar'),('BUILT','2009'))): a.text(6,20+i*8,k,5.2,'#1a1a1a',MED,'lm'); a.text(33,20+i*8,v,5.6,'#1a1a1a',MONO,'lm')
    D('back_plate',a.im,(.160,.2648,.290),.100,.070,rough=.4,metal=.5,height=-5e-5,wear=.12,**BKP)
    a=img(120,60,'#f0c419',14); a.rect(1.5,1.5,117,57,None,'#111',1); a.warn(20,33,14,kind='hot'); a.text(74,16,'HOT WATER + STEAM',10,'#111'); a.text(74,30,'Let boiler cool 60 min',8,'#111',MED); a.text(74,42,'before removing panel',8,'#111',MED); D('back_panel',a.im,(-.030,.264,.290),.115,rough=.35,height=1e-4,wear=.25,**BKP)
    a=img(60,18,ppm=16); a.text(30,9,'WATER IN',9,'#1a1a1a'); D('back_panel',a.im,(-.230,.264,.243),.050,rough=.4,**BKP); a=img(60,18,ppm=16); a.text(30,9,'DRAIN',9,'#1a1a1a'); D('back_panel',a.im,(-.150,.264,.243),.050,rough=.4,**BKP)
    a=img(120,40,'#ece6d2',14); a.text(60,13,'DESCALED 02 / 24',12,'#1b2f7a',HAND); a.text(60,28,'next: august!  - Rita',12,'#1b2f7a',HAND); D('back_panel',a.im,(-.12,.264,.355),.10,rough=.85,height=1.4e-4,wear=.12,rot=3,**BKP)
else:
    a=img(128,40,ppm=24); a.text(64,18,'Corvano',22,'#2a1504',f2('Lobster')); a.text(64,33,'TEMPESTA',5.2,'#2a1504'); a.rect(1.6,1.6,124.8,36.8,None,'#2a1504',.6,r=17); D('badge$',a.im,(0,-.2195,.461),.128,.040,rough=.5,metal=.3,height=-1.8e-4,wear=.10,name='badge_engraving')
    a=img(300,26,ppm=16); a.text(8,13,'CORVANO TEMPESTA  2 GR  ELETTRONICA',9,'#cfcac0',anchor='lm'); a.text(292,13,'MADE BY HAND',7,'#cfcac0',MED,'rm'); D('base_plate',a.im,(-.150,-.2569,.130),.300,.026,rough=.4,metal=.8,height=-6e-5,wear=.15)
    a=img(58,46,ppm=20); [a.text(29+17*S_(q),23-17*C_(q),s,5.5,'#e9e4d4') for q,s in((-.75,'0'),(0,'I'),(.75,'II'))]; a.text(29,42.5,'MAINS',4,'#e9e4d4'); D('switch_plate',a.im,(.300,-.2575,.131),.058,.046,rough=.45,height=3e-5,wear=.12)
    # button pictograms: one small, one large, two small, two large, manual
    for x in(-.155,.155):
        a=img(118,36,ppm=24); a.rect(1.5,1.5,115,33,None,'#8d7a4a',.35,r=15.5)
        for k in range(5): 
            cx=59+(k-2)*21.2
            if k==4: a.text(cx,29.5,'MAN',3.6,'#cfc8b4'); continue
            n=1 if k<2 else 2; s=1.5 if k%2==0 else 2.1
            for q in range(n): u=cx+(q-(n-1)/2)*5.4; a.poly([(u-s,28.6-s),(u+s,28.6-s),(u+s*.6,28.6+s*.8),(u-s*.6,28.6+s*.8)],'#cfc8b4'); a.d.arc([(u+s*.5)*24,(28.6-s*.8)*24,(u+s*1.6)*24,(28.6+s*.3)*24],-90,90,fill='#cfc8b4',width=10)
        D('pad$',a.im,(x,-.2195,.461),.118,.036,rough=.45,height=3e-5,wear=.12)
    for x,mx,un,red,nm in((-.253,3,'bar',.66,'BOILER'),(.253,16,'bar',.70,'PUMP')):
        a=img(36,36,'#ece7d6',36)
        for i in range(31):
            q=math.radians(-135+i*9); r0=12.6 if i%5==0 else 13.8; a.line([(18+r0*S_(q),18-r0*C_(q)),(18+15*S_(q),18-15*C_(q))],'#c01810' if i/30>red else '#151515',.42 if i%5==0 else .22)
            if i%5==0: a.text(18+10*S_(q),18-10*C_(q),f'{mx*i/30:g}'[:3],2.9,'#151515')
        a.d.arc([2.2*36,2.2*36,33.8*36,33.8*36],-90-135+270*red,45,fill='#c01810',width=22); a.text(18,24.5,un,3.2,'#151515'); a.text(18,28.2,nm,2.5,'#151515',MED); a.text(18,13.2,'Corvano',2.9,'#0c4a3a',f2('Lobster')); D('gauge_face',a.im,(x,-.2215,.461),.036,.036,rough=.18,depth=.004)
        q=Pt('gauge_face')*(np.abs(X-x)<.03); r=np.hypot(X-x,Z-.461); t.lay(q*ss(.0135,.018,r)*.35,(.10,.07,.03),.4,name='grime')
    # porcelain: green rim line and small script on every cup
    a=img(200,52,ppm=8); [a.text(50+100*i,25,'Corvano',11,'#0c4a3a',f2('Lobster')) for i in(0,1)]; a.rect(0,3.2,200,1.6,'#0c4a3a'); a.rect(0,5.8,200,.6,'#c09a3a')
    zc=lambda rx:[t.P[t.order[t.starts[p]:t.starts[p+1]],2].min() for p in pids(t,rx)]
    for rx in('cups_top_','cup_tray_'):
        z_=zc(rx); hp=t.part(rx)                      # handle texels lie outside the cup radius and are skipped by nmax and radius
        ck=t.C.copy(); wrap(t,rx,a.im,lambda j:z_[j],lambda j:z_[j]+.052,rot=.25,rough=.09)
        rr=np.hypot(X-t.pc[t.pid,0],Y-t.pc[t.pid,1]); hd=hp&(rr>.0345); t.C[hd]=ck[hd]
    for i in range(9): z=.517+i*.0068; m=Pt(f'saucers_{i}$'); r=np.hypot(X-.060,Y-.110); t.lay(m*(np.abs(r-.0545)<.0012),hexc('#0c4a3a'),.09); t.lay(m*(np.abs(r-.0520)<.0004),(.55,.36,.08),.2)
    # espresso surface: crema marbling and tiger stripes
    cr=M('crema'); wv=t.warp(140,.012,3,30); n=wv.noise(90,4,31); t.lay(cr,np.array([.42,.18,.045],f32)*(.45+1.1*n)[:,None],.28); t.lay(cr*ss(.60,.72,wv.noise(150,3,32)),(.12,.04,.012),.2); cel,_=t.cells(420,33); t.lay(cr*(1-ss(.10,.22,cel))*ss(.45,.6,n),(.66,.38,.15),.2); t.H+=cr*(n-.5)*2e-4
    ml=M('milk'); cel,_=t.cells(300,34); t.H-=ml*(1-ss(.05,.25,cel))*3e-4; t.lay(ml*(1-ss(.03,.16,cel))*.35,(.62,.55,.42),.25)
print('base+art %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 3 wear
en=M('enamel'); mt=M('steel','tray_steel','brass','badge','steel_dark','wand_steel','screw','alu'); ch=M('chrome')
t.chips(en,.44,primer=(.62,.60,.54),metal_c=(.30,.28,.26),rust=.55,flat=-.05,thick=1.8e-4,bias=.06*(1-ss(.10,.17,Z))); cz=t.warp(24,.03,2,50).cells(30,51)[0]; t.lay(en*ss(.72,.78,cz)*ss(.55,.70,t.noise(5,3,52))*.35,(.02,.07,.055),.3,name='crazing')
t.lay(t.scratches(300,1,5,.84)*en*.35,t.C*1.4+.04,.42,add_h=-1.5e-5,name='scratches'); wear_plastic(t,M('black_plastic','rubber','cable_black','bakelite','hose_grey','btn_grey'),.45,.35); wear_metal(t,mt,.4,.35,.84); t.lay(ch*t.scratches(420,5,5,.82)*.35,t.C*.9,.32,add_h=-1.2e-5,name='scratches'); t.R+=ch*(t.noise(26,4,53)-.42)*.16
# wiping haze swirls on the big polished panels
sw=t.warp(5,.10,2,54).noise(160,2,55,sq=(1,1,.12)); t.R+=(mt|en)*(sw-.5)*.10; 
br=M('brass','badge'); t.lay(br*ss(.45,.72,t.noise(30,4,56)+t.crev*.35)*.6,(.20,.105,.040),.5,.75,name='tarnish'); t.lay(br*ss(.62,.74,t.noise(46,4,57)+t.crev*.30-t.edge*.2)*.55,(.12,.30,.22),.85,0,add_h=3e-5,name='verdigris')
wn=M('walnut'); t.lay(wn*t.edge*.5,t.C*1.8+.05,.4,name='edge_polish'); t.lay(wn*ss(.5,.72,t.noise(26,4,58))*.5,t.C*.45,.22,name='hand_grease')
r=ss(.60,.75,t.noise(30,5,59)+t.crev*.18+(t.rnd-.5)*.2); t.rust(r*M('screw','steel_dark')*.8,.05)
print('wear %.1f'%(time.time()-t0),flush=True)
# ======================================================================= 4 coffee, milk, limescale
gx=(-.155,.155)
if setn=='body':
    tp=Pt('tray_pan')*(t.up>.6); n=t.noise(24,5,60); wet=np.zeros(t.n,f32)
    for x in gx: wet=np.maximum(wet,1-ss(.03,.13,np.hypot((X-x)*.8,Y+.135)*(.6+.9*n)))
    t.lay(tp*ss(.05,.5,wet)*.95,COF,.10,0,name='coffee_pool'); t.lay(tp*ss(.42,.62,n)*.6,(.13,.06,.025),.45,.1,name='coffee_film'); gr=t.noise(420,2,61); t.lay(tp*ss(.60,.68,gr)*ss(.4,.7,t.noise(14,3,62)+.25*wet),(.030,.012,.006),.9,0,add_h=5e-4,name='coffee_grounds')
    t.lay(M('coffee'),COF,.05,0); cel,_=t.cells(260,63); t.lay(M('coffee')*(t.up>.7)*(1-ss(.05,.18,cel))*ss(.5,.65,n),(.45,.22,.07),.25)
    sp=Pt('splash$')
    for x in gx:    # fan of dried coffee spatter behind each group
        d=np.hypot(X-x,(Z-.215)*1.0); q,i_=t.cells(95,64+int(x*100)); s=(1-ss(.10,.17+.25*i_,q))*(1-ss(.02,.135,d))*(i_>.35); t.lay(sp*s*.92,COF,.32,0,add_h=6e-5,name='coffee_splatter')
        for k in range(5): drip(t,'splash$',0,x+(k-2)*.026,.006,.262-.012*(k%3),.085,COF,.8,70+k+int(x*100),420,.28,'coffee_runs',FR,free=.6)
    t.lay(sp*(1-ss(.0,.03,(Z-.170)*(.5+t.noise(30,4,66))))*.7,(.10,.045,.018),.5,0,name='coffee_film')
    gb=Pt('grate'); 
    for x in gx: d=np.hypot(X-x,Y+.135); t.lay(gb*(1-ss(.02,.085,d*(.55+.9*n)))*ss(.30,.6,t.noise(90,3,67))*.85,COF,.18,0,add_h=4e-5,name='coffee_drops')
    t.lay(gb*(1-ss(.02,.075,np.hypot(X-.262,Y+.165)*(.6+.8*n)))*.8,(.74,.68,.56),.5,0,add_h=6e-5,name='milk_dried')
    for k,(x,l) in enumerate(((-.22,.03),(-.06,.045),(.12,.035),(.24,.04))): drip(t,'(base_box|base_lip)',0,x,.022,.157,l*1.3,COF,.75,80+k,330,.3,'coffee_runs',FR)
    lm=ss(.66,.78,t.noise(34,5,68)+t.crev*.22)
    t.lay(Pt('(base_box|base_lip|legs|splash|tray_pan)')*lm*ss(.35,.6,t.noise(160,3,95))*.32,LIME,.8,0,add_h=3e-5,name='limescale'); tt=Pt('(top_tray|body$)')*(t.up>.7); cel,_=t.cells(34,69); t.lay(tt*(np.abs(cel-.38)<.05)*ss(.5,.65,t.noise(7,3,70))*.5,LIME,.6,name='water_rings')
    drip(t,'back_panel',0,-.23,.02,.205,.08,LIME,.8,90,300,.8,'limescale',BK); drip(t,'back_panel',0,-.15,.02,.205,.07,(.12,.30,.22),.6,91,300,.8,'verdigris',BK); 
    for x in(-.306,.306): [drip(t,'back_panel',0,x,.007,z-.004,.07,RU,.8,int(92+z*50),480,.7,'rust_runs',BK) for z in(.184,.320,.456)]
    rg=np.random.default_rng(6); fingerprints(t,[((rg.uniform(-.33,.33),-.2168,rg.uniform(.430,.492)),FR) for i in range(16)],'fascia_band',3,.7,.0095); fingerprints(t,[((sg*.3885,rg.uniform(-.15,.2),rg.uniform(.2,.45)),(sg,0,0)) for sg in(-1,1) for i in range(12)],'side_inlay',4,.6,.0095)
else:
    # burnt oil collar on the groups, coffee varnish on spouts and baskets
    g=Pt('(group|porta$|spouts)'); n=t.noise(60,4,60); low=1-ss(.325,.352,Z); t.lay(Pt('group_(head|gasket|bolts)')*low*ss(.25,.6,n+t.crev*.2)*.75,(.060,.024,.009),.38,.2,name='burnt_oil'); t.lay(Pt('(porta$|spouts)')*ss(.45,.68,n+t.crev*.25+(1-ss(.265,.300,Z))*.25)*.75,(.085,.034,.012),.30,.3,name='coffee_varnish')
    sp=Pt('spouts')*(1-ss(.268,.276,Z)); t.lay(sp*.9,COF,.08,0,name='coffee_drops')
    # baked milk on the wands
    wd=Pt('(wand_[lr]|wand_tips)'); f=1-ss(.195,.262,Z+(t.noise(60,4,61)-.5)*.05); t.lay(wd*f*.92,np.array([.66,.52,.33],f32)*(.65+.7*t.noise(160,3,62))[:,None],.72,0,add_h=1.6e-4,name='milk_crust'); t.H+=wd*f*(t.noise(400,3,63)-.5)*3e-4; t.lay(wd*f*ss(.58,.70,t.noise(90,3,64))*.7,(.22,.12,.05),.6,name='milk_burnt')
    hk=M('chrome')*ss(.26,.34,Z)*Pt('steam_joint|water')*1.; t.lay(Pt('(steam_joint|water_|steam_flange)')*ss(.52,.68,t.noise(60,5,65)+t.crev*.25)*ss(.35,.6,t.noise(220,3,95))*.35,LIME,.85,0,add_h=6e-5,name='limescale')
    pc=Pt('pitcher'); z=Z-.1577; r=np.hypot(X-.252,Y+.162); inn=pc*((r<.0365)|((z<.066)&(t.N[:,2]>.0)&(r<.041))); t.lay(Pt('pitcher$')*(np.abs(z-.062-(t.noise(26,3,66)-.5)*.012)<.014)*(((X-.252)*t.N[:,0]+(Y+.162)*t.N[:,1])<0)*.8,(.82,.76,.64),.4,0,name='milk_film')
    for k,a_ in enumerate((3.75,3.95)):
        cx,cy=.252+.0455*C_(a_),-.162+.0455*S_(a_); q=np.hypot(X-cx,Y-cy); ln=.055 if k==0 else .03; t.lay(Pt('pitcher$')*(q<.012)*(1-ss(.0018,.0030,np.abs(np.arctan2(Y+.162,X-.252)-(a_-2*np.pi))*.043))*(z>.085-ln)*.95,(.86,.80,.69),.28,0,add_h=9e-5,name='milk_drips')
    # stained cups: coffee tide marks inside a few, drips on the working ones
    cu=Pt('cup(s_top|_tray)_'); rin=((X-t.pc[t.pid,0])*t.N[:,0]+(Y-t.pc[t.pid,1])*t.N[:,1])<0; zz=Z-np.where(Z>.45,np.where(Z>.553,.553,.517),.1577); use=((t.pid%4)==1)|(Z<.3); t.lay(cu*rin*use*(1-ss(.016,.022,np.abs(zz-.024-(t.noise(40,3,67)-.5)*.012)))*.55,(.30,.15,.06),.3,name='coffee_stain'); t.lay(Pt('cup_tray')*(~rin)*(1-ss(.0012,.0022,np.abs(np.arctan2(Y+.13,X+.1755)*.032+.02)))*(zz>.018)*(X<-.13)*.9,COF,.1,name='coffee_drips')
    q,i_=t.cells(150,68); t.lay(Pt('cup_tray')*(~rin)*(1-ss(.06,.10+.1*i_,q))*(i_>.6)*.9,COF,.2,name='coffee_drips')
    tm=Pt('tamper$')*(Z<.529); t.lay(tm*ss(.55,.66,t.noise(200,2,69)),(.030,.012,.006),.9,0,add_h=2e-4,name='coffee_grounds'); t.lay(Pt('glasses')*ss(.4,.8,t.noise(20,3,70))*.3,(.75,.78,.76),.25,name='water_marks')
    rg=np.random.default_rng(7); fingerprints(t,[((x+(k-2)*.0212+rg.normal()*.002,-.2193,.460+rg.normal()*.003),FR) for x in gx for k in range(5)],'(pad$|pad_buttons)',5,.6,.008)
    kn=M('btn_grey'); t.lay(kn*ss(.45,.7,t.noise(60,4,71)+t.crev*.4)*.45,(.16,.09,.045),.5,name='grime')
    gl=M('gauge_face'); q=np.minimum(np.hypot(X-.253,Z-.461),np.hypot(X+.253,Z-.461)); 
keep=M('gauge_face','crema','milk','coffee','porcelain','led.*','lamp_green','tumbler'); t.smudges(1-.6*keep,.09); t.grime(1-.92*keep,.62,color=(.032,.018,.010),rough=.55); t.dust(1-.8*keep,.30 if setn=='body' else .16,color=(.34,.29,.23))
t.save(out,'EspressoMachine_'+setn.capitalize(),masks=MK); print('done %.1f'%(time.time()-t0))
