import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=81 if setn=='sword' else 87); t.rescale(1.5); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=22 if hi else 11
sidey=np.abs(t.N[:,1])
gi=M('gilt'); st=M('steel'); gilt(t,gi,.45); bright(t,M('silver'),(.60,.585,.55),.28); gem(t,M('garnet'),(.20,.004,.008)); gem(t,M('lapis'),(.010,.030,.17),.10); t.lay(M('lapis')*ss(.68,.76,sn(170,3,5))*.9,(.80,.55,.2),.3,.8); t.base(M('void'),(.004,.004,.004),.95)
satin(t,st,(.33,.33,.335),.30,3); t.lay(st*ss(.35,.8,sn(10,5,6)+t.crev*.3)*.45,(.085,.078,.072),.42,1,name='patina')
DZ=gen.DZ/1e3; SX=gen.SX/1e3
if setn=='sword':
    # ---- blade : satin bevels, pattern welded fuller, gilded letters ----
    bl=M('blade'); xm=X*1e3; xs=np.linspace(-6,905,700); hw=np.interp(xm,xs,[gen.bw(x) for x in xs])/1e3; fu_=np.interp(xm,xs,[gen.fw(x) for x in xs])/1e3; az=np.abs(Z); fu=bl*ss(.0004,-.0004,az-fu_)*(X<.615)
    satin(t,bl,(.50,.505,.515),.33,0); ed=bl*ss(.70,.82,az/np.maximum(hw,1e-4)); satin(t,ed,(.62,.625,.635),.25,7)
    ln=fb(np.stack([X,Z,Y],1),(1400,60,1),2,8); t.lay(ed*ss(.55,.8,ln)*.4,(.68,.68,.68),.14,1,name='whetstone')                     # cross strokes left by the stone
    tw=np.sin((X/.0085+np.where(Z>0,1,-1)*az/.0035)*2*np.pi+4*fb(np.stack([X,Z,Y*0],1),(60,120,1),3,9)); core=ss(-.35,.35,tw+.5*np.sin(az/.0011*2*np.pi)); t.lay(fu,np.array([.17,.172,.178],f32)*(1-core)[:,None]+np.array([.37,.372,.378],f32)*core[:,None],.34-.10*core,1,name='pattern_weld'); t.H+=fu*(core-.5)*2.2e-5
    for off in(0,.0011): t.lay(bl*(X<.60)*ss(.00022,.0001,np.abs(az-fu_-.0010-off))*.8,(.09,.085,.08),.5,1,add_h=-1e-4,name='engraving')
    L_=380; a=Art(L_,11,ppm*1.3); 
    def cross(a,x,y,r): 
        a.line([(x-r,y),(x+r,y)],W,.9); a.line([(x,y-r),(x,y+r)],W,.9)
        for u,v in((r,0),(-r,0),(0,r),(0,-r)): a.line([(x+u-(v!=0)*r*.45,y+v-(u!=0)*r*.45),(x+u+(v!=0)*r*.45,y+v+(u!=0)*r*.45)],W,.8)
    def legend(txt):
        a=Art(L_,11,ppm*1.3); n=len(txt); g=(L_-26)/n
        for i,ch in enumerate(txt):
            x=13+g*(i+.5)
            if ch=='+': cross(a,x,5.5,3.6)
            elif ch=='*': [a.circ(x,y,.75,W) for y in(2.9,5.5,8.1)]
            elif ch!=' ': a.text(x,5.4,ch,7.2,W,'SairaStencilOne')
        return a.im
    for s_,o,tx in((-1,RS,'+ FIDES * FERRVM * FATVM +'),(1,LS,'+ NOX * NON * VINCIT +')):
        s=samp(t,legend(tx),(.262,s_*.003,0),*o,L_/1e3,m=fu>.5,depth=.006,cosmin=.5); w=ss(.27,.42,sn(70,4,10)+.09); t.H-=s*1.4e-4; t.lay(s,(.05,.04,.03),.6,.5,name='engraving'); t.lay(s*w,GOLD,.22,1,name='gold_inlay')
    # forte : maker's star, a crowned sun and moon; running beast near the end of the fuller
    a=Art(30,30,ppm*1.3); a.circ(15,15,12.5,outline=W,lw=1.0); a.circ(15,15,5.4,outline=W,lw=.9)
    for i in range(12): an=i*math.pi/6; r1=11 if i%2==0 else 8.6; a.poly([(15+r1*math.cos(an),15+r1*math.sin(an)),(15+6*math.cos(an+.2),15+6*math.sin(an+.2)),(15+6*math.cos(an-.2),15+6*math.sin(an-.2))],W)
    a.circ(13.4,14,.7,W); a.circ(16.6,14,.7,W); a.line([(13.2,16.8),(15,17.6),(16.8,16.8)],W,.6)
    b=Art(30,30,ppm*1.3); b.circ(15,15,11,W); b.d.ellipse([10.5*b.k,2.2*b.k,29*b.k,21*b.k],fill=(0,0,0,0)); b.circ(20,10.5,1.6,W); b.circ(24.5,16,1.0,W)
    for zz in(-1,1):
        for im,x_ in((a.im,.052),(b.im,.075)):
            s=both(t,im,(x_,.0032,zz*.0168),.0115,bl,depth=.005,cosmin=.6); t.H-=s*1.5e-4; t.lay(s,(.06,.05,.04),.5,.6,name='engraving'); t.lay(s*ss(.30,.45,sn(80,4,12)+.08)*.95,GOLD,.24,1,name='gold_inlay')
    # beast : drawn as strokes
    c=Art(60,16,ppm*1.4); P=[(6,9),(12,6.4),(22,6),(34,6.6),(44,5.6),(49,3.4),(54,4.6),(52.5,6.8),(47,8.4),(40,10),(24,10.2),(13,10)]; c.poly(P,W)
    for p in([(14,9),(9,12),(4,13)],[(18,9.6),(16,13),(11,14.6)],[(38,9.6),(44,12),(50,12)],[(35,9.6),(38,13.4),(44,14.6)],[(7,9),(2,6),(4,2.4),(9,2)],[(48.6,4),(47,1.4),(50.4,3)]): c.line(p,W,1.3)
    c.circ(51,4.8,.5,(0,0,0,0)); s=both(t,c.im,(.515,.0028,0),.040,fu>.5,depth=.005,cosmin=.5); t.H-=s*1.3e-4; t.lay(s,(.84,.55,.20),.26,1,name='gold_inlay')
    # use : oil and old blood-dark stain in the fuller, hairlines, nicks along the edges, sharpened rim
    t.lay(fu*ss(.50,.75,sn(14,5,13))*.45,(.055,.045,.038),.35,1,name='patina'); scratch(t,bl,.42,(.68,.68,.68),620,1,6,.80,1,.20,1.0e-5); s1=ss(.70,.80,fb(np.stack([X,Z,Y*0],1),(8,1700,1),1,14)); t.lay(bl*s1*.35,(.60,.60,.60),.18,1,add_h=-5e-6,name='hairlines'); nicks(t,bl*ss(.0040,.0022,hw-az),.55,60,0,5e-4); t.lay(bl*ss(.0010,.0004,hw-az)*.9,(.76,.76,.77),.14,1,name='edge_polish'); pq=sn(260,3,231)+(sn(7,3,232)-.5)*.35; t.lay(bl*(1-ed)*ss(.76,.84,pq)*.85,(.16,.135,.115),.34,1,add_h=-2e-5,name='pits')
    # ---- guard ----
    gu=Pt('guard$'); fl=gu*(sidey>.75); u=np.abs(Z); s=np.zeros(t.n,f32)
    gc=np.interp(Z*1e3,np.linspace(-110,110,111),[gen.gx(z) for z in np.linspace(-110,110,111)])/1e3; dx=X-gc
    h,ma=braid(Z,dx,.0105,.0026,.00115); f=fl*ss(.0361,.0365,u)*ss(.0825,.0821,u)*ss(.0044,.0041,np.abs(dx)); t.H+=f*(h-1)*4.6e-4; t.lay(f*(1-ma)*.85,(.012,.010,.009),.6,name='engraving'); t.lay(f*ma*ss(.5,.95,h)*.65,(.56,.55,.53),.24,1); engrave(t,gu*(sidey<.75)*ss(.14,.06,np.abs(((Z)/.0030)%1-.5))*ss(.0361,.0365,u)*ss(.0825,.0821,u),1.6e-4,amt=.7)
    ec=Pt('ecusson$')&(sidey>.8); r=region(44,30,ppm*1.4,[[(x+17,15-z) for x,z in gen.ec]],[],[(13.5,15,7.6)]); s=both(t,scroll(r,ppm*1.4,7,5.2,1.1,.30,(1.9,.32),gap=.4),(.005,.0134,0),.044,ec,depth=.002); engrave(t,s,2.6e-4); nanako(t,(ec&(s<.05)).astype(f32)*.5,X,Z,.0008,1.2e-4)
    fi=Pt('finial_(lo|hi)$'); cxf=gen.gx(109)/1e3+.0015; an=np.arctan2(np.abs(Z)-.117,X-cxf); engrave(t,fi*ss(.15,.05,np.abs((an*24/(2*np.pi))%1-.5))*(sidey<.8),1.5e-4,amt=.6)
    # ---- grip : oxblood goat leather over cord risers, gold threads, seam at the back ----
    le=M('leather'); leather(t,le,(.115,.014,.010),.44); an=np.arctan2(Z,Y); ris=np.array(gen.ris)/1e3; d=np.min(np.abs(X[:,None]-ris),1); t.lay(le*ss(.0021,.0008,d)*(.4+.6*sn(30,4,15))*.7,(.24,.050,.030),.30,name='hand_polish'); t.lay(le*ss(.0010,.0004,np.abs(d-.0030))*.75,(.020,.004,.004),.7,add_h=-1.6e-4,name='tooling')
    mid=le*ss(.0036,.0042,d); q=((X/.0150)+an/(2*np.pi)*7); q2=((X/.0150)-an/(2*np.pi)*7); lz=np.minimum(np.abs(q%1-.5),np.abs(q2%1-.5)); t.lay(mid*ss(.07,.03,lz)*.75,(.020,.004,.004),.7,add_h=-2.2e-4,name='tooling'); dt=np.hypot(q%1-1*(q%1>.5),q2%1-1*(q2%1>.5)); t.lay(mid*ss(.17,.10,dt)*.9,(.66,.42,.15),.32,.9,add_h=-1.2e-4,name='gold_studs')
    sm=an-np.pi*.5*0; bk_=((an+np.pi*1.5)%(2*np.pi))-np.pi; dv=bk_*.0150; t.lay(le*ss(.00035,.00015,np.abs(dv))*.9,(.010,.003,.003),.8,add_h=-3e-4,name='wrap_seams'); 
    for o_ in(-.0017,.0017): stitches(t,le.astype(f32),X,dv-o_,.0030,.00036,(.60,.42,.18))
    sw=le*np.exp(-((X+.045)/.026)**2)*ss(.35,.65,sn(12,4,16)); t.lay(sw*.5,(.030,.006,.005),.28,name='hand_grime')
    wi=Pt('wire_'); S_,A_=polycoord(t,wi,[np.asarray(gen.WIRE)/1e3]); wire(t,wi,S_,A_,(.60,.585,.55),.0030,1.7e-4); t.lay(wi*ss(.4,.75,sn(12,4,17)+t.crev*.3)*.6,(.060,.050,.045),.42,1,name='tarnish')
    for xc in(-.2196,-.1356):
        tk=Pt('turk_')&(np.abs(X-xc)<.006); h,ma=braid(an*.0165,X-xc,2*np.pi*.0165/10,.0020,.00092); t.H+=tk*(h-1)*6e-4; t.lay(tk*(1-ma)*.9,(.018,.014,.011),.6,name='wire_grooves'); t.lay(tk*ma*ss(.5,.95,h)*.5,(.80,.78,.74),.2,1)
    rm=Pt('ring_mid$'); engrave(t,rm*ss(.22,.10,np.abs((an*44/(2*np.pi))%1-.5))*ss(.0036,.0030,np.abs(X+.126)),1.6e-4)
    # ---- pommel : cloisonne star field, engraved legend ring, leaf border ----
    PX=gen.PX/1e3; r=np.hypot(X-PX,Z); a_=np.arctan2(Z,X-PX); en=M('enamel'); enamel(t,en,(.012,.030,.20)); sec=(a_*12/(2*np.pi))%1; red=en*((np.floor(a_*6/(2*np.pi)+.25)%2)==0)*(r>.0088); enamel(t,red,(.26,.008,.010))
    cl=en*np.maximum(ss(.00042,.00028,np.abs(r-.0088)),np.maximum(ss(.00042,.00028,np.abs(r-.0138)),ss(.00042,.00028,np.abs(((a_*6/(2*np.pi)+.25)%1-.0*1)-.5*0-np.round((a_*6/(2*np.pi)+.25)%1))*r*2*np.pi/6)*(r>.0088))); t.lay(cl,GOLD,.22,1,add_h=9e-5,name='cloisonne')
    po=Pt('pommel$'); zr=po*(sidey>.5); k=zr*(r>.0246)*(r<.0292); lf=np.abs(((a_*28/(2*np.pi))+np.abs(r-.0269)/.0024*.5)%1-.5); engrave(t,k*ss(.12,.04,lf),2.2e-4); engrave(t,zr*np.maximum(ss(.0003,.0002,np.abs(r-.0212)),ss(.0003,.0002,np.abs(r-.0250))),2.4e-4); lip=po*(r>.0160)*(r<.0192); t.lay(lip*.9,(.84,.55,.20),.26,1,name='gold_inlay'); engrave(t,lip*ss(.16,.06,np.abs((a_*52/(2*np.pi))%1-.5)),1.4e-4,fill=(.16,.08,.03))
    edge=po*(sidey<.45)*(r>.027); engrave(t,edge*ss(.10,.04,np.abs(((a_*20/(2*np.pi))+Y/.0065*.5)%1-.5)),1.8e-4)
    pr=Pt('pommel_rim'); t.H+=pr*np.cos(a_*110)*1.0e-4
    scratch(t,st|gi|M('silver'),.40,None,560,2,6,.80,1,.26,1.5e-5); nicks(t,st,.35,90,5,3.5e-4)
else:
    # ---- scabbard leather : deep brown, tooled diaper field, scroll panel, stitched spine seam ----
    le=M('scab_leather'); leather(t,le,(.070,.026,.012),.46,.8); Lx=(X-SX); z=Z-DZ; hwv=np.interp(Lx*1e3,[0,300,600,800,905,925],[31.6,28.6,24,19.4,13.6,11])/1e3; vf=z/hwv; front=le*(sidey>.25)
    pan=np.maximum(ss(.128,.131,Lx)*ss(.258,.255,Lx),ss(.352,.355,Lx)*ss(.772,.769,Lx)); fr=front*pan*ss(.84,.82,np.abs(vf))
    for o_ in(.82,.75): t.lay(front*pan*ss(.00055,.00025,np.abs(np.abs(vf)-o_)*hwv)*.8,(.014,.006,.004),.7,add_h=-3e-4,name='tooling')
    q=(Lx+z)/.0165; q2=(Lx-z)/.0165; sc=front*ss(.352,.355,Lx)*ss(.772,.769,Lx)*ss(.74,.72,np.abs(vf)); lz=np.minimum(np.abs(q%1-.5),np.abs(q2%1-.5)); t.lay(sc*ss(.055,.02,np.abs(lz-.00))*.85,(.014,.006,.004),.65,add_h=-3.4e-4,name='tooling'); t.lay(sc*ss(.022,.008,np.abs(lz-.085))*.6,(.014,.006,.004),.65,add_h=-2e-4,name='tooling')
    # a fleur in each lozenge, touched with old gold
    k_=40 if hi else 20; im=Image.new('L',(16*k_,16*k_),0); fleurs(ImageDraw.Draw(im),8,8.4,3.9,k_); im=np.asarray(im.filter(ImageFilter.GaussianBlur(k_*.12))).astype(f32)/255
    cu=(q+q2)/2; cv=(q-q2)/2; a1=np.round((q));b1=np.round((q2)); dq=q-a1; dq2=q2-b1; lx_=(dq+dq2)/2*.0165; lz_=(dq-dq2)/2*.0165; uu=.5+lz_/.016; vv=.5-lx_/.016; ok=np.flatnonzero((sc>.1)&(uu>0)&(uu<1)&(vv>0)&(vv<1)); fv=np.zeros(t.n,f32); fv[ok]=ndi.map_coordinates(im,[vv[ok]*im.shape[0],uu[ok]*im.shape[1]],order=1,mode='nearest'); t.H-=sc*fv*3.6e-4; t.lay(sc*fv*.9,(.018,.008,.005),.6,name='tooling'); t.lay(sc*fv*ss(.36,.5,sn(46,4,21)),(.62,.39,.14),.36,.85,name='gold_leaf')
    s=both(t,scroll(region(122,46,ppm,[[(0,0),(122,0),(122,46),(0,46)]]),ppm,31,9.5,1.9,.55,(1.4,.6),gap=.7),(SX+.193,.0085,DZ),.122,le&(np.abs(vf)<.73),depth=.010,cosmin=.3); t.H-=s*4.6e-4; t.lay(s*.88,(.014,.006,.004),.65,name='tooling'); g=front*ss(.130,.132,Lx)*ss(.256,.254,Lx)*ss(.74,.72,np.abs(vf))*(1-s); t.lay(g*.35,t.C*1.35,.36,name='hand_polish')
    bkf=le*(Y>0)*(sidey>.25); dv=z; t.lay(bkf*ss(.0004,.0002,np.abs(dv))*0,(.01,.005,.003),.8); em=le*(np.abs(vf)>.9); 
    zz=np.sign(z)*(hwv-np.abs(z)); t.lay(le*ss(.0010,.0004,np.abs(Y))*(z<0)*.9,(.010,.005,.003),.8,add_h=-4e-4,name='wrap_seams')
    for o_ in(-.0019,.0019): stitches(t,(le&(z<0)).astype(f32)*ss(.9,.95,np.abs(vf)),Lx,Y-o_,.0036,.00048,(.44,.32,.17))
    # ---- mounts : scroll field, beaded borders that follow the scallops ----
    mt_=Pt('(locket|mid_mount|chape)$'); satin(t,mt_,(.34,.34,.345),.28,5)
    for rx,x0,x1,h_,sd in(('locket$',.017,.0445,56,41),('locket$',.049,.0815,54,42),('mid_mount$',.2825,.2975,50,43),('mid_mount$',.3145,.330,50,44),('chape$',.8815,.914,18,45)):
        w_=(x1-x0)*1e3; s=both(t,scroll(region(w_,h_,ppm*1.3,[[(0,0),(w_,0),(w_,h_),(0,h_)]],[],[((.030-x0)*1e3,h_/2,10.5)] if x0<.02 else []),ppm*1.3,sd,6.4,1.1,.34,(.9,.34),gap=.45),(SX+(x0+x1)/2,.0105,DZ),w_/1e3,Pt(rx),depth=.012,cosmin=.25); engrave(t,s,2.6e-4)
    ch=Pt('chape$'); ribs=ch*(Lx>.782)*(Lx<.874); hx_=np.minimum(np.minimum(np.hypot(Lx-.800,z)-.0135,np.hypot(Lx-.828,z)-.0118),np.hypot(Lx-.852,z)-.0102); nanako(t,ribs*(hx_>0),Lx,z,.0012,2.2e-4); t.lay(ribs*ss(.0006,.0003,np.abs(hx_-.0002)),GOLD,.24,1,add_h=1e-4,name='gold_inlay')
    # edge line that hugs scalloped edges, from the convex edge mask blurred out by distance in x
    for a,b,n_,am,sg_ in((.082,'locket$',5,.009,1),(.280,'mid_mount$',5,-.008,1),(.332,'mid_mount$',5,.008,1),(.784,'chape$',5,-.010,1)):
        W_=.036 if 'chape' not in b else .034; ph=(z+W_)/(2*W_)*n_; i=np.floor(ph); sc_=a+am*np.abs(np.sin(np.pi*(ph-i)))*np.where(np.abs(i-2)<.6,1.6,1); d=np.abs(Lx-sc_); m_=Pt(b)*ss(.0036,.0032,d)*(np.abs(Lx-a)<.02); t.lay(m_*ss(.0032,.0028,d)*ss(.0008,.0012,d)*.9,GOLD,.25,1,name='gold_inlay'); bd=np.abs((ph*9)%1-.5); t.H-=m_*ss(.0004,.0002,np.abs(d-.0034))*1.5e-4; engrave(t,m_*ss(.12,.05,bd)*ss(.0012,.0016,d)*ss(.0032,.0028,d),1.2e-4,fill=(.16,.08,.03))
    # ---- belt : stitched borders, tooled vine between the studs ----
    be=M('belt'); leather(t,be,(.095,.034,.014),.48,.9,seed=4); S_,V_,K_,tot=strip(t,be,[np.asarray(p)/1e3 for p in gen.PATH.values()]); f=be*(sidey>.6)
    for s_ in(-1,1): stitches(t,f.astype(f32),S_,V_-s_*.0068,.0036,.0005,(.52,.38,.19)); t.lay(f*ss(.0004,.0002,np.abs(V_-s_*.0052))*.7,(.018,.008,.005),.65,add_h=-1.6e-4,name='tooling')
    v=.0024*np.sin(S_/.0190*2*np.pi); vi=ss(.00045,.00025,np.abs(V_-v)/np.sqrt(1+(.0024*2*np.pi/.019*np.cos(S_/.019*2*np.pi))**2)); ph=(S_/.0095+.25)%1-.5; ce=np.where((np.floor(S_/.0095+.25)%2)==0,1,-1); lf=np.hypot(ph*.0095/.0024,(V_+ce*.0012)/.0017); t.lay(f*np.maximum(vi,ss(1.05,.9,lf)*ss(.55,.75,lf))*.8,(.018,.008,.005),.65,add_h=-2.4e-4,name='tooling')
    t.lay(be*(sidey<.5)*.7,(.028,.012,.006),.5,name='burnished_edge'); lo=Pt('belt_loops'); stitches(t,lo.astype(f32)*(sidey>.8),X,(np.abs(Z-np.where(X>.25,(gen.zb-8)/1e3,(gen.za-8)/1e3))-.0046),.0030,.00042,(.52,.38,.19)); wd=be*ss(.45,.8,sn(7,4,22)); t.lay(wd*.35,(.15,.062,.028),.55,name='scuffs')
    engrave(t,Pt('(buckle_plate|strap_end)$')*(sidey>.8)*ss(.10,.04,np.abs(((X+Z*.4)/.0030)%1-.5))*0,1e-4)
    bp=Pt('(buckle|buckle_plate|strap_end|belt_plaque)$')&(sidey>.8); nanako(t,bp*ss(.3,.5,1-t.edge)*(sn(1,1,3)*0+1)*.55,X,Z,.0011,1.6e-4,(.18,.09,.03)); lg=Pt('lug_'); t.H+=0*lg
    for rx in('strap_end$','buckle_plate$','belt_plaque$'):
        m_=Pt(rx)
        if m_.any():
            c=[(X[m_].min()+X[m_].max())/2,.0035,(Z[m_].min()+Z[m_].max())/2]; a=Art(26,16,ppm*1.4); fleurs(a.d,13,8,5.4 if 'plaque' not in rx else 2,a.k,(255,255,255,255)); y_=np.median(Y[m_&(t.N[:,1]<-.8)]); s=samp(t,a.im.rotate(-90,expand=False) if 0 else a.im,(c[0],y_,c[2]),*RS,.026,m=m_,depth=.003,cosmin=.8); engrave(t,s*('plaque' not in rx),2.2e-4,fill=(.10,.045,.015))
    # leather wear : rubbed high edges, scars, dry patches
    al=le|be; e=al*t.edge*(.5+.9*sn(38,4,23)); t.lay(ss(.40,.8,e)*.75,(.19,.085,.040),.62,name='scuffs'); scratch(t,al,.45,(.17,.078,.036),420,3,5,.80,None,.6); scratch(t,st|gi,.40,None,560,2,6,.80,1,.26,1.5e-5); nicks(t,st,.25,90,5,3e-4)
print('base %.1f'%(time.time()-t0),flush=True)
t.lay(st*ss(.45,.8,t.edge+sn(40,3,24)*.35-.1)*.8,(.60,.59,.57),.20,1,name='edge_polish'); specks(t,st,.42,150,4); q_=sn(34,5,25)+t.crev*.30; t.lay(st*ss(.60,.72,q_)*.6,(.055,.042,.036),.55,.8,name='rust_stain'); t.rust(st*ss(.72,.765,q_)*.85,.05,h=4e-5)
gems=M('garnet','lapis').astype(f32); cl=1-gems*.7-M('blade')*.93; t.smudges(cl,.09); t.grime(cl,.95,(.016,.012,.008),.66); t.dust(cl,.20,(.27,.235,.18))
t.save(out,'Longsword_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
