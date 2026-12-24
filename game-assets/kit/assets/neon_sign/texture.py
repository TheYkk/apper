import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common'))
from homewear import *
from scipy.spatial import cKDTree
t=start('NeonSign',523,{'tubes':1.6,'panel':.85,'back':.9}); setn=t.setn; M=t.mat; Pt=t.part; prep(t); X,Y,Z=t.P.T; rg=np.random.default_rng(31)
J=json.load(open(HERE+'/paths.json')); FY=J['FY']; TD=J['TD']; LX,LZ,LR=J['lobe']; X0,X1,Z0,Z1=J['box']; NV='#16273f'; CR='#f0e2c2'
GLOW=dict(neon_pink=(1.,.045,.20),neon_aqua=(.02,.78,.74),neon_gold=(1.,.50,.045),neon_white=(1.,.72,.48),neon_orange=(1.,.20,.02),neon_red=(1.,.03,.02),neon_blue=(.03,.20,1.),neon_dead=(0,0,0))
# ======================================================================= 1 base
metals(t,trim_steel=((.60,.60,.58),.28,.08,(.42,.36,.28)),rivet=((.58,.57,.54),.34,.12,None),back_galv=((.50,.52,.53),.44,.12,(.38,.39,.40)),galv=((.54,.56,.57),.42,.12,(.42,.43,.44)),label_alu=((.64,.64,.63),.34,.05,None),copper=((.62,.28,.15),.36,.15,(.25,.12,.07)))
plastics(t,dict(panel_paint=(NV,.34,2e-5),side_paint=('#7c1f1c',.36,3e-5),iron_paint=('#2b2e31',.46,6e-5),trafo_paint=('#4d5a52',.42,6e-5),boot_rubber=('#171616',.70,5e-5),black=('#050505',.9),cable_gto=('#8c2a1e',.48,3e-5),ceramic=('#d9d0ba',.14,1e-5),label_warn=('#f0c419',.45,0),cord_black=('#151517',.5,4e-5),plug_black=('#131314',.35,3e-5),standoff=('#aab8b8',.08,0),tube_blackout=('#101012',.52,6e-5)))
g_=M('back_galv','galv'); q,i_=t.cells(24,24); t.R+=g_*(i_-.5)*.18; t.C*=(1+g_*(i_-.5)*.18)[:,None]; q2,i2=t.cells(70,25); t.C*=(1+g_*(i2-.5)*.10)[:,None]
if setn=='tubes':
    tb=np.zeros(t.n,bool)
    for k,c in GLOW.items():
        m=M(k)
        if not m.any(): continue
        tb|=m; col=np.array(c,f32)
        if k=='neon_dead':
            t.base(m,hexc('#8d908a'),.12,0,var=.10); t.lay(m*ss(.40,.70,t.noise(30,4,30)),(.05,.045,.04),.30,name='burnt_phosphor'); continue
        t.base(m,.25+.75*col*.8,.10,0,var=.02); t.Em[m]=col[None]*(.92+.10*(t.noise(12,3,31)[m][:,None]-.5))
    # hotter towards the middle of each run, dim cathode ends, a few striations
    for p_ in J['paths']:
        rx=f"tube_{p_['n']}_"; i=texels(t,rx)
        if not len(i): continue
        P_=np.array(p_['p']); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P_,axis=0).T))]; s=np.linspace(0,L[-1],max(20,int(L[-1]/.003))); Q=np.stack([np.interp(s,L,P_[:,k]) for k in(0,1)],1); d,j=cKDTree(Q).query(np.stack([X[i],Z[i]],1)); u=s[j]; en=np.minimum(u,L[-1]-u); k=.45+.55*ss(.0,.032,en); t.Em[i]*=k[:,None]; 
        # tubes read whiter where you look through more gas: front centre line
        fr=np.clip(-t.N[i,1],0,1)**2; t.Em[i]+=(t.Em[i].max(1)*.035*fr)[:,None]*np.array([1,1,1],f32); by=ss(.012,.0,en); t.C[i]*=(1-.75*by)[:,None]; t.Em[i]*=(1-.7*by)[:,None]
    bo=M('tube_blackout'); t.lay(bo*ss(.62,.74,t.noise(60,4,32)),(.55,.42,.36),.16,name='blackout_flaked'); t.lay(M('standoff')*ss(.45,.7,t.noise(40,3,33))*.6,(.20,.17,.13),.7,name='standoff_grime')
    al=tb&(t.N[:,2]>.2); dd=al*ss(.40,.70,t.noise(60,5,34))*t.N[:,2]*.55; t.lay(dd,(.24,.20,.15),.85,name='tube_dust'); t.Em*=(1-.55*dd)[:,None]; q,i3=t.cells(210,35); sp=tb*(1-ss(.10,.24,q))*(i3>.90); t.lay(sp*.8,(.10,.08,.06),.7,name='rain_specks'); t.Em*=(1-.7*sp)[:,None]; t.lay(M('copper')*ss(.45,.65,t.noise(120,3,36))*.7,(.10,.26,.20),.8,.1,name='verdigris'); wear_plastic(t,M('boot_rubber'),.3,.3)
    k=tb*1.; t.smudges(1-.7*k,.08); t.grime(1-.9*k,.6); t.dust(1-.92*k,.45); t.save(t.out,t.pre+'_Tubes',masks=t.MK); print('done'); sys.exit()
if setn=='panel':
    # ================================================================== 2 hand painted face: art in metres, 1 px = 0.35 mm
    PX=2900; ax0,az1=-.612,1.236; wm,hm=1.182,.946; W_,H_=int(wm*PX),int(hm*PX); im=Image.new('RGBA',(W_,H_),(0,0,0,0)); d=ImageDraw.Draw(im); U=lambda x,z:((x-ax0)*PX,(az1-z)*PX)
    def disc(x,z,r,c,o=None,w=0): a,b=U(x,z); d.ellipse([a-r*PX,b-r*PX,a+r*PX,b+r*PX],fill=c,outline=o,width=int(w*PX))
    # sky disc with sun rays behind the moon, dawn band along the bottom
    disc(LX,LZ,LR-.012,'#1d3a5c'); 
    for k in range(32):
        a=k*math.pi/16; p=[U(LX+r*C_(a+da),LZ+r*S_(a+da)) for r,da in((.05,0),(LR-.014,.049),(LR-.014,-.049))]; d.polygon(p,fill='#24476d')
    d.rounded_rectangle([*U(X0+.016,.462),*U(X1-.016,Z0+.016)],int(.02*PX),fill='#a3331f'); x_,z_=U(X0+.016,.462); d.rectangle([x_,z_,*U(X1-.016,.440)],fill='#a3331f'); d.line([U(X0+.016,.462),U(X1-.016,.462)],fill=CR,width=int(.0035*PX)); d.line([U(X0+.016,.468),U(X1-.016,.468)],fill='#d9a33a',width=int(.0015*PX))
    for k in range(70): x=rg.uniform(X0+.03,X1-.03); z=rg.uniform(.50,Z1-.03); r=rg.choice([.0012,.0018,.003]); disc(x,z,r,'#dfe3d8')
    pth={p['n']:p for p in J['paths']}
    def stroke(n,w,c,dx=0,dz=0,close=False):
        q=[U(x+dx,z+dz) for x,z in pth[n]['p']]; q=q+[q[0]] if close else q; d.line(q,fill=c,width=int(w*PX),joint='curve'); [d.ellipse([a-w*PX/2,b-w*PX/2,a+w*PX/2,b+w*PX/2],fill=c) for a,b in(q[0],q[-1])]
    for n,w,c,s_ in [(n,.058,CR,'#a3331f') for n in('L','U','N','A','Abar')]:
        pass
    for n in('L','U','N','A','Abar'): stroke(n,.050,'#0b1524',.010,-.012)
    for n in('L','U','N','A','Abar'): stroke(n,.050,'#d9a33a')
    for n in('L','U','N','A','Abar'): stroke(n,.041,CR)
    stroke('diner',.036,'#0b1524',.006,-.007); stroke('diner',.036,'#d9a33a'); stroke('diner',.029,'#1f7f86')
    for n in list(pth):
        if n[0]=='s' and n[1].isdigit(): stroke(n,.013,CR)
    mo=[U(*p) for p in pth['moon_a']['p']]+[U(*p) for p in pth['moon_b']['p']]; d.polygon(mo,fill='#e9bf55'); d.line(mo+[mo[0]],fill='#e9bf55',width=int(.016*PX),joint='curve')
    ex,ez=LX-.098,LZ+.020; d.arc([*U(ex-.016,ez+.012),*U(ex+.016,ez-.012)],20,160,fill='#6a3d14',width=int(.0035*PX)); d.arc([*U(ex-.004,ez-.045),*U(ex+.040,ez-.085)],20,120,fill='#6a3d14',width=int(.0035*PX)); disc(LX-.112,LZ-.030,.012,'#e08a4a')
    d.polygon([U(*p) for p in pth['star']['p']],fill=CR); cu=[U(*p) for p in pth['cup']['p']]; d.polygon([(a+.006*PX,b+.008*PX) for a,b in cu],fill='#0b1524'); d.polygon(cu,fill=CR); d.line(cu+[cu[0]],fill=CR,width=int(.012*PX),joint='curve'); stroke('handle',.016,CR); stroke('saucer',.020,CR); cx=.300; d.rectangle([*U(cx-.074,.408+.074),*U(cx+.074,.408+.060)],fill='#a3331f')
    f=font(f2('Lobster'),int(.030*PX)); d.text(U(.300,.386) if 0 else U(.30,.345),'hot coffee & pie',font=f,fill=CR,anchor='mm'); f=font(BOLD,int(.024*PX)); d.text(U(LX,LZ-.200),'SINCE 1956',font=f,fill=CR,anchor='mm')
    D(t,'cab_front',im,(ax0+wm/2,FY,az1-hm/2),wm,hm,depth=.004,cosmin=.8,rough=.36,height=5e-5,wear=.15,name='sign_painting'); t.R+=Pt('cab_front')*(t.noise(300,2,37,sq=(1,1,.05))-.5)*.10
    a=img(44,22,ppm=24); a.text(22,6.5,'Bright Bros.',8.2,CR,HAND); a.text(22,15.5,'Port Alder',7.4,CR,HAND); D(t,'cab_front',a,(.476,FY,.490),.050,depth=.004,rough=.36,wear=.14)
    n=t.noise(20,5,50); pf=Pt('cab_front'); sd=M('side_paint'); t.chips(pf,.34,primer=(.42,.40,.36),metal_c=(.40,.38,.35),rust=.9,flat=.02,bias=.02); t.chips(sd,.52,primer=(.42,.40,.36),metal_c=(.40,.38,.35),rust=.9,flat=.05,bias=.03)
    cz=np.abs(t.warp(20,.012,2,53).noise(46,3,54)-.5); t.lay((pf|sd)*(1-ss(.002,.0065,cz))*ss(.52,.66,t.noise(5,3,55))*.55,(.05,.045,.04),.6,add_h=-3e-5,name='paint_crazing'); fd=ss(.35,.7,t.noise(3,4,56)+.25*(Z-.6)); t.lay((pf|sd)*fd*.22,t.C*.6+.22,.55,name='sun_fade')
    bleed(t,'lip_rivet','(cab_front|cab_lip)',.10,.006,.75); z0=pf*ss(.70,.80,t.noise(12,5,58)+.30*(1-ss(.0,.05,np.minimum(Z-Z0,.2)))); t.rust(z0*.8,.09); rusty(t,M('trim_steel'),.60,.75); wear_metal(t,M('trim_steel','rivet'),.4,.35,.83)
    # rust and soot below every place where a tube goes through the sheet
    for p_ in J['paths']:
        for x,z in(p_['p'][0],p_['p'][-1]): d_=np.hypot(X-x,Z-z); t.lay(pf*(1-ss(.012,.034,d_*(.7+.6*n)))*.55,(.030,.024,.020),.8,name='electrode_soot'); drip(t,'cab_front',0,x,.007,z-.010,.07,RU,.42,int(abs(x*999+z*77))%97,330,.7,'rust_runs',FR)
    t.runs(sd*1.,(.17,.07,.03),.35,40,.05,name='side_runs'); spots(t,pf,38,.94,(.66,.64,.58),.7,.7,8e-5,63,'bird_lime',.20)
    # spill light of the tubes, fades with distance
    y_=Y-(FY-TD); 
    for p_ in J['paths']:
        c=np.array(GLOW[p_['mat']],f32)
        if c.max()<=0: continue
        P_=np.array(p_['p']); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P_,axis=0).T))]; s=np.linspace(0,L[-1],max(12,int(L[-1]/.010))); Q=np.stack([np.interp(s,L,P_[:,k]) for k in(0,1)],1); i=np.flatnonzero((X>Q[:,0].min()-.13)&(X<Q[:,0].max()+.13)&(Z>Q[:,1].min()-.13)&(Z<Q[:,1].max()+.13)&(t.N[:,1]<.3)); d_,_=cKDTree(Q).query(np.stack([X[i],Z[i]],1)); k=1/(1+(d_/.026)**2)**1.5; t.Em[i]+=(t.C[i]*.85+.015)*c*(k*.40)[:,None]
    t.Em=np.clip(t.Em,0,1); finish(t,None,.55,.30,0.,gcol=(.036,.028,.020),dcol=(.34,.30,.24))
else:
    screws(t,'(jbox_scr)',.0026,.0006,'cross'); BYp=.045; TX,TZ=.080,.640; JX,JZ=.330,.760
    D(t,'trafo_label',plate_art(92,66,'VOLTAIC GAS TUBE TRANSFORMER',(('PRI','120 V~ 60 Hz 450 VA'),('SEC','15000 V  30 mA'),('SERIAL','GT-56-20931'),('TYPE','outdoor, end of line')),bg='#c5c6c2',ppm=20),(TX,BYp+.0916,TZ+.014),.092,.066,n=BK,rough=.42,metal=.5,wear=.09,name='labels')
    a=img(80,30,'#f0c419',20); a.warn(14,15,11,kind='bolt'); a.text(29,9.5,'15,000 VOLTS',8,'#111',anchor='lm'); a.text(29,20.5,'KEEP BACK. UNPLUG FIRST.',4.6,'#111',anchor='lm'); D(t,'trafo_warn',a,(TX,BYp+.0913,TZ-.046),.080,.030,n=BK,rough=.4,wear=.12,name='labels')
    a=img(110,40,'#0000',18); a.rect(1.5,1.5,107,37,None,'#17171a',.7,r=2); a.text(55,11,'BRIGHT BROS. SIGNS',9,'#17171a'); a.text(55,22,'Port Alder   est. 1948',5.6,'#17171a',MED); a.text(55,31,'JOB 1187   LUNA DINER',5.6,'#17171a',MONO); D(t,'maker_plate',a,(-.130,BYp+.001,.350),.110,.040,n=BK,rough=.5,metal=.3,height=-1.2e-4,wear=.08,name='engraving')
    a=img(24,42,ppm=24); a.text(12,6,'ON',6.4,CR); a.text(12,36,'OFF',6.4,CR); D(t,'switch_plate',a,(JX,BYp+.0536,JZ),.024,.042,n=BK,rough=.5,wear=.10); a=img(120,40,ppm=14); a.text(60,14,'THIS SIDE',14,'#1a1a1a',f2('Bungee') if 0 else 'SairaStencilOne'); a.text(60,30,'IN THE DARK',14,'#1a1a1a','SairaStencilOne'); D(t,'back_sheet',a,(-.36,BYp,1.06),.24,n=BK,rough=.6,wear=.22,name='stencil')
    a=img(110,60,'#efe6cf',14); a.rect(1,1,108,58,None,'#8d1a12',.8); a.text(55,11,'SERVICE',9,'#8d1a12'); [a.text(6,24+i*11,q,11,'#1b2f7a',HAND,'lm') for i,q in enumerate(('9/61 new border tubes','4/68 E flickers again','11/74 E is dead. Leave it.'))]; D(t,'back_sheet',a,(-.115,BYp,.800),.120,n=BK,rough=.8,height=1e-4,wear=.17,rot=2,name='paper_label')
    n=t.noise(20,5,50); ir=M('iron_paint'); t.chips(ir,.52,primer=(.30,.12,.07),metal_c=(.32,.31,.30),rust=1.,flat=.05,bias=.05); t.rust(ir*ss(.56,.72,t.noise(9,5,51)+.35*(1-ss(.0,.10,Z)))*.85,.10); t.chips(M('trafo_paint'),.42,primer=(.34,.32,.28),metal_c=(.40,.38,.35),rust=.8,flat=-.02)
    rusty(t,g_,.64,.75); t.lay(g_*ss(.62,.76,t.noise(14,5,52))*.45,(.72,.73,.72),.8,.2,name='white_rust'); bs=Pt('back_sheet'); bleed(t,'(back_bolt|cab_bolt|trafo_bolt)','back_sheet',.11,.006,.75); [drip(t,'back_sheet',0,x_,.05,z_,.18,RU,.45,40+k,150,.7,'rust_runs',BK) for k,(x_,z_) in enumerate(((-.400,.335),(.400,.335),(-.400,.845),(.400,.845),(.08,.55)))]; t.runs(bs*1.,(.24,.22,.19),.40,30,.04,name='water_runs')
    wear_metal(t,M('zinc','galv','steel','label_alu','back_galv'),.4,.30,.84); rusty(t,M('zinc','steel'),.52,.85); wear_plastic(t,M('cable_gto','ceramic','boot_rubber','cord_black'),.35,.3); t.lay(M('ceramic')*ss(.42,.7,n+.4*t.crev)*.6,(.09,.07,.05),.5,name='tracking_soot')
    fl=Pt('(foot_|post_|brace_)'); t.lay(fl*(1-ss(.0,.14,Z+(n-.5)*.12))*.55,(.24,.19,.13),.9,add_h=6e-5,name='ground_splash'); prints(t,'(jbox_cover|trafo_box)',[((JX+rg.uniform(-.04,.04),BYp+.0524,JZ+rg.uniform(-.04,.04)),BK) for _ in range(5)],3,.8,.01)
    finish(t,None,.66,.42,.06,gcol=(.036,.028,.020),dcol=(.34,.30,.24))
