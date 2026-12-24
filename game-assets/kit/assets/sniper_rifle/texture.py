import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=181 if setn=='body' else 187); t.rescale(1.5); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=26 if hi else 14; sidey=np.abs(t.N[:,1])
B=.120; OZ=gen.OZ/1e3; TOP=gen.T_/1e3; WH=(.60,.585,.54); DK=(.030,.027,.022); star_=star(ppm)
# 1 metals and plain finishes
bs=M('black_steel'); coat(t,bs,(.030,.032,.034),.46,.56,seed=2); st=M('steel'); bright(t,st,(.42,.41,.39),.29); al=M('alu'); coat(t,al,(.040,.042,.043),.46,.50,metal_c=(.60,.60,.60),seed=5); coat(t,M('red_alu'),(.42,.020,.012),.30,.55,metal_c=(.62,.60,.58),rim=(.10,.01,.01),seed=7); ch=M('chrome'); bright(t,ch,(.56,.56,.555),.17,sq=(.05,1,1)); brass(t,M('brass')); cu=M('copper'); bright(t,cu,(.70,.32,.16),.25); patina(t,cu,.35,(.16,.065,.030)); coat(t,M('black_plate'),(.020,.021,.022),.40,.45,seed=8)
ba=M('barrel'); coat(t,ba,(.052,.053,.050),.50,.44,seed=9,metal_c=(.42,.41,.40)); polymer(t,M('polymer'),(.024,.024,.025)); rb=M('rubber'); t.base(rb,(.021,.021,.021),.80,var=.18,grain=6e-5,grain_f=1100); t.base(M('void'),(.004,.004,.004),.95); t.base(M('red_paint'),(.55,.02,.012),.36,var=.12); t.base(M('level_glass'),(.42,.72,.05),.06); lens(t,M('lens'))
# 2 field camouflage : olive coat, colours fogged on through a net and leaf stencils, worn through to black laminate
ca=M('camo'); cam2=ca|(ba&(X>.16))
def camo(m,k=1.):
    P_=np.stack([X,Y*.7,Z*1.25],1); c,ci=_c(P_); net=ss(.10,.24,c); g=sn(1100,2,21)-.5; v=sn(6,4,22)
    lay=lambda ms,col,r=.66,h=1.2e-5,nm='camo':t.lay(m*ms*k,np.asarray(col,f32)*(1+(v-.5)*.3+g*.16)[:,None],r+g*.08,0,add_h=h,name=nm)
    lay(1.,(.098,.104,.056),nm='camo_olive')
    a=fb(P_,(17,17,34),3,23); lay(ss(.52,.56,a+(net-.5)*.05)*(.35+.65*net),(.255,.200,.118),nm='camo_tan')
    b=fb(P_+.37,(20,20,42),3,24); lay(ss(.545,.575,b+(net-.5)*.05)*(.3+.7*net),(.072,.044,.024),nm='camo_brown')
    d=fb(P_+.71,(24,24,60),3,25); lay(ss(.575,.60,d),(.026,.030,.021),nm='camo_dark')
    # sprayed leaves : crisp negative shapes
    q=.052; ix=np.floor(X/q); iz=np.floor((Z+.013*np.sin(ix*2.1))/q); h1=np.modf(np.abs(np.sin(ix*12.9898+iz*78.233+(Y>0)*37.7)*43758.5453))[0]; lx_=X-(ix+.5+(h1-.5)*.4)*q; lz_=Z+.013*np.sin(ix*2.1)-(iz+.5)*q; th=h1*6.28; u=lx_*np.cos(th)+lz_*np.sin(th); w=-lx_*np.sin(th)+lz_*np.cos(th); L=.019; pr=.0062*np.clip(1-(u/L)**2,0,1)*(1+.18*np.sin(u/.0022)); lf=ss(.0004,-.0002,np.abs(w)-pr)*(np.abs(u)<L)*(sidey>.45)*(h1>.35); vein=ss(.0002,.0005,np.minimum(np.abs(w),np.abs(((u-np.abs(w)*.8)/.0036)%1-.5)*.0036)); lay(lf*vein*.9,(.030,.036,.021),nm='leaf_stencil')
    ov=ss(.56,.72,sn(9,4,26))*ss(.5,.7,sn(420,2,27)); lay(ov*.5,(.215,.175,.110),.75,nm='overspray')
from texkit import _cells
def _c(P_): return _cells(np.ascontiguousarray((P_*.0+np.stack([X,Y*.0+(Y>0)*.5,Z],1)).astype(f32)),115,91)
camo(cam2,1.)
n1=sn(38,4,31); n2=sn(190,3,32); bg=sn(4,3,33); e=np.maximum(t.edge*(.44+.85*n1)+(n2-.5)*.34+(bg-.5)*.45,.38*4*(n2-.545)*.4+(bg-.5)*.8+.26); hand=np.maximum.reduce([t.near((-.135,0,.03),.075),t.near((.23,0,.085),.09),t.near((-.29,0,.142),.08)]); e=e+hand*.12
t.lay(ss(.44,.58,e)*ca*.5,(.045,.048,.030),.42,name='paint_thinning'); wrn=ss(.60,.645,e)*ca; t.lay(wrn*.95,(.020,.020,.021),.40,0,add_h=-2.6e-5,name='worn_to_laminate'); gf=np.abs(fb(np.stack([X+Z,Y,X-Z],1),(700,700,700),1,3)-.5); t.lay(wrn*ss(.06,.02,gf)*.4,(.075,.078,.075),.35,name='glass_fibres'); t.lay((ba&(X>.16))*ss(.62,.67,e)*.9,(.40,.39,.38),.30,1,name='edge_polish')
RR=np.random.default_rng(3)
def tally(k,n):
    a=Art(60,16,k)
    for i in range(n): g_,j=divmod(i,5); x=4+g_*17+j*2.9; (a.line([(x+RR.normal(0,.2),2.5),(x+RR.normal(0,.3),13.5)],W,.7) if j<4 else a.line([(x-13,12),(x-.6,4)],W,.7))
    return a.im
side=sidey>.75
if setn=='body':
    sr=Pt('stock_rear$'); fo=Pt('forend$'); rc=Pt('receiver$'); pl=Pt('mag_body')
    mark(t,ink_text(['KORVANE'],50,10,ppm,8.6,anchor='mm'),(.090,.0178,B-.009),LS,.044,rc&(sidey>.5),WH,1.4e-4,.08,depth=.006,cosmin=.5); mark(t,ink_text(['LR-9  LONGWATCH'],52,8,ppm,5.6,anchor='mm'),(.036,.0178,B-.009),LS,.044,rc&(sidey>.5),WH,1.4e-4,.08,depth=.006,cosmin=.5); mark(t,ink_text(['LR9-004417'],30,6,ppm,4.8,'ShareTechMono',anchor='mm'),(-.020,.0178,B-.009),LS,.034,rc&(sidey>.5),WH,1.6e-4,.1,depth=.006,cosmin=.5)
    mark(t,ink_text(['CAL. 8.4 x 71','PROOF 3180'],30,11,ppm,4.2),(.131,-.0178,B-.004),RS,.026,rc&(sidey>.5),WH,1.4e-4,.1,depth=.006,cosmin=.5); mark(t,star_,(.106+.004,.0178,B+.003),LS,.0001 if 0 else .009,rc&(sidey>.5),WH,1.4e-4,.1,depth=.006,cosmin=.4)
    a=Art(74,20,ppm); a.text(37,10,'LONGWATCH 09',11,W,'SairaStencilOne'); s=samp(t,a.im,(.045,.023,.0895),*LS,.080,m=sr&side,depth=.004,cosmin=.8); t.lay(s*ss(.30,.46,sn(60,4,35)+.06)*.88,(.46,.40,.28),.6,0,name='stencil') if 0 else None
    a=Art(74,14,ppm); a.text(37,7,'KORVANE LR-9',9.5,W,'SairaStencilOne')
    for sy,o in((-1,RS),(1,LS)): s=samp(t,a.im,(.028,sy*.023,.0835),*o,.070,m=sr&side,depth=.004,cosmin=.8); t.lay(s*ss(.30,.46,sn(60,4,35)+.15)*.9,(.52,.46,.33),.6,0,name='stencil')
    a=Art(70,22,ppm); a.text(35,11,'OVERWATCH 3',10,W,'SairaStencilOne'); s=samp(t,a.im,(-.250,.023,.082),*LS,.058,m=sr&side,depth=.004,cosmin=.8); t.lay(s*ss(.30,.46,sn(60,4,36)+.06)*.9,(.52,.46,.33),.6,0,name='stencil')
    s=samp(t,tally(ppm,14),(-.236,-.023,.076),*RS,.040,m=sr&side,depth=.004,cosmin=.8); t.lay(s*.9,(.030,.030,.030),.6,add_h=-1.8e-4,name='tally_cuts'); s=samp(t,tally(ppm,9),(-.165,.023,.0165),*LS,.026,m=sr&side,depth=.004,cosmin=.8); t.lay(s*.9,(.030,.030,.030),.6,add_h=-1.6e-4,name='tally_cuts')
    # range card taped on the left of the butt
    a=Art(66,46,ppm); a.rect(0,0,66,46,'#c4b993'); a.rect(2,2,62,7,'#3a3a2c'); a.text(33,5.6,'RANGE  /  ELEV  /  WIND',4.4,'#e8e0c4'); cols=(12,33,54)
    for i in range(7):
        y=12.6+i*4.7; a.line([(2,y+2.3),(64,y+2.3)],'#7d745a',.25); [a.text(cols[j],y,v_,3.9,'#23211b','ShareTechMono' if j<1 else 'PermanentMarker') for j,v_ in enumerate((str(300+i*150),'%.1f'%(1.1+i*1.35+i*i*.22),'%.1f'%(.3+i*.31)))]
    for x_ in(22.5,43.5): a.line([(x_,10),(x_,44)],'#7d745a',.3)
    cf=Pt('cuff'); t.decal(a.im,(-.330,.0249,.080),*LS,.062,m=cf&side,rough=.72,metal=0,wear=.10,height=1.6e-4,depth=.004)
    # checkered rubber on the grip, butt pad and cheek pad
    gp=Pt('grip_panels')&side; u=(X+Z*.35); w1=np.minimum(np.abs(((u*.9+Z*.6)/.0030)%1-.5),np.abs(((u*.9-Z*.6)/.0030)%1-.5)); t.H-=gp*ss(.16,.05,w1)*3.4e-4; t.lay(gp*ss(.16,.05,w1)*.5,(.007,.007,.007),.85,name='grooves'); mark(t,star_,(-.126,-.0240,.0205),RS,.013,Pt('grip_panels')&side,None,2.2e-4); mark(t,star_,(-.126,.0240,.0205),LS,.013,Pt('grip_panels')&side,None,2.2e-4)
    cp=Pt('cheek_pad'); stipple(t,cp,260,2.6e-4,.4); bp=Pt('butt_pad'); stipple(t,bp&(sidey<.6),300,2.4e-4,.3); mark(t,ink_text(['VARDE'],26,8,ppm,6.5,anchor='mm'),(-.4425,-.023,.092),RS,.013,bp&side,None,2e-4)
    # magazine : numbers, scratches, label
    for z_,n in((.082,'5'),(.072,'4'),(.062,'3'),(.052,'2')):
        for s_,o in((-1,RS),(1,LS)): mark(t,ink_text([n],6,5,ppm,4.6,anchor='mm'),(.0215,s_*.012,z_),o,.0060,pl,WH,8e-5,.1,depth=.004)
    a=Art(40,13,ppm); a.rect(0,0,40,13,'#b9ae8c'); a.text(20,6.8,'8.4 MATCH',7.4,'#1c1b19','PermanentMarker'); t.decal(a.im,(.0800,-.0120,.066),*RS,.028,m=pl,rough=.8,metal=0,wear=.14,height=1.2e-4,depth=.004) if 0 else None
    # bolt : jewelled turning, straw and blue colour on the handle root, bright wear on the sweep
    bb=Pt('bolt_body'); c,ci=t.cells(190,41); t.H+=bb*np.sin(c*46)*8e-6; t.R+=bb*np.sin(c*46)*.05; ln=ss(.60,.76,fb(np.stack([X,Y,Z],1),(6,1500,1500),2,42)); t.lay(bb*ln*.45,(.20,.19,.18),.34,1,name='bolt_track'); bh=Pt('bolt_handle'); t.lay(bh*ss(.40,.68,sn(26,4,43)*.7+t.edge*.5+.05)*.7,(.46,.45,.44),.27,1,name='handle_polish')
    # cartridges
    cs=Pt('shell_|port_round'); t.lay(cs*ss(.4,.75,t.crev)*.6,(.10,.055,.02),.5,1,name='tarnish'); nk=Pt('shell_')*ss(.090,.0945,Z); t.lay(nk*.45,ramp(np.clip((Z-.090)/.014,0,1),[(0,(.62,.36,.14)),(.5,(.40,.21,.20)),(1,(.23,.22,.33))]),.26,1,name='annealing'); t.lay(cs*ss(.60,.70,sn(120,3,44))*.35,(.30,.16,.06),.45,1,name='fingerprints'); tp=Pt('bullet_')*(Z>.1285); t.lay(tp*1.,(.07,.16,.045),.4,0,name='tip_paint')
    # floorplate cartouche and trigger polish
    t.lay(Pt('trigger$')*ss(.4,.8,sn(40,3,45))*.25,(.25,.24,.23),.35,1)
else:
    tb=Pt('scope_tube$'); sd=Pt('saddle$')&side; 
    for s_,o in((-1,RS),(1,LS)):
        mark(t,ink_text(['VARDE','PX-9   5-25 x 56'],50,15,ppm,5.0,anchor='mm'),(.1745,s_*.027,OZ),o,.050,tb&(X>.150)&(X<.2),WH,8e-5,.1,depth=.014,cosmin=.5) if 0 else None
        mark(t,ink_text(['VARDE  PX-9'],50,8,ppm,7.0,anchor='mm'),(.2160,s_*.0316,OZ),o,.034,tb&(X>.199),WH,1e-4,.10,depth=.010,cosmin=.5); mark(t,ink_text(['VARDE LONG RANGE OPTICS','5-25 x 56   0.1 MIL'],50,10,ppm,4.0),(.270,s_*.0324,OZ),o,.052,Pt('sunshade'),WH,8e-5,.12,depth=.010,cosmin=.5)
        mark(t,ink_text(['1 CLICK = 0.1 MIL'],34,5,ppm,3.8,anchor='mm'),(.050,s_*.0195,OZ-.0138),o,.026,sd,WH,8e-5,.1,depth=.004); mark(t,ink_text(['H2'],8,6,ppm,4.6,anchor='mm'),(.0245,s_*.0195,OZ+.0112),o,.006,sd,WH,8e-5,.1,depth=.004)
    # turret scales wrap the drums
    def drum(p,axis,R,z0,lab):
        m=Pt(p); 
        if axis=='z': r=np.hypot(X-.050,Y); a=np.arctan2(Y,X-.050); h=Z-OZ
        else: r=np.hypot(X-.050,Z-OZ); a=np.arctan2(Z-OZ,X-.050); h=np.abs(Y)
        f_=(a*50/(2*np.pi))%1; big=(np.abs(((a*10/(2*np.pi))+.5)%1-.5)<.5/10); b_=m*(np.abs(h-z0)<.0050)*(r>R-.0014); tk=b_*ss(.13,.07,np.abs(f_-.5))*((h-z0)<-.0012); t.lay(tk*.9,WH,.5,0,name='markings')
        for i in range(10):
            an=i*2*math.pi/10+.063
            if axis=='z': c=(.050+R*math.cos(an),R*math.sin(an),OZ+z0+.0017); n=(math.cos(an),math.sin(an),0); up=(0,0,1)
            else: c=(.050+R*math.cos(an),lab*(z0+.0017),OZ+R*math.sin(an)); n=(math.cos(an),0,math.sin(an)); up=(0,lab,0)
            s=samp(t,ink_text([str(i)],6,5,ppm*1.5,4.6,anchor='mm').im,c,n,up,.0062,m=m,depth=.003,cosmin=.7); t.lay(s*.92,WH,.5,0,name='markings')
        fc=m*((h>z0+.012)); rr=ss(R-.0052,R-.0050,r)*ss(R-.0034,R-.0036,r); t.lay(fc*rr*(((a*4/(2*np.pi))%1)<.6)*.9,WH,.5,0,name='markings')
    drum('turret_top','z',.016,.0245,1); drum('turret_right','y',.0145,.0228,-1); drum('turret_left','y',.0155,.0215,1)
    zr=Pt('zoom_ring'); a=np.arctan2(Z-OZ,Y); 
    for i,n in enumerate(('5','8','12','16','20','25')): an=math.radians(205-i*20); s=samp(t,ink_text([n],8,6,ppm*1.4,5.4,anchor='mm').im,(-.0955,.0216*math.cos(an),OZ+.0216*math.sin(an)),(0,math.cos(an),math.sin(an)),(1,0,0),.0085,m=tb,depth=.005,cosmin=.7); t.lay(s*.92,WH,.5,0,name='markings')
    rl=Pt('rail$')
    for i in range(0,27,2): s=samp(t,ink_text([str(i+1)],8,6,ppm,5,anchor='mm').im,(-.075+i*.010,0,TOP+.0104),(0,0,1),(0,1,0),.0054,m=rl,depth=.003,cosmin=.8); t.H-=s*6e-5; t.lay(s*ss(.30,.45,sn(70,4,11)+.05)*.9,WH,.5,0,name='markings')
    mark(t,ink_text(['KORVANE  8.4 x 71  1:9 TWIST'],60,6,ppm,5.0,anchor='mm'),(.250,-.0140,B+.003),RS,.070,Pt('barrel_a'),WH,1e-4,.1,depth=.006,cosmin=.6); mark(t,ink_text(['VARDE HUSH-84'],36,6,ppm,5,anchor='mm'),(.7045,-.0232,B),RS,.026,Pt('supp$'),WH,1e-4,.1,depth=.006,cosmin=.5) if 0 else None
    for x_ in(-.046,.116): mark(t,ink_text(['6 NM'],14,5,ppm,4.2,anchor='mm'),(x_,-.0146,TOP+.0142),RS,.012,Pt('ring_base'),WH,8e-5,.1,depth=.004)
    fc=Pt('flip_cap'); # white ring and arrow on the lens cap
    th=math.radians(104); nx,nz=math.sin(th),math.cos(th); qx=X-.316; qz=Z-OZ-.064; r=np.hypot(Y,qx*math.cos(th)-qz*math.sin(th)); t.lay(fc*ss(.0004,.0002,np.abs(r-.0165))*.6,(.30,.30,.29),.6,name='markings'); t.H+=fc*np.sin(r/.0011*2*np.pi)*(r>.021)*5e-5
    lv=M('level_glass'); t.lay(lv*ss(.0042,.0034,np.abs(Y-.0008))*.75,(.75,.95,.35),.05); t.lay(lv*ss(.0004,.0002,np.abs(np.abs(Y)-.0050))*.95,(.01,.01,.01),.3)
    # barrel and suppressor heat, soot at the crown
    sp=Pt('supp'); ht=np.clip((X-.62)/.12+(sn(9,3,12)-.5)*.6,0,1)*sp; hc=ramp(ht,[(0,(.05,.05,.052)),(.4,(.16,.105,.050)),(.7,(.12,.060,.075)),(1,(.055,.065,.125))]); t.lay(sp*ss(.1,.6,ht)*ss(.35,.7,sn(18,4,13)+.1)*.6,hc,.32,1,name='heat_tint'); mz=ss(.895,.914,X)*ss(.25,.55,sn(45,4,14)+.15+ss(.905,.914,X)*.3); t.lay(mz*.85,(.011,.010,.010),.75,.2,name='soot')
    # burlap : open jute weave, dyed in patches, dark between the threads
    bu=M('burlap'); bg_=M('burlap_green'); al_=bu|bg_; an=np.arctan2(Z-B,Y)*.0246; wrap_=Pt('burlap_a'); uu=np.where(wrap_,X,X+Y*.15); vv=np.where(wrap_,an,Z+Y*.25); wx_=(sn(60,3,51)-.5)*.0022; uu=uu+wx_; vv=vv+(sn(60,3,52)-.5)*.0022; p=.00200; U_=uu/p; V_=vv/p; iu=np.floor(U_); iv=np.floor(V_); fu=U_-iu-.5; fv=V_-iv-.5; h_=lambda a,b:np.modf(np.abs(np.sin(a*12.9898+b*4.1)*43758.5))[0]; tu=.30+.15*h_(iu,1); tv=.30+.15*h_(iv,7); o_=((iu+iv)%2)*2-1
    hu=np.sqrt(np.clip(1-(fu/tu)**2,0,1))*(.62+.38*o_*np.cos(fv*np.pi)); hv=np.sqrt(np.clip(1-(fv/tv)**2,0,1))*(.62-.38*o_*np.cos(fu*np.pi)); hh=np.maximum(hu,hv); fib=sn(1500,2,53); wh=hu>hv; tone=np.where(wh,.75+.5*h_(iu,3),.75+.5*h_(iv,5))
    dy=ss(.50,.56,sn(26,3,54)); cb=np.where(bg_[:,None],np.array([.115,.125,.055],f32),np.array([.30,.215,.115],f32)*(1-dy[:,None])+np.array([.120,.118,.055],f32)*dy[:,None]); dk_=ss(.60,.64,sn(30,3,55)); cb=cb*(1-dk_[:,None]*.6); t.lay(al_,cb*(tone*(.30+.80*hh)*(.75+.5*fib))[:,None],.90,0,name='burlap'); t.H+=al_*((hh-1)*3.6e-4+(fib-.5)*8e-5); t.lay(al_*ss(.30,.10,hh)*.88,(.016,.013,.009),.95,name='weave_gaps'); fr=ss(.80,.86,fb(np.stack([uu,vv,X*0],1),(150,1700,1),2,56)); t.lay(al_*fr*.6,(.46,.36,.21),.9,add_h=9e-5,name='loose_fibres')
    co=M('cord'); S_,A_=polycoord(t,co,[np.asarray(h)/1e3 for h in gen.CORDS]); q=S_/.0021; wv=np.maximum(np.sin(2*np.pi*(q+A_/np.pi)),np.sin(2*np.pi*(q-A_/np.pi))); t.lay(co,np.array([.105,.108,.060],f32)*(.50+.45*wv+(sn(9,4,9)-.5)*.6)[:,None],.85,0); t.H+=co*(wv*1.8e-4+(sn(1400,2,10)-.5)*6e-5); t.lay(co*ss(.93,.99,np.sin(2*np.pi*q/3+A_))*.7,(.42,.30,.12),.85)
    # tape on the scope : cloth weave, dirty edges ; leg click marks
    tp=M('tape'); t.base(tp,(.165,.150,.090),.80,var=.2); wv=np.sin(X/.0005*2*np.pi)*np.sin(np.arctan2(Z-OZ,Y)*.0178/.0005*2*np.pi); t.H+=tp*wv*3e-5; t.lay(tp*ss(.0065,.0088,np.abs(X-.008)+(sn(200,3,57)-.5)*.002)*.7,(.035,.028,.018),.8,name='dirty_edge'); s=samp(t,ink_text(['WIND L +0.4'],30,6,ppm,5.2,'PermanentMarker',anchor='mm').im,(.008,-.0180,OZ),(0,-1,0),(1,0,0),.028,m=tp,depth=.007,cosmin=.4); t.lay(s*.9,(.02,.02,.02),.7,0,name='markings')
# webbing : ribbed weave with edge binding and bar tacks
wb=M('webbing','webbing_dark'); sl=Pt('sling_'); 
if setn=='body': S_=np.where(Pt('loops'),Z,X); V_=np.where(Pt('loops'),np.arctan2(Y+.0314,X)*.0094,Z-.080); hw=np.where(Pt('loops'),9.,.025)
else: S_,V_,_,_=strip(t,sl&wb,[np.asarray(gen.SLING)/1e3]); hw=np.where(Pt('sling_pad'),.019,.013)
wd=M('webbing_dark'); rib=np.sin(V_/.0017*2*np.pi); br_=np.sin((S_/.0016+np.floor(V_/.00085)*.5)*2*np.pi); wv=.5+.5*rib*.6+.25*br_; cw=np.where(wd[:,None],np.array([.062,.064,.040],f32),np.array([.150,.140,.082],f32)); t.lay(wb,cw*(.45+.65*wv+(sn(7,4,61)-.5)*.6)[:,None],.86,0,name='webbing'); t.H+=wb*(wv*1.8e-4+(sn(1300,2,62)-.5)*5e-5)
fz=ss(.70,.78,fb(np.stack([S_,V_,X*0],1),(260,1500,1),2,63))*ss(.45,.7,t.edge+sn(12,3,64)*.7); t.lay(wb*fz*.6,cw*2.1+.03,.92,add_h=5e-5,name='frayed_threads')
if setn=='body': cf=Pt('cuff')&side; d=np.minimum(.066-np.abs(X+.328),.025-np.abs(Z-.080)); s_=np.where(.066-np.abs(X+.328)<.025-np.abs(Z-.080),Z,X); stitches(t,cf,s_,d-.0035,.0036,.0005,(.33,.31,.20)); stitches(t,cf,Z,np.abs(((X+.380)/.026+.5)%1-.5)*.026-.0125,.0032,.0005,(.33,.31,.20))
else:
    stitches(t,sl&wb,S_,np.abs(V_)-(hw-.0026),.0038,.0005,(.36,.33,.21)); L_=float(np.linalg.norm(np.diff(np.asarray(gen.SLING),axis=0),axis=1).sum())/1e3
    for c in(.022,.034,L_-.022,L_-.034): t.lay(sl&wb,None) if 0 else stitches(t,sl&wb&(np.abs(V_)<.0100),V_,S_-c-.0012*np.sin(V_/.0016*np.pi),.0026,.0005,(.36,.33,.21))
    s=samp(t,ink_text(['KORVANE'],44,10,ppm,9,anchor='mm').im,(.000,-.0225,-.0695),(0,-1,0),(0,0,1),.060,m=Pt('sling_pad'),depth=.012,cosmin=.4); t.lay(s*.85,(.36,.33,.21),.85,0,add_h=2e-4,name='embroidery')
print('base %.1f'%(time.time()-t0),flush=True)
# 3 wear and dirt
cl_=1.-M('lens','level_glass')*.95; mt=bs|al|M('black_plate'); scratch(t,mt|ba,.20,(.24,.24,.235),700,1,5,.82,1,.30,1.2e-5); scratch(t,ca,.45,(.030,.030,.028),420,2,5,.80,0,.5,2.4e-5); scratch(t,st|ch|M('brass','copper'),.34,None,560,3,5,.81,1,.22,8e-6); scratch(t,rb|M('polymer'),.35,None,420,4,4,.81); nicks(t,ca,.30,60,5,3e-4) if 0 else None
specks(t,bs|st|ba,.22,150); t.lay(M('polymer','rubber')*hand*ss(.45,.75,sn(12,4,71))*.3,(.030,.022,.015),.36,name='hand_grime')
t.smudges(cl_,.09); t.grime(cl_,.95,(.022,.017,.012),.76); t.dust(cl_,.30,(.30,.25,.18)); mu=ss(.80,.835,sn(46,5,72)*.75+sn(8,3,73)*.35+ss(-.02,-.11,Z)*.35+t.crev*.10)*cl_; t.lay(mu*.85,(.165,.118,.072),.92,add_h=7e-5,name='dried_mud'); t.M*=1-mu*.85
t.save(out,'SniperRifle_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
