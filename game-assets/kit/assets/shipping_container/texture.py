import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/road_common'))
from roadtex import *
bk,out,setn=sys.argv[1:4]; t=STex(bk,setn,seed=101,size={'walls':2.6,'interior':1.5,'frame':2.0,'doorleft':1.3,'doorright':1.3}[setn]); M,pt=t.mat,t.part; X,Y,Z=t.P.T; NM='ShippingContainer_'+setn.capitalize(); HX,HY,H=1.219,3.029,2.591
BLU=hexc('#1c4c7c'); WH='#e9e7de'; OLD=(hexc('#8b9490'),hexc('#7b2f1c'))
def logo(k=1.0,ppm=.6):
    "emblem: ring, three waves and a tower"
    a=Art(600,600,ppm); a.circ(300,300,280,None,WH,34); a.poly([(262,380),(280,150),(320,150),(338,380)],WH); a.rect(268,112,64,30,WH)
    for j in range(3): a.line([(96+j*14+x,410+j*46+15*math.sin(x*.045+j)) for x in range(0,410-j*28,8)],WH,20)
    return a.im
CODE='HLVU 042618'; 
def code_block(a,x,y,s):
    a.text(x,y,CODE,s,WH,BOLD,'rm'); a.rect(x+s*.16,y-s*.52,s*.62,s*1.04,None,WH,s*.07); a.text(x+s*.47,y,'5',s*.86,WH); a.text(x+s*.78,y+s*1.25,'22G1',s,WH,BOLD,'rm')
if setn=='walls':
    p=M('panel'); v=M('vent'); t.paint(f(p),BLU,.36,var=.08); t.base(v,(.030,.031,.032),.55,0,var=.1,grain=8e-5); n=t.N; 
    t.lay(p*ss(.36,.74,t.noise(2.2,5,10)+.18*(Z/H-.5))*.55,hexc('#5f86a8'),.60,name='chalk_fade'); t.H+=p*((t.noise(9,3,11)-.5)*1.4e-3+(t.noise(420,2,12)-.5)*5e-5)
    # side lettering: emblem, big name, code and small rows, on both sides; blind end gets the code
    dk=dict(depth=.16,cosmin=.12,rough=.40,height=9e-5,wear=.13)
    big=Art(3650,620,.42); big.text(1825,235,'HALVORN',600,WH); big.text(1825,560,'O C E A N   L I N E S',118,WH,MED)
    cod=Art(1150,270,1.3); code_block(cod,960,70,105)
    sm=Art(620,120,2.2); sm.text(310,32,'MAX GROSS 30,480 KG   TARE 2,230 KG',30,WH,MED); sm.text(310,80,'OWNED BY HALVORN LINES  PORT OF MERIDIAN',26,WH,MED)
    for s_,nr in((-1,LT),(1,RT)):
        m=f(pt('side_l' if s_<0 else 'side_r')); al=s_          # along-wall direction as read by the viewer = s_*Y
        t.decal(logo(),(s_*HX,-s_*1.95,1.46),nr,UP,.98,m=m,**dk); t.decal(big.im,(s_*HX,s_*.55,1.42),nr,UP,3.55,m=m,**dk); t.decal(cod.im,(s_*HX,s_*1.72,2.20),nr,UP,1.10,m=m,**dk); t.decal(sm.im,(s_*HX,-s_*1.95,.55),nr,UP,.80,m=m,**dk)
    t.decal(cod.im,(-.35,HY,2.20),BK,UP,1.15,m=f(pt('end_wall')),**dk); t.decal(logo(),(0,HY,1.25),BK,UP,.95,m=f(pt('end_wall')),**dk)
    # tags, forklift and stacking notes
    a=Art(1700,620,1.0)
    for dx,dy,cl,q in((14,16,'#101216',430),(0,0,'#e9e4d2',430),(-5,-8,'#e2562f',405)): a.text(850+dx,300+dy,'ZEBO',q,cl,F2('Bungee'))
    a.text(1300,560,'26 for biscuit',70,'#101216',MARK); t.decal(a.im,(HX,-1.35,.85),RT,UP,1.95,m=f(pt('side_r')),depth=.16,cosmin=.12,rough=.32,wear=.10); a=Art(700,240,2); a.text(350,120,'ORKA',190,'#15171b',MARK); t.decal(a.im.rotate(5,expand=True),(-HX,-.75,.72),LT,UP,1.25,m=f(pt('side_l')),depth=.16,cosmin=.1,rough=.3,opacity=.9); a=Art(600,200,2); a.text(300,100,'KILO 7',140,'#c9cdd0',MARK); t.decal(a.im,(.35,HY,.62),BK,UP,.95,m=f(pt('end_wall')),depth=.16,cosmin=.1,rough=.3,opacity=.85)
    y1=Art(500,120,2.6,'#e0b51c'); y1.rect(5,5,490,110,None,K,5); y1.text(250,62,'CORTEN STEEL  REPAIR PER CODE',37,K); [t.decal(y1.im,(s_*HX,-s_*1.95,.33),nr,UP,.62,m=f(pt('side_l' if s_<0 else 'side_r')),depth=.16,cosmin=.2,rough=.42,height=2e-4,wear=.24) for s_,nr in((-1,LT),(1,RT))]
    # square repair patches welded on and painted in a slightly wrong blue
    for (s_,y0,z0,w,h) in((1,1.55,.62,.30,.24),(-1,.95,1.95,.26,.30),(1,-2.35,1.72,.22,.20)):
        q=np.maximum(np.abs(Y-y0)/w*2,np.abs(Z-z0)/h*2); mm=pt('side_r' if s_>0 else 'side_l'); t.lay(mm*(q<1)*.95,hexc('#2a6190')*(.9+.2*t.noise(6,3,13))[:,None],.42,add_h=2.4e-3,name='repair_patch'); wd=mm*(np.abs(q-1)<.05); t.H+=wd*(1.8e-3+(t.noise(120,2,14)-.5)*2.2e-3); t.rust(wd*ss(.4,.6,t.noise(26,3,15))*.8,.12)
    t.lap('art'); low=1-ss(.18,.75,Z); out_=np.where(pt('end_wall'),ss(3.0,3.006,Y),ss(HX-.028,HX-.0155,np.abs(X))); t.enamel(f(p),OLD,.50,bias=low*.05+(out_-.5)*.06,flat=.36,thick=2.2e-4,rust=.95,seed=0)
    # long scrapes from other boxes on the outer flats only
    sc=t.warp(4,.03,2,16).noise(120,3,17,sq=(1,.02,1)); g=ss(.56,.66,t.noise(2.6,3,18)); t.lay(p*out_*ss(.62,.70,sc)*g*.9,(.36,.34,.32),.45,.8,add_h=-1.5e-4,name='box_scrapes'); t.rust(p*out_*ss(.66,.74,sc)*g*ss(.4,.6,t.noise(30,3,19))*.85,.12)
    # rust along the bottom weld, blistering spots, runs
    t.rust(p*ss(.585,.71,t.noise(9,5,20)+low*.27+.18*ss(2.35,2.5,Z)+.12*t.crev)*.92,.16,h=4e-4); t.lay(p*ss(.50,.60,t.noise(9,5,20)+low*.26+.18*ss(2.35,2.5,Z)+.12*t.crev)*.45,(.17,.062,.02),.65,name='rust_stain')
    d,i=t.cells(26,21); bl=ss(.20*i,.10*i,d)*(i>.72)*p; t.rust(bl*.9,.12); t.H+=bl*6e-4; rg=np.random.default_rng(4); Lp=[]
    for _ in range(34): s_=rg.choice((-1,1)); Lp.append((s_*(HX-.03),rg.uniform(-2.8,2.8),rg.choice((2.50,rg.uniform(.6,2.3)))))
    for _ in range(14): Lp.append((rg.uniform(-1,1),3.0,rg.choice((2.50,rg.uniform(.6,2.3)))))
    t.bleed(Lp,.030,.60,.80,seed=1,m=f(p),blob=.045); t.streaks(f(p|v),(.045,.042,.036),.62,60,.020,.49,.69); t.streaks(f(p),(.52,.54,.55),.22,80,.02,.6,.78,.8,seed=8,name='salt_streaks')
    n2=t.noise(9,5,22); t.lay(p*(1-ss(.18,.62,Z+(n2-.5)*.35))*ss(.40,.62,.55*t.noise(90,3,23)+.45*n2)*.6,(.20,.16,.115),.92,name='yard_mud'); moss(t,p*ss(.66,.76,t.noise(9,5,24)+low*.16+.2*t.crev),.7); finish(t,out,NM,scr=.35,grime=.8,dust=.32)
elif setn=='frame':
    metals(t); fr=M('frame'); ro=M('roof'); ca=M('casting'); un=M('under'); t.paint(f(fr),BLU,.36,var=.08,part_var=.05); t.paint(f(ro),hexc('#28587f'),.5,var=.10); t.paint(f(ca),hexc('#1a4672'),.45,var=.1); t.paint(f(un),(.022,.021,.020),.7,var=.15); t.H+=ca*((t.noise(40,4,8)-.5)*1.6e-3+(t.noise(240,3,9)-.5)*5e-4)
    t.lay((fr|ro)*ss(.36,.72,t.noise(2.4,5,10)+.22*t.up)*.60,hexc('#6f8fa8'),.66,name='chalk_fade')
    # yellow and black height warning on the roof corners and header; codes
    a=Art(1000,90,1.6,'#e0b51c'); [a.poly([(x,90),(x+45,90),(x+105,0),(x+60,0)],K) for x in range(-100,1020,90)]; hd=pt('header'); [t.decal(a.im,(sx*.62,-3.0155,H-.062),F,UP,.80,.072,m=f(hd),depth=.02,rough=.4,wear=.24,height=1e-4) for sx in(-1,1)]
    a=Art(900,200,1.6); code_block(a,740,60,82); 
    b=Art(1500,300,1.0); b.text(750,150,'HLVU 042618 5',215,WH); t.decal(b.im,(0,1.9,H-.03),UP,BK,1.55,m=f(ro),depth=.12,cosmin=.4,rough=.5,wear=.22); rp=pt('roof_plate'); q=((X+Y)*1000/70)%1<.5; t.lay(rp*(t.up>.5)*np.where(q,1,0)*.92*ss(.62,.58,t.noise(16,4,11)),hexc('#e0b51c'),.5,name='hazard_paint'); 
    a=Art(260,60,5); a.text(130,30,'2.591 m   8 FT 6',34,K); a2=Art(260,60,5,'#e0b51c'); a2.rect(2,2,256,56,None,K,3); a2.text(130,30,'2.591 m   8 FT 6',30,K); [t.decal(a2.im,(sx*(HX-.006),-2.60,H-.052),(sx,0,0),UP,.20,.048,m=f(pt('rail_top')),depth=.03,rough=.4,wear=.2) for sx in(-1,1)]
    a=Art(300,80,5); a.text(150,28,'FORKLIFT POCKETS',30,WH); a.text(150,60,'EMPTY LIFT ONLY',24,'#e0b51c'); [t.decal(a.im,(sx*(HX-.006),0,.10),(sx,0,0),UP,.34,m=f(pt('rail_bot')),depth=.04,rough=.45,wear=.24) for sx in(-1,1)]
    t.lap('art'); low=1-ss(.05,.30,Z); t.enamel(f(fr|ca),OLD,.58,bias=low*.06+ca*.12+pt('fork_[lr]')*.10+pt('(keeper|sill|hinge)')*.05,flat=.38,thick=2e-4,rust=.95,seed=0); t.enamel(f(ro),OLD,.52,bias=0,flat=.40,thick=2e-4,rust=.95,seed=30)
    t.lay(ca*ss(.40,.62,t.noise(18,4,12)+.3*t.edge)*.75,(.40,.385,.36),.36,1,name='crane_polish'); t.rust((fr|ca)*ss(.55,.70,t.noise(11,5,17)+low*.20+t.crev*.18)*.92,.15,h=3e-4); t.rust(un*ss(.45,.62,t.noise(9,5,18))*.9,.16,h=3e-4); zinc_wear(t)
    # roof: ponds in the dents, rust rings, twistlock drag marks, bird life, leaf mush
    d=np.maximum.reduce([np.clip(1-np.hypot((X-a_)/ra,(Y-b_)/rb),0,1) for a_,b_,ra,rb in((.3,-.6,.55,.60),(-.5,1.6,.45,.50),(.6,2.3,.3,.35))]); pn=d+(t.noise(6,4,19)-.5)*.35; t.lay(ro*ss(.12,.40,pn)*.75,(.10,.082,.058),.6,add_h=2e-4,name='pond_silt'); t.rust(ro*ss(.10,.18,pn)*(1-ss(.22,.40,pn))*ss(.35,.6,t.noise(14,4,20))*.85,.16); t.rust(ro*ss(.58,.72,t.noise(8,5,21)+.2*t.crev)*.9,.16,h=3e-4)
    dg=t.warp(3,.04,2,22).noise(90,3,23,sq=(1,.03,1)); t.lay(ro*(t.up>.8)*ss(.62,.72,dg)*ss(.52,.64,t.noise(2.5,3,24))*.85,(.40,.38,.36),.4,.85,add_h=-1.5e-4,name='drag_marks'); droppings(t,[(-.6,-1.8,.030,301),(.7,-2.2,.024,302),(.2,1.0,.034,303),(-.9,.4,.022,304),(.9,.9,.026,305)],f(ro)); moss(t,ro*ss(.60,.72,t.noise(9,5,25)+.25*t.crev+.12*ss(.9,1.1,np.abs(X))),.85); lichen(t,(ro|fr)*(t.up>.5),.7)
    rg=np.random.default_rng(4); L=[(s_*(HX-.006),rg.uniform(-2.7,2.7),.16) for s_ in(-1,1) for _ in range(12)]+[(rg.uniform(-1,1),-3.015,rg.choice((.15,H-.03))) for _ in range(12)]+[(sx*1.19,-3.02,z-.06) for sx in(-1,1) for z in(.42,.98,1.56,2.16) for _ in(0,1)]+[(sx*1.2,3.02,rg.uniform(.6,2.4)) for sx in(-1,1) for _ in range(6)]; t.bleed(L,.016,.26,.85,seed=1,m=f(fr|ca),blob=.026)
    t.streaks(f(fr|ca),(.045,.042,.036),.6,70,.022,.50,.69); t.lay((fr|ca|un)*low*ss(.36,.60,.55*t.noise(80,3,26)+.45*t.noise(9,4,27))*.65,(.20,.16,.115),.92,name='yard_mud'); finish(t,out,NM,scr=.45,grime=.85,dust=.38)
elif setn in('doorleft','doorright'):
    if setn=='doorright':      # work in closed-door space, so marks line up with the other leaf
        A=math.radians(-112); h=np.array((1.182,-3.0215),f32); c_,s_=math.cos(A),math.sin(A); R=np.array([[c_,-s_],[s_,c_]],f32); P=t.P.copy(); N=t.N.copy(); P[:,:2]=(P[:,:2]-h)@R.T+h; N[:,:2]=N[:,:2]@R.T; t.P,t.N=P,N; t.rescale(.7/1.3); X,Y,Z=t.P.T
    metals(t); L_=setn=='doorleft'; sx=-1 if L_ else 1; fr=M('frame'); p=M('panel'); pp=f(p); t.paint(f(fr|p),BLU,.36,var=.08,part_var=.03); t.lay((fr|p)*ss(.36,.74,t.noise(3,5,10)+.15*(Z/H-.5))*.50,hexc('#5f86a8'),.60,name='chalk_fade'); t.H+=p*((t.noise(10,3,11)-.5)*1.2e-3)
    ru=M('rubber'); t.base(ru,(.020,.020,.020),.7,0,var=.15,grain=7e-5); ck=np.abs(t.warp(30,.02,3,12).noise(26,3,13,sq=(1,1,2))-.5); t.lay(ru*(1-ss(.006,.02,ck))*.7,(.10,.10,.095),.9,add_h=-4e-4,name='perished_rubber'); ba=M('bar'); galv(t,ba,(.44,.45,.455),old=.7); hn=M('handle'); galv(t,hn,(.46,.47,.48),old=.6); t.lay(pt('d[lr]_grip')*.9*ss(.60,.52,t.noise(20,4,14)),hexc('#b3261c'),.4,0,name='handle_paint')
    dk=dict(depth=.06,cosmin=.2,rough=.40,height=9e-5,wear=.18); y0=-3.0; al=f(p)
    def dp(im,x,z,w,m=al,**k): t.decal(im,(x,y0,z),F,UP,w,m=m,**{**dk,**k})
    if L_:
        dp(logo(ppm=1.2),-.58,1.98,.44); a=Art(560,150,3); a.text(280,48,'HALVORN',98,WH); a.text(280,122,'OCEAN LINES',44,WH,MED); dp(a.im,-.58,1.665,.56)
        a=Art(200,300,8,'#c9c8c2'); a.rect(5,5,190,290,None,'#33383c',2); a.text(100,24,'CSC SAFETY APPROVAL',15,'#22272b'); [a.text(14,52+i*21,q,10.5,'#22272b',MONO,'lm') for i,q in enumerate(('MER/HLV 2219/08','DATE MANUFACTURED 03/2008','IDENT NO  HLVU 0426185','MAX GROSS 30480 KG 67200 LB','STACK 1.8G  192000 KG','RACKING     15240 KG','ACEP MER 2219'))]; a.line([(12,204),(188,204)],'#33383c',1.4); a.text(100,222,'HALVORN CONTAINER WORKS',10,'#22272b'); a.text(100,240,'PORT OF MERIDIAN',10,'#22272b',MED); barcode(a,30,254,140,30,7,'#22272b'); cs=M('csc'); t.base(cs,(.52,.52,.50),.36,.9,var=.08); t.decal(a.im,(-.600,-3.0073,.480),F,UP,.200,m=f(cs),depth=.01,rough=.42,wear=.12,metal=.6)
        a=Art(300,300,5,(0,0,0,0)); a.poly([(150,6),(294,150),(150,294),(6,150)],WH); a.poly([(150,18),(282,150),(150,282),(18,150)],'#c5411f'); ghs(a,150,122,58,'flame') if False else a.text(150,120,'!',120,WH); a.text(150,196,'CARGO',34,WH); a.text(150,232,'9',30,WH); dp(a.im,-.33,.60,.25,height=2e-4,wear=.24); dp(torn(Art(200,200,3,'#cfcbbd').im,5,.2),-.86,.86,.20,m=al*ss(.44,.6,t.noise(16,4,15)),rough=.85,height=2e-4,wear=0)
        a=badge(130,90,8,'#e0b51c',[(20,'CAUTION',20,K),(44,'9 FT 6 NOT ALLOWED',11,K),(66,'CHECK SEAL 0426',11,'#b3261c')],r=3,edge=K); dp(a,-.30,1.16,.13,height=2e-4)
        a=Art(420,150,4); a.text(210,75,'nine*',100,'#dfe3e6',MARK); dp(a.im.rotate(6,expand=True),-.60,1.30,.42,rough=.3,opacity=.9,wear=.08)
    else:
        a=Art(1000,300,2.4); code_block(a,790,75,112); dp(a.im,.56,2.05,.88)
        a=Art(620,520,3); rows=(('MAX GROSS','30,480 KG','67,200 LB'),('TARE','2,230 KG','4,920 LB'),('NET','28,250 KG','62,280 LB'),('CU CAP','33.2 CU M','1,173 CU FT'))
        for i,(q,b1,b2) in enumerate(rows): a.text(10,40+i*122,q,48,WH,BOLD,'lm'); a.text(610,34+i*122,b1,44,WH,MED,'rm'); a.text(610,84+i*122,b2,44,WH,MED,'rm')
        dp(a.im,.58,1.62,.54); a=badge(200,110,6,'#f0ede0',[(26,'INSPECTED',30,'#1b7a46'),(62,'10 / 2026',30,K,MONO),(92,'MERIDIAN PORT',16,K,MED)],r=4,edge='#1b7a46'); dp(a,.32,1.18,.14,height=2e-4,wear=.24); a=Art(420,150,4); a.text(210,75,'ORKA',110,'#e2562f',MARK); dp(a.im.rotate(-5,expand=True),.62,.62,.46,rough=.3,opacity=.9,wear=.08)
        a=badge(120,120,7,'#1f4f9c',[(40,'KEEP',34,WH),(80,'DRY',40,WH)],r=60,edge=WH); dp(a,.88,.95,.12,height=2e-4,wear=.25)
    se=M('seal'); t.base(se,hexc('#e0a71c'),.35,0,var=.05); 
    t.lap('art'); low=1-ss(.20,.60,Z); t.enamel(f(fr|p),OLD,.56,bias=low*.05+pt('d[lr]_(latch|guides|hinges|cams)')*.05,flat=.37,thick=2e-4,rust=.95,seed=0); t.rust((fr|p)*ss(.56,.70,t.noise(11,5,17)+low*.24+t.crev*.16)*.92,.14,h=3e-4); t.rust((ba|hn)*ss(.50,.66,t.noise(16,5,18)+.2*t.crev+low*.15)*.92,.12,h=2e-4); zinc_wear(t)
    arc=np.abs(np.hypot(X-sx*.255,Z-1.5)-.52); t.lay(p*ss(.09,.02,arc)*ss(.56,.66,t.noise(120,3,19,sq=(.15,1,.6)))*(Z<1.2)*.8,(.44,.43,.41),.4,.8,add_h=-1e-4,name='handle_scrapes'); t.oilfilm((ba|fr)*ss(.055,.02,np.min(np.stack([np.abs(Z-z) for z in(.69,1.37,2.05)]),0))*ss(.40,.6,t.noise(18,4,20)+.3*t.crev)*pt('d[lr]_(bar|collar|guides)'),.75)
    rg=np.random.default_rng(4); Lp=[(sx*xb+rg.uniform(-.05,.05),-3.02,z-.05) for xb in(.255,.905) for z in(.69,1.37,2.05,1.05) for _ in(0,1)]+[(sx*rg.uniform(.05,1.1),-3.015,z) for z in(H-.17,.27,.98,1.56) for _ in range(5)]; t.bleed(Lp,.014,.26,.85,seed=1,m=f(fr|p),blob=.024); t.streaks(f(fr|p|ba|ru),(.045,.042,.036),.62,75,.022,.49,.69); t.streaks(f(p),(.52,.54,.55),.2,90,.02,.6,.78,.8,seed=8,name='salt_streaks')
    n2=t.noise(9,5,22); t.lay((fr|p|ba|ru)*(1-ss(.16,.55,Z+(n2-.5)*.3))*ss(.40,.62,.55*t.noise(90,3,23)+.45*n2)*.6,(.20,.16,.115),.92,name='yard_mud')
    if setn=='doorright': pass
    finish(t,out,NM,scr=.45,grime=.85,dust=.34)
else:
    metals(t); iw=M('panel','roof'); t.paint(f(iw),hexc('#aeb4b2'),.55,var=.08); t.rust(iw*ss(.58,.72,t.noise(8,5,8)+.2*t.crev+.18*(1-ss(.18,.7,Z))+.1*ss(2.2,2.5,Z))*.9,.16,h=3e-4); t.enamel(f(iw),(hexc('#7b2f1c'),),.44,flat=.36,thick=1.5e-4,rust=.9,seed=0); sc=t.warp(4,.03,2,9).noise(110,3,10,sq=(1,.02,1)); t.lay(iw*(Z<1.5)*ss(.62,.71,sc)*ss(.46,.6,t.noise(3,3,11))*.8,(.12,.10,.085),.6,name='cargo_scuffs'); t.streaks(f(iw),(.16,.10,.06),.45,70,.03,.52,.70,name='sweat_runs')
    a=Art(500,160,2.4); a.text(250,80,'KEEP CLEAR OF LINE',52,'#b3261c',STEN); t.decal(a.im,(1.19,-1.6,1.9),LT,UP,.9,m=f(iw),depth=.12,cosmin=.2,rough=.5,wear=.26)
    # plywood floor: planks, tyre tracks of forklifts, stains, nails
    fl=M('floor'); w=t.tri('weathered_brown_planks_diff',1.1,.1)*.4+t.tri('plywood_diff',.8,.2)*.6; wd=t.tri('plywood_disp',.8,.2)[:,0]; gr=t.noise(150,4,12,sq=(1,.03,1)); t.lay(f(fl),w*np.array((.62,.50,.38),f32)*(.55+.55*t.rnd+.35*(gr-.5))[:,None],.72,0); t.H+=fl*((wd-.5)*8e-4+(gr-.5)*7e-4)
    for x0 in(-.62,.42): tr=np.exp(-((X-x0-.05*np.sin(Y*1.4))/.11)**2); zg=np.abs(((Y*14+np.abs(X-x0)*9)%1)-.5); t.lay(fl*tr*ss(.30,.6,t.noise(12,4,13))*(.35+.6*(zg<.27))*.8,(.020,.018,.016),.6,name='forklift_tracks')
    d,i=t.cells(5,14); t.lay(fl*ss(.42,.30,d+(t.noise(14,4,15)-.5)*.3)*(i>.6)*.55,(.035,.022,.014),.35,name='spills'); t.lay(fl*ss(.55,.75,t.noise(20,5,16)+.3*t.crev)*.55,(.25,.21,.16),.94,add_h=1.5e-4,name='floor_dust'); t.lay(fl*t.scratches(260,3,6,.82,.018)*.7,(.42,.32,.21),.75,add_h=-2.5e-4,name='gouges')
    # cargo: cartons, pallet, drum, strap
    pa=M('pallet'); wp=t.tri('weathered_planks_diff',.55,.2); t.lay(f(pa),mean1(wp)*np.array((.36,.26,.155),f32)*(.6+.8*t.rnd)[:,None],.82,0); g2=t.noise(200,3,17,sq=(.04,1,1)); t.H+=pa*(g2-.5)*8e-4; d,i=t.cells(22,18); t.lay(pa*(d<.10+.10*i)*(i>.6)*.8,(.10,.055,.028),.7,name='knots'); 
    cb=M('carton'); t.base(cb,(.40,.27,.155),.82,0,var=.07,part_var=.12,grain=1e-5); fl_=np.abs(((X+Y)*1000/7%1)-.5); t.H+=cb*ss(.1,.5,fl_)*1.2e-4*(np.abs(t.N[:,2])<.5); n=t.noise(5,4,19); t.lay(cb*ss(.55,.75,n+.35*t.edge)*.45,(.28,.18,.10),.85,name='carton_wear'); cr=np.abs(t.warp(8,.06,3,20).noise(9,3,21)-.5); t.lay(cb*(1-ss(.003,.014,cr))*ss(.5,.6,t.noise(4,3,22))*.6,(.55,.41,.27),.85,add_h=-6e-4,name='creases')
    a=Art(400,300,3); a.text(200,60,'FIZZGIG',76,'#a3261c',F2('Shrikhand')); a.text(200,120,'BLOOD ORANGE  24 x 330 ML',26,'#3a2a1c'); a.line([(60,240),(60,180),(44,198)],'#3a2a1c',7); a.line([(60,180),(76,198)],'#3a2a1c',7); a.line([(110,240),(110,180),(94,198)],'#3a2a1c',7); a.line([(110,180),(126,198)],'#3a2a1c',7); a.text(200,214,'THIS WAY UP',24,'#3a2a1c',MED,'lm'); barcode(a,250,232,120,40,3,'#3a2a1c')
    b=Art(400,300,3); b.text(200,70,'BLINKMASTER',56,'#1c3f7a'); b.text(200,130,'LAMP UNITS   QTY 40',30,'#3a2a1c'); b.poly([(170,180),(230,180),(212,225),(188,225)],'#3a2a1c'); b.rect(196,225,8,36,'#3a2a1c'); b.rect(178,258,44,7,'#3a2a1c'); b.text(300,225,'FRAGILE',32,'#a3261c')
    for k,(x,y,z,s,rz,im) in enumerate(((-.800,-1.930,.3285,(.46,.54,.46),4,a.im),(-.320,-1.900,.3285,(.46,.54,.46),1,b.im),(-.790,-1.360,.3285,(.46,.50,.40),3,b.im),(-.310,-1.350,.3285,(.46,.50,.52),5,a.im),(-.560,-1.900,.7885,(.56,.50,.38),-6,b.im))):
        r=math.radians(rz)
        for dx,dy,h_ in((0,-1,s[1]/2),(1,0,s[0]/2),(0,1,s[1]/2),(-1,0,s[0]/2)): n_=(dx*math.cos(r)-dy*math.sin(r),dx*math.sin(r)+dy*math.cos(r),0); t.decal(im,(x+n_[0]*h_,y+n_[1]*h_,z+s[2]*.5),n_,UP,.38,m=f(pt(f'cargo_box{k}$')),depth=.02,rough=.75,wear=.20)
        # packing tape over the middle seam and down the ends
        u=(X-x)*math.cos(r)+(Y-y)*math.sin(r); v=-(X-x)*math.sin(r)+(Y-y)*math.cos(r); t.lay(pt(f'cargo_box{k}$')*(np.abs(v)<.026)*((t.N[:,2]>.5)|(Z>z+s[2]-.075))*.85,(.46,.33,.19),.25,add_h=1e-4,name='packing_tape')
    t.base(M('tape'),(.42,.30,.17),.3,0); dr=M('drum'); t.paint(f(dr),hexc('#b5521c'),.36,var=.08); q=np.hypot(X-.560,Y+1.350); 
    a=Art(420,300,3,'#efeadc'); a.rect(6,6,408,288,None,K,4); a.text(210,60,'HALVORN MARINE',44,K); a.text(210,120,'DECK SEALANT 40',46,'#b3261c'); a.text(120,180,'NET 200 L',26,K,MED); ghs(a,320,205,64,'flame'); a.text(120,220,'UN 1263  III',24,K,MONO); barcode(a,40,245,170,34,8); t.cyl(a.im,-14,.63,.286,.30,c=(.560,-1.350),m=f(dr),rough=.4,height=1.2e-4,wear=.2,depth=.02); t.lay(dr*(np.abs(Z-1.0)<.034)*(t.N[:,2]<.5)*.9,hexc('#e9e4d2'),.4,name='drum_band')
    t.enamel(f(dr),(hexc('#7b2f1c'),),.56,bias=0,flat=.42,thick=1.6e-4,rust=.8,seed=60); t.lay(dr*(t.up>.5)*ss(.5,.62,t.noise(12,4,24))*.8,(.03,.026,.020),.25,name='sealant_spill'); st=M('strap'); t.base(st,hexc('#d9731a'),.7,0,var=.1); t.lay(st*(np.abs(((X+.555)*1000/9%1)-.5)<.08)*.6,(.05,.04,.03),.8); t.H+=st*np.sin(Z*2600)*1.2e-4; galv(t,M('zinc'),old=.6); zinc_wear(t)
    t.lay(1.*ss(.0,.9,t.up)*ss(.36,.62,t.noise(9,5,25))*.40*(1-f(iw)),(.33,.28,.215),.92,add_h=5e-5,name='settled_dust'); finish(t,out,NM,scr=.3,grime=.85,dust=.3)
