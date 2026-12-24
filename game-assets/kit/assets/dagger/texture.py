import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=141 if setn=='dagger' else 147); t.rescale(2.0); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=40 if hi else 20; sidey=np.abs(t.N[:,1]); W_=(255,255,255,255)
go=M('gold'); gilt(t,go,.30,(.86,.56,.20),(.80,.56,.26)); si=M('silver'); bright(t,si,(.62,.605,.57),.26); gem(t,M('ruby'),(.27,.004,.012),.045); gem(t,M('emerald'),(.006,.135,.045),.05)
pe=M('pearl'); t.base(pe,(.74,.68,.58),.16,0,var=.12); t.base(M('void'),(.004,.004,.004),.95)
def curve(tab,x): xs=np.linspace(tab[0][0],tab[-1][0],500); return np.interp(x*1e3,xs,[gen.sitp(q,tab)[0] for q in xs])/1e3
if setn=='dagger':
    # ---- blade : ladder and rose pattern welded steel, ground edges, gold koftgari near the hilt ----
    bl=M('blade'); zc=curve(gen.MID,X); hw=curve(gen.HWT,X); z=Z-zc; az=np.abs(z); v=az/np.maximum(hw,1e-4); satin(t,bl,(.42,.42,.43),.28,0)
    w1=fb(np.stack([X,z,Y*3],1),(26,60,20),3,3)-.5; w2=fb(np.stack([X,z,Y],1),(120,160,60),3,4)-.5; dl=np.abs(((X/.030)%1)-.5)*2; ros=np.hypot(((X/.030)%1-.5)*.030,z); fld=az*1.0+w1*.012+w2*.0040+.0030*np.cos(ros/.0042*2*np.pi)*ss(.013,.004,ros)+.0014*ss(.25,.0,dl)
    x_=.5+.5*np.sin(fld/.00105*2*np.pi); x_=ss(.22,.78,x_*.88+.12*sn(500,2,5)); body=bl*ss(.86,.80,v)*ss(.0022,.0034,az); t.lay(body,np.array([.082,.082,.088],f32)*(1-x_)[:,None]+np.array([.52,.52,.515],f32)*x_[:,None],.36-.13*x_,1,name='pattern_weld'); t.H+=body*(x_-.5)*2.6e-5
    ed=bl*ss(.82,.88,v); ln=fb(np.stack([X,z,Y],1),(1700,70,1),2,6); t.lay(ed,np.array([.55,.555,.565],f32)*(.94+.10*ln)[:,None],.22+(ln-.5)*.12,1,(ln-.5)*1.5e-6,name='whetstone'); rim=bl*ss(.0009,.0003,hw-az); t.lay(rim*.95,(.76,.76,.77),.14,1,name='edge_polish'); nicks(t,bl*ss(.0030,.0014,hw-az),.62,75,2,3.5e-4)
    rib=bl*(az<np.minimum(.0027,hw*.2)); t.lay(rib*.9,(.50,.50,.495),.24,1,name='edge_polish'); gr=bl*ss(.0009,.0003,np.abs(az-np.minimum(.0033,hw*.24))); t.lay(gr*.75,(.030,.026,.022),.55,.8,name='patina')
    # koftgari : gold scroll panels on each side of the rib by the hilt, and a line of script cartouches
    f=bl*(sidey>.5)
    for sgn,sd in((1,71),(-1,72)):
        r=region(74,15,ppm*1.2,[[(0,0),(50,0),(62,4),(74,7.5),(62,11),(50,15),(0,15)]]); im=scroll(r,ppm*1.2,sd,3.6,.8,.26,(.55,.30),gap=.3,stipple=False)
        zz=t.P.copy(); P0=t.P; t.P=np.stack([X,Y,z],1).astype(f32); s=both(t,im,(.050,.0030,sgn*.0113),.074,f,depth=.006,cosmin=.4); t.P=P0; w_=ss(.28,.42,sn(60,4,7)+.12); t.lay(s*.6*(1-w_),(.03,.026,.022),.55,.7,name='engraving'); t.lay(s*w_,GOLD,.24,1,add_h=5e-5,name='gold_inlay')
    for i,x0 in enumerate((.112,.138,.162)):
        a=Art(20,8,ppm*1.3); a.poly([(0,4),(3,1),(17,1),(20,4),(17,7),(3,7)],W_); a.poly([(1.3,4),(3.4,1.7),(16.6,1.7),(18.7,4),(16.6,6.3),(3.4,6.3)],(0,0,0,0)); rg=np.random.default_rng(5+i)
        for q in range(5): x9=4.6+q*2.5; a.line([(x9,5.2),(x9+.9,5.5),(x9+1.8,4.6),(x9+1.6,2.6 if q%2 else 3.8)],W_,.42); a.circ(x9+.6,3.1-.4*rg.random(),.28,W_)
        for sgn in(1,-1):
            P0=t.P; t.P=np.stack([X,Y,z],1).astype(f32); s=both(t,a.im,(x0,.0025,sgn*[.0088,.0082,.0074][i]),[.021,.019,.017][i],f,depth=.006,cosmin=.4); t.P=P0; t.lay(s*ss(.28,.42,sn(60,4,8)+.12),GOLD,.24,1,add_h=5e-5,name='gold_inlay')
    t.lay(bl*ss(.60,.78,sn(16,5,9))*(1-ed)*.35,(.055,.045,.038),.36,.9,name='patina'); scratch(t,bl,.32,(.62,.62,.62),900,1,5,.82,1,.20,6e-6)
    # ---- jade : cloudy pale and spinach green, veins, carved acanthus, gold line inlay ----
    ja=M('jade'); w=t.warp(12,.06,3,10); a=w.noise(17,5,11); b=w.noise(60,4,12); c_=ramp(np.clip((a-.5)*2.9+.45+(b-.5)*.6,0,1),[(0,(.005,.032,.016)),(.35,(.017,.080,.038)),(.65,(.052,.150,.074)),(1,(.20,.33,.19))]); t.lay(ja,c_,.17+(b-.5)*.08,0); vn=np.abs(w.noise(30,4,13)-.5); t.lay(ja*ss(.022,.004,vn)*.55,(.42,.50,.34),.2,name='jade_veins'); t.lay(ja*ss(.70,.80,sn(150,3,14))*.6,(.012,.030,.016),.24,name='jade_specks'); rs=ss(.62,.78,sn(22,4,15)+(np.abs(Z)>.022)*.10); t.lay(ja*rs*.55,(.30,.150,.040),.2,name='jade_rind')
    hh=np.interp(X*1e3,np.linspace(-124,-8,200),[gen.hab(q)[1] for q in np.linspace(-124,-8,200)])/1e3; vv=Z/hh; side=ja*(sidey>.35)
    def groove(m,d,wd=.0004,dp=2.6e-4,g=1): t.H-=m*ss(wd,wd*.25,np.abs(d))*dp; t.lay(m*ss(wd,wd*.4,np.abs(d))*(.92 if g else .55),GOLD if g else (.012,.035,.018),.25 if g else .5,1 if g else 0,name='gold_inlay' if g else 'carving')
    # leaves carved on the lower flare rising from the waist
    lo_=side*(X>-.031)*(X<-.0095); u=np.clip((X+.031)/.0215,0,1); k=np.abs(((vv*2.5)%1)-.5)*2; lf=1-np.sqrt(np.clip(1-u,0,1))*0-u**1.5; d=(k-lf)*hh/2.5; t.H+=lo_*ss(0,-.0022,d)*4.5e-4; groove(lo_,d,.00035); groove(lo_*(d<-.0006),k*hh/2.5,.00028,1.6e-4,0); fr=np.abs(((u*7-k*1.4)%1)-.5); groove(lo_*(d<-.0008),(.5-fr)*.0028,.00022,1.2e-4,0)
    up=side*(X<-.0815)*(X>-.1195); groove(side,X+.1175,.0004); groove(up,(np.abs(vv)-.90)*hh,.00032); s=np.abs(X+.1100)
    r_=np.hypot(X+.110,Z); a_=np.arctan2(Z,X+.110); groove(up,r_-(.0104+.0006*np.cos(a_*12)),.00028)
    for x0 in(-.0292,-.0815): groove(ja,X-x0,.0003)
    # ---- gold : chased scrolls, beaded grounds, petal veins ----
    co=Pt('collar$'); an=np.arctan2(Z/.028,Y/.0132); engrave(t,co*np.maximum(ss(.0003,.00015,np.abs(X+.0058)),ss(.0003,.00015,np.abs(X-.0010))),2e-4,(.16,.075,.025)); p5=co*(np.abs(X+.0024)<.0030); n_=((Z/.010)+.5)%1-.5; nanako(t,p5*ss(.0036,.0040,np.hypot(n_*.010,X+.0025)),X,Z,.00075,1.1e-4,(.16,.075,.025)); engrave(t,co*(X>.0015)*ss(.12,.05,np.abs((an*42/(2*np.pi))%1-.5)),1.3e-4,(.16,.075,.025))
    pt=Pt('petals_'); e=np.minimum(np.minimum(np.abs(Z),np.abs(np.abs(Z)-.0076)),np.abs(np.abs(Z)-.015)); engrave(t,pt*ss(.00030,.00012,e)*(X>.0135),1.6e-4,(.16,.075,.025)); engrave(t,pt*ss(.12,.05,np.abs(((X+e*1.5)/.0017)%1-.5))*ss(.0006,.0010,e)*(sidey>.6),1.0e-4,(.16,.075,.025),.6)
    ps=Pt('pommel_strap'); L_=np.arctan2(Z,-(X+.095)); engrave(t,ps*(np.abs(Y)<.0032)*np.maximum(ss(.0003,.00015,np.abs(np.abs(Y)-.0026)),ss(.10,.04,np.abs(((L_*16)+np.abs(Y)/.0050)%1-.5))),1.6e-4,(.16,.075,.025))
    wa=Pt('waist_'); an=np.arctan2(Z/.0148,Y/.011); engrave(t,wa*ss(.16,.06,np.abs(((an*30/(2*np.pi))+X/.004)%1-.5)),1.6e-4,(.16,.075,.025)); wi=Pt('grip_wire'); S_,A_=polycoord(t,wi,[np.asarray(gen.WR)/1e3]); wire(t,wi,S_,A_,(.62,.60,.56),.0021,1.4e-4); t.lay(wi*ss(.4,.75,sn(12,4,17)+t.crev*.3)*.55,(.055,.045,.040),.42,1,name='tarnish')
    hand=t.near((-.055,0,0),.05); dirty=1-M('blade')*.94
else:
    # ---- sheath : dyed ray skin with polished nodules, larger down the middle ----
    sh=M('shagreen'); xs=X-gen.SX/1e3; zc=curve(gen.SM,xs)+gen.SZ/1e3; hh=np.interp(xs*1e3,[q[0] for q in gen.SWT],[q[1] for q in gen.SWT])/1e3; z=Z-zc; vv=z/hh
    big=ss(.40,.05,np.abs(vv)); c1,i1=t.cells(330,21); c2,i2=t.cells(560,22); d1=ss(.50,.36,c1); d2=ss(.50,.36,c2); dm=np.maximum(d2*.8,d1*(i1>.55-.5*big)); hue=sn(5,4,23); base=ramp(np.clip(hue*1.2-.1+(i2-.5)*.25,0,1),[(0,(.004,.030,.040)),(.5,(.008,.070,.082)),(1,(.022,.135,.140))]); t.lay(sh,base,.42); t.H+=sh*dm*1.7e-4; t.lay(sh*(1-ss(.2,.7,dm))*.8,(.002,.012,.016),.6,name='shagreen_pits'); t.lay(sh*ss(.6,1,dm)*.55,(.10,.30,.29),.20,name='shagreen_polish')
    bg,ib=t.cells(100,24); t.lay(sh*ss(.17,.12,bg)*(np.abs(vv)<.30)*(ib>.35),(.42,.52,.44),.16,add_h=2.6e-4,name='pearl_nodules'); t.lay(sh*ss(.0007,.0003,np.abs(z*0+Y*0+np.abs(np.abs(vv)-1.0)*hh))*.6,(.002,.008,.010),.7,name='wrap_seams')
    # gold : repousse scrolls
    G=(.16,.075,.025); th=Pt('throat$'); ch=Pt('chape$'); P0=t.P; t.P=np.stack([xs,Y,z],1).astype(f32)
    s=both(t,scroll(region(46,48,ppm*1.2,[[(0,0),(46,0),(46,48),(0,48)]],[],[(17,12.5,10.6),(17,35.5,10.6),(33,24,5.2)]),ppm*1.2,81,4.6,.9,.28,None,gap=.35),(.039,.0095,0),.046,th&(xs>.017),depth=.012,cosmin=.25); engrave(t,s,2.2e-4,G); rr=np.minimum(np.hypot(xs-.033,z-.0115),np.hypot(xs-.033,z+.0115)); nanako(t,th*(xs>.017)*ss(.0104,.0100,rr),xs,z,.00072,1.1e-4,G); engrave(t,th*(xs>.017)*ss(.0003,.00015,np.abs(rr-.0106)),2e-4,G)
    s=both(t,scroll(region(86,44,ppm*1.2,[[(0,0),(86,0),(86,44),(0,44)]]),ppm*1.2,82,4.2,.9,.28,None,gap=.35),(.189,.0072,0),.086,ch,depth=.014,cosmin=.25); engrave(t,s,2.2e-4,G)
    engrave(t,th*(xs<.0132)*(xs>.0045)*ss(.10,.04,np.abs(((z/.0062)+np.abs(xs-.0088)/.0088*.5)%1-.5)),1.8e-4,G)
    md=Pt('medallion'); r=np.hypot((xs-.100)/1.22,z*1.0); a_=np.arctan2(z,(xs-.100)/1.22); nanako(t,md*ss(.0066,.0070,r)*ss(.0132,.0128,r),xs,z,.00072,1.2e-4,G); engrave(t,md*ss(.0003,.00015,np.abs(r-.0136)),2e-4,G); engrave(t,md*(r>.0138)*ss(.16,.06,np.abs((a_*30/np.pi)%1-.5)),1.4e-4,G)
    t.P=P0; lb=Pt('(lug_band|throat_lip)$'); engrave(t,lb*ss(.14,.05,np.abs(((z/.0034)+xs/.0045)%1-.5)),1.7e-4,G); cu=Pt('chape_curl'); S_,A_=polycoord(t,cu,[np.stack([gen.tp[:,0],gen.tp[:,0]*0,gen.tp[:,1]],1)/1e3]); q1=((S_/.0052)+A_/np.pi*1.5)%1-.5; q2=((S_/.0052)-A_/np.pi*1.5)%1-.5; engrave(t,cu*np.maximum(ss(.10,.04,np.abs(q1)),ss(.10,.04,np.abs(q2))),1.9e-4,G); t.H+=Pt('curl_ball')*(np.sin(np.arctan2(Y,X-t.P[Pt('curl_ball')].mean(0)[0] if Pt('curl_ball').any() else X)*10)*1.4e-4)
    tc=Pt('tassel_cap'); sv=(X*.8+Z*.6); engrave(t,tc*ss(.14,.05,np.abs((sv/.0024)%1-.5)),1.6e-4,G)
    # silk : twisted crimson and gold cord, soft tassel strands
    sk=M('silk'); cord=Pt('(cord_|tail_)'); S_,A_=polycoord(t,sk,[np.asarray(q)/1e3 for q in gen.CORDS]); rope(t,sk,S_,A_,(.36,.012,.018),.0046,3,2.2e-4); st=np.floor((S_/.0046*2*np.pi+A_)*3/2/np.pi)%3; t.lay(cord*(st==0)*.9*ss(.1,.4,np.abs(np.sin((S_/.0046*2*np.pi+A_)*1.5))),(.62,.38,.10),.42,0,name='gold_thread'); t.R-=sk*.28; ts=Pt(r'tassel_\d_'); t.lay(ts*ss(.5,.8,sn(30,3,25))*.4,(.52,.035,.035),.45,name='silk_sheen'); kn=Pt('knot|cord_loops'); t.lay(kn*(np.sin((X+Y+Z)*2*np.pi/.0024)>.75)*.7,(.62,.38,.10),.42,name='gold_thread')
    t.lay(sk*ss(.55,.85,sn(9,4,26)+t.crev*.2)*.4,(.075,.006,.008),.75,name='hand_grime')
    hand=t.near((.06,0,-.09),.05); dirty=np.ones(t.n,f32)
print('base %.1f'%(time.time()-t0),flush=True)
G2=(.13,.060,.022); t.lay(go*ss(.35,.9,t.crev+t.occ*.4+(sn(30,4,30)-.5)*.5)*.7,G2,.5,.8,name='patina'); t.lay(si*ss(.4,.9,t.crev+(sn(24,4,31)-.5)*.7)*.7,(.055,.048,.044),.5,.8,name='tarnish'); scratch(t,go|si,.38,None,620,2,6,.80,1,.24,1.1e-5); nicks(t,go,.30,95,5,2.2e-4); t.lay((go|si)*ss(.5,.85,t.edge+(sn(40,3,32)-.5)*.4)*.55,(.98,.76,.40) if setn=='dagger' else (.96,.74,.40),.17,1,name='edge_polish')
if setn=='dagger': scratch(t,M('jade'),.22,(.40,.50,.36),700,4,5,.83,0,.3,8e-6)
gems=M('ruby','emerald').astype(f32); cl=dirty*(1-gems*.75); t.lay(hand*cl*ss(.45,.75,sn(14,4,33)+t.crev*.2)*.25,(.030,.020,.012),.36,name='hand_grime'); t.smudges(cl,.07); t.grime(cl,.80,(.020,.013,.008),.62); t.dust(cl,.16,(.28,.24,.18))
t.save(out,'Dagger_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
