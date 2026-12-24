import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=91 if setn=='head' else 97); t.rescale(1.5); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=20 if hi else 11; H=gen.H/1e3; sidey=np.abs(t.N[:,1])
SIL=(.74,.73,.70)
ax=M('axe_steel'); iron(t,ax,(.100,.100,.102),.42,hammer=.75,rust=.12,wear=.55,seed=3,f=36); iron(t,M('iron'),rust=.50,wear=.55); gilt(t,M('bronze'),.35,(.60,.36,.13),(.72,.47,.20)); bright(t,M('silver'),(.62,.61,.58),.26); bright(t,M('copper'),(.62,.27,.12),.30)
if setn=='head':
    BL=[(Pt('axe_blade'),gen.C1,gen.R1,1,.171),(Pt('rear_blade'),gen.C2,gen.R2,-1,.108)]
    edge_all=np.zeros(t.n,f32); clean=Pt('spear$')*.85
    for m,C,R,sg,rb in BL:
        r=np.hypot(X-C[0]/1e3,Z-C[1]/1e3); an=np.arctan2(X-C[0]/1e3,(Z-C[1]/1e3)*sg); bv=m*ss(rb-.0005,rb+.0012,r); 
        # ground bevel, whetstone strokes running across the edge, temper line, bright rim
        ln=fb(np.stack([an*R/1e3,r,Y*0],1),(1500,45,1),2,21); l2=fb(np.stack([an*R/1e3+r*.6,r,Y*0],1),(500,30,1),2,22); t.H*=1-bv*.9; t.lay(bv,np.array([.42,.425,.43],f32)*(.74+.34*ln+.18*l2)[:,None],.26+(ln-.5)*.14,1,(ln-.5)*1.4e-5,name='whetstone'); clean=np.maximum(clean,bv*.94); wv=.0050*(fb(np.stack([an*R/1e3,Y*0,Y*0],1),(70,1,1),3,23)-.5); hz=m*ss(-.0012,.0012,r-(R/1e3-.012)+wv); t.lay(hz*.6,(.60,.605,.61),.33,1,name='hamon'); rim=m*ss(R/1e3-.0022,R/1e3-.0008,r); t.lay(rim*.95,(.70,.70,.70),.17,1,name='edge_polish'); edge_all=np.maximum(edge_all,ss(R/1e3-.006,R/1e3-.001,r)*m)
        nicks(t,m*ss(R/1e3-.007,R/1e3-.002,r),.60,62,3,9e-4)
        # body : blackened field with silver knot borders and a ribbon beast
        fl=m*ss(rb-.0008,rb-.0016,r)*ss(.080 if sg>0 else .062,.082 if sg>0 else .064,r)*(sidey>.8)
        b_=fl*ss(.0052,.0048,np.abs(r-(rb-.0075))); h,ma=braid(an*(rb-.0075),r-(rb-.0075),.0230,.0032,.00145,3); t.H+=b_*(h-1)*4.6e-4; t.lay(b_*(1-ma)*.9,(.012,.011,.010),.6,name='engraving'); w_=ss(.27,.42,sn(60,4,24)+.10); t.lay(b_*ma*w_,np.asarray(SIL,f32)*(.55+.5*h)[:,None],.24,1,name='silver_inlay')
        for q in(-.0136,-.0014): t.lay(fl*ss(.0005,.0003,np.abs(r-rb-q))*w_,SIL,.24,1,add_h=6e-5,name='silver_inlay')
    k=ppm
    # three-cornered knots between the rays
    k=ppm*2; im=Image.new('L',(24*k,24*k),0); D=ImageDraw.Draw(im); th=np.linspace(0,2*np.pi,241); R3_=4.9; pr=np.stack([12+R3_*(np.sin(th)+1.05*np.sin(2*th))*1.0,12.0-R3_*(np.cos(th)-1.05*np.cos(2*th))*1.0],1)
    def band_(a,b,w,v): D.line([tuple(x*k) for x in pr[a:b]],fill=v,width=int(w*k),joint='curve')
    for lap in range(2):
        for a in range(0,240,8):
            if (a//40)%2==lap: band_(max(a-2,0),min(a+11,241),2.7,0); band_(max(a-2,0),min(a+11,241),1.7,255); band_(max(a-2,0),min(a+11,241),.5,90)
    D.ellipse([1.0*k,1.0*k,23*k,23*k],outline=255,width=int(.55*k)); a=rgba(im.filter(ImageFilter.GaussianBlur(k*.05))); ab=Pt('axe_blade')&(sidey>.8); rA=np.hypot(X-gen.C1[0]/1e3,Z-gen.C1[1]/1e3); k=ppm
    for deg in(80.5,99.5):
        q_=math.radians(deg); c_=(gen.C1[0]/1e3+.1345*math.cos(q_),.005,gen.C1[1]/1e3+.1345*math.sin(q_)); s=both(t,a,c_,.0215,ab,flip=False,depth=.004,cosmin=.8); t.H-=s*2.2e-4; t.lay(s,(.012,.011,.010),.6,.4,name='engraving'); t.lay(s*ss(.24,.38,sn(60,4,24)+.10)*.96,SIL,.23,1,name='silver_inlay')
    # rays : bevelled silver lines that frame every opening
    cv=Image.new('L',(340*k,215*k),0); Dv=ImageDraw.Draw(cv)
    for poly,g in [(gen.tear(*q_),1.7) for q_ in gen.TEAR]+[(gen.foil(*q_),1.5) for q_ in gen.FO]:
        c=np.asarray(poly); ctr=c.mean(0); e=np.roll(c,-1,0)-np.roll(c,1,0); e/=np.linalg.norm(e,axis=1)[:,None]+1e-9; nn=np.stack([e[:,1],-e[:,0]],1); sgn_=np.sign(((c-ctr)*nn).sum()); o_=c+nn*sgn_*g; pp=[((170+x-gen.C1[0])*k,(205-(z-gen.C1[1]))*k) for x,z in o_]; Dv.line(pp+[pp[0]],fill=255,width=max(1,int(.75*k)))
    s=both(t,rgba(cv),(gen.C1[0]/1e3,.005,gen.C1[1]/1e3+.0975),.340,ab,flip=False,depth=.004,cosmin=.8); t.H-=s*2e-4; t.lay(s*ss(.24,.38,sn(60,4,25)+.10),SIL,.24,1,name='silver_inlay')
    # neck : scroll and runes ; rear blade scroll
    s=both(t,scroll(region(56,30,ppm*1.2,[[(0,0),(56,0),(50,30),(6,30)]]),ppm*1.2,61,6.5,1.2,.36,(1.0,.4),gap=.5),(H,.010,.0555),.050,Pt('axe_blade')&(rA<.082)&(Z>.041),flip=False,depth=.009,cosmin=.5); engrave(t,s,3.2e-4)
    rb_=Pt('rear_blade')&(sidey>.8); rB=np.hypot(X-gen.C2[0]/1e3,Z-gen.C2[1]/1e3); s=both(t,scroll(region(130,40,ppm,[[(0,0),(130,0),(130,40),(0,40)]],[],[(65,29,9.5),(91,34,6.2),(39,33,6.2)]),ppm,62,7.0,1.2,.36,None,gap=.5),(H,.0046,-.063),.130,rb_&(rB<.0935)&(rB>.064),flip=False,depth=.004,cosmin=.8); engrave(t,s,3e-4)
    # socket : triskele boss in silver on black, rune plates each side, hatched bands
    bo=Pt('boss$')&(sidey>.8); r=np.hypot(X-(H-.002),Z); a_=np.arctan2(Z,X-(H-.002)); t.lay(bo*ss(.0146,.0142,r)*.9,(.020,.020,.021),.5,.8,name='blackened'); tr=np.zeros(t.n,f32)
    for i in range(3): u=(a_-i*2*np.pi/3+np.where(Y<0,1,-1)*5.2*np.sqrt(np.clip(r/.0142,0,1)))%(2*np.pi); u=np.minimum(u,2*np.pi-u); tr=np.maximum(tr,ss(.62,.50,u)*ss(.0132,.0128,r)*ss(.0012,.0018,r))
    t.lay(bo*tr,SIL,.24,1,add_h=1.8e-4,name='silver_inlay'); t.lay(bo*ss(.0003,.0002,np.abs(r-.0137)),SIL,.24,1,name='silver_inlay'); engrave(t,bo*ss(.0148,.0152,r)*ss(.0165,.0160,r)*ss(.16,.06,np.abs((a_*48/(2*np.pi))%1-.5)),1.6e-4)
    so=Pt('socket$'); 
    for sz in(-1,1):
        for xc,wd in((H-.0015,'rahtungi'),):
            n_=np.array([0,.0,1.]); f=so&(np.abs(t.N[:,2])<.95)&(np.abs(t.N[:,2])>.35)&(Z*sz>0)
            for sy in(-1,1):
                s=samp(t,runes(54,9,list(wd if sy<0 else wd[::-1]),ppm*1.5,.85,6.6),(xc,sy*.0157,sz*.0205),(0,sy*.80,sz*.60),(0,-sy*.6*sz,.8) if 1 else (0,0,1),.054,m=f&(Y*sy>0),depth=.012,cosmin=.6); t.H-=s*2.4e-4; t.lay(s*ss(.24,.38,sn(60,4,26)+.10),SIL,.24,1,name='silver_inlay'); t.lay(s*.0,SIL)
    # langets : wave border and rune rows
    lg=Pt('langet_[rl]$')&(sidey>.85); uu=np.clip((H-.046-X)/.210,0,1); w_=.0124*(1-.32*uu)+.0015*np.abs(np.sin(uu*np.pi*4))*(1-uu); dd=w_-np.abs(Z); engrave(t,lg*(uu<.88)*np.maximum(ss(.0004,.0002,np.abs(dd-.0024)),ss(.0003,.0001,np.abs(dd-.0032))),3e-4)
    for j,(a1,b1) in enumerate([(288,236),(236,184),(184,132)]):
        w1=(a1-b1-13)/1e3
        for sy,o in((-1,RS),(1,LS)): s=samp(t,runes(w1*1e3,10,[['s','t','o','r'],['m','b','i','t'],['u','l','f','r']][j if sy<0 else 2-j],ppm*1.5,.95,7.6),((a1+b1)/2e3,sy*.018,0),*o,w1,m=lg,depth=.004,cosmin=.8); t.H-=s*2.2e-4; t.lay(s*ss(.24,.38,sn(60,4,27)+.10),SIL,.24,1,name='silver_inlay')
    # spear : ground facets, tempered colours to the point
    sp=Pt('spear$'); L=X-H; g=fb(np.stack([L,Z,Y],1),(60,1200,60),2,28); t.H*=1-sp*.85; t.lay(sp,np.array([.36,.36,.365],f32)*(.72+.5*g)[:,None],.30+(g-.5)*.2,1,(g-.5)*2e-5,name='whetstone'); q=ss(.125,.180,L)+(sn(20,4,29)-.5)*.35; t.lay(sp*ss(.1,.4,q)*ss(1.,.6,q)*.5,(.24,.15,.075),.30,1,name='heat_tint'); t.lay(sp*ss(.5,.8,q)*ss(1.3,.9,q)*.45,(.10,.075,.15),.30,1,name='heat_tint')
    er=ss(.0012,.0004,np.abs(np.abs(Z)-np.interp(L*1e3,[70,78,90,100,118,142,164,178,182],[9,13,21,23,19,12.6,6.4,1.9,.3])/1e3)); t.lay(sp*er*.9,(.68,.68,.68),.18,1,name='edge_polish')
    # dried blood low in the engraving near the edge, soot on the neck
    bd=np.maximum.reduce([m*ss(.735,.765,sn(22,6,30)+edge_all*.13+t.crev*.12) for m,*_ in BL]); t.lay(bd*.93,np.array([.060,.0055,.0035],f32)*(.6+.8*sn(120,3,31))[:,None],.50,.15,name='dried_blood')
else:
    clean=np.zeros(t.n,f32)
    ash=M('ash'); ASH=[(0,(.255,.165,.085)),(.3,(.180,.108,.052)),(.6,(.105,.058,.026)),(1,(.036,.019,.009))]; wood(t,ash,(1,0,0),(0,0,1),(0,0,0),ASH,ring=.0036,rough=.46,seed=5,fig=.35,pore=1.5,relief=9e-5)
    an=np.arctan2(Z,Y); u=an*.0165
    # carved braid on the haft between the copper turns stays clear: burnt rune spiral follows the copper strip
    sp=np.asarray(gen.SPI)/1e3; ph=(X-sp[0,0])/((sp[-1,0]-sp[0,0])/5.0)-(an-26)/(2*np.pi); ph=ph-np.floor(ph); pitch=(sp[-1,0]-sp[0,0])/5.0; mid=ash*((X>-.112)&(X<.060)); d=(ph-.5)*pitch; along=u+X*.30
    for q in(-.0100,.0100): t.lay(mid*ss(.0006,.0003,np.abs(d-q))*.85,(.010,.006,.004),.7,add_h=-4e-4,name='brand_burn')
    i=along/.0085; ti=np.abs(i%1-.5); k_=np.floor(i).astype(int)%4; g=np.select([k_==0,k_==1,k_==2],[np.minimum(np.abs(ti*.0085),np.where(d>0,np.abs(ti*.0085-d*.5),9)),np.abs((i%1-.5)*.0085-np.sign(d)*.0010-d*.25),np.minimum(np.abs((i%1-.5)*.0085-d*.42),np.abs((i%1-.5)*.0085+d*.42))],np.abs(ti*.0085)); rn=mid*ss(.00062,.00036,g)*ss(.0072,.0068,np.abs(d)); t.lay(mid*ss(.0022,.0004,g)*ss(.0085,.007,np.abs(d))*.4,(.030,.014,.006),.6,name='brand_burn'); t.lay(rn*.92,(.007,.004,.003),.75,add_h=-5e-4,name='brand_burn')
    # upper haft : carved rows of chip cuts beside the langets
    up=ash*((X>.135)&(X<.292)); q=np.abs(np.abs(an)-np.pi/2); v=(np.abs(an-np.sign(an)*np.pi/2))*.0165; tri=np.abs((X/.0090)%1-.5)*2; ch=up*ss(0,.10,(1-tri)-np.abs(v)/.0062)*(np.abs(v)<.0062); t.H-=ch*(1-np.abs(v)/.0062)*8e-4; t.lay(ch*.55,(.040,.019,.008),.65,name='carving'); t.lay(up*ss(.0005,.0003,np.abs(np.abs(v)-.0078))*.85,(.010,.006,.004),.7,add_h=-3.5e-4,name='carving')
    woodwear(t,ash,(.30,.20,.11),.45,5,.5)
    # copper strip : hammered dots, verdigris along the edges
    cp=M('copper'); c,ci=t.cells(150,41); t.H-=cp*np.clip(.55-c,0,1)*2.4e-4; pd=np.abs(((ph+.0)-np.round(ph))*pitch); e=ss(.0026,.0040,pd); t.lay(cp*ss(.0004,.0002,np.abs(pd-.0031))*.8,(.06,.022,.010),.6,.6,add_h=-1.6e-4,name='engraving'); t.lay(cp*ss(.45,.75,sn(18,5,42)+t.crev*.4)*.65,(.13,.055,.028),.45,1,name='patina'); t.lay(cp*ss(.58,.74,sn(30,5,43)+t.crev*.40)*.7,(.075,.23,.17),.85,.1,name='verdigris')
    # grip : dark hide, seam, cross laced
    le=M('leather'); leather(t,le,(.072,.034,.018),.50); ld=M('leather_dark'); leather(t,ld,(.150,.075,.034),.55,seed=9); back=((an+np.pi*.0)%(2*np.pi))-np.pi; t.lay(le*ss(.0005,.0002,np.abs(back*.017))*.9,(.008,.005,.003),.8,add_h=-4e-4,name='wrap_seams'); 
    for o_ in(-.0022,.0022): stitches(t,le.astype(f32),X,back*.017-o_,.0040,.0005,(.46,.34,.19))
    la=Pt('lace_'); L2=t.edge; t.lay(ld*ss(.4,.8,L2*(.6+.8*sn(36,4,44)))*.7,(.33,.19,.10),.5,name='scuffs'); near=le*ss(.6,.95,t.occ+t.crev*.5); t.lay(near*.6,(.010,.006,.004),.75,name='grime')
    # stamped sun wheels in the leather diamonds
    N_=8; pch=.256/N_; a1=(X+.402)/pch-an/(2*np.pi); a2=(X+.402)/pch+an/(2*np.pi); b1=a1%1-.5; b2=a2%1-.5; cr=np.hypot((b1+b2)/2*pch,(b2-b1)*np.pi*.017)*(t.N[:,0]*0+1); st=le*(cr<.0062); aa=np.arctan2((b2-b1)*np.pi*.017,(b1+b2)/2*pch); wh=np.maximum(ss(.0007,.0004,np.abs(cr-.0048)),np.maximum(ss(.0007,.0004,np.abs(cr-.0016)),ss(.0005,.0003,np.abs(np.sin(aa*4))*cr/4)*(cr>.0016)*(cr<.0048))); t.lay(st*wh*.85,(.012,.007,.004),.65,add_h=-3e-4,name='tooling')
    hz=np.exp(-((X+.27)/.06)**2); t.lay((le|ld)*hz*ss(.35,.65,sn(12,4,45))*.45,(.026,.012,.007),.28,name='hand_grime')
    cl=M('cord_linen'); rope(t,cl,u,np.where(X<-.3,(X+.415),(X+.147))/.0028*6.283,(.36,.27,.15),.0050,2,2e-4); rh=M('rawhide'); leather(t,rh,(.42,.29,.15),.50,.6,seed=3); lp=[np.asarray(gen.LASH)/1e3]+[np.asarray(p)/1e3 for p in gen.LK]; S_,A_=polycoord(t,rh,lp); t.H+=rh*np.sin(A_*2+S_/.012*6.28)*1.6e-4; t.lay(rh*ss(.4,.7,sn(20,4,46)+t.crev*.3)*.55,(.16,.085,.038),.55,name='hand_grime')
    # bands : hammered iron with braid, ferrule hatch, butt cap with silver
    h_=np.hypot(Y,Z)
    for xc,hw,am in((.118,.0054,.0034),(-.126,.0040,.0024),(-.446,.0066,.0044)):
        b=Pt('(band_b|band_d|ferrule)$')&(np.abs(X-xc)<.010); h,ma=braid(an*.019,X-xc,2*np.pi*.019/(9 if hw>.0045 else 12),am,.0014 if hw>.0045 else .0011); f=b*ss(hw,hw-.0004,np.abs(X-xc)); t.H+=f*(h-1)*5e-4; t.lay(f*(1-ma)*.85,(.012,.011,.010),.65,name='engraving'); t.lay(f*ma*ss(.5,.95,h)*.6,SIL,.26,1,name='silver_inlay')
    kn=Pt('(band_b[12]|band_d[12]|ferrule_[ab]|band_a|butt_ring)$'); t.H+=kn*np.cos(an*40)*1.6e-4; bc=Pt('butt_cap'); w=np.abs(np.abs(X+.482)-.0070); f8=np.cos(an*8); t.lay(bc*ss(.0006,.0003,w)*ss(.24,.38,sn(60,4,47)+.1),SIL,.24,1,name='silver_inlay')
    # token : a wolf-sun coin with worn legend
    k=ppm*2; a=Art(34,34,k); a.circ(17,17,13,outline=W,lw=.6); 
    for i in range(16): q=i*math.pi/8; r1=12 if i%2==0 else 10; a.poly([(17+r1*math.cos(q),17+r1*math.sin(q)),(17+7.4*math.cos(q+.16),17+7.4*math.sin(q+.16)),(17+7.4*math.cos(q-.16),17+7.4*math.sin(q-.16))],W)
    a.circ(17,17,6.6,outline=W,lw=.8); a.circ(14.9,15.6,.8,W); a.circ(19.1,15.6,.8,W); a.line([(17,16.4),(16.4,18.2),(17.6,18.2)],W,.5); a.line([(14.2,19.8),(17,20.8),(19.8,19.8)],W,.6)
    s=both(t,a.im,(-.4524,.0018,-.1086),.034,Pt('token$'),depth=.003,cosmin=.8); t.H+=s*3.2e-4; t.lay(Pt('token$')*(1-s)*(sidey>.8)*.7,(.075,.040,.016),.55,1,name='patina'); t.lay(s*.8,(.80,.54,.24),.22,1,name='edge_polish')
print('base %.1f'%(time.time()-t0),flush=True)
mt=ax|M('iron','bronze','silver','copper'); scratch(t,mt,.42,None,520,1,6,.80,1,.28); specks(t,ax,.45,140); t.lay(M('bronze')*ss(.62,.78,sn(26,4,92)+t.crev*.35)*.55,(.07,.18,.12),.8,.1,name='verdigris')
q_=sn(34,5,80)+t.crev*.34; ir_=(ax|M('iron'))*(1-clean); t.lay(ir_*ss(.56,.68,q_)*.7,(.050,.036,.030),.6,.75,name='rust_stain'); t.rust(ir_*ss(.655,.70,q_)*.88,.05,h=5e-5); scratch(t,M('leather','leather_dark','rawhide'),.40,None,420,3,4,.81); t.lay(M('leather')*ss(.45,.85,t.edge*(.5+.9*sn(40,4,93)))*.6,(.18,.095,.050),.55,name='scuffs')
t.smudges(1,.12); cl=1-clean; t.grime(cl,1.0,(.017,.012,.008),.70); d=ss(.66,.80,sn(24,5,94)+t.crev*.32)*cl; t.lay(d*.34,np.array([.10,.072,.046],f32)*(.6+.8*sn(220,3,95))[:,None],.93,0,name='dried_mud'); t.M*=1-.35*d
t.dust(cl,.24,(.27,.225,.165))
t.save(out,'BattleAxe_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
