import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wtex import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=21); t.rescale(2.5); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise
ZB,ZC=.118,.1045; RS=((0,-1,0),(0,0,1)); LS=((0,1,0),(0,0,1)); W='#efe9dc'
steel=M('steel'); bl=M('blued'); ca=M('casehard')
# 1 finishes -----------------------------------------------------------------------
muzzle=ss(.165,.212,X); holster=.10*muzzle+.07*Pt('cylinder$')+.06*Pt('latch')
wst=blued(t,bl,wear=.46,bias=holster); casehard(t,ca,wear=.42,k=1.15); bright(t,steel,(.47,.46,.44),.27)
t.lay(Pt('hammer|trigger$')*steel*.55,ramp(t.warp(9,.08,2,5).noise(14,3,6),[(.3,(.42,.33,.20)),(.45,(.30,.15,.09)),(.55,(.11,.09,.22)),(.7,(.12,.20,.32))]),.28,1)
bright(t,M('brass'),(.76,.50,.19),.24); bright(t,M('gold'),(.90,.59,.22),.20); t.base(M('lead'),(.33,.33,.35),.45,1,var=.2,grain=3e-5); t.base(M('sightblack'),(.022,.022,.024),.55,.4,grain=5e-5)
t.base(M('insert_red'),(.62,.035,.012),.28); t.base(M('white_paint'),(.75,.74,.70),.5)
# walnut grips: grain follows the grip axis
ga=np.array([.36,0,1.],f32); GR=M('walnut')
wood(t,GR&(Y<0),ga,(1,0,0),(-.045,0,.045),WALNUT,ring=.0034,rough=.30,seed=1,fig=.9); wood(t,GR&(Y>0),ga,(1,0,0),(-.045,0,.045),WALNUT,ring=.0034,rough=.30,seed=2,fig=.9)
# 2 engraving ----------------------------------------------------------------------
import importlib.util
FR=[(63,134.4),(-14,134.4),(-20,132.4),(-23.2,127.5),(-25,121.5),(-31,117.6),(-38,113.6),(-42.6,108),(-43,102.5),(-40.4,97.5),(-32,89.5),(-23,85.6),(-17.5,80),(-14.5,72.6),(-6,71.2),(20,70.8),(33,71.2),(42,73.2),(49.5,77),(55.5,82.4),(60,89),(62.4,95),(63,100)]
ox,oz=-46,137; ppm=26 if t.S>2000 else 16; fx=lambda p:[(x-ox,oz-z) for x,z in p]
win=fx([(-2.2,128.6),(47,128.6),(47,80.6),(-2.2,80.6)])
cr=[(-33.5,105.5,3.6),(-20,111,3.6),(-6.5,77,3.6),(43.5,78.2,3.5),(-26.5,97.5,2.0),(-3.5,84.6,2.0)]; cl=[(-20,107,3.6),(14,75.6,3.6),(43.5,78.2,3.5),(-26.5,97.5,2.0),(-3.5,84.6,2.0)]
shield=fx([(-14.5,126),(-1.6,126),(-1.6,82.6),(-14.5,82.6)])
regR=region(112,69,ppm,[fx(FR)],[win,shield],[(x-ox,oz-z,r) for x,z,r in cr]); sR=scroll(regR,ppm,3,6.2,.9,.20,(.9,.26))
latch=fx([(-32,113.5),(-16,113.5),(-16,101),(-32,101)]); regL=region(112,69,ppm,[fx(FR)],[win,shield,latch],[(x-ox,oz-z,r) for x,z,r in cl]); sL=scroll(regL,ppm,8,6.2,.9,.20,(.9,.26))
cen=(ox+56)/1e3,(oz-34.5)/1e3; fm=(Pt('frame$|side_plate|crane$')&(np.abs(t.N[:,1])>.85)).astype(f32)
eR=samp(t,sR,(cen[0],-.0098,cen[1]),*RS,.112,m=fm*(Y<0),depth=.002); eL=samp(t,sL.transpose(Image.FLIP_LEFT_RIGHT),(cen[0],.0096,cen[1]),*LS,.112,m=fm*(Y>0),depth=.002); engrave(t,np.maximum(eR,eL),2.0e-4)
# recoil shield lobes and the frame ring
for s_,o in((-1,RS),(1,LS)):
    a=scroll(region(13,38,ppm,[[(.6,.6),(12.2,3),(12.2,35),(.6,37.4)]]),ppm,12+s_,3.4,.8,.20,(.7,.24)); engrave(t,samp(t,a if s_<0 else a.transpose(Image.FLIP_LEFT_RIGHT),(-.0080,s_*.018,ZC),*o,.013,m=Pt('recoil'),depth=.012,cosmin=.3),1.8e-4)
    a=scroll(region(34,14,ppm,[[(0,0),(27,0),(34,7),(27,14),(0,14)]]),ppm,20+s_,3.4,.8,.20,(.8,.24)); engrave(t,samp(t,a if s_<0 else a.transpose(Image.FLIP_LEFT_RIGHT),(.0845,s_*.010,ZB-.001),*o,.034,m=Pt('barrel$'),depth=.008),1.7e-4)
    a=scroll(region(24,12,ppm,[[(5,0),(24,0),(24,12),(5,12),(0,6)]]),ppm,24+s_,3.0,.8,.20,(.8,.24)); engrave(t,samp(t,a if s_<0 else a.transpose(Image.FLIP_LEFT_RIGHT),(.190,s_*.010,ZB-.001),*o,.024,m=Pt('barrel$'),depth=.008),1.7e-4)
# cylinder lands: a small panel between the flutes, and bands
for i in range(6):
    an=math.radians(30+60*i); n=(0,math.cos(an),math.sin(an)); a=scroll(region(29,8.4,ppm,[[(0,4.2),(4,0),(29,0),(29,8.4),(4,8.4)]]),ppm,40+i,2.6,.7,.19,(.55,.22)); engrave(t,samp(t,a,(.0245,n[1]*.022,ZC+n[2]*.022),n,(0,-n[2],n[1]),.029,m=Pt('cylinder$'),depth=.003),1.7e-4)
cy=Pt('cylinder$')&(np.hypot(Y,Z-ZC)>.0212); lin=lambda c,w:ss(w,w*.6,np.abs(X-c)); g=np.maximum(lin(.0415,.00016),lin(.0422,.00016)); inlay(t,cy*np.maximum(g,lin(.0068,.0002)))
br=Pt('barrel$')&(np.hypot(Y,Z-ZB)<.0109)&(np.abs(t.N[:,0])<.4)&(Z<ZB+.0095)&(Z>ZB-.0062); inlay(t,br*np.maximum(lin(.0692,.00028),np.maximum(lin(.1034,.00028),lin(.2028,.0002))))
# rib and rear strap serrations, hammer jewelling
rib=(Pt('barrel$')&(t.N[:,2]>.9)&(Z>ZB+.0155))|(Pt('top_strap_flute')&(t.N[:,2]>.8)); tr=np.abs(((X/.0011)%1)-.5)*2; t.H+=rib*(np.abs(Y)<.0036)*(tr-1)*3.2e-4; t.lay(rib*(np.abs(Y)<.0036)*ss(.45,.1,tr)*.7,(.010,.010,.012),.6)
q=np.stack([X*1e3/2.2,Z*1e3/2.2],1); fr=q-np.floor(q)-.5; r=np.hypot(*fr.T); hm=Pt('hammer$|firing')&(np.abs(t.N[:,1])>.8); t.lay(hm*(.5+.5*np.sin(r*46))*.35,t.C*1.5,.2); t.H+=hm*np.sin(r*46)*5e-6
rs=Pt('ramp|sight_ramp'); sl=(X*.95+Z*.3)/.0010%1; t.H+=rs*(np.abs(t.N[:,0])<.95)*(t.N[:,2]>.25)*(np.abs(sl-.5)*2-1)*2.2e-4
# 3 lettering ----------------------------------------------------------------------
def cutt(a,c,o,wd,rx,gold=False,**k):
    s=samp(t,a.im,c,*o,wd,m=Pt(rx),**{'depth':.006,**k}); inlay(t,s,h=2e-5) if gold else engrave(t,s,1.7e-4)
a=Art(74,9,30); a.text(37,4.5,'HARROWGATE  .44  FRONTIER',7.6,W); cutt(a,(.146,-.0100,ZB-.0006),RS,.060,'barrel$',True,depth=.004)
a=Art(74,9,30); a.text(37,4.5,'HARROWGATE ARMS WORKS',7.2,W); cutt(a,(.146,.0100,ZB-.0006),LS,.060,'barrel$',depth=.004)
a=Art(40,6,40); a.text(20,3,'.44 HRG MAGNUM  6 IN.',4.6,W,'BarlowCondensed-Medium'); cutt(a,(.1735,-.0072,ZB-.0125),RS,.036,'barrel$'); 
a=Art(40,6,40); a.text(20,3,'PROVED 1200 BAR',4.6,W,'BarlowCondensed-Medium'); a.poly([(3,1),(5.6,3),(3,5),(.6,3)],W); cutt(a,(.1735,.0072,ZB-.0125),LS,.034,'barrel$')
a=Art(26,4,50); a.text(13,2,'HG 440 1187',3.4,W,'ShareTechMono'); cutt(a,(.0265,-.0096,.0743),RS,.019,'frame$',True,depth=.002)
# medallion : a harrow star in a ring of dots
a=Art(26,26,40); a.circ(13,13,11.8,outline=W,lw=.6)
for i in range(28): a.circ(13+10.2*math.cos(i*math.pi/14),13+10.2*math.sin(i*math.pi/14),.42,W)
for i in range(8):
    an=i*math.pi/4; r_=8.4 if i%2==0 else 5.6; P_=lambda r,d:(13+r*math.cos(an+d),13+r*math.sin(an+d)); a.poly([P_(r_,0),P_(2.6,.39),(13,13)],W); a.line([P_(r_,0),P_(2.6,-.39)],W,.35)
a.circ(13,13,1.7,(0,0,0,0),W,.5)
for s_,o in((-1,RS),(1,LS)): s=samp(t,a.im,(-.0296,s_*.013,.0772),*o,.0118,m=Pt('medallion'),depth=.002); t.H+=s*3.2e-4; t.lay(Pt('medallion')*(1-s)*(np.abs(t.N[:,1])>.8)*.72,(.055,.030,.012),.5)
# case head stamps
for i in range(6):
    an=math.pi/2+i*math.pi/3; a=Art(14,14,30); [a.text(7+5.1*math.cos(b),7+5.1*math.sin(b),c,2.2,W) for b,c in zip(np.linspace(0,2*math.pi,9)[:-1],'HRG.44M*')]; engrave(t,samp(t,a.im,(-.00125,.0135*math.cos(an),ZC+.0135*math.sin(an)),(-1,0,0),(0,0,1),.0134,m=Pt('case_'),depth=.0006),1.4e-4)
# 4 checkering ---------------------------------------------------------------------
zz=Z*1e3; cxx=np.interp(zz,[2,20,36,52,66,78,90],[-51,-47.9,-43.3,-37.9,-33,-29.5,-27.8])/1e3; ax=(Z-.045)*1.06; rad=np.arctan2((X-cxx),np.abs(Y))*.0165
bd=np.interp(zz,[5.5,9,20,36,52,63,67.5],[0,9.8,12.6,12.4,11.4,8.6,0])/1e3-np.abs(rad+0)                       # distance inside the panel
dm=np.minimum(bd,np.minimum(np.hypot(X+.0398,Z-.046)-.0066,np.hypot(X+.0296,Z-.0772)-.0085)); dm=np.where((zz>5.5)&(zz<67.5),dm,-1)
ck=ss(0,.00012,dm)*GR; hand=ss(.35,.7,sn(7,3,61)+(.045-np.abs(Z-.05))*4); checker(t,ck,ax,rad,.00135,33,3.0e-4,worn=hand*.8)
bo=GR*(ss(.0016,.0014,-dm)*ss(.0005,.0007,-dm)); t.H-=bo*2.2e-4; t.lay(bo*.75,(.020,.010,.005),.7,name='checker_cuts'); l2=GR*ss(.0030,.0028,-dm)*ss(.0024,.0026,-dm); t.H-=l2*1.6e-4; t.lay(l2*.6,(.020,.010,.005),.7)
t.lay(GR*(1-ck)*ss(.35,.65,sn(5,4,62))*.25,rough=.20)
# dents, dings and raw edges in the wood
c,ci=t.cells(20,63); d=ss(.16,.06,c)*(ci>.60)*GR; t.H-=d*3.2e-4; t.lay(d*.45,(.035,.016,.007),.5,name='dents')
e=GR*t.edge*(.4+.9*sn(40,4,64)); t.lay(ss(.45,.8,e)*.6,(.21,.105,.045),.5,name='edge_polish')
scratch(t,GR,.40,(.20,.10,.045),330,7,rough=.5)
print('base %.1f'%(time.time()-t0),flush=True)
# 5 metal wear ---------------------------------------------------------------------
mt=bl|ca|steel|M('brass','gold','lead','sightblack')
scratch(t,bl,.30,(.24,.235,.23),420,1,5,.81,1,.28); scratch(t,ca|steel,.45,None,420,2,5,.80,1,.26); scratch(t,M('brass','gold','sightblack'),.5,None,500,4)
# cylinder drag line at the stop notches, holster rub on the barrel flanks
dr=Pt('cylinder$')*lin(.0082,.0016)*(np.hypot(Y,Z-ZC)>.0213)*ss(.30,.60,sn(60,3,65,sq=(1,.12,.12))+.12); t.lay(dr*.85,(.50,.49,.47),.22,1,name='drag_line')
hr=bl*ss(.55,.75,sn(120,3,66,sq=(.03,1,1))*.7+sn(6,3,67)*.4+.18*muzzle)*(np.abs(t.N[:,1])>.5)*(.35+.65*muzzle); t.lay(hr*.55,(.30,.29,.28),.30,1,name='holster_wear')
sc=Pt('.*screw'); t.lay(sc*ss(.4,.7,t.edge+sn(80,3,68)*.4)*.7,(.62,.61,.58),.2,1)
# burnt powder around the cylinder gap, muzzle and cylinder face
gap=np.exp(-((X-.0455)/.006)**2)*ss(.080,.128,Z)*(ca|bl|steel); fc=Pt('cylinder$|bullet')*ss(.0425,.0440,X); mz=ss(.2095,.2122,X); so=np.clip(gap*.95+fc*.75+mz*.75,0,1)*ss(.22,.62,sn(38,4,69)+.18); t.lay(so*.88,(.012,.011,.011),.72,.2,name='soot')
specks(t,bl,.10,170); specks(t,steel,.35,170,3); specks(t,ca,.15,170,5)
patina(t,M('brass','gold'),.55,(.12,.062,.024)); patina(t,M('lead'),.5,(.07,.07,.075))
t.smudges(1,.10); t.grime(1,.85,(.014,.011,.008),.62); t.oil([((-.02,-.0098,.098),.016,.012),((.044,-.0098,.079),.012,.01),((-.024,.0098,.101),.014,.01)],mt.astype(f32),.55)
t.lay(ca*t.crev*.25,(.02,.014,.01),.4); lint=ss(.62,.72,sn(330,2,70))*t.crev; t.lay(lint*.35,(.30,.26,.20),.9,name='dust'); t.dust(1.,.16,(.30,.26,.20))
t.save(out,'Revolver_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
