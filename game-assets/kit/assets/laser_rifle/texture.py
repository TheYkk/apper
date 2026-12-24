import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=41); K=2.3; t.rescale(K); M=t.mat; Pt=t.part; X,Y,Z=t.P.T*1000        # millimetres here
bases(t,dict(paint_sand=('#a5875a',.50),paint_dark=('#23272a',.50),accent=('#cf4d0c',.42)))
t.base(M('polymer'),hexc('#25282b'),.62,0,var=.08,grain=1.1e-4,grain_f=750); pm=lambda x,y,z:(x/1000,y/1000,z/1000); HOT=hexc('#ff6a18'); W='#e6e0cf'; INK='#1b1a17'
# plasma: hot core, filaments and pulses along the tube
pl=M('plasma','plasma_soft'); n=t.noise(60,4,4,sq=(.25,1,1)); fil=ss(.52,.66,n); pulse=.55+.45*np.sin(X/132*6.283*4+n*4)
t.lay(pl,HOT*.5,.15); t.Em+=(HOT*(.45+.55*pulse)[:,None]+np.array([.6,.45,.2],f32)*fil[:,None]*.7)*pl[:,None]*np.where(M('plasma'),1.,.75)[:,None]
S=lambda s:(0,s,0)                                                       # s=-1 operator side
def dec(im,x,z,s,y,w,m,**k): t.decal(im,pm(x,s*y,z),S(s),UP,w/1000,m=m,depth=k.pop('depth',.004),**k)
if setn=='receiver':
    for s in(-1,1):
        r=Pt('receiver_[rl]'); fx=lambda x,s=s:(180+x if s<0 else 180-x)            # drawing runs along the visible side
        a=Art(380,90,22); q=lambda x,z:(fx(x),262-z); L=lambda p,lw=.55:a.line([q(*v) for v in p],'#fff',lw)
        L([(-160,217),(-60,217),(-50,226),(0,226)]); L([(0,257),(0,226),(12,214),(12,188)]); L([(164,188),(164,250)]); L([(-122,257),(-122,236),(-112,228)]); L([(-40,188),(-40,200),(-30,206),(4,206)])
        for i in range(4): x_,z_=q(-34+i*7,196); a.rect(x_-2,z_-1,4,2,'#fff',r=.9)
        t_=r*(t.N[:,1]*s>.6); engrave(t,a.im,pm(0,s*27,217),S(s),UP,.360*380/360,.090,m=t_,cut=4.5e-4,depth=.005)
        # the drawing is centred on x = 10 on both sides
        a=Art(200,60,30); a.text(100,16,'HLR-9',21,INK,STEN); a.text(100,34,BRAND+' ARMS',8.5,INK); a.text(100,44,'DIRECTED ENERGY  150 kW',5.2,INK,MED); dec(a.im,-96,243,s,27,100 if s<0 else 78,r,rough=.55,wear=.30)
        a=Art(60,16,40); a.text(30,5,'SN 166-04471',6,INK,MONO); barcode(a,8,9.5,44,5,s+3,INK); dec(a.im,84,244,s,27,46,r,rough=.55,wear=.22)
        dec(warnlabel(60,24,'LASER CLASS 4',['Avoid eye or skin','exposure to the beam','Eject cell to service'],'!',bar='#d9b01a',ppm=40),119 if s<0 else 119,194.2,s,20,34,r,rough=.34,height=6e-5,wear=.22)
        a=Art(26,20,40); a.text(5,5,'S',6,W); a.text(13,3,'1',6,'#ff5a30'); a.text(22,5,'A',6,'#ff5a30'); dec(a.im,-104,191.5,s,20,20,Pt('lower$'),rough=.5)
        a=Art(60,40,30); a.text(30,8,'CELL 24 MJ',9,W); a.warn(12,28,8,kind='bolt'); a.text(36,24,'600 V',8,W); dec(a.im,33,165,s,23,40,Pt('lower_plate|magwell'),rough=.5,wear=.2)
        a=Art(130,40,22); q=INK if s<0 else W; a.text(65,10,'S H 3 2  SMART SIGHT',9,q); a.rect(12,18,106,.8,q); a.text(65,26,'OPTIC 4x / IR',7,q,MED); dec(a.im,-46 if s<0 else 30,307 if s<0 else 300,s,22 if s<0 else 16,44 if s<0 else 34,Pt('optic$|optic_arm'),rough=.5,wear=.2)
        a=Art(150,60,24); a.line([(4,40),(40,40),(48,32),(146,32)],'#fff',.6); a.line([(100,2),(100,32)],'#fff',.6); [a.rect(108+i*6,40,3,10,'#fff',r=1.2) for i in range(5)]; engrave(t,a.im,pm(-4,s*20,310),S(s),UP,.150,.060,m=Pt('optic$'),cut=4e-4,depth=.004)
        pass
        a=Art(38,14,40,'#cf4d0c'); a.text(19,7,'PUSH',9,W); dec(a.im,-9,148,s,17,8,Pt('cell_release'),rough=.4)
        a=Art(64,16,40); a.text(32,8,'EC-24  RECHARGE < 400 CYCLES',5,W); dec(a.im,38,45,s,17,50,Pt('cell_foot'),rough=.6,wear=.2)
    a=scr(56,18,60,'#0a0402'); a.text(3,4,'CHG',4,'#ff9a50',BOLD,'lm'); a.text(53,4,'87%',5,'#ffd0a0',MONO,'rm'); [a.rect(3+i*5,8,4,7,('#ff7a28' if i<8 else '#3a1a08')) for i in range(10)]; t.decal(a.im,pm(-94,28.9,206),S(1),UP,.056,.018,m=Pt('status_scr'),depth=.004)
    a=scr(56,21,60,'#0a0402'); a.circ(12,10.5,8,None,'#ff8a3a',.5); a.line([(2,10.5),(22,10.5)],'#ff8a3a',.35); a.line([(12,1),(12,20)],'#ff8a3a',.35); a.circ(15,8,1.2,'#ff3a20'); [a.text(26,4+i*4.4,q_,3.6,'#ffb070',MONO,'lm') for i,q_ in enumerate(('RNG 0418 m','WND 2.1 L','TMP  61 C','LOCK  1/3'))]; t.decal(a.im,pm(-36,23.4,308),S(1),UP,.056,.021,m=Pt('optic_side_scr'),depth=.004)
    # stippled grip and knurled rail numbers
    g=Pt('grip$'); d,_=t.cells(420,5); t.H+=g*(1-ss(.1,.55,d))*4.5e-4*ss(8,16,Z-74); t.H+=Pt('cell_body')*(1-ss(.1,.5,t.cells(520,6)[0]))*1.5e-4
    rt=Pt('receiver_top|rail_base'); a=Art(300,16,20); [a.text(8+i*10,8,f'{i+1}',4.6,W) for i in range(29)]; t.decal(a.im,pm(47,0,269),TOP,(0,1,0),.300,.016,m=Pt('rail_teeth'),rough=.45,depth=.004,wear=.15)
    lg=M('lens_glass'); q_=t.P-np.array(pm(80,0,309)); t.lay(lg,(.02,.008,.05),.04,.0); th=ss(.3,.7,t.noise(9,3,6)); t.lay(lg*.8,(.10,.02,.16),.05); t.Em+=lg[:,None]*np.array([.16,.03,.02],f32)*ss(.02,.0,np.linalg.norm(q_,axis=1))[:,None]
    glow(t,M('lens_red'),hexc('#ff2418'),.9,.1); b=M('btn_red'); t.lay(b,hexc('#a81710'),.4)
    t.lay(Pt('chamber_bus|chamber_coils')*.6,t.C*.6+HOT*.10,.4); t.Em+=t.C*(Pt('chamber_(bus|coils|rods)|receiver_core|win_frame')*np.exp(-np.hypot(np.abs(Y),Z-220)/18)*(np.abs(X-89)<72))[:,None]*HOT*.7
else:
    for s in(-1,1):
        sb=Pt('stock_body')*(t.N[:,1]*s>.6); a=Art(220,170,24); q=lambda x,z:((x+410 if s<0 else -200-x),250-z); L=lambda p,lw=.6:a.line([q(*v) for v in p],'#fff',lw)
        L([(-222,205),(-262,206),(-300,170)]); L([(-398,128),(-376,128)]); L([(-398,206),(-376,206)]); [a.rect(*[c-1 for c in q(-387,150+i*8)],2.4,5,'#fff',r=1) for i in range(5)]; engrave(t,a.im,pm(-300,s*17,165),S(s),UP,.220,.170,m=sb,cut=4.5e-4,depth=.004)
        a=Art(80,30,30); a.text(40,9,'07 / KESTREL',9.5,W); a.text(40,21,'SECURITY DET.',7,W,MED); dec(a.im,-306 if s<0 else -300,220,s,19,64,Pt('stock_spine'),rough=.5,wear=.25)
        sh=Pt('shroud_[rl]')*(t.N[:,1]*s>.6); a=Art(260,46,24); q=lambda x,z:((x-178 if s<0 else 438-x),234-z); [a.line([q(195+i*42,228),q(203+i*42,221.5),q(232+i*42,221.5)],'#fff',.55) for i in range(5)]; engrave(t,a.im,pm(308,s*32.5,211),S(s),UP,.260,.046,m=sh,cut=4e-4,depth=.004)
        a=Art(200,12,30); a.text(100,6,'CAUTION  HOT  -  EMITTER  166-B',7.4,INK); dec(a.im,308,194,s,32.5,150,Pt('shroud_[rl]'),rough=.55,wear=.28)
    a=Art(240,34,20); a.text(60,17,'NO STEP',15,INK,STEN); a.text(185,17,'HLR-9',17,INK,STEN); 
    for x in(214,): t.decal(a.im,pm(302,0,252),TOP,(0,1,0),.200,m=Pt('shroud_top'),rough=.55,wear=.32,depth=.006)
    # heat tint towards the muzzle
    mz=Pt('muzzle$|muzzle_prongs|barrel_core|focus_rings'); d=(X-470)/60+(t.noise(20,3,6)-.5)*.7
    for a_,b_,c in((-.9,-.3,(.42,.28,.12)),(-.4,.1,(.30,.14,.22)),(.0,.45,(.12,.16,.36)),(.4,1.2,(.20,.19,.19))): t.lay(ss(a_-.15,a_,d)*(1-ss(b_-.1,b_+.1,d))*mz*.3,c,.34)
    t.lay(Pt('muzzle$')*ss(494,500,X)*(.4+.6*t.noise(50,3,27))*.9,(.012,.011,.010),.95,0,name='soot')
    t.Em+=t.C*HOT*(Pt('fin_stack|emit_rails|focus_rings|barrel_core|shroud|muzzle')*(.9*np.exp(-np.minimum(np.abs((X-210)%46),46-np.abs((X-210)%46))/7)*np.exp(-np.hypot(Y,Z-212)/26)+ .9*np.exp(-np.linalg.norm(t.P*1000-np.array([486,0,212],f32),axis=1)/16)))[:,None]
    glow(t,M('lens_white'),(.95,.95,.88),.12,.08); ck=M('rubber'); t.H+=Pt('cheek$')*(1-ss(.1,.5,t.cells(480,6)[0]))*2.2e-4
    hz=(((X+Y*0+Z)/9)%2<1); t.lay(Pt('muzzle_ring')*hz,(.012,.013,.015),.5); lc=Pt('hose_b'); t.lay(lc*(((X+Z*.3)%38)<5),(.02,.02,.02),.5)
print('base+decals %.1f'%(time.time()-t0),flush=True)
PT=PAINTS+('polymer_none',); grip=Pt('grip|charge|cell_|foregrip|cheek|shroud_ties|receiver_top|handguard|bipod_collars'); bias=grip*.05+ss(400,440,X)*.05
wear(t,.68,rust=.12,primer=(.40,.37,.31),bias=bias,sc=.42,flat=.05,streak=.0)
po=M('polymer'); t.lay(po*t.edge*(.15+.5*t.noise(60,4,20)),(.11,.115,.12),.42,name='edge_polish'); t.lay(po*t.scratches(380,4,5,.81)*.5,(.13,.135,.14),.6,add_h=-1.6e-5,name='scratches')
gm=M('gunmetal','steel_dark'); t.lay(gm*ss(.50,.85,t.edge*(.5+.8*t.noise(38,4,65)))*.85,(.46,.45,.44),.27,1,name='edge_polish')
handgrease(t,[(pm(-139,0,125),.055),(pm(-40,0,195),.05),(pm(238,0,125),.05),(pm(-306,0,250),.05)],1,.45)
lit=M('plasma','plasma_soft','screen','lens_.*'); dirt(t,lit*.95,.85,.42,dcol=(.40,.32,.21),sm=.09); low=1-ss(5,60,Z+(t.noise(40,4,83)-.5)*50); t.lay(low*(1-lit)*.6*ss(.3,.6,t.noise(70,4,84)),(.36,.27,.17),.93,name='mud')
screen(t,M('screen'),.12)
finish(t,out,'LaserRifle_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
