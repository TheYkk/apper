import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vehlib import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=37); t.rescale(.68); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; S=np.sign(X)
BR='DUNEHOUND'; TEAL=hexc('#0e6f78'); OR=hexc('#e2560f'); WHT=(.70,.68,.62); DRK=(.018,.020,.024)
bases(t)
bp=M('body_paint'); t.paint(bp,WHT,.30,var=.05); fr=M('frame_paint'); t.paint(fr,hexc('#b8340c'),.34,peel=5e-5,var=.06); t.paint(M('arm_paint'),(.030,.031,.034),.38,peel=5e-5)
t.paint(M('spring_paint'),hexc('#d9a406'),.34); t.paint(M('dash_paint'),(.030,.032,.036),.55,peel=1.2e-4); t.paint(M('rim_paint'),(.026,.027,.029),.36); t.paint(M('jerry_paint'),hexc('#4a5230'),.48,peel=5e-5)
t.base(M('mesh_dark'),(.10,.10,.10),.5,.9); t.base(M('foam_pad'),(.022,.022,.024),.90,0,grain=4e-4,grain_f=420); t.base(M('rope_syn'),hexc('#c4590a'),.85,var=.2); r_=M('rope_syn'); t.H+=r_*np.sin((np.arctan2(Z-.58,Y+1.59)*.045+X)*2600)*2.5e-4
vinyl(t,M('vinyl'),(.026,.026,.028)); vinyl(t,M('vinyl_accent'),hexc('#0c4d54')); t.base(M('suede'),(.022,.022,.024),.92,grain=1.6e-4,grain_f=900)
w=M('webbing_red'); t.base(w,hexc('#a3180c'),.86,var=.12); t.H+=w*np.sin(X*2600)*np.sin((Y+Z)*2600)*1.6e-4
b=M('braid'); t.base(b,(.52,.52,.53),.34,1); t.H+=b*np.sin((X+Y+Z)*2400)*np.sin((X-Y+Z)*2400)*2e-4; t.base(M('filter_red'),(.34,.022,.016),.88,grain=1.5e-4)
t.base(M('whip_orange'),hexc('#e2560f'),.4); t.base(M('flag'),hexc('#e2560f'),.8); t.H+=M('flag')*np.sin(Y*3000)*np.sin(Z*3000)*8e-5; t.base(M('screen'),(.008,.012,.016),.08); t.base(M('led_glass'),(.30,.31,.33),.08)
low=1-ss(.15,.75,Z)
if setn=='body':
    # livery painted in object space: teal wedge + orange pin over the whole side, teal hood stripes
    side=Pt('side_panel|side_nose|fender'); n=t.N; k=Z-.50-.26*(Y+.15); tm=ss(-.0012,.0012,-k)*(Pt('side_')); t.lay(tm,TEAL,.28,name='livery_teal'); o=(1-ss(.0105,.0122,np.abs(k-.021)))*Pt('side_'); t.lay(o,OR,.28,name='livery_orange')
    hd=Pt('hood_panel|roof_panel|roof_ribs|hood_scoop'); s1=(1-ss(.0585,.060,np.abs(np.abs(X)-.092)))*hd; t.lay(s1,TEAL,.28,name='livery_teal'); s2=(1-ss(.0042,.0052,np.abs(np.abs(X)-.165)))*hd; t.lay(s2,OR,.28,name='livery_orange')
    fd=Pt('fender_[fr][lr]'); ax=np.abs(X); t.lay(fd*(1-ss(.0135,.0148,np.abs(ax-np.where(Y<0,.89,.925)))),OR,.28,name='livery_orange')
    for s in(-1,1):
        P=Pt('side_panel_'+('r' if s>0 else 'l'))
        rr=np.hypot(Y-.17,Z-.525); t.lay(P*(1-ss(.128,.1295,rr)),(.76,.74,.68),.3,name='roundel'); t.lay(P*(1-ss(.0028,.0040,np.abs(rr-.120))),DRK,.3); a=Art(200,150); a.text(100,78,'27',135); t.decal(Image.composite(Image.new('RGBA',a.im.size,'#15161a'),a.im,a.im.split()[3]),(s*.67,.17,.525),(s,0,0),(0,0,1),.250,m=P,depth=.10,rough=.32,height=8e-5,wear=.20)
        a=Art(260,46); a.text(6,24,BR,42,'#f2eee2',anchor='lm'); t.decal(a.im,(s*.62,-.225,.418),(s,0,0),(0,0,1),.30,m=P,depth=.10,rough=.3,height=8e-5,wear=.28)
        Q=Pt('side_nose_'+('r' if s>0 else 'l')); nn=(s*.92,-.38,0)
        for (y,z,tx,fg,bg,w_) in((-1.10,.545,'VOLTRA','#111','#f2c21a',.13),(-1.11,.485,'KESTREL OIL','#fff','#a81410',.13),(-.90,.500,'GRIPLOCK','#f2eee2','#111214',.15),(-.90,.445,'TORQ+ TOOLS','#111','#f2eee2',.13),(-.92,.70,'M. ARDAL','#15161a',None,.13)):
            a=Art(100,26,bg=bg or (0,0,0,0)); a.text(50,13.5,tx,min(19,150/len(tx)),fg); t.decal(a.im,(s*(.40 if y>-1 else .355),y,z),nn,(0,0,1),w_,m=Q,depth=.12,rough=.3,height=9e-5,wear=.24)
    a=Art(180,160); a.text(90,84,'27',150,'#15161a'); a2=a.im; t.lay(Pt('roof_panel')*(1-ss(.158,.160,np.hypot(X,Y-.06))),(.74,.72,.66),.3); t.decal(a2,(0,.06,1.62),(0,0,1),(0,-1,0),.26,m=Pt('roof_panel'),rough=.32,wear=.24,depth=.03)
    a=Art(300,60); a.text(150,30,BR,54,'#f2eee2'); a=Art(220,120); a.rect(0,0,220,120,outline='#15161a',lw=2,r=6); a.text(110,46,'27',84,'#15161a'); a.text(110,102,'DESERT CLASS 2',17,'#15161a'); t.decal(a.im,(0,1.565,.820),(0,1,.2),(0,0,1),.215,m=Pt('number_plate'),rough=.35,height=1e-4,wear=.26,depth=.05)
    a=Art(120,24); a.text(60,12,'LUMEQ 40',18,'#c9c6bc'); t.decal(a.im,(-.27,-.395,1.594),(0,0,1),(0,1,0),.12,m=Pt('ledbar_body'),rough=.4,depth=.02)
    a=Art(90,40); a.text(45,14,'WINCH 4500 LB',12,'#e9e6da'); a.text(45,29,'KEEP HANDS CLEAR',8,'#e2560f'); t.decal(a.im,(.112,-1.59,.638),(0,0,1),(0,1,0),.05,m=Pt('winch_ends'),rough=.4,depth=.02)
    L=Pt('ledbar_lens'); cx=((X+.375)/.0484); cz=(Z-1.560)/.0125; q=(cx-np.floor(cx)-.5); r=np.hypot(q*.0484,np.abs(Z-1.560)); t.lay(L*(1-ss(.006,.021,r)),(.80,.82,.85),.05); t.lay(L*ss(.019,.023,r),(.05,.05,.055),.2); t.lay(L*(1-ss(.0035,.0045,r)),(.85,.70,.12),.2)
    welds(t,Pt('frame_welds'),700,2.5e-4)
elif setn=='wheels':
    for s in(-1,1):
        for nm,c,r in((('tyre_f'+('r' if s>0 else 'l')),(s*.90,-1.25,.36),.272),(('tyre_r'+('r' if s>0 else 'l')),(s*.95,1.20,.42),.305)): tyre_text(t,Pt(nm),c,r,[('GRIPLOCK MUD',90),('M/T 27x9.5 R15' if 'tyre_f' in nm else 'M/T 33x13 R16',270)],s,.032,h=1.5e-3); 
    tint_heat(t,Pt('discs')*1.,(0,0,0)); r=np.hypot(Y-np.where(Y<0,-1.25,1.2),Z-np.where(Y<0,.36,.42)); g=np.interp(r*2600,np.arange(2000),np.random.default_rng(4).random(2000)).astype(f32); t.lay(Pt('discs')*(.4+.6*g)*.8,(.48,.48,.49),.22+.12*g,1,name='disc_swept')
    a=Art(100,30); a.text(50,15,'TORQ+',24,'#e9e6da'); [t.decal(a.im,(s*(x+.034),y,z),(s,0,0),(0,0,1),.055,m=Pt('calipers'),rough=.3,depth=.03,wear=.3) for s in(-1,1) for x,y,z in((.725,-1.135,.375),(.655,1.082,.44))]
elif setn=='engine':
    tint_heat(t,M('exhaust'),(0,1.45,.40),1.7)
    a=Art(200,60); a.text(100,30,BR,46); [t.decal(a.im,(s*.327,1.45,.555),(s,0,.1),(0,0,1),.17,m=Pt('valve_covers'),emboss=8e-4,color=False,depth=.03) for s in(-1,1)]
    a=Art(140,60,bg='#f0ede2'); a.rect(0,0,140,60,outline='#111',lw=1); a.warn(24,32,20,kind='hot'); a.text(86,18,'RACE FUEL 100',15,'#111'); a.text(86,38,'62 L  VENT BEFORE OPENING',7.6,'#a01810'); t.decal(a.im,(.02,.91,.76),(0,1,0),(0,0,1),.17,m=Pt('fuel_cell'),rough=.35,height=1e-4,wear=.24,depth=.03)
    a=Art(160,70); a.text(80,26,'WATER',40,'#e9e6da','SairaStencilOne'); a.text(80,56,'20 L',22,'#e9e6da','SairaStencilOne'); [t.decal(a.im,(-.17,1.02+d*.075,.985),(0,d,0),(0,0,1),.17,m=Pt('jerry$'),rough=.6,wear=.34,depth=.03) for d in(-1,1)]
    a=Art(120,50); a.text(60,25,'TORQ+',36,'#f2eee2'); t.decal(a.im,(.18,1.10,.885),(0,1,0),(0,0,1),.10,m=Pt('toolbox'),rough=.3,wear=.34,depth=.03)
    a=Art(100,30); a.text(50,15,'DH-1915 F4',17); t.decal(a.im,(0,1.62,.455),(0,1,0),(0,0,1),.09,m=Pt('engine_case'),emboss=6e-4,color=False,depth=.02)
else:
    c,s_=math.cos(math.radians(24)),math.sin(math.radians(24)); n=(0,c,s_); 
    for nm,A,x,w_ in(('gauge_face_a',dial(180,20,'km/h',160,bg='#0f1012',fg='#e9e6da'),-.355,.079),('gauge_face_b',dial(8,1,'rpm x1000',6,bg='#0f1012',fg='#e9e6da'),-.255,.079)):
        m=Pt(nm); p=np.median(t.P[m&(t.N@np.array(n,f32)>.95)],0); p[0]=x; t.decal(A.im,tuple(p),n,(0,0,1),w_,m=m,rough=.10,depth=.01)
    for i,(x,A) in enumerate(((-.12,dial(100,25,'OIL PSI')),(-.05,dial(150,50,'OIL C',125)),(.02,dial(16,4,'VOLT')),(.09,dial(4,1,'FUEL',None)))): m=Pt('gauge_face_c')&(np.abs(X-x)<.03); p=np.median(t.P[m&(t.N@np.array(n,f32)>.95)],0); p[0]=x; t.decal(A.im,tuple(p),n,(0,0,1),.05,m=m,rough=.10,depth=.01)
    up=(0,-s_,c); sp=Pt('switch_plate'); p=np.median(t.P[sp&(t.N@np.array(n,f32)>.95)],0); a=Art(300,60,8); [a.text(275-36*i,52,q,8,'#111') for i,q in enumerate(('LIGHT','BAR','FAN','PUMP','HORN','WINCH'))]; a.text(150,6,'ARDAL RACING ELECTRICS',6,'#111'); a.text(45,8,'IGNITION',7,'#a01810'); t.decal(a.im.transpose(Image.FLIP_LEFT_RIGHT).transpose(Image.FLIP_LEFT_RIGHT),tuple(p),n,up,.30,m=sp,rough=.4,metal=.3,depth=.01)
    g=Pt('nav_glass'); p=np.median(t.P[g&(t.N@np.array(n,f32)>.95)],0); a=Art(165,96,8,bg='#0b1a1c'); rr=np.random.default_rng(3)
    for k in range(9): pts=[(x_,10+k*11+7*math.sin(x_*.045+k*.8)+4*math.sin(x_*.11+k)) for x_ in range(0,170,5)]; a.line(pts,'#1f5a55',.7)
    a.line([(10,84),(34,70),(52,72),(74,50),(98,54),(120,30),(150,22)],'#e2760f',2.2); a.circ(74,50,4,'#f2eee2'); a.rect(0,0,165,11,'#123236'); a.text(5,6,'WP 14  DRY LAKE',7,'#cfe6e0',anchor='lm'); a.text(160,6,'12.4 km',7,'#cfe6e0',anchor='rm'); a.rect(4,82,42,11,'#e2760f'); a.text(25,87.5,'HDG 312',7,'#111'); q=t.Em.copy(); C0=t.C.copy(); t.decal(a.im,tuple(p),n,up,.165,m=g,rough=.09,depth=.01); t.Em[g]=t.C[g]*.7
    for x in(-.27,.27):
        a=Art(150,50); a.text(75,25,BR,38); [t.decal(a.im,(x,.02+.56,1.13),(0,-1,.25),(0,0,1),.16,m=Pt('seat_bol')&(np.abs(X-x)<.14),emboss=9e-4,color=False,depth=.25)]
        for sg in(-1,1): a=Art(100,20); a.text(50,10,'ARDAL HARNESS',12,'#f2eee2'); t.decal(a.im.rotate(90,expand=True),(x+sg*.073,.33,.78),(0,-1,.3),(0,0,1),.022,m=Pt('harness$'),rough=.7,depth=.09,wear=.2)
    v=Pt('seat_pad'); st=np.zeros(t.n,f32)
    for i in range(12): z0=.52+.052*i; st=np.maximum(st,(1-ss(0,.004,np.abs(Z-z0)))*(Y>.30))
    for i in range(6): st=np.maximum(st,(1-ss(0,.004,np.abs(Y-(-.03+.052*i))))*(Z<.50))
    t.H-=st*v*2.4e-3; t.lay(st*v*.6,(.008,.008,.008),.7,name='seat_seams'); a=warning('WARNING',('Off-road use only.','Helmet and harness required.','Max two occupants.'),80,40,band='#e8b008',kind='!'); t.decal(a.im,(.33,-.60,.845),n,up,.11,m=Pt('dash$'),rough=.34,height=1e-4,wear=.22,depth=.03)
    a=Art(80,70,bg='#f0ede2'); a.text(40,12,'FIRE EXTINGUISHER',8,'#a01810'); a.warn(40,40,16,kind='hot'); a.text(40,62,'PULL  AIM  SQUEEZE',7,'#111'); t.decal(a.im,(.262,-.19,.434),(0,.3,1),(1,0,0),.055,m=Pt('ext_bottle'),rough=.3,depth=.05,wear=.2)
print('base+decals %.1f'%(time.time()-t0),flush=True)
t.chips(bp,.50,primer=(.22,.22,.22),rust=.45,flat=.10,bias=low*.05); t.chips(fr,.56,primer=(.055,.055,.055),rust=.65,flat=.16,bias=low*.09); t.chips(M('arm_paint','spring_paint','rim_paint','black_paint','jerry_paint','red_paint'),.55,primer=(.17,.16,.15),rust=.6,flat=.16,bias=low*.07)
sc=t.scratches(280,1,7,.80); t.lay(sc*bp*.55,(.30,.29,.27),.55,add_h=-3e-5,name='scratches'); t.lay(t.scratches(300,2,5,.82)*(fr|M('arm_paint','black_paint','jerry_paint'))*.55,t.C*1.3+.08,.5,add_h=-2e-5,name='scratches')
metal_wear(t,.35,low); rubber_wear(t,Pt('knobs|tyre')*ss(.2,.9,1-np.abs(t.N[:,0])),low)
t.lay(M('aluminium','alu_brushed')*Pt('floor|skid')*t.scratches(140,9,6,.72,aniso=.02)*.7,(.80,.80,.79),.3,1,add_h=-1e-4,name='scratches')
print('wear %.1f'%(time.time()-t0),flush=True)
t.smudges(1,.10); t.grime(1-.7*M('gauge_face','mirror','lens_clear','screen','led_glass'),.8)
if setn=='engine': t.oil([((s*.31,1.45,.44),.08,.10) for s in(-1,1)]+[((0,1.62,.44),.08,.08),((0,1.15,.36),.08,.05),((.115,1.585,.64),.04,.08),((s*.19,1.155,.45),.07,.08) if False else ((.19,1.155,.45),.07,.08)],1,.75)
keep=1-.9*M('gauge_face','mirror','screen')-.55*M('lens_clear','led_glass')
if setn=='body':
    wheelspray=np.clip(np.maximum(1-np.hypot(Y+1.25,Z-.36)/.85,1-np.hypot(Y-1.2,Z-.42)/.95),0,1)
    mud(t,keep*(1-.35*Pt('roof|ledbar|whip')),.95,.85,(.26,.175,.10),6e-4); under=Pt('fender')*ss(0,.4,t.dn); t.lay(under*ss(.25,.5,t.noise(26,4,73)),(.17,.112,.064),.95,add_h=1.2e-3,name='mud')
    fl=(1-ss(.10,.24,t.cells(60,130)[0]))*ss(.40,.62,wheelspray+(t.noise(9,4,131)-.5)*.9)*keep; t.lay(fl*.9,(.23,.152,.088),.93,add_h=5e-4,name='mud_splatter')
elif setn=='wheels': mud(t,1.,.62,.72,(.25,.168,.096),9e-4); t.lay(Pt('knobs|tyre')*ss(.3,.7,t.crev+.4*t.noise(40,3,74))*.75,(.27,.185,.108),.95,add_h=5e-4,name='mud')
elif setn=='engine': mud(t,1.,.62,.62,(.25,.168,.096),6e-4)
else: mud(t,Pt('floor|pedal|firewall|seat_shell|seat_mounts|shift_boot')*1.,.50,.8,(.26,.175,.10),7e-4)
t.dust(keep,.62,(.44,.32,.20),low=.55)
finish(t,out,'OffroadBuggy_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
