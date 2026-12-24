import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wtex import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=61 if setn=='head' else 67); t.rescale(1.6); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; H=.345
RS=((0,-1,0),(0,0,1)); LS=((0,1,0),(0,0,1)); W='#fff'; ppm=20 if t.S>2000 else 11; mir=lambda a:a.transpose(Image.FLIP_LEFT_RIGHT)
sf=M('steel_forged'); iron(t,M('iron'),rust=.45,wear=.55); iron(t,sf,(.105,.103,.102),.42,hammer=1.0,rust=.26,wear=.62,seed=3,f=34); bright(t,M('steel'),(.44,.43,.41),.30); bright(t,M('brass'),(.66,.43,.16),.30)
GOLD=(.80,.50,.17)
if setn=='head':
    t.base(M('oak'),(.13,.075,.035),.6)
    cut=lambda s,d=4e-4:engrave(t,s,d)
    # head block : scroll engraved cheeks round the rosette, inlaid line frame
    for s_,o,sd in((-1,RS,5),(1,LS,6)):
        g=scroll(region(48,58,ppm,[[(0,0),(48,0),(48,58),(0,58)]],[],[(24,29,15.6)]),ppm,sd,7.6,1.4,.42,(1.0,.6),gap=.5); s=samp(t,g if s_<0 else mir(g),(H,s_*.028,0),*o,.048,m=Pt('head_block'),depth=.002,cosmin=.8); cut(s,4.2e-4)
        r=np.hypot(X-H,Z); ln=Pt('head_block')*(np.abs(t.N[:,1])>.8)*(Y*s_>0); inlay(t,ln*ss(.0005,.0003,np.abs(r-.0166)),GOLD)
    # top and bottom of the block behind the neck
    rm=Pt('head_rims'); d=np.minimum(np.abs(np.abs(Y)-.0235),np.abs(np.abs(Z)-.0285)); fr=rm*(np.abs(t.N[:,0])>.8)*(np.maximum(np.abs(Y)/.0235,np.abs(Z)/.0285)<1.03); cut(fr*ss(.0008,.0005,d),3e-4)
    # hammer : braid bands round the drum and a gold rune on each flat
    dr=Pt('hammer$'); an=np.arctan2(Y,X-H); u=an*.035; side=np.abs(t.N[:,2])<.5
    for zc in(.0795,.0945):
        h,ma=braid(u,Z-zc,2*np.pi*.035/14,.0014,.00095); f=dr*side*ss(.0030,.0027,np.abs(Z-zc)); t.H+=f*(h-1)*5.5e-4; t.lay(f*(1-ma)*.85,(.012,.011,.010),.65,name='engraving'); t.lay(f*ma*ss(.5,.95,h)*.6,(.46,.45,.43),.26,1)
    seq=['r','a','u','h','n','d','g','f']
    for k in range(8):
        a=k*math.pi/4; n=(math.cos(a),math.sin(a),0); s=samp(t,runes(13,13,[seq[k]],ppm*1.5,1.1,10),(H+n[0]*.0335,n[1]*.0315,.1145),n,(0,0,1),.0095,m=dr,depth=.008,cosmin=.80); t.H-=s*2.2e-4; t.lay(s,GOLD,.26,1,name='gold_inlay')
    # striking face : peened bright, bruised, chipped corners
    wf=Pt('waffle'); c,ci=t.cells(90,71); t.H-=wf*ss(.45,.15,c)*(ci>.35)*3.5e-4; tip=wf*ss(.126,.1305,Z+(sn(40,3,72)-.5)*.004); t.lay(tip*.9,(.50,.49,.47),.24,1,name='edge_polish'); t.lay(wf*ss(.127,.1235,Z)*.7,(.035,.028,.022),.7,.3,name='grime')
    # langets : engraved border following the wave, rune row in gold between the rivets
    lg=Pt('langet_[rl]$'); wv=lambda x:(.0124*(1-.30*x)+.0013*np.sin(x*np.pi*5)); uu=np.clip((.311-X)/.265,0,1); dd=wv(uu)-np.abs(Z); f=lg*(np.abs(t.N[:,1])>.85)*(uu<.93); cut(f*np.maximum(ss(.0004,.0002,np.abs(dd-.0026)),ss(.0003,.0001,np.abs(dd-.0034))),3e-4)
    words=[['t','h','u','n'],['r','a','g','.'],['h','a','l','f'],['b','r','u','k']]
    for s_,o in((-1,RS),(1,LS)):
        for j,(a_,b_) in enumerate([(288,238),(238,184),(184,128),(128,72)]):
            w_=(a_-b_-13)/1e3; s=samp(t,runes(w_*1e3,11,words[j if s_<0 else 3-j],ppm*1.5,.95,8.6),((a_+b_)/2e3,s_*.0194,0),*o,w_,m=lg,depth=.003,cosmin=.8); t.H-=s*2e-4; t.lay(s*ss(.28,.42,sn(60,4,73)+.10),GOLD,.26,1,name='gold_inlay')
    lt=Pt('langet_[tb]$'); u2=np.clip((.311-X)/.170,0,1); dd=.0094*(1-.3*u2)+.0013*np.sin(u2*np.pi*5)-np.abs(Y); f=lt*(np.abs(t.N[:,2])>.85)*(u2<.93); cut(f*ss(.0004,.0002,np.abs(dd-.0022)),3e-4)
    for z_ in(-1,1):
        for a_,b_ in((290,232),(232,176)): h,ma=braid(X-a_/1e3,Y,.0085,.0021,.0011); f2=lt*(Z*z_>0)*(np.abs(t.N[:,2])>.85)*(X<(a_-7)/1e3)*(X>(b_+7)/1e3)*ss(.0038,.0034,np.abs(Y)); t.H+=f2*(h-1)*4e-4; t.lay(f2*(1-ma)*.8,(.012,.011,.010),.65,name='engraving')
    # beak and spike : ground bevels with file lines, tempered tips, worn points
    bs=Pt('beak$|spike$'); L=np.where(Pt('beak$'),-Z,X-H); g=fb(np.stack([L,(X+Z)*.7,Y],1),(1500,40,40),2,74); t.lay(bs,np.array([.27,.265,.26],f32)*(.75+.5*g)[:,None],.33+(g-.5)*.2,1); t.H+=bs*(g-.5)*3e-5
    q=ss(.10,.165,L)+(sn(20,4,75)-.5)*.35; t.lay(bs*ss(.1,.4,q)*ss(1.,.6,q)*.55,(.24,.15,.075),.30,1,name='heat_tint'); t.lay(bs*ss(.5,.8,q)*ss(1.3,.9,q)*.5,(.10,.075,.15),.30,1,name='heat_tint'); t.lay(bs*ss(.45,.8,t.edge+sn(40,3,76)*.35)*.9,(.52,.51,.49),.20,1,name='edge_polish')
    c,ci=t.cells(70,77); nk=ss(.22,.08,c)*(ci>.55)*t.edge*sf; t.H-=nk*7e-4; t.lay(nk*.7,(.45,.44,.42),.28,1,name='nicks')
    # flutes on the rosettes
    ro=Pt('side_rosettes'); a=np.arctan2(Z,X-H); t.H+=ro*np.cos(a*24)*1.2e-4*(np.hypot(X-H,Z)>.0105)
else:
    ok=M('oak'); OAK=[(0,(.200,.125,.060)),(.3,(.135,.078,.036)),(.6,(.078,.042,.019)),(1,(.026,.014,.007))]
    wood(t,ok,(1,0,0),(0,0,1),(0,0,0),OAK,ring=.0030,rough=.48,seed=5,fig=.35,pore=1.4,relief=8e-5)
    # rune band burnt into the bare haft and notch tallies
    for s_,o in((-1,RS),(1,LS)): 
        im=runes(88,13,list('hrafn.') +['b','r','k'],ppm*1.4,1.1,10); s=samp(t,im,(-.040,s_*.0145,0),*o,.088,m=ok,depth=.004,cosmin=.8); b=samp(t,im.filter(ImageFilter.GaussianBlur(14)),(-.040,s_*.0145,0),*o,.088,m=ok,depth=.004,cosmin=.8); t.lay(b*.6,(.022,.010,.005),.6,name='brand_burn'); t.lay(s*.93,(.006,.004,.003),.75,add_h=-5e-4,name='brand_burn')
    # leather grip : wound strip, tooled lines, sweat-dark hand zone, cord grooves
    le=M('leather'); leather(t,le,(.085,.034,.015),.48); ld=M('leather_dark'); leather(t,ld,(.042,.022,.012),.6,seed=9); hz=np.exp(-((X+.29)/.07)**2)
    an=np.arctan2(Z,Y); ph=(X+.430)/.020-an/(2*np.pi); f=ph-np.floor(ph); e1=np.minimum(f,1-f); t.H+=le*(ss(0,.12,e1)*6e-4); t.lay(le*ss(.14,.02,e1)*.7,(.014,.007,.004),.75,name='wrap_seams'); 
    st=le*ss(.012,.006,np.abs(e1-.20))*(np.abs((an*.019/.0042)%1-.5)<.32); t.lay(st*.85,(.34,.25,.13),.75,add_h=2.5e-4,name='stitches'); lz=(np.abs(((f-.5)*.020/.0050+an*.019/.0050)%1-.5)<.055)|(np.abs(((f-.5)*.020/.0050-an*.019/.0050)%1-.5)<.055); t.lay(le*lz*(np.abs(f-.5)<.24)*.65,(.020,.009,.005),.6,add_h=-2.6e-4,name='tooling'); t.lay(le*hz*ss(.35,.65,sn(12,4,78))*.45,(.030,.014,.008),.28,name='hand_polish')
    # cords
    cd=M('cord_dark'); hc=[np.asarray(gen.hc)/1e3]; S_,A_=polycoord(t,cd,[hc[0][::2]]); rope(t,cd,S_,A_,(.10,.062,.034),.0052,2,2.2e-4)
    cl=M('cord_linen'); rope(t,cl,an*.020,(np.where(X<-.3,(X+.437),(X+.181))/.00325)*6.283,(.30,.215,.115),.0050,2,2e-4)
    # rondel : rays and gold ring, pommel : braid and engraved facets
    ro=Pt('rondel$'); r=np.hypot(Y,Z); a=np.arctan2(Z,Y); fl=ro*(np.abs(t.N[:,0])>.7); ry=np.abs((a*36/(2*np.pi))%1-.5)*2; engrave(t,fl*ss(.10,.03,1-ry)*(r>.0245)*(r<.0285),3e-4); engrave(t,fl*np.maximum(ss(.0005,.0003,np.abs(r-.0240)),ss(.0005,.0003,np.abs(r-.0290))),3e-4); inlay(t,fl*ss(.0007,.0005,np.abs(r-.0395)),GOLD)
    dd=np.abs(((a*12/(2*np.pi)))%1-.5)*2; engrave(t,fl*ss(.14,.05,np.hypot((dd)*.5,(r-.0330)/.02*0+0))*(r>.030)*(r<.0385)*0,2e-4)
    po=Pt('pommel$'); zz=-.447-X; h,ma=braid(a*.027,X+.4735,2*np.pi*.027/12,.0030,.0013); f=po*ss(.0062,.0058,np.abs(X+.4735))*(r>.021); near_=0; t.H+=f*(h-1)*5e-4; t.lay(f*(1-ma)*.85,(.012,.011,.010),.65,name='engraving'); t.lay(f*ma*ss(.5,.95,h)*.6,(.46,.45,.43),.26,1); inlay(t,po*np.maximum(ss(.0005,.0003,np.abs(X+.4662)),ss(.0005,.0003,np.abs(X+.4808))),GOLD)
    for xc in(.024,-.104):
        b=Pt('band_[ab]$'); h,ma=braid(a*.019,X-xc,2*np.pi*.019/9,.0032,.0014); f=b*ss(.0060,.0056,np.abs(X-xc)); t.H+=f*(h-1)*4.5e-4; t.lay(f*(1-ma)*.85,(.012,.011,.010),.65,name='engraving'); t.lay(f*ma*ss(.5,.95,h)*.55,(.42,.41,.39),.28,1)
    kn=Pt('band_[ab][12]|ferrule'); t.H+=kn*np.cos(a*40)*1.6e-4
    bn=M('bone'); bone(t,bn,axis=(0,0,1)); tp=Pt('claw|fang'); t.lay(tp*ss(-.084,-.112,Z)*.8,(.045,.030,.020),.30); br=Pt('beads_bone'); t.H-=br*ss(.0004,.0002,np.abs((Z*1e3)%3-1.5)/1e3)*3e-4; t.lay(br*ss(.0004,.0002,np.abs((Z*1e3)%3-1.5)/1e3)*.85,(.03,.018,.01),.6)
    woodwear(t,ok,(.24,.155,.078),.45,5,.45)
print('base %.1f'%(time.time()-t0),flush=True)
mt=sf|M('iron','steel','brass'); scratch(t,mt,.42,None,520,1,6,.80,1,.28); specks(t,sf|M('steel'),.45,140); patina(t,M('brass'),.75,(.095,.052,.020)); t.lay(M('brass')*ss(.62,.78,sn(26,4,92)+t.crev*.35)*.5,(.07,.17,.11),.8,.1,name='verdigris'); t.lay(M('brass')*ss(.35,.8,t.edge+sn(40,3,79)*.3)*.7,(.86,.60,.26),.22,1,name='edge_polish')
rj=ss(.55,.78,sn(34,5,80)+t.crev*.34)*(sf|M('iron')); t.rust(rj*.55,.05,h=5e-5)
scratch(t,M('leather','leather_dark','bone'),.40,None,420,3,4,.81); t.lay(M('leather','leather_dark')*ss(.45,.85,t.edge*(.5+.9*sn(40,4,93)))*.6,(.20,.105,.052),.55,name='scuffs')
t.smudges(1,.12); t.grime(1,1.0,(.017,.012,.008),.70); d=ss(.66,.80,sn(24,5,94)+t.crev*.32); t.lay(d*.38,np.array([.10,.072,.046],f32)*(.6+.8*sn(220,3,95))[:,None],.93,0,name='dried_mud'); t.M*=1-.35*d
t.dust(1.,.26,(.27,.225,.165))
t.save(out,'WarHammer_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
