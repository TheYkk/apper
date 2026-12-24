import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from streettex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=21,size=.90 if setn=='drum' else .45); M,pt=t.mat,t.part; X,Y,Z=t.P.T; Rxy=np.hypot(X,Y); TH=np.degrees(np.arctan2(X,-Y))
TEAL=hexc('#175a5c'); CREAM=hexc('#cfc4a2'); ORG=hexc('#c8541a'); BUNG=np.array((.0866,-.1946,.87)); NOZ=np.array((-.0514,-.1686,.94)); VENT=np.array((-.0903,.2028,.87))
adiff=lambda a:np.abs((TH-a+180)%360-180)
# ---- plain metals and rubbers shared by both sets
t.base(M('zinc'),(.56,.54,.49),.34,1,var=.14,hue=(.60,.50,.33),part_var=.12,grain=2e-5); t.base(M('ring_zinc'),(.50,.51,.51),.36,1,var=.12,hue=(.38,.38,.37),grain=3e-5); t.base(M('wire'),(.45,.44,.42),.4,1); t.base(M('rubber'),(.022,.021,.020),.80,0,grain=8e-5); t.base(M('seal_red'),hexc('#b3201a'),.38,0,grain=2e-5)
if setn=='drum':
    sh=M('body_paint'); shell=pt('shell$'); lid=M('lid_paint'); band=ss(-.0008,.0008,.0935-np.abs(Z-.4425)+(t.noise(60,3,4)-.5)*.0012)*(shell|pt('weld_seam'))
    t.paint(sh,TEAL,.34,var=.10,var_f=5,rvar=.07); t.paint(lid,CREAM,.40,var=.08,var_f=5); t.lay(band,CREAM*(.93+.14*t.noise(5,3,3))[:,None],.40,0,add_h=6e-5,name='band')
    t.lay(sh*(1-band)*ss(.42,.75,t.noise(4,3,5)+.12*(t.N[:,1]<0))*.40,hexc('#3b7f7c'),.52,name='sun_fade'); t.lay(band*ss(.5,.75,t.noise(5,3,6))*.35,hexc('#b9a878'),.5)
    # panel ripple, weld seam, spray texture
    t.H+=(sh|lid)*((t.noise(14,3,7)-.5)*4e-4+(t.noise(260,2,8)-.5)*3.5e-5); sm=shell*(adiff(118)<1.1); t.H+=sm*(2.2e-4+1.6e-4*np.sin(Z*2*np.pi/.0042+t.noise(40,2,9)*3)); heat=shell*np.exp(-(adiff(118)/3.2)**2); t.lay(heat*.25,t.C*.6,.5)
    # lid embossing
    a=Art(280,280,8); arctext(a,140,140,88,'VORMANN PETROLEUM',12,0); arctext(a,140,140,88,'UN 1A2 / Y1.5 / 100 / 23',10,180,flip=True); a.text(140,128,'200 L',30); a.text(140,155,'0.9 - 0.9 mm',10); a.text(140,170,'RECONDITION  R 08 23',8)
    ar=Art(280,280,8); ar.im.paste(a.im); t.decal(a.im,(0,0,.866),(0,0,1),(0,1,0),.280,emboss=1.6e-3,m=pt('lid$'),depth=.012)
    # printed art on the band and shell
    a=Art(330,150,12); K='#0f3f42'; O='#c04c14'
    a.poly([(12,78),(40,24),(68,78),(55,78),(40,49),(25,78)],O); a.circ(40,70,9,K); a.poly([(33,65),(47,65),(40,50)],K)
    a.text(78,45,'VORMANN',50,K,anchor='lm'); a.text(80,82,'HYDRAULIC OIL',21,O,anchor='lm'); a.rect(12,96,306,2.2,K); a.text(12,117,'HLP 46',28,K,anchor='lm'); a.text(116,110,'ANTI-WEAR  ZINC FREE',11,K,MED,'lm'); a.text(116,124,'ISO VG 46   DIN 51524-2',11,K,MED,'lm'); a.text(318,117,'200 L',28,O,anchor='rm')
    for az in(-10,172): t.cyl(a.im,az,.4425,.286,.315,m=shell,rough=.42,height=3e-5,wear=.36)
    b=Art(70,120,20,'#efece0'); b.rect(0,0,70,120,outline='#333',lw=.5); b.rect(0,0,70,13,K); b.text(35,6.6,'VORMANN PETROLEUM',5.4,'#fff'); b.text(4,19,'HYDRAULIC OIL HLP 46',5.4,'#111',anchor='lm')
    for i,k in enumerate(('!','env')): ghs(b,18+i*33,41,15,k)
    b.text(35,62,'WARNING',7.5,'#111')
    for i,s_ in enumerate(('Causes skin irritation. Harmful to aquatic life','with long lasting effects. Avoid release to the','environment. Wear protective gloves. Collect','spillage. Dispose of contents in accordance','with local regulations.')): b.text(4,69+i*3.9,s_,2.7,'#222',MED,'lm')
    b.line([(3,89),(67,89)],'#333',.3); barcode(b,5,92,34,13,3); b.text(26,108,'4 017922 0046 8',3.4,'#111',MONO); b.text(66,95,'LOT 23H17',3.6,'#111',MONO,'rm'); b.text(66,101,'NET 178 kg',3.2,'#111',MONO,'rm'); b.text(66,107,'08/2023',3.2,'#111',MONO,'rm'); b.text(4,115,'UN 3082  MADE UNDER ISO 9001',3,'#222',MED,'lm')
    t.cyl(torn(b.im,2,.05),48,.4400,.286,.098,m=shell,rough=.72,height=1.6e-4,wear=.24); t.cyl(torn(b.im,9,.07),-100,.4400,.286,.098,m=shell,rough=.75,height=1.6e-4,wear=.32)
    a=Art(140,40); a.text(70,20,'D-0417',34,'#e8e3d2',STEN); t.cyl(a.im,-18,.242,.289,.17,m=shell,rough=.55,height=3e-5,wear=.40); a=Art(150,30); a.text(75,15,'RETURN TO YARD 3',16,'#e8e3d2',STEN); t.cyl(a.im,150,.242,.289,.20,m=shell,rough=.55,height=3e-5,wear=.42)
    a=Art(60,30); a.text(30,10,'topped up',9,'#15161a',MARK); a.text(30,21,'12/3  J.K.',9,'#15161a',MARK); t.cyl(a.im.rotate(4,expand=True),18,.641,.290,.10,m=shell,rough=.5,opacity=.85)
    a=Art(100,40); a.text(50,20,'HYD 46',26,'#23262b',MARK); t.decal(a.im.rotate(-14,expand=True),(-.02,.03,.866),(0,0,1),(.25,1,0),.13,m=pt('lid$'),opacity=.82,rough=.5,depth=.012,cosmin=.6)
    t.lap('art')
    # ---- wear
    hoop=shell*ss(.2935,.2968,Rxy)*((np.abs(Z-.300)<.034)|(np.abs(Z-.585)<.034)); chime=pt('chime'); low=1-ss(.02,.12,Z)
    dent=shell*ss(.0035,.009,.286-Rxy)*(np.abs(Z-.4425)<.26)
    body=f(sh)
    t.enamel(body,(hexc('#8f8c84'),hexc('#6b2a17')),.50,bias=hoop*.20+chime*.20+low*.08+dent*.10,flat=.38,thick=1.3e-4,rust=.75)
    t.enamel(f(lid),(hexc('#8f8c84'),hexc('#6b2a17')),.52,bias=t.near(BUNG,.09)*.10+pt('lid_ribs')*.08+ss(.255,.275,Rxy)*.10,flat=.40,thick=1.3e-4,rust=.7,seed=30)
    # rolled hoops: long rubbed-through bands with bare steel
    n=t.noise(28,4,30); hv=ss(.50,.66,hoop*(.30+.55*n+.35*(t.noise(4,2,31)-.35))+(t.noise(230,2,32,sq=(.15,.15,1))-.5)*.35); t.lay(hv,np.array((.42,.40,.38),f32)*(.75+.5*n)[:,None],.32,1,add_h=-1.2e-4,name='hoop_wear'); t.rust(hv*ss(.48,.66,t.noise(46,4,33))*.85,.10,'hoop_rust')
    t.rubs(shell,t.C*1.35+.02,.28,seed=1); t.lay(t.scratches(420,1,6,.83,.022)*(sh|lid)*.55,t.C*1.35+.03,.55,add_h=-3e-5,name='scratches'); d=t.scratches(330,7,4,.865,.018)*(sh|lid); t.lay(d*.9,(.34,.32,.30),.35,.9,add_h=-9e-5,name='deep_scratches')
    r=ss(.50,.66,t.noise(20,5,34)+low*.17+t.crev*.16)*(chime|pt('bottom')|(shell&(Z<.06))); t.rust(r*.95,.10,h=1.4e-4)
    t.rust(ss(.52,.68,t.noise(26,5,35)+t.crev*.30+(t.rnd-.5)*.1)*(M('ring_zinc')|M('zinc'))*.8,.08,h=1e-4); t.lay(M('ring_zinc')*ss(.55,.75,t.noise(75,4,36))*.28,(.52,.52,.49),.75,.2,name='white_rust'); t.edgewear(M('ring_zinc')|M('zinc'))
    t.lay(M('ring_zinc')*t.scratches(260,3,4,.80)*.8,(.62,.62,.60),.28,1,add_h=-2e-5)
    pol=lambda n,r_,z,ph=0:[(r_*math.sin(math.radians(ph+360*i/n)),-r_*math.cos(math.radians(ph+360*i/n)),z) for i in range(n)]
    rg=np.random.default_rng(3); B=f(shell)
    t.bleed([p for i,p in enumerate(pol(22,.290,.853,7)) if rg.random()<.65],.010,.15,.80,seed=1,m=B); t.bleed([p for p in pol(26,.297,.572) if rg.random()<.6],.008,.13,.80,seed=2,m=B,blob=.012); t.bleed([p for p in pol(26,.297,.287,5) if rg.random()<.6],.008,.12,.80,seed=3,m=B,blob=.012); t.bleed([(.29*math.sin(math.radians(a)),-.29*math.cos(math.radians(a)),z) for a,z in((-52,.848),(-40,.47),(118,.54),(112,.36),(150,.43))],.016,.20,.9,seed=4,m=B,blob=.02)
    t.streaks(shell*ss(.25,.6,t.noise(3,2,40)+.1),(.075,.060,.042),.55,95,.03); t.streaks(shell,(.42,.40,.34),.14,120,.03,.60,.78,.8,seed=8,name='mineral_streaks')
    t.smudges(sh|lid,.13); t.grime(1.,.72,color=(.036,.028,.020))
    # lid water line, dirt basin
    basin=lid*ss(.8662,.8645,Z)*(t.up>.7); w=t.noise(9,4,41); ring=np.exp(-((np.hypot(X+.05,Y-.06)-.085-.05*(w-.5))/.004)**2)+.6*np.exp(-((np.hypot(X+.04,Y-.05)-.12-.06*(w-.5))/.003)**2); t.lay(basin*np.clip(ring,0,1)*.5*ss(.3,.6,t.noise(30,3,42)),(.13,.085,.045),.7,name='tide_marks')
    t.lay(basin*ss(.40,.70,w*.7+t.noise(60,4,43)*.35+ss(.22,.265,Rxy)*.15)*.55,(.105,.082,.055),.88,add_h=4e-5,name='lid_dirt'); t.rust(basin*ss(.60,.72,t.noise(17,5,44)+ss(.24,.266,Rxy)*.14)*.9,.10,h=1.2e-4)
    t.dust(1.,.55,low=.10)
    # ---- oil: pooled on the lid round the pump and under the nozzle, over the rim and down the shell
    q=t.noise(13,4,45); q2=t.noise(50,3,46); p1=1-ss(.055,.115,np.hypot(X-BUNG[0],Y-BUNG[1])+(q-.5)*.13+(q2-.5)*.02); p2=1-ss(.020,.052,np.hypot(X-NOZ[0],(Y-NOZ[1])*.85)+(q-.5)*.07+(q2-.5)*.015)
    pool=np.maximum(p1,p2)*(lid|M('ring_zinc'))*(.55+.45*ss(.8700,.8640,Z)); old=np.maximum(1-ss(.10,.19,np.hypot(X-BUNG[0],Y-BUNG[1])+(q-.5)*.17),1-ss(.05,.10,np.hypot(X-NOZ[0],Y-NOZ[1])+(q-.5)*.10))*lid; t.lay(old*.55,(.060,.040,.022),.60,name='old_oil'); t.oilfilm(ss(.25,.6,pool),1.)
    col=t.noise(75,2,47,sq=(1,1,.02)); wob=(t.noise(10,2,48)-.5)*4
    run=np.zeros(t.n,f32)
    for az,wd,L in((22,2.2,.62),(27.5,1.1,.36),(17,.8,.46),(33,.7,.17),(12.5,.6,.22),(-15,1.0,.33),(-19,.6,.14)):
        u=adiff(az+0)+0; u=np.abs((TH-az+wob+180)%360-180)/wd; b=(1-ss(.55,1,u))*(1-ss(.90,1.0,(.875-Z)/L)); tip=(1-ss(.6,1.,np.hypot(u*.8,(Z-(.875-L))/.011))); run=np.maximum(run,np.maximum(b*(.55+.45*ss(.35,.55,col)),tip))
    sm=np.zeros(t.n,f32)
    for az,wd,L in((22,8,.55),(-17,5,.28)): sm=np.maximum(sm,(1-ss(.3,1,np.abs((TH-az+wob*1.5+180)%360-180)/wd))*(1-ss(.4,1.1,(.875-Z)/L*(.6+.8*q))))
    t.lay(sm*(shell|M('ring_zinc'))*.55*ss(.3,.6,t.noise(40,3,49)),(.050,.034,.020),.65,name='old_oil'); t.oilfilm(run*(shell|M('ring_zinc')|pt('chime')),.95); 
else:
    P_=hexc('#b8481c'); pp=M('pump_paint'); t.paint(pp,P_,.36,var=.10,peel=3e-5); t.lay(pp*ss(.4,.75,t.noise(6,3,5))*.35,hexc('#cf6a3a'),.5); t.H+=pp*((t.noise(90,4,6)-.5)*2.2e-4+(t.noise(420,2,7)-.5)*7e-5)
    t.cast(M('cast_iron'),(.20,.19,.18),.55); t.base(M('steel'),(.56,.55,.53),.24,1,var=.08); t.H+=M('steel')*np.sin(Y*2*np.pi/.0009)*6e-6; t.base(M('brass'),(.62,.42,.16),.34,1,var=.14,hue=(.34,.21,.09)); t.base(M('nozzle_alu'),(.60,.60,.60),.40,1,var=.1,grain=4e-5); t.paint(M('crank_black'),(.018,.018,.019),.36)
    # hose: ribbed fabric-braid rubber with a printed stripe look
    ho=M('hose'); t.base(ho,(.026,.025,.024),.62,0,var=.18,grain=5e-5,grain_f=900); cx,cc=t.cells(230,3); t.H+=ho*(ss(.55,.2,cx)-.5)*6e-5; crk=np.abs(t.warp(60,.01,2,8).noise(80,2,9)-.5); t.lay(ho*(1-ss(.008,.02,crk))*ss(.52,.68,t.noise(8,3,10)),(.012,.011,.010),.9,add_h=-1.4e-4,name='rubber_cracks'); t.lay(ho*ss(.55,.72,t.noise(20,4,11))*.45,(.115,.105,.095),.85,name='rubber_bloom')
    for dy,cz in((-.012,0),): t.lay(ho*(np.abs(t.N@f((.70,-.66,.25))-.93)<.035)*ss(.32,.5,t.noise(60,3,12))*.75,hexc('#c9a21d'),.5,name='hose_stripe')
    # wood grip with turned rings, varnish worn off by the palm
    wd=M('wood'); g=t.tri('rough_wood_diff',.16,.2); wc=g/g.mean(0)*np.array((.26,.135,.055),f32); t.lay(wd,wc,.42); yy=t.noise(120,3,13,sq=(1,.06,1)); t.lay(wd*ss(.52,.70,yy)*.6,(.075,.036,.014),.6,add_h=-8e-5); t.lay(wd*ss(.50,.66,t.noise(26,3,14)+t.edge*.2)*.75,(.37,.25,.14),.72,name='worn_varnish'); t.lay(wd*ss(.55,.75,t.noise(18,4,15))*.6,(.035,.024,.016),.45,name='hand_grease')
    # cast lettering
    a=Art(120,120,16); arctext(a,60,60,44.6,'KORDELL',10,0); arctext(a,60,60,44.6,'ROTARY PUMP R-25',7,180,flip=True); t.decal(a.im,(BUNG[0],-.2360,1.085),(0,-1,0),(0,0,1),.120,emboss=7e-4,m=pt('pump_cover'),depth=.012)
    a=Art(120,120,16); a.text(60,46,'KORDELL',15); a.text(60,64,'25 L/100 REV',9); a.text(60,78,'PAT 118402',7); arctext(a,60,60,44,'OIL  DIESEL  KEROSENE',7.5,0); t.decal(a.im,(BUNG[0],-.1546,1.085),(0,1,0),(0,0,1),.120,emboss=7e-4,m=pt('pump_body'),depth=.006)
    a=Art(60,30,16); a.poly([(4,15),(18,4),(18,11),(40,11),(40,19),(18,19),(18,26)],'#efe9d8'); a.text(50,15,'OUT',8,'#efe9d8'); t.decal(a.im.transpose(Image.ROTATE_180),(BUNG[0]+.071,-.2175,1.155),(0,-1,0),(0,0,1),.03,m=pp,wear=.4,opacity=.01)
    rl=pp*1.
    cov=pt('pump_cover')*(np.hypot(X-BUNG[0],Z-1.085)>.0405)*(np.hypot(X-BUNG[0],Z-1.085)<.0480); t.lay(cov*.0,P_)
    t.enamel(f(pp),(hexc('#8b8f8e'),hexc('#5f2415')),.56,bias=.02+pt('pump_lobes')*.10,flat=.40,thick=1.4e-4,rust=.7); t.enamel(f(M('crank_black')),(hexc('#7c7f7e'),),.62,bias=.05,flat=.42,thick=9e-5,rust=.55,seed=60)
    t.rust(ss(.46,.64,t.noise(22,5,16)+t.crev*.30)*M('cast_iron')*.9,.08,h=1.2e-4); t.rust(ss(.55,.70,t.noise(30,5,17)+t.crev*.32+(t.rnd-.5)*.14)*M('zinc')*.85,.07); t.edgewear(M('zinc')|M('cast_iron')|M('nozzle_alu')|M('brass'),amt=.9)
    t.lay(M('brass')*ss(.48,.68,t.noise(36,4,18)+t.crev*.3)*.7,(.10,.21,.15),.8,.1,add_h=4e-5,name='verdigris'); t.lay(t.scratches(560,1,5,.84,.022)*(pp|M('crank_black')|M('nozzle_alu'))*.6,t.C*1.5+.07,.45,add_h=-3e-5,name='scratches'); t.lay(M('nozzle_alu')*ss(.5,.7,t.noise(40,4,19)+t.crev*.2)*.55,(.30,.30,.29),.7,.4,name='oxide')
    t.smudges(1.,.12); t.grime(1.,.85,color=(.030,.023,.016)); t.dust(1.,.42)
    q=t.noise(26,4,20); z=Z
    wet=np.maximum(t.near((BUNG[0],-.236,1.030),.055)*(z<1.06),t.near((BUNG[0],-.256,1.075),.035)); wet=np.maximum(wet,t.near((BUNG[0]+.137,-.1946,1.150),.045)*(z<1.165)); wet=np.maximum(wet,t.near(NOZ,.045)); wet=np.maximum(wet,(1-ss(.885,.935,z+(q-.5)*.05))*(np.hypot(X-BUNG[0],Y-BUNG[1])<.06))
    t.oilfilm(ss(.30,.62,wet*(.55+.9*q)),.9)
t.lap('done'); t.save(out,'OilDrum_'+setn.capitalize(),masks='--masks' in sys.argv)
