import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wtex import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=41 if setn=='tiller' else 47); t.rescale(1.5); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise
RS=((0,-1,0),(0,0,1)); LS=((0,1,0),(0,0,1)); W='#efe9dc'; ppm=24 if t.S>2000 else 13; mir=lambda a:a.transpose(Image.FLIP_LEFT_RIGHT)
LINEN=(.36,.255,.135); mm=lambda p:np.asarray(p)/1e3
iron(t,M('iron'),rust=.42,wear=.55); bright(t,M('steel'),(.40,.39,.37),.32); bright(t,M('brass'),(.62,.40,.15),.33)
if setn=='tiller':
    wd=M('walnut'); 
    for s_,sd in((-1,5),(1,6)): wood(t,wd&(Y*s_>=0),(1,0,.03),(0,0,1),(-.05,0,.08),WALNUT,ring=.0052,rough=.40,seed=sd,fig=.8)
    # relief carving on both flanks of the butt, a carved border and chip-carved triangles ahead of the lock
    reg=region(150,62,ppm,[[(0,10),(20,6),(75,2),(150,0),(150,50),(75,46),(40,53),(0,61)]]); 
    for s_,o,sd in((-1,RS,51),(1,LS,52)):
        a=scroll(reg,ppm,sd,13.,2.2,.62,(1.6,.7),gap=.8); a=a if s_<0 else mir(a); s=samp(t,a,(-.3150,s_*.021,.0740),*o,.150,m=wd,depth=.012,cosmin=.45)
        fld=samp(t,Image.merge('RGBA',[reg]*4) if s_<0 else mir(Image.merge('RGBA',[reg]*4)),(-.3150,s_*.021,.0740),*o,.150,m=wd,depth=.012,cosmin=.45)
        t.H-=s*6.5e-4; t.lay(s*.85,(.012,.006,.003),.7,name='carving'); t.lay(fld*(1-s)*.35,t.C*1.25+.004,.32,name='hand_polish')
    side=np.abs(t.N[:,1])>.5
    # line borders that run the length of the tiller
    for z0 in(.0685,.0975):
        d=np.abs(Z-z0); g=wd*side*ss(.0007,.0004,d)*((X>.012)&(X<.25)); t.H-=g*4e-4; t.lay(g*.8,(.012,.006,.003),.7,name='carving')
    u=(X-.05)/.0068; tri=np.abs(u%1-.5)*2; k=wd*side*((X>.088)&(X<.25)); q=(Z-.0985)/.0045; ch=k*((q>0)&(q<1))*ss(0,.08,(1-tri)-q); t.H-=ch*(1-np.abs(tri-.5))*7e-4; t.lay(ch*.55,(.018,.009,.004),.65,name='carving')
    top=wd*(t.N[:,2]>.6)*(X<-.11); s=samp(t,scroll(region(150,24,ppm,[[(0,12),(12,2),(138,2),(150,12),(138,22),(12,22)]]),ppm,57,8.,1.6,.5,(1.2,.6),gap=.6),(-.300,0,.100),(0,0,1),(0,1,0),.150,m=top,depth=.016); t.H-=s*5e-4; t.lay(s*.85,(.012,.006,.003),.7,name='carving')
    # bone : scrimshaw hunt panel, track plates with a ruler of rings, nut
    bone(t,M('bone'))
    for s_,o,n in((-1,RS,'r'),(1,LS,'l')):
        r_=region(96,18,ppm,[[(1,1),(95,1),(95,17),(1,17)]],[[(37,9),(48,1.5),(59,9),(48,16.5)]]); a=scroll(r_,ppm,60+s_,6.6,1.2,.30,(.7,.35)); a=a if s_<0 else mir(a); s=samp(t,a,(.166,s_*.0226,.086),*o,.0965,m=Pt('inlay_'+n),depth=.003); t.H-=s*2.0e-4; t.lay(s*.92,(.018,.012,.008),.6,name='scrimshaw')
        a=Art(22,15,30); R_=lambda r,d:(11+r*math.cos(d),7.5+r*math.sin(d))   # a small boar-spear star
        for i in range(8): an=i*math.pi/4; r1=6.8 if i%2==0 else 4.4; a.poly([R_(r1,an),R_(1.9,an+.39),(11,7.5)],W); a.line([R_(r1,an),R_(1.9,an-.39)],W,.3)
        a.circ(11,7.5,7.2,outline=W,lw=.3); s=samp(t,a.im,(.166,s_*.0226,.086),*o,.0205,m=Pt('inlay_'+n),depth=.003); t.H-=s*2e-4; t.lay(s*.92,(.018,.012,.008),.6,name='scrimshaw')
    tk=Pt('track_'); x5=np.abs((X/.005)%1-.5)*2; l=ss(.93,.97,x5)*(np.abs(np.abs(Y)-.0096)<.0026); z=np.abs(((X+(np.abs(Y)-.0096)*2)/.005)%1-.5)*2; l=np.maximum(l,ss(.93,.97,z)*(np.abs(Y)>.0096)); t.lay(tk*l*.85,(.03,.018,.010),.6,add_h=-1.2e-4,name='scrimshaw')
    nt=Pt('nut$')&(np.abs(t.N[:,1])<.4); an=np.arctan2(Z-.103,X+.004); t.lay(nt*ss(.3,.7,sn(200,2,81,sq=(1,.05,1)))*.4,(.22,.13,.06),.3); nf=Pt('nut$')&(np.abs(t.N[:,1])>.8); r=np.hypot(X+.004,Z-.103); t.lay(nf*np.maximum(ss(.0004,.0002,np.abs(r-.0150)),ss(.0004,.0002,np.abs(r-.0138)))*.9,(.03,.018,.01),.6,add_h=-1.5e-4,name='scrimshaw')
    # lock plates : engraved scroll field, bright border
    lp=[(p[0],p[1]) for p in gen.lp]; rg=lambda s_:region(172,44,ppm,[[(x+84,106-z) for x,z in lp]],[],[(x+84,106-z,4.4) for x,z in gen.rv]+[(-4+84,3,10),(-46+84,20,11)])
    for s_,o,n in((-1,RS,'r'),(1,LS,'l')):
        a=scroll(rg(s_),ppm,71+s_,7.4,1.3,.34,(1.3,.45)); a=a if s_<0 else mir(a); s=samp(t,a,(.002,s_*.0292,.084),*o,.172,m=Pt('lock_plate_'+n),depth=.0012,cosmin=.8); t.lay(Pt('lock_plate_'+n)*(1-s)*.45,(.30,.29,.28),.34,1); engrave(t,s,3.2e-4)
    # brass bands : punched dot borders
    bb=Pt('butt_band|band_mid'); for_=[(-.416,.0065),(.103,.0045)]
    for xc,hw in for_:
        for d0 in(-hw*.62,hw*.62): t.H-=bb*ss(.0005,.0003,np.abs(X-xc-d0))*2.2e-4
        an=np.arctan2(Z-(.060 if xc<0 else .085),Y); q_=np.abs(((an*18/np.pi)%1)-.5)*.0052; t.H+=bb*ss(.0016,.0008,np.hypot(q_,X-xc))*4e-4
    # leather : sleeve with tooled lozenges, stitching, straps
    le=M('leather'); ld=M('leather_dark'); leather(t,le,(.115,.045,.018),.50); leather(t,ld,(.045,.022,.012),.55,seed=9)
    sl=Pt('sleeve$'); an=np.where(np.abs(Y)>.0155,Z,Y*.9+.2*np.sign(Z-.085)); p=(X*.8+an)/.0135; q=(X*.8-an)/.0135; lz=np.minimum(np.abs(p%1-.5),np.abs(q%1-.5)); gl=ss(.075,.03,lz); dot=ss(.0021,.0012,np.hypot((p%1-1*(p%1>.5)),(q%1-1*(q%1>.5)))*.0095); t.lay(sl*gl*.7,(.028,.012,.006),.6,add_h=-3.0e-4,name='tooling'); t.lay(sl*dot*.6,(.028,.012,.006),.6,add_h=-3.2e-4,name='tooling')
    wq=Pt('tickler_wrap'); d=(X*.86+Z*.5+np.arctan2(Y,Z-.038)*.0014)/.0068; g=np.abs(d%1-.5)*2; t.lay(wq*ss(.80,.97,g)*.85,(.012,.007,.004),.8,add_h=-5e-4,name='wrap_seams'); t.H+=wq*(1-g**2)*1.8e-4
    for rx in('sleeve_bands','quiver_straps'):
        m=Pt(rx); xc=np.array([-.211,-.129] if 'bands' in rx else [-.296,-.150]); j=np.argmin(np.abs(X[:,None]-xc),1); dx=np.abs(X-xc[j]); w_=.0050 if 'bands' in rx else .0036; an=np.where(np.abs(Y)>.0155,Z,Y); st=ss(.0005,.0003,np.abs(dx-w_*.68))*(np.abs(an/.0042%1-.5)<.33); t.lay(m*st*.9,(.42,.33,.19),.75,add_h=2.4e-4,name='stitches')
    m=Pt('quiver_block'); q1=np.minimum(np.abs(np.abs(X+.296)-.0062),np.abs(np.abs(X+.150)-.0052)); st=ss(.0005,.0003,q1)*(np.abs(Z/.0042%1-.5)<.33)*(t.N[:,1]<-.6); t.lay(m*st*.9,(.42,.33,.19),.75,add_h=2.4e-4,name='stitches')
    # whippings
    c=M('cord_linen'); w=Pt('whip'); zc=np.where(X<0,.066,.084); S_=np.arctan2(Z-zc,Y)*.032; rope(t,c,S_,np.where(X<0,(X+.366)/.00335,(X-.222)/.00395)*6.283,LINEN,.0052,2,1.8e-4)
    # painted owner's mark on the butt plate
    a=Art(40,40,16); a.line([(20,4),(20,36)],W,3); a.line([(20,8),(8,18)],W,3); a.line([(20,8),(32,18)],W,3); a.line([(9,30),(31,30)],W,3); s=samp(t,a.im,(-.437,0,.058),*((-1,0,0),(0,0,1)),.020,m=Pt('butt_plate'),depth=.003); engrave(t,s,3e-4)
    a=Art(60,16,20); a.text(30,8,'VALDREN',12,W); s=samp(t,a.im,(-.0905,0,.1135),*((1,0,0),(0,0,1)),.016,m=Pt('sight_leaf'),depth=.003); engrave(t,s,2e-4)
    woodwear(t,wd,(.19,.095,.040),.50,3,.42)
else:
    # prod : pattern welded, ground flats, stamped maker marks, blackened middle
    pr=Pt('prod_[rl]$'); damascus(t,pr,Z*1.1+np.abs(Y)*.05+X*.10,.0034,(.070,.070,.076),(.36,.35,.34),1.,3.5e-5); v=sn(8,4,82); t.lay(pr*ss(.35,.75,v)*.30,(.12,.115,.11),.40,1,name='fire_scale')
    cc,ci=t.warp(20,.02,2,83).cells(26,84); t.H+=pr*np.minimum(cc,.75)**2*2.2e-4
    a=Art(30,14,30); a.circ(7,7,6,outline=W,lw=.9); a.text(7,7.1,'V',8,W); a.poly([(17,2),(27,2),(27,9),(22,13),(17,9)],W); a.text(22,6.2,'X',5,(0,0,0,0))
    for y in(-.085,.085):
        for nx_ in(-1,1): s=samp(t,a.im,(.299,y,.0855),(nx_,0,0),(0,0,1),.020,m=pr,depth=.02,cosmin=.55); engrave(t,s,4e-4)
    q=t.noise(30,5,85)+t.crev*.25; t.rust(ss(.66,.82,q)*pr*.7,.05,h=6e-5); e=t.edge*(.45+.9*sn(36,4,86)); t.lay(ss(.42,.7,e)*pr*.85,(.50,.49,.47),.24,1,name='edge_polish')
    # string : waxed hemp, serving wound tight
    st=M('string'); sg_=np.sign(Y); d=np.array([.177,.321],f32); d/=np.linalg.norm(d); S_=X*d[0]+np.abs(Y)*d[1]; A_=np.arctan2(Z-.1115,(X-.0065)*d[1]-(np.abs(Y)-.026)*d[0]); rope(t,st,S_,A_*sg_,(.30,.215,.115),.0105,6,3.2e-4,.25)
    sv=M('serving'); lp_=Pt('string_loop'); an=np.arctan2(Z-.1094,(X-.184)*.91+(np.abs(Y)-.3455)*.41)*.0086; S2=np.where(lp_,an,np.where(Pt('serving'),Y,S_)); g=np.abs(S2/.00125%1-.5)*2; t.base(sv,(.13,.030,.016),.70,var=.2); t.H+=sv*(1-g**2)*1.8e-4; t.lay(sv*ss(.70,.98,g)*.8,(.018,.007,.005),.85,name='cord_grooves')
    # lashings, bolt bindings
    c=M('cord_linen')&Pt('lashing'); 
    if c.any():
        pl=[np.vstack([q_,q_[:1]])/1e3 for s_ in(-1,1) for q_ in [gen.lash(s_,k) for k in range(5)]]; S_,A_=polycoord(t,c,pl); rope(t,c,S_,A_,LINEN,.0068,3,2.6e-4)
    b=M('cord_linen')&~Pt('lashing'); g=np.abs(X/.00095%1-.5)*2; t.base(b,(.20,.035,.018),.7,var=.15); t.H+=b*(1-g**2)*1.3e-4; t.lay(b*ss(.7,.98,g)*.75,(.025,.009,.005),.85,name='cord_grooves')
    leather(t,M('leather_dark'),(.045,.022,.012),.55)
    # bolts : ash shafts with crest rings, barred goose feather
    ash=M('ash'); wood(t,ash,(1,0,0),(0,0,1),(0,0,.09),[(0,(.36,.235,.115)),(.4,(.26,.16,.074)),(.75,(.16,.092,.040)),(1,(.08,.045,.020))],ring=.0028,rough=.45,fig=.2,pore=.8,relief=5e-5)
    BO=[(6,0,111.4,336,0,(0,115,245),'loaded')]+[(-372+i*5,y+1,z,262,r_,(90,205,335),'spare%d'%i) for i,(y,z,r_) in enumerate([(-34.5,64,20),(-36.5,77.5,-15),(-34,91,8)])]
    for x0,y0,z0,L_,roll,fl,n in BO:
        x=X-x0/1e3; sh=ash&Pt(n+'_shaft')
        for a_,b_,co in((.0965,.1035,'#8d1f12'),(.1050,.1072,'#e6dcc2'),(.1087,.1130,'#20303f'),(.1145,.1160,'#8d1f12')): t.lay(sh*ss(a_-.0002,a_+.0002,x)*ss(b_+.0002,b_-.0002,x)*ss(.30,.42,sn(60,4,87)+.05),hexc(co),.42,name='crest_paint')
        f=Pt(n+'_fletch'); r=np.hypot(Y-y0/1e3,Z-z0/1e3); u=(x-(r-.0045)*.95); bar=fb(np.stack([u,r*.02,r*0],1),(1900,1,1),2,88); bn=.5+.5*np.sin(u*2*np.pi/.0125+sn(30,2,89)*3); col=np.array([.46,.42,.36],f32)*(.70+.6*bar)[:,None]; t.lay(f,col,.72,0); t.lay(f*ss(.55,.80,bn)*.85,(.075,.058,.045),.72,name='feather_bars'); t.H+=f*(bar-.5)*2.6e-4; qu=f*ss(.0062,.0054,r); t.lay(qu*.9,(.62,.52,.36),.45); sp=f*ss(.80,.84,bar)*ss(.010,.014,r); t.lay(sp*.7,(.03,.022,.016),.9,name='feather_splits')
    hd=Pt('.*_head'); t.lay(hd*ss(.35,.75,t.edge+sn(40,3,90)*.35)*.8,(.52,.51,.49),.22,1,name='edge_polish'); g=fb(t.P*t.kz,(30,900,900),1,91); t.lay(hd*(g-.35)*.5,(.40,.39,.38),.3,1)
    scratch(t,ash,.35,(.52,.38,.22),420,5,rough=.6)
print('base %.1f'%(time.time()-t0),flush=True)
mt=M('iron','prod_steel','steel','brass'); scratch(t,mt,.38,None,650,1,5,.81,1,.30); specks(t,M('steel','prod_steel'),.5,140); patina(t,M('brass'),.75,(.095,.052,.020))
v=ss(.62,.78,sn(26,4,92)+t.crev*.35)*M('brass'); t.lay(v*.5,(.07,.17,.11),.8,.1,name='verdigris')
scratch(t,M('leather','leather_dark','bone'),.40,None,420,3,4,.81); t.lay(M('leather','leather_dark')*ss(.45,.85,t.edge*(.5+.9*sn(40,4,93)))*.6,(.24,.125,.060),.55,name='scuffs')
t.smudges(1,.12); t.grime(1,.95,(.017,.012,.008),.72); d=ss(.66,.80,sn(24,5,94)+t.crev*.32); t.lay(d*.40,np.array([.10,.072,.046],f32)*(.6+.8*sn(220,3,95))[:,None],.93,0,name='dried_mud'); t.M*=1-.35*d
t.dust(1.,.34,(.27,.225,.165))
t.save(out,'Crossbow_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
