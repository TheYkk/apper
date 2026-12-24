import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=121 if setn=='body' else 127); t.rescale(1.7); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=30 if hi else 16; sidey=np.abs(t.N[:,1])
B=gen.B/1e3; TOP=gen.TOP/1e3; OZ=gen.OZ/1e3; WH=(.60,.585,.54); DK=(.035,.030,.024); star_=star(ppm)
TAN=(.285,.195,.108); tn=M('coat_tan'); dk=M('coat_dark'); coat(t,tn,TAN,.52,.50,metal_c=(.40,.395,.385),rim=(.05,.04,.03),bias=.02,var=.10); coat(t,dk,(.034,.035,.037),.48,.54,seed=3); park(t,M('black_steel'),(.036,.036,.038),.48,.55); bright(t,M('steel'),(.44,.43,.41),.28); coat(t,M('alu'),(.024,.025,.027),.44,.50,metal_c=(.60,.60,.60),seed=5); coat(t,M('red_alu'),(.42,.020,.012),.30,.55,metal_c=(.62,.60,.58),rim=(.10,.01,.01),seed=7)
bright(t,M('chrome'),(.58,.58,.58),.16); ba=M('barrel'); blued(t,ba,(.045,.046,.050),.34,.40); brass(t,M('brass')); bright(t,M('copper'),(.70,.32,.16),.26)
polymer(t,M('polymer'),(.026,.026,.027)); pt_=M('polymer_tan'); polymer(t,pt_,(.255,.175,.098),.60,var=.12,seed=2); t.base(M('rubber'),(.020,.020,.020),.80,var=.15,grain=6e-5,grain_f=1100); t.base(M('red_rubber'),(.42,.02,.014),.6,grain=4e-5); t.base(M('void'),(.004,.004,.004),.95); t.base(M('smoke_window'),(.045,.032,.018),.14); t.base(M('led_white'),(.85,.82,.62),.3); t.Em+=M('led_white')[:,None]*np.array([1.,.95,.8],f32); lens(t,M('lens'))
if setn=='body':
    up=Pt('upper$'); lo=Pt('lower$'); st=Pt('stock$'); side=sidey>.8
    mark(t,ink_text(['HARROWGATE'],62,10,ppm,8.4,anchor='mm'),(-.034,.0176,.1585),LS,.058,up&side&(X<-.006),DK); mark(t,ink_text(['HR-7  WARDEN'],50,8,ppm,6,anchor='mm'),(.0355,.0162,.154),LS,.048,up&(X>-.004)&(X<.076),DK); mark(t,star_,(.110,.0176,.158),LS,.015,up&side,DK); mark(t,star_,(-.0835,-.0176,.150),RS,.0085,up&side,DK)
    mark(t,ink_text(['HR-7 WARDEN','CAL. 6.2 x 41'],34,11,ppm,4.4),(-.036,-.0176,.1585),RS,.030,up&side&(X<-.012),DK); mark(t,ink_text(['PROOF 2251'],24,5,ppm,3.4),(.114,-.0176,.150),RS,.020,up&side,DK)
    mark(t,ink_text(['HARROWGATE ARMS WORKS','NORTHREACH   LOT 07'],46,8,ppm,3.0),(-.055,-.0154,.1345),RS,.036,lo&side,DK) if 0 else None
    for s_,o in((-1,RS),(1,LS)):
        for tx,x_,z_,c_ in(('SAFE',-.0265,.1095,WH),('SEMI',-.0560,.1125,WH),('AUTO',-.0420,.1310 if s_>0 else .1295,(.60,.03,.02))): mark(t,ink_text([tx],12,5,ppm,4,anchor='mm'),(x_,s_*.0154,z_),o,.0085,lo&side,c_,1e-4,.10)
    mark(t,ink_text(['HR7-031188'],30,6,ppm,4.6,'ShareTechMono',anchor='mm'),(-.0205,.0154,.1310),LS,.032,lo&side&(X>-.04)&(X<-.001),DK,1.8e-4,.2); mark(t,ink_text(['CAL 6.2 x 41 MM','FULL TRAVEL ONLY'],34,8,ppm,3.1),(.090,.0154,.1255),LS,.030,lo&side,DK)
    # cheek of the magwell : pressed star between ribs is geometry; add unit stencil and tape on the stock
    a=Art(60,22,ppm); a.text(30,11,'WARDEN 04',12,W,'SairaStencilOne'); s=samp(t,a.im,(-.199,-.017,.1385),*RS,.044,m=st&side,depth=.004,cosmin=.8); t.lay(s*ss(.30,.46,sn(60,4,5)+.06)*.85,(.42,.33,.20),.6,0,name='stencil')
    a=Art(64,20,ppm); a.rect(0,0,64,20,'#8d8466'); r_=np.random.default_rng(7); a.text(32,10,'KESTREL 2-6',9,'#1b1a17','PermanentMarker'); t.decal(a.im,(-.199,.017,.1385),*LS,.044,m=st&side,rough=.78,metal=0,wear=.12,height=1.2e-4,depth=.004)
    a=Art(60,16,ppm)
    for k in range(12): g_,i=divmod(k,5); x=4+g_*17+i*2.9; (a.line([(x+r_.normal(0,.2),2.5),(x+r_.normal(0,.3),13.5)],W,.7) if i<4 else a.line([(x-13,12),(x-.6,4)],W,.7))
    s=samp(t,a.im,(-.2985,-.017,.0850),*RS,.030,m=st&side,depth=.004,cosmin=.8); t.lay(s*.85,(.30,.29,.27),.6,add_h=-1.5e-4,name='tally_cuts')
    # grip : stippled panels with a clean border ; magazine : numbers, mould texture, marker line, code patch
    gr=Pt('grip$'); u=(X+.069-(Z-.060)*.355); pn=gr*ss(.0155,.0150,np.abs(u))*ss(.026,.0265,Z)*ss(.0925,.092,Z)*(sidey>.35); stipple(t,pn,300,3.6e-4); ln=gr*(sidey>.35)*np.maximum(ss(.0004,.0002,np.abs(np.abs(u)-.0162))*(np.abs(Z-.0592)<.0338),ss(.0004,.0002,np.abs(np.abs(Z-.0592)-.0338))*(np.abs(u)<.0162)); t.H-=ln*2.4e-4; t.lay(ln*.7,(.008,.008,.008),.7,name='grooves'); bk2=gr*(t.N[:,0]<-.5); t.H-=bk2*ss(.3,.1,np.abs((Z/.0042)%1-.5))*2.2e-4
    mg=Pt('mag_[ab]$'); mcx=np.array([gen.mc(z*1e3)/1e3 for z in np.linspace(-.06,.1,200)]); mx=np.interp(Z,np.linspace(-.06,.1,200),mcx); q=X-mx
    pp=mg*(sidey>.6)*ss(.0165,.0160,np.abs(q-.0062))*(Z<.0565)*(Z>.0075); w1=np.minimum(np.abs(((q+Z)/.0052)%1-.5),np.abs(((q-Z)/.0052)%1-.5)); t.H-=pp*(q>-.0025)*ss(.10,.05,w1)*1.8e-4; t.lay(pp*(q>-.0025)*ss(.10,.05,w1)*.4,(.09,.06,.033),.7,name='grooves')
    for z_,n in((.0186,'30'),(.0278,'20'),(.0370,'10'),(.0462,'5')):
        for s_,o in((-1,RS),(1,LS)): mark(t,ink_text([n],7,5,ppm,4.2,anchor='mm'),(gen.mc(z_*1e3)/1e3-.0165,s_*.0119,z_),o,.0062,mg,WH,8e-5,.1,depth=.004)
    a=Art(46,16,ppm); a.rect(0,2,46,12,'#c9c2ac'); a.text(23,8.2,'6.2 BALL',7,'#1c1b19','PermanentMarker'); t.decal(a.im,(gen.mc(70)/1e3,-.0121,.0648),*RS,.027,m=mg,rough=.8,metal=0,wear=.16,height=1e-4,depth=.004)
    ca=M('smoke_window'); t.lay(ca*ss(.25,.55,np.abs((Z-.0186)/.0092%1-.5)*2)*.8,(.36,.21,.07),.12,.2,name='rounds_behind_window')
    # carrier : jewelled turning swirls, gas soot ; dust cover inside line
    bc=Pt('bolt_carrier$'); c,ci=t.cells(120,6); t.H+=bc*np.sin(c*60)*1.0e-5; t.R+=bc*(np.sin(c*60)*.05); pk=np.exp(-((X-.040)/.040)**2)*np.exp(-((Z-B)/.016)**2)*(Y<-.004); t.lay(pk*ss(.30,.65,sn(40,4,7)+.12)*.65,(.012,.011,.010),.65,.25,name='soot'); bt=tn*(np.abs(t.N[:,1])>.5)*np.exp(-((X-.092)/.012)**2)*np.exp(-((Z-.158)/.012)**2)*(Y<-.018); t.lay(bt*ss(.35,.55,sn(120,3,8))*.8,(.66,.44,.17),.3,1,name='brass_strikes')
    # butt pad diamond, cheek stipple, buffer tube numbers, cord weave
    stipple(t,Pt('stock_cheek$')&(t.N[:,2]>-.2),300,2.2e-4,.35); bp=Pt('butt_pad')&(t.N[:,0]<-.7); t.H+=bp*(np.sin((Z+Y)*2*np.pi/.0034)*np.sin((Z-Y)*2*np.pi/.0034)>0)*2e-4
    for i in range(6): mark(t,ink_text([str(i+1)],5,5,ppm,4.2,anchor='mm'),(-.120-i*.022,-.0141,B-.006),RS,.0050,Pt('buffer_tube'),WH,8e-5,.1)
    co=M('cord'); S_,A_=polycoord(t,co,[np.asarray(gen.CORD)/1e3]); q=S_/.0021; ac=np.cos(A_); wv=np.maximum(np.sin(2*np.pi*(q+A_/np.pi)),np.sin(2*np.pi*(q-A_/np.pi))); t.lay(co,np.array([.075,.080,.045],f32)*(.55+.45*wv+(sn(9,4,9)-.5)*.6)[:,None],.85,0); t.H+=co*(wv*1.7e-4+(sn(1400,2,10)-.5)*6e-5); t.lay(co*ss(.93,.99,np.sin(2*np.pi*q/3+A_))*.7,(.40,.10,.04),.85)
    hand=np.maximum(t.near((-.02,0,.115),.06),t.near((-.23,0,.17),.07)); 
else:
    hgd=Pt('handguard$'); side=sidey>.6
    mark(t,ink_text(['HARROWGATE'],62,10,ppm,8.0,anchor='mm'),(.2985,.0190,.1655) if 0 else (.176,-.0190,.1375),RS,.044,hgd&(sidey>.5),WH,1.2e-4,.05,depth=.008); mark(t,star_,(.386,-.0193,.1645),RS,.010,hgd&(sidey>.5),WH,1.2e-4,.05)
    rl=Pt('rail_b'); 
    for i in [*range(0,20,2),24]: 
        s=samp(t,ink_text([str(i+1)],8,6,ppm,5,anchor='mm').im,(.1430+i*.010+.0,0,TOP+.005),(0,0,1),(0,1,0),.0052,m=rl,depth=.002,cosmin=.8); t.H-=s*6e-5; t.lay(s*ss(.30,.45,sn(70,4,11)+.05)*.9,WH,.5,0,name='markings')
    for s_,o in((-1,RS),(1,LS)): 
        mark(t,ink_text(['VARDE','PX3  3x24'],36,12.6,ppm,4.4),(.0850,s_*.0205,OZ+.001),o,.0165,Pt('optic_tube$')&(X>.074),WH,8e-5,.12); mark(t,ink_text(['VARDE','WL-12  1200 LM'],34,11.6,ppm,4),(.3700,(gen.LY+s_*12.4)/1e3,gen.LZ/1e3),o,.026,Pt('light_body$')&((Y-gen.LY/1e3)*s_>0),WH,8e-5,.12,depth=.008)
        mark(t,ink_text(['VARDE LX-2','CLASS 3R LASER'],34,10.6,ppm,3.7),(.3600,s_*.0125,TOP+.0125),o,.019,Pt('laser_box$'),DK,8e-5,.12); mark(t,ink_text(['HARROWGATE AG-1'],40,6,ppm,4.4),(.292,s_*.0126,.1155),o,.034,Pt('foregrip$')&(sidey>.8),DK,8e-5,.12)
    a=Art(12,12,ppm); a.warn(6,6.6,5.4); t.decal(a.im,(.3530,-.0125,TOP+.0205),*RS,.0066,m=Pt('laser_box$'),depth=.004,rough=.45,wear=.22); a=Art(12,12,ppm); a.warn(6,6.6,5.4,kind='hot'); t.decal(a.im,(.4005,(gen.LY-15.8)/1e3,gen.LZ/1e3),*RS,.0085,m=Pt('light_head$'),depth=.008,rough=.45,wear=.22)
    # turret clicks and arrows
    r=np.hypot(X-.046,Y); a_=np.arctan2(Y,X-.046); tt=Pt('turret_top'); tk=tt*(t.N[:,2]>.8)*ss(.0064,.0066,r)*ss(.0088,.0086,r)*ss(.10,.05,np.abs((a_*20/(2*np.pi))%1-.5)); t.lay(tk*.9,WH,.5,0,name='markings'); r=np.hypot(X-.046,Z-OZ); a_=np.arctan2(Z-OZ,X-.046); tt=Pt('turret_side'); t.lay(tt*(t.N[:,1]<-.8)*ss(.0064,.0066,r)*ss(.0088,.0086,r)*ss(.10,.05,np.abs((a_*20/(2*np.pi))%1-.5))*.9,WH,.5,0,name='markings'); mark(t,ink_text(['CR2032'],14,5,ppm,3.8,anchor='mm'),(.046,.0247,OZ-.0052),LS,.0125,Pt('optic_battery'),WH,8e-5,.1)
    # barrel heat, brake soot and bare baffles, handguard heat haze
    ht=np.clip((X-.40)/.09+(sn(9,3,12)-.5)*.5,0,1); hc=ramp(ht,[(0,(.05,.05,.052)),(.35,(.16,.105,.050)),(.6,(.12,.060,.075)),(.8,(.050,.060,.130)),(1,(.07,.085,.11))]); t.lay(ba*ss(.05,.5,ht)*.75,hc,.30,1,name='heat_tint'); br=Pt('brake'); t.lay(br*ss(.35,.7,sn(18,4,13)+t.crev*.3)*.55,hc,.36,1,name='heat_tint'); sb=br*ss(.30,.70,sn(45,4,14)*.8+t.crev*.5+t.occ*.2); t.lay(sb*.75,(.011,.010,.010),.75,.2,name='soot'); t.lay(hgd*ss(.385,.397,X)*ss(.3,.7,sn(30,4,15))*.4,(.012,.012,.012),.7,.2,name='soot')
    fg=Pt('foregrip$')&(sidey>.8); stipple(t,fg&(Z<.122),300,2.2e-4,.35); rc=Pt('rail_covers')&(sidey>.8); stipple(t,rc,360,2.0e-4,.3)
    rf=Pt('light_reflect'); r=np.hypot(Y-gen.LY/1e3,Z-gen.LZ/1e3); t.H+=rf*np.sin(r/.0005*2*np.pi)*3e-5; cb=Pt('cable'); t.lay(cb*ss(.0,.3,np.sin(X/.0016*2*np.pi))*.25,(.04,.04,.04),.7)
    hand=np.maximum(t.near((.29,0,.11),.06),t.near((.24,0,.15),.05))
print('base %.1f'%(time.time()-t0),flush=True)
mt=tn|dk|M('black_steel','steel','alu','red_alu')
scratch(t,tn,.42,(.42,.32,.20),800,1,5,.82,0,.55,1.2e-5); scratch(t,tn,.35,(.33,.325,.315),380,8,3,.84,1,.32,2e-5); scratch(t,dk|M('black_steel','alu'),.17,(.20,.20,.197),900,2,5,.83,1,.30,1.2e-5); scratch(t,M('steel','chrome','brass'),.35,None,560,3,5,.81,1,.22,8e-6); scratch(t,M('polymer','polymer_tan','rubber'),.26,None,440,4,5,.81,None,.5)
t.lay(M('rubber')*ss(.4,.8,t.edge*(.5+.8*sn(40,3,20)))*.5,(.075,.072,.068),.75,name='scuffs'); fd=(tn|pt_)*ss(.45,.8,sn(5,4,21)); t.lay(fd*.22,(.36,.265,.165),.62,name='sun_fade')
oil=ss(.62,.8,sn(10,4,16)+t.crev*.35)*mt; t.lay(oil*.30,t.C*.55,.18,name='oil_film'); specks(t,M('black_steel','steel'),.30,150); t.lay(hand*(1-M('lens'))*ss(.4,.7,sn(16,4,22))*.32,(.028,.021,.015),.36,name='hand_grime')
cl=1-M('lens','led_white')*.9; t.smudges(cl,.10); t.grime(cl,.95,(.026,.019,.013),.74); md=ss(.67,.80,sn(24,5,23)+t.crev*.32+t.occ*.10)*cl; t.lay(md*.50,np.array([.135,.095,.058],f32)*(.6+.8*sn(220,3,24))[:,None],.93,0,name='dried_mud'); t.H+=md*(sn(260,3,25)-.3)*9e-5; t.M*=1-.5*md
t.dust(cl,.36,(.30,.245,.17))
t.save(out,'AssaultRifle_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
