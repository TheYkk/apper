import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=151 if setn=='head' else 157); t.rescale(1.5); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=16 if hi else 9; H=gen.H/1e3; sidey=np.abs(t.N[:,1]); an=np.arctan2(Z,Y)
BG=(.021,.020,.021); GI=(.80,.51,.18)
st=M('steel'); satin(t,st,(.34,.34,.345),.31,0); t.lay(st*ss(.35,.8,sn(9,5,1)+t.crev*.3)*.35,(.10,.09,.08),.42,1,name='patina')
br=M('brass'); gilt(t,br,.45,(.70,.44,.15),(.74,.50,.22))
def etch(img,c,w,m,g=1.,dp=1.6e-4,depth=.02,cosmin=.35,flip=True):
    "acid etched ornament: gilded raised lines on a blackened stippled ground"
    s=both(t,img,c,w,m,flip=flip,depth=depth,cosmin=cosmin); k=ss(.24,.40,sn(55,4,2)+.10)*g; t.H+=s*dp; t.lay(s,(.45,.44,.42),.28,1); t.lay(s*k,GI,.25,1,name='gilding'); return s
def ground(m):
    n=sn(900,2,3); t.H-=m*1.5e-4; t.lay(m,np.asarray(BG,f32)*(.7+.7*n)[:,None],.62,.6,name='etched_ground'); t.H+=m*(n-.5)*5e-5
def plan(polys,holes,cx,cz,w,h,k,rings,mar):
    "distance based borders that follow the drawn outline and every opening; returns line art and the inner field"
    q=lambda p:[((x-cx+w/2)*k,(cz+h/2-z)*k) for x,z in p]; im=Image.new('L',(int(w*k),int(h*k)),0); d=ImageDraw.Draw(im); [d.polygon(q(p),fill=255) for p in polys]; hm=Image.new('L',im.size,0); dh=ImageDraw.Draw(hm); [dh.polygon(q(p),fill=255) for p in holes]
    a=np.asarray(im)>0; b=np.asarray(hm)>0; do=ndi.distance_transform_edt(a)/k; dd=ndi.distance_transform_edt(~b)/k if holes else np.full(a.shape,99.); ln=np.zeros(a.shape,f32)
    for r,lw in rings[0]: ln=np.maximum(ln,ss(lw,lw*.6,np.abs(do-r)))
    for r,lw in rings[1]: ln=np.maximum(ln,ss(lw,lw*.6,np.abs(dd-r)))
    fld=(do>mar[0])&(dd>mar[1])&a; return ln*a*(~b),fld
A8=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
if setn=='head':
    k=ppm*1.0; ax=Pt('axe$'); C=gen.C1; r=np.hypot(X-C[0]/1e3,Z-C[1]/1e3); aa=np.arctan2(X-C[0]/1e3,Z-C[1]/1e3); rb=.183
    # bevel trimmed by a circle: field stays inside r<172
    circ=[(C[0]+171*math.cos(q),C[1]+171*math.sin(q)) for q in np.linspace(math.radians(18),math.radians(162),60)]+[(C[0],C[1])]
    w,h=330,190; cx,cz=C[0],96
    im=Image.new('L',(int(w*k),int(h*k)),0); d=ImageDraw.Draw(im); q=lambda p:[((x-cx+w/2)*k,(cz+h/2-z)*k) for x,z in p]; d.polygon(q(gen.o1),fill=255); i2=Image.new('L',im.size,0); ImageDraw.Draw(i2).polygon(q(circ),fill=255); a=(np.asarray(im)>0)&(np.asarray(i2)>0); yy=np.arange(a.shape[0])[:,None]/k; a&=(cz+h/2-yy)>35
    hm=Image.new('L',im.size,0); dh=ImageDraw.Draw(hm); [dh.polygon(q(p),fill=255) for p in gen.CUT]; b=np.asarray(hm)>0; do=ndi.distance_transform_edt(a)/k; dd=ndi.distance_transform_edt(~b)/k
    ln=np.zeros(a.shape,f32)
    for r_,lw in((.6,.55),(5.4,.42)): ln=np.maximum(ln,ss(lw,lw*.6,np.abs(do-r_)))
    for r_,lw in((1.3,.5),(2.9,.32)): ln=np.maximum(ln,ss(lw,lw*.6,np.abs(dd-r_)))
    ln*=a&~b; fld=(do>6.2)&(dd>3.6)&a
    sc=np.asarray(scroll(A8(fld.astype(f32)),k,11,8.4,1.2,.42,None,gap=.45,stipple=False,n=170))[...,3]/255.; pan=(a&~b).astype(f32)
    # running leaf between the two border lines
    gy,gx=np.mgrid[0:a.shape[0],0:a.shape[1]]; th=np.arctan2(gx/k-w/2,(cz+h/2-gy/k)-C[1]); arc=th*171; s_=(arc+(gy/k)*(np.abs(np.gradient(do,axis=0))*k<.6))/3.4; bd=(do>1.3)&(do<4.9)&(dd>3.4); lf=bd*ss(.20,.10,np.abs((s_+(do-3.1)*.22)%1-.5))
    art=np.maximum(np.maximum(ln,sc),lf); P_=(cx/1e3,.0045,cz/1e3); pm=both(t,rgba(A8(pan)),P_,w/1e3,ax&(sidey>.35),flip=True,depth=.02); ground(ss(.4,.6,pm)); etch(rgba(A8(art).filter(ImageFilter.GaussianBlur(k*.05))),P_,w/1e3,ax&(sidey>.35))
    # ground edge: strokes of the stone, faint temper line, nicks
    bv=ax*ss(rb-.0008,rb+.0012,r); l1=fb(np.stack([aa*.2,r,Y*0],1),(1300,40,1),2,21); t.H*=1-bv*.9; t.lay(bv,np.array([.50,.505,.515],f32)*(.88+.24*l1)[:,None],.25+(l1-.5)*.1,1,(l1-.5)*3e-6,name='whetstone'); wv=.004*(fb(np.stack([aa*.2,Y*0,Y*0],1),(60,1,1),3,23)-.5); t.lay(ax*ss(-.001,.001,r-.196+wv)*.55,(.64,.645,.65),.33,1,name='hamon'); rim=ax*ss(.2038,.2052,r); t.lay(rim*.95,(.74,.74,.74),.15,1,name='edge_polish'); nicks(t,ax*ss(.198,.2035,r),.62,55,3,1.0e-3); clean=np.maximum(bv,0)
    a=Art(150,9,ppm*1.5)
    # motto that bends with the edge, in the plain strip above the field
    mt='CVSTOS  *  PORTAE  *  AVREAE  *  MDLXXXVII'; im=Image.new('RGBA',(int(210*k*1.4),int(10*k*1.4)),(0,0,0,0)); dr=ImageDraw.Draw(im); fnt=font('BarlowCondensed-Bold',int(7.4*k*1.4)); tw=fnt.getlength(mt); dr.text((im.width/2,im.height/2),mt,fill='#fff',font=fnt,anchor='mm'); al=np.asarray(im)[...,3].astype(f32)/255
    for sy in(-1,1):
        m_=ax&(Y*sy>0)&(np.abs(r-.1772)<.0050); u=(aa*(-sy*-1 if 0 else (1 if sy<0 else -1))*.1772*1e3+105)*k*1.4; v=(5-(r-.1772)*1e3)*k*1.4; i=np.flatnonzero(m_&(u>0)&(u<im.width-1)&(v>0)&(v<im.height-1)); g=np.zeros(t.n,f32); g[i]=ndi.map_coordinates(al,[v[i],u[i]],order=1); t.H-=g*2e-4; t.lay(g,(.03,.027,.025),.6,.5,name='engraving'); t.lay(g*ss(.26,.40,sn(60,4,24)+.1),GI,.25,1,name='gold_inlay')
    # beak : scrolls that taper, borders round the cross
    bk_=Pt('beak$'); bz=np.array([-z for z in gen.bz]); ed=[(gen.H+c_-w_,-z) for z in gen.bz for c_,w_,_ in[gen.sitp(z,gen.BK)]]+[(gen.H+c_+w_,-z) for z in gen.bz[::-1] for c_,w_,_ in[gen.sitp(z,gen.BK)]]
    ln,fl=plan([ed],[gen.cross(gen.H-2,-48,8.4),gen.dsk(gen.H-10,-73,3.2),gen.dsk(gen.H+3,-29,3.0)],gen.H-20,-85,130,135,k*1.3,([(3.2,.4),(4.6,.28)],[(1.4,.45)]),(5.2,2.4)); yy=(np.arange(ln.shape[0])/(k*1.3))[:,None]; z_=-85+67.5-yy; on=ss(-104,-100,z_)*ss(-24,-26,z_); s1=np.asarray(scroll(A8(fl.astype(f32)),k*1.3,12,6.4,1.1,.36,None,gap=.4,stipple=False))[...,3]/255.
    do_=ln*0; pn=plan([ed],[],gen.H-20,-85,130,135,k*1.3,([],[]),(3.0,0))[1]; P2=((gen.H-20)/1e3,.004,-.085); pm=both(t,rgba(A8(pn*on)),P2,.130,bk_,depth=.02); ground(ss(.4,.6,pm)*(sidey>.3)); etch(rgba(A8(np.maximum(ln,s1)*on)),P2,.130,bk_)
    bz_=np.interp(-Z*1e3,gen.bz,[gen.sitp(z,gen.BK)[1] for z in gen.bz])/1e3; bc_=np.interp(-Z*1e3,gen.bz,[gen.sitp(z,gen.BK)[0] for z in gen.bz])/1e3+H; e_=bk_*ss(.0022,.0008,bz_-np.abs(X-bc_)); t.lay(e_*.8,(.60,.60,.60),.20,1,name='edge_polish'); clean=np.maximum(clean,np.maximum(e_,bk_*ss(-.104,-.112,Z)))
    # spike : etched lower third, fullered facets, bright point
    sp=Pt('spike_[ab]$'); L=X-H; hw=np.interp(L*1e3,[q[0] for q in gen.SP],[q[2] for q in gen.SP])/1e3; v=np.abs(Z)/np.maximum(hw,1e-4); g=fb(np.stack([L,Z,Y],1),(50,1300,50),2,28); t.lay(sp,np.array([.43,.43,.435],f32)*(.78+.42*g)[:,None],.29+(g-.5)*.16,1,(g-.5)*8e-6,name='whetstone')
    LQ=130; reg=region(LQ,42,k*1.4,[[(0,8),(24,1.6),(46,1),(LQ,17.6),(LQ,24.4),(46,41),(24,40.4),(0,34)]],[[(0,20.2),(LQ,20.2),(LQ,21.8),(0,21.8)]]); pm=both(t,rgba(reg),(H+.176,.004,0),.130,sp,depth=.02,cosmin=.2); ground(ss(.4,.6,pm)); etch(scroll(reg,k*1.4,13,5.4,1.0,.34,(.7,.34),gap=.4,stipple=False),(H+.176,.004,0),.130,sp,cosmin=.2); e_=sp*ss(.90,.97,v); t.lay(e_*.85,(.66,.66,.66),.18,1,name='edge_polish'); nicks(t,sp*ss(.93,.98,v),.45,60,4,5e-4); clean=np.maximum(clean,sp*ss(.24,.26,L)); q_=ss(.36,.392,L)+(sn(20,4,29)-.5)*.3; t.lay(sp*ss(.1,.5,q_)*ss(1.05,.7,q_)*.4,(.22,.135,.065),.3,1,name='heat_tint')
    # socket faces, boss, langets
    so=Pt('socket$'); 
    for x0,wd,sd in((-.031,40,14),(.033,36,15)):
        reg=region(wd,14,k*1.5,[[(0,0),(wd,0),(wd,14),(0,14)]],[],[(wd/2+(-13 if x0<0 else 11),11.2,3.8)]); m_=so&(sidey>.85); c_=(H+x0,.0184,0); pm=both(t,rgba(reg),c_,wd/1e3,m_,depth=.004); ground(ss(.4,.6,pm)); etch(scroll(reg,k*1.5,sd,4.4,.9,.3,(.4,.34),gap=.35,stipple=False),c_,wd/1e3,m_,depth=.004)
    dg=so*(sidey<.85)*ss(.052,.050,np.abs(X-H)); engrave(t,dg*ss(.14,.05,np.abs(((X+np.abs(Z)*.8)/.0044)%1-.5)),1.7e-4)
    bo=Pt('boss$'); rr=np.hypot(X-H,Z); a_=np.arctan2(Z,X-H); ray=bo*ss(.0024,.0030,rr)*ss(.0110,.0104,rr)*(sidey>.4); sun=ss(.34,.22,np.abs((a_*12/(2*np.pi))%1-.5)*(1+rr/.011*1.2)); t.H+=ray*sun*2.4e-4; t.lay(ray*(1-sun)*.8,(.10,.05,.018),.6,.8,name='patina'); engrave(t,bo*ss(.0128,.0131,rr)*ss(.0152,.0149,rr)*ss(.16,.06,np.abs((a_*40/(2*np.pi))%1-.5)),1.6e-4,(.12,.06,.02))
    for nm,pl in(('langet_[rl]$',Z),('langet_[tb]$',Y)):
        lg=Pt(nm)&((sidey>.85) if pl is Z else (np.abs(t.N[:,2])>.85)); uu=(H-.084-X); wd=np.where(pl is Z,.0082*(1-.18*uu/.300),.0076*(1-.18*uu/.170)); dd=wd-np.abs(pl); lim=.275 if pl is Z else .155; engrave(t,lg*(uu<lim)*np.maximum(ss(.00035,.00018,np.abs(dd-.0016)),ss(.00028,.00012,np.abs(dd-.0023))),2.4e-4); ph=X/.0105; vv=pl/.0056; wv=np.abs(vv-.55*np.sin(ph*2*np.pi)); wv2=np.abs(vv+.55*np.sin(ph*2*np.pi)); engrave(t,lg*(uu<lim)*(dd>.0026)*np.maximum(ss(.13,.06,wv),ss(.13,.06,wv2)),2.2e-4)
    nk=Pt('spike_neck'); engrave(t,nk*ss(.12,.05,np.abs((an*24/(2*np.pi)+L*60)%1-.5))*(np.abs(L-.102)>.004),1.6e-4)
    # wool : dyed yarn twisted in two plies, flyaway fibres, dusty ends
    S_,A_=polycoord(t,M('wool_.*'),[np.asarray(p)/1e3 for p in gen.WO])
    for nm,c in(('wool_red',(.33,.014,.018)),('wool_white',(.52,.46,.35)),('wool_gold',(.52,.29,.055)),('wool_dark',(.045,.010,.012))):
        w=M(nm); rope(t,w,S_,A_,c,.0125,2,2.2e-4,.10,2.5); t.lay(w*(.5+.5*np.sin(S_*0+sn(60,3,33,sq=(.1,1,1))*25))*.35,np.asarray(c,f32)*.5,.92); f_=sn(520,3,31,sq=(.15,1,1)); t.lay(w*ss(.55,.8,f_)*.4,np.asarray(c,f32)*1.6+.02,.9,name='wool_fibres'); t.H+=w*(f_-.5)*2.2e-4
    wo=M('wool_.*')&Pt('wool_'); t.lay(wo*ss(.05,.10,S_)*ss(.35,.7,sn(14,4,32))*.45,(.10,.075,.05),.95,name='dust_ends')
    tc=Pt('tassel_collar'); q1=((an*.0205+X)/.0056)%1-.5; q2=((an*.0205-X)/.0056)%1-.5; wv=np.maximum(np.abs(q1),np.abs(q2)); t.H+=tc*wv*6e-4; t.lay(tc*(np.floor((an*.0205+X)/.0056)%3==0)*.9,(.52,.29,.055),.6,.2,name='gold_thread'); t.lay(tc*ss(.16,.05,np.minimum(np.abs(q1),np.abs(q2)))*0.6,(.03,.003,.004),.9,name='cord_grooves')
    soft=M('wool_.*').astype(f32)
else:
    clean=np.zeros(t.n,f32); ash=M('ash'); ASH=[(0,(.34,.215,.105)),(.3,(.24,.142,.064)),(.6,(.145,.078,.034)),(1,(.055,.028,.012))]; wood(t,ash,(1,0,0),(0,.4,1),(0,0,0),ASH,ring=.0040,rough=.44,seed=5,fig=.35,pore=1.4,relief=9e-5)
    # lower pole: spiral livery paint, oxblood and cream with a black fillet, worn through on the corners
    lo=ash*(X<-.337)*(X>-.930); ph=(X/.150+an/(2*np.pi))%1; e=np.minimum(np.abs(ph-.5),np.minimum(ph,1-ph))*.150*.72; n1=sn(40,5,41); n2=sn(170,3,42); wr=t.edge*(.55+.8*n1)+(n2-.5)*.4+(sn(5,3,43)-.5)*.9; pt_=lo*ss(.56,.50,wr)*ss(.30,.36,sn(24,5,44)+.12); v=(.8+.4*sn(9,4,45))[:,None]
    t.lay(pt_*(ph<.5),np.array([.20,.012,.012],f32)*v,.40,0,add_h=6e-5,name='livery_paint'); t.lay(pt_*(ph>=.5),np.array([.52,.45,.32],f32)*v,.44,0,add_h=6e-5,name='livery_paint'); t.lay(pt_*ss(.0040,.0034,e),(.014,.013,.013),.42,0,name='livery_paint'); t.lay(pt_*ss(.0004,.0002,np.abs(e-.0062))*.9,GI,.3,1,name='gold_line'); ck=np.abs(fb(t.P*t.kz,(16,130,130),3,46)-.5); t.lay(pt_*ss(.012,.004,ck)*.7,(.05,.028,.014),.6,add_h=-6e-5,name='paint_cracks')
    # upper pole : branded arsenal marks and carved rings
    bu=ash*(X>.075)*(X<.60); k=ppm*2
    for x0 in(.250,.340):
        a=Art(26,14,k); a.circ(7,7,5.4,outline=W,lw=.8); [a.line([(7,7),(7+4.6*math.cos(q),7+4.6*math.sin(q))],W,.7) for q in np.linspace(0,2*math.pi,8,endpoint=False)]; a.text(19,7,'XIV',8,W,'SairaStencilOne'); s=both(t,a.im,(x0,.0150,0),.026,bu>0,depth=.006,cosmin=.85); t.lay(bu*0,(0,0,0)); t.lay(s*.92,(.008,.005,.003),.7,add_h=-3.4e-4,name='brand_burn'); 
    for x0 in(.078,.086,.196,.244,-.340,-.348,-.536,-.584): t.lay(ash*ss(.0010,.0005,np.abs(X-x0))*.85,(.020,.010,.005),.7,add_h=-4e-4,name='carving')
    woodwear(t,ash,(.40,.27,.15),.50,5,.45)
    # velvet : deep crimson pile, bald corners, crushed lines beside the tape
    ve=M('velvet'); p=sn(1500,2,51); v=sn(11,4,52); cr=sn(34,4,53,sq=(.4,1,1)); t.lay(ve,np.array([.150,.0065,.016],f32)*(.40+1.0*cr*v*1.8+(p-.5)*.6)[:,None],.88,0); t.H+=ve*(p-.5)*1.3e-4+ve*(cr-.5)*2.4e-4; bl_=ve*ss(.52,.72,t.edge*(.55+.8*sn(38,4,54))+(sn(200,3,55)-.5)*.3+(v-.5)*.5); wv=.5+.5*np.sin(X/.00062*2*np.pi)*np.sin((an*.017)/.00062*2*np.pi); t.lay(bl_*.85,np.array([.27,.10,.075],f32)*(.6+.6*wv)[:,None],.82,name='threadbare'); t.H-=bl_*1.3e-4
    bd=M('braid'); S_,V_,K_,tot=strip(t,bd,[np.asarray(p)/1e3 for p in gen.TAPE],(1,0,0)); d1=((S_+np.abs(V_)*1.0)/.0024)%1; t.lay(bd,np.array([.55,.33,.085],f32)*(.45+.75*np.abs(d1-.5)*2)[:,None],.46,.45,name='gold_thread'); t.H+=bd*(np.abs(d1-.5)-.25)*4.5e-4; t.lay(bd*ss(.0004,.0002,np.abs(np.abs(V_)-.0026))*.9,(.13,.006,.012),.8,name='braid_edge'); t.lay(bd*ss(.0010,.0005,np.abs(V_))*.8,(.13,.006,.012),.8); t.lay(bd*ss(.5,.85,sn(18,4,56)+t.edge*.3)*.45,(.16,.10,.05),.7,name='hand_grime')
    # metalwork on the pole
    bs=Pt('band_[ab]$'); h,ma=braid(an*.0195,X-np.where(X>0,.220,-.560),2*np.pi*.0195/8,.0030,.0013); f=bs*ss(.0048,.0044,np.abs(X-np.where(X>0,.220,-.560))); t.H+=f*(h-1)*4.6e-4; t.lay(f*(1-ma)*.9,BG,.6,name='engraving'); t.lay(f*ma*ss(.25,.42,sn(60,4,57)+.1)*.9,GI,.25,1,name='gilding')
    kn=Pt('(band_[ab][12]|grip_rib_.*|butt_ring_.*)$'); engrave(t,kn*ss(.18,.07,np.abs((an*36/(2*np.pi))%1-.5)),1.6e-4,(.10,.05,.02)); gb=Pt('grip_band'); engrave(t,gb*ss(.12,.05,np.abs(((an*18/(2*np.pi))+np.abs(X-np.where(X>-.1,.060,-.330))/.0065*.5)%1-.5)),1.7e-4,(.10,.05,.02))
    a=Art(66,15,ppm*2.2); a.text(33,7.6,'AVREA GATE',7.4,W,'SairaStencilOne'); a.line([(6,2.1),(60,2.1)],W,.4); a.line([(6,12.9),(60,12.9)],W,.4); s=samp(t,a.im,(.140,-.0172,0),*RS,.066,m=Pt('plate$'),depth=.003,cosmin=.8); engrave(t,s,2.4e-4,(.035,.02,.01),.95)
    bu=Pt('butt$'); L=X-gen.X0/1e3; reg=region(56,15,k*.8,[[(0,0),(56,0),(56,15),(0,15)]],[],[(56/2+4,7.5,4.2)]); c_=((gen.X0+20)/1e3,.0188,0); pm=both(t,rgba(reg),c_,.056,bu&(sidey>.85),depth=.005); ground(ss(.4,.6,pm)); etch(scroll(reg,k*.8,17,4.6,.9,.32,(.4,.34),gap=.35,stipple=False),c_,.056,bu&(sidey>.85),depth=.005); engrave(t,bu*(sidey<.85)*(L>.0)*(L<.05)*ss(.14,.05,np.abs(((X+np.abs(Z)*.8)/.0050)%1-.5)),1.7e-4)
    md=np.clip(1-(X+1.128)/.16,0,1); mu=ss(.80,.835,sn(24,5,58)+md*.34+t.crev*.2)*ss(0,.15,md); t.M*=1-mu; t.lay(mu*.95,np.array([.115,.080,.050],f32)*(.6+.8*sn(220,3,59))[:,None],.93,0,name='dried_mud'); t.H+=mu*(sn(260,3,60)-.3)*1.4e-4; soft=(M('velvet')|M('braid')).astype(f32); hz=(ash+0)*np.maximum(np.exp(-((X-.14)/.07)**2),np.exp(-((X+.42)/.08)**2)); t.lay(hz*ss(.35,.65,sn(12,4,61))*.45,(.030,.015,.007),.27,name='hand_grime')
print('base %.1f'%(time.time()-t0),flush=True)
mt=(st|br)*1.; scratch(t,mt,.36,None,520,1,6,.80,1,.28,1.2e-5); nicks(t,mt*(1-clean),.35,70,6,4e-4); t.lay(st*ss(.50,.85,t.edge+(sn(40,3,71)-.5)*.35)*.75,(.62,.61,.59),.21,1,name='edge_polish'); t.lay(br*ss(.40,.9,t.crev+(sn(26,4,72)-.5)*.6)*.6,(.10,.052,.020),.5,.8,name='patina'); t.lay(br*ss(.64,.78,sn(26,4,73)+t.crev*.35)*.5,(.07,.18,.12),.8,.1,name='verdigris')
specks(t,st*(1-clean),.42,140); q_=sn(34,5,74)+t.crev*.34; ir=st*(1-clean); t.lay(ir*ss(.62,.74,q_)*.65,(.050,.036,.030),.6,.75,name='rust_stain'); t.rust(ir*ss(.735,.77,q_)*.88,.05,h=5e-5)
cl=1-clean*.96; t.smudges(cl,.10); t.grime(cl*(1-soft*.5),.95,(.017,.012,.008),.70); t.dust(cl,.24,(.27,.225,.165))
t.save(out,'Halberd_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
