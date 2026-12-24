import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=101 if setn=='bow' else 107); t.rescale(1.4); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=18 if hi else 10; sidey=np.abs(t.N[:,1])
gilt(t,M('brass'),.30,(.70,.45,.16),(.78,.55,.24)); bright(t,M('silver'),(.66,.65,.62),.26); bright(t,M('steel'),(.44,.43,.41),.30); iron(t,M('iron'),(.115,.113,.11),.42,hammer=.7,rust=.35,wear=.6,f=60); t.base(M('void'),(.005,.004,.003),.95)
def stag(k,w=40,h=44):
    "front view of a stag head with antlers, white on clear"
    im=Image.new('L',(int(w*k),int(h*k)),0); D=ImageDraw.Draw(im); c=w/2; P=lambda p:[((c+x)*k,y*k) for x,y in p]
    for s in(-1,1):
        D.polygon(P([(0,22),(s*3.6,23),(s*4.2,27),(s*2.6,34),(s*2.2,39),(0,41.5)]),fill=255); D.polygon(P([(s*3.6,24.6),(s*9.6,21.4),(s*10.6,23.4),(s*6,27.2),(s*4,27.4)]),fill=255)
        be=spl_(np.array([(s*2.4,22),(s*4.6,17),(s*9.6,13),(s*12.6,7.4),(s*10.4,1.8)]),30)
        for i in range(len(be)-1): D.line(P([tuple(be[i]),tuple(be[i+1])]),fill=255,width=max(1,int((1.9-1.2*i/len(be))*k)))
        for u,q in((6,[(s*2.4,15),(s*2.0,11)]),(13,[(s*7.6,8.4),(s*6.4,3.6)]),(18,[(s*14.4,12.2),(s*17.0,9.6)]),(23,[(s*15.4,6.8),(s*17.4,3.4)])): D.line(P([tuple(be[u])]+q),fill=255,width=max(1,int(1.05*k)),joint='curve')
        D.ellipse([*P([(s*2.5-.75,28)])[0],*P([(s*2.5+.75,29.5)])[0]],fill=0)
    D.line(P([(0,24),(0,35)]),fill=0,width=int(.5*k)); D.ellipse([*P([(-1.3,38.2)])[0],*P([(1.3,40.2)])[0]],fill=0); return im
def spl_(p,n): 
    from scipy.interpolate import CubicSpline as C; s=np.linspace(0,1,len(p)); return C(s,p)(np.linspace(0,1,n))
def vine(s,v,per,amp,w,leaf=(.0024,.0015),off=.0014):
    "running stem with leaves on alternate sides; returns stem and leaf masks"
    d=np.abs(v-amp*np.sin(s/per*2*np.pi))/np.sqrt(1+(amp*2*np.pi/per*np.cos(s/per*2*np.pi))**2); st=ss(w,w*.55,d); q=s/(per/2)+.25; p=(q%1-.5)*per/2; ce=np.where(np.floor(q)%2==0,1,-1); a=p; b=v+ce*off*-1; e=np.hypot(a/leaf[0],b/leaf[1]); lf=ss(1.05,.9,e)*(1-ss(.0,.5,ss(.00030,.00012,np.abs(b)))*.8); return st,lf
if setn=='bow':
    xs=np.linspace(-870,870,1201); c_=np.interp(X*1e3,xs,[gen.cz(x) for x in xs])/1e3; hb=np.interp(np.abs(X)*1e3,xs,[gen.sitp(abs(x),gen.BW)[1] for x in xs])/1e3; zl=(Z-c_)/hb; ye=M('yew'); an=np.arctan2(Z-c_,Y); u=an*.0150
    HE=[(0,(.42,.175,.060)),(.3,(.30,.110,.036)),(.6,(.185,.060,.020)),(1,(.065,.022,.009))]; SA=[(0,(.56,.37,.175)),(.35,(.47,.29,.125)),(.7,(.34,.19,.075)),(1,(.19,.095,.036))]
    wood(t,ye,(1,0,0),(0,0,1),(0,0,-.05),HE,ring=.0026,rough=.32,seed=5,fig=.5,pore=.7,relief=5e-5); C0=t.C.copy(); H0=t.H.copy(); wood(t,ye,(1,0,0),(0,0,1),(0,0,-.05),SA,ring=.0030,rough=.34,seed=6,fig=.35,pore=.6,relief=4e-5); b_=ss(.36,.46,zl+(sn(9,4,3)-.5)*.35+(fb(np.stack([X,Y,Z],1),(8,160,160),3,4)-.5)*.14)*ye; t.C[:]=t.C*b_[:,None]+C0*(1-b_[:,None]); 
    # pin knots with swirled dark centres
    c,ci=fb(np.stack([X,Y,Z],1),(1,1,1),1,1)*0,0; kn=t.cells(26,11); q=ss(.10,.03,kn[0])*(kn[1]>.6)*ye; t.lay(q*.8,(.055,.020,.008),.45,add_h=-1e-4,name='pin_knots'); t.lay(ss(.17,.10,kn[0])*(kn[1]>.6)*ye*.35,(.20,.075,.026),.4)
    # inked vine along both flanks, thin border lines, burnt rings by the bindings
    ax=np.abs(X); zone=np.zeros(t.n,f32)
    for a,b in((.172,.308),(.336,.492),(.518,.676)): zone=np.maximum(zone,ss(a,a+.002,ax)*ss(b,b-.002,ax)*ss(a+.0,a+.002,ax))
    v=(zl+.10)*hb; stm,lf=vine(ax,v,.026,.0030,.00055,(.0036,.0019),.0008); f=ye*zone*(sidey>.35)*ss(.0082,.0078,np.abs(v)); w_=ss(.24,.38,sn(60,4,13)+.10); ink=np.maximum(stm,lf)*f; t.lay(ink*w_*.92,(.014,.010,.009),.42,add_h=-7e-5,name='ink_vine'); t.lay(lf*f*ss(.0010,.0004,np.abs(v+0))*0,(.6,.4,.1))
    be=ss(.0008,.0004,np.hypot((ax/.013%1-.5)*.013,np.abs(v)-.0066))*f; t.lay(be*w_*.9,(.36,.030,.018),.42,name='red_dots')
    for a in(.166,.313,.331,.497,.513,.681): t.lay(ye*ss(.0005,.0003,np.abs(ax-a))*.85,(.020,.009,.005),.6,add_h=-2e-4,name='brand_burn')
    k=ppm*2
    for x_ in(-.112,): s=both(t,rgba(stag(k)),(x_,.0165,gen.cz(-112)/1e3-.0004),.0205,ye,depth=.012,cosmin=.3); t.lay(s*.92,(.010,.006,.004),.7,add_h=-2.5e-4,name='brand_burn')
    a=Art(60,8,ppm*2); a.text(30,4,'· 78 LB · HARROWGATE BOWYERS ·',5.4,W); s=samp(t,a.im,(-.238,-.016,gen.cz(-238)/1e3+.0055),*RS,.058,m=ye,depth=.012,cosmin=.1); t.lay(s*0,(.012,.007,.004),.6)
    woodwear(t,ye,(.62,.42,.22),.75,5,.30); pol=ye*np.exp(-((ax-.10)/.05)**2); t.R-=pol*.08
    # grip : hide wrap, spiral seam, stitches along the belly
    le=M('leather'); leather(t,le,(.060,.030,.017),.46); sp=((X+.064)/.0205-an/(2*np.pi)); fsp=sp%1; e1=np.minimum(fsp,1-fsp); t.H+=le*ss(0,.10,e1)*5e-4; t.lay(le*ss(.10,.02,e1)*.75,(.010,.006,.004),.75,name='wrap_seams'); stitches(t,le.astype(f32),u,(e1-.17)*.0205,.0034,.00045,(.52,.38,.20)); cro=np.minimum(np.abs(((fsp-.5)*.0205+u)/.0048%1-.5),np.abs(((fsp-.5)*.0205-u)/.0048%1-.5)); t.lay(le*ss(.10,.05,cro)*(e1>.27)*.6,(.012,.007,.004),.65,add_h=-2e-4,name='tooling'); t.lay(le*np.exp(-(X/.035)**2)*ss(.35,.65,sn(12,4,14))*.45,(.022,.011,.007),.26,name='hand_grime')
    ld=M('leather_dark'); leather(t,ld,(.135,.062,.028),.5,seed=9); dx=ax-.066; h,ma=braid(an*.0175,dx,2*np.pi*.0175/8,.0030,.0014); t.H+=ld*(h-1)*7e-4; t.lay(ld*(1-ma)*.9,(.012,.006,.004),.75,name='braid_grooves')
    # thread bindings : fine turns of waxed red and dark silk
    th=M('thread'); pit=.00085; q=(X/pit+an/(2*np.pi))%1; r_=np.sqrt(np.clip(1-(2*q-1)**2,0,1)); red=(np.abs(ax-np.select([ax<.2,ax<.4,ax<.6],[.150,.322,.505],.690))<.0032); t.lay(th,np.where(red[:,None],np.array([.19,.012,.010],f32),np.array([.030,.024,.020],f32))*(.45+.75*r_)[:,None],.42,0); t.H+=th*(r_-1)*2.0e-4; t.lay(th*ss(.4,.1,r_)*.7,(.008,.005,.004),.7,name='thread_grooves')
    # horn : dark to honey streaks along the curl, carved flutes, groove
    ho=M('horn'); s_=ax; st=fb(np.stack([X,Y,Z],1),(26,420,420),3,15); tip=ss(.905,.955,ax); t.lay(ho,ramp(st+(tip-.4)*.35,[(.2,(.016,.012,.010)),(.5,(.055,.036,.022)),(.72,(.24,.145,.065)),(1,(.52,.37,.20))]),.20+(st-.5)*.12,0); hz=np.interp(ax,[p/1e3 for p in(838,866,892,916,938,956,965)],[gen.cz(838)/1e3,gen.cz(866)/1e3,gen.cz(866)/1e3-.017,gen.cz(866)/1e3-.029,gen.cz(866)/1e3-.031,gen.cz(866)/1e3-.022,gen.cz(866)/1e3-.009]); ah=np.arctan2(Z-hz,Y); fl=ho*ss(.846,.850,ax)*ss(.884,.880,ax); sq=(ah*8/(2*np.pi)+ax/.022)%1; engrave(t,fl*ss(.16,.06,np.abs(sq-.5)),3.6e-4,fill=(.008,.006,.005)); 
    for a in(.8455,.8855,.9185,.9215): engrave(t,ho*ss(.0006,.0003,np.abs(ax-a)),3e-4,fill=(.008,.006,.005))
    # pearl plate
    pe=M('pearl'); v1=t.warp(30,.03,3,16).noise(30,4,17); t.lay(pe,ramp(v1,[(.3,(.62,.66,.68)),(.45,(.74,.70,.66)),(.55,(.60,.70,.64)),(.65,(.72,.62,.70)),(.8,(.78,.76,.68))]),.12,.25); d=np.hypot((X-.109)/.0245,(Z-gen.cz(108)/1e3+.0002)/.0058); engrave(t,pe*ss(.05,.02,np.abs(d-.86)),1.2e-4,fill=(.03,.02,.015)); a_=np.arctan2((Z-gen.cz(108)/1e3)/.0058,(X-.109)/.0245); engrave(t,pe*ss(.10,.04,np.abs((a_*8/(2*np.pi))%1-.5))*(d<.62)*(d>.1),1.0e-4,fill=(.03,.02,.015)); t.lay(Pt('arrow_plate')*ss(.5,.8,sn(300,2,18,sq=(.03,1,1)))*(np.abs(Z-gen.cz(108)/1e3)<.004)*.4,(.35,.30,.24),.45,name='arrow_rub')
    # string : twisted flax, waxed; servings tight and dark; woollen puffs
    st_=M('string'); se=M('serving'); ps=[p/1e3 for p in gen.STR]; S_,A_=polycoord(t,st_|se,ps); S_=np.where(np.abs(Y)+np.abs(Z-gen.ZS/1e3)<.004,X,S_); rope(t,st_,S_,A_,(.52,.41,.25),.0052,3,2.4e-4); qz=(S_/.00080+A_/(2*np.pi))%1; r_=np.sqrt(np.clip(1-(2*qz-1)**2,0,1)); t.lay(se,np.array([.115,.016,.012],f32)*(.4+.8*r_)[:,None],.5,0); t.H+=se*(r_-1)*1.7e-4; t.lay(se*ss(.4,.1,r_)*.7,(.010,.004,.003),.75,name='thread_grooves'); t.lay(se*(ax<.03)*ss(.35,.65,sn(20,4,19))*.45,(.035,.018,.012),.35,name='hand_grime')
else:
    QZ=gen.QZ/1e3; QY=gen.QY/1e3; an=np.arctan2(Z-QZ,Y-QY); z=Z-QZ; front=ss(.15,.3,-t.N[:,1])
    le=M('leather'); leather(t,le,(.150,.064,.026),.48,1.0); ld=M('leather_dark'); leather(t,ld,(.052,.025,.014),.50,seed=9)
    qv=Pt('quiver_[abc]$'); u=np.where(np.abs(np.cos(an))>.35,z,(Y-QY))
    # panels : oak leaf scroll beside the cap, lozenge diaper beside the mouth, stag shield above the pouch line
    for s_ in(-1,1):
        for x0,x1,sd in((-.283,-.206,21),(.168,.216,22)): 
            w_=(x1-x0)*1e3; s=samp(t,scroll(region(w_,58,ppm,[[(0,0),(w_,0),(w_,58),(0,58)]]),ppm,sd+s_,10.5,2.2,.7,(1.6,.7),gap=.8),((x0+x1)/2,QY+s_*.030,QZ),*(RS if s_<0 else LS),w_/1e3,m=qv&((Y-QY)*s_>0),depth=.026,cosmin=.25); t.H-=s*5e-4; t.lay(s*.85,(.024,.010,.005),.65,name='tooling')
    q=(X+z)/.0190; q2=(X-z)/.0190; lz=np.minimum(np.abs(q%1-.5),np.abs(q2%1-.5)); di=qv*((X>-.172)&(X<.132))*ss(.041,.040,np.abs(z)); t.lay(di*ss(.055,.02,lz)*.85,(.024,.010,.005),.65,add_h=-3.6e-4,name='tooling'); cr=np.hypot(q-np.round(q),q2-np.round(q2))*.0134; at=np.arctan2(q-np.round(q),q2-np.round(q2)); fo=ss(.0030,.0026,cr/(.62+.38*np.abs(np.cos(2*at)))*.8); t.lay(di*fo*.85,(.024,.010,.005),.6,add_h=-4e-4,name='tooling'); t.lay(di*ss(.0008,.0005,cr)*.9,(.74,.48,.18),.3,1,add_h=3e-4,name='brass_pins')
    for x_ in(-.176,-.172,.132,.136,-.2035,-.2865,.1655,.2195): t.lay(qv*ss(.0006,.0003,np.abs(X-x_))*.85,(.020,.009,.005),.65,add_h=-3e-4,name='tooling')
    seam=(z<0)*(np.abs(Y-QY)<.012); bk_=qv*(z<0); t.lay(bk_*ss(.0006,.0002,np.abs(Y-QY))*.9,(.010,.005,.003),.8,add_h=-5e-4,name='wrap_seams')
    for o_ in(-.0034,.0034): stitches(t,bk_.astype(f32)*(np.abs(Y-QY)<.012),X,Y-QY-o_,.0050,.0006,(.56,.42,.23),3e-4)
    # mouth band and lip : stitched rows, punched triangles ; cap ; straps
    mb=Pt('quiver_mouth$'); al=an*.040
    for x_ in(.2255,.2505): stitches(t,mb.astype(f32),al,X-x_,.0044,.00055,(.60,.45,.24))
    tri=np.abs((al/.0085)%1-.5)*2; pp=(X-.2295)/.0050; t.lay(mb*((pp>0)&(pp<1))*ss(0,.12,(1-tri)-pp)*.8,(.012,.006,.004),.65,add_h=-3e-4,name='tooling'); pp=(.2465-X)/.0050; t.lay(mb*((pp>0)&(pp<1))*ss(0,.12,(1-tri)-pp)*.8,(.012,.006,.004),.65,add_h=-3e-4,name='tooling')
    li=Pt('quiver_lip$'); h,ma=braid(al,X-.260,.0220,.0024,.0012); t.H+=li*(h-1)*6e-4; t.lay(li*(1-ma)*.8,(.010,.005,.003),.7,name='braid_grooves'); cp=Pt('quiver_cap$'); stitches(t,cp.astype(f32),al,X+.3005,.0044,.00055,(.60,.45,.24)); 
    for i,x_ in enumerate((-.190,.150)):
        sm=Pt(f'quiver_strap_{i}$')
        for o_ in(-.0062,.0062): stitches(t,sm.astype(f32),al,X-x_-o_,.0040,.0005,(.60,.45,.24))
        for n_ in('a','b'): 
            tl_=Pt(f'buckle_{"ab"[i]}_(tail)$'); stitches(t,tl_*(sidey>.8)*1.,Z,np.abs(X-x_)-.0056,.0036,.00045,(.60,.45,.24)) if n_=='a' else None
    # pouch and flap
    po=Pt('pouch$')&(t.N[:,1]<-.8); fl=Pt('pouch_flap$')&(t.N[:,1]<-.8); px=np.abs(X+.022); pz=Z-(QZ-.002); dd=np.minimum(.059-px,.031-np.abs(pz)); stitches(t,po.astype(f32),np.where(.059-px<.031-np.abs(pz),Z,X),dd-.0062,.0040,.0005,(.60,.45,.24))
    im=Image.new('L',(int(126*ppm),int(53*ppm)),0); D=ImageDraw.Draw(im); pl=[(0,0),(126,0),(126,29),(109,42),(79,48),(63,53),(47,48),(17,42),(0,29)]; ctr=np.array([63,24]); sh=lambda k_:[tuple(((np.array(p)-ctr)*k_+ctr)*ppm) for p in pl]; g=np.zeros((im.height,im.width),f32)
    def ring_(a,b): i2=Image.new('L',im.size,0); d2=ImageDraw.Draw(i2); d2.polygon(sh(a),fill=255); d2.polygon(sh(b),fill=0); return np.asarray(i2)
    brd=np.maximum(ring_(.90,.885),ring_(.80,.785)); st=stag(ppm*.86); im.paste(st,(int(63*ppm-st.width/2),int(2.5*ppm))); f_=scroll(region(126,53,ppm,[[(9,6),(42,6),(40,42),(18,36),(9,26)],[(117,6),(84,6),(86,42),(108,36),(117,26)]]),ppm,29,7.6,1.7,.55,(.9,.5),gap=.6); a_=np.maximum(np.maximum(np.asarray(im),brd),np.asarray(f_)[...,3]); s=samp(t,rgba(Image.fromarray(a_)),(-.022,(gen.QY-53)/1e3,QZ+.0065),*RS,.126,m=fl,depth=.004,cosmin=.8); t.H-=s*4.4e-4; t.lay(s*.88,(.022,.009,.005),.62,name='tooling')
    s2=samp(t,rgba(st),(-.022,(gen.QY-53)/1e3,QZ+.0113),*RS,st.width/ppm/1e3,m=fl,depth=.004,cosmin=.8); t.lay(s2*ss(.30,.46,sn(60,4,31)+.08)*.9,(.70,.44,.16),.34,.9,name='gold_leaf')
    # sling
    sl=Pt('sling$|sling_pad$'); S_,V_,_,tot=strip(t,sl,[np.asarray(gen.PATH['sling'])/1e3]); pa=Pt('sling_pad$')
    for sg in(-1,1): stitches(t,(sl&~pa)*(sidey>.6)*1.,S_,V_-sg*.0075,.0040,.0005,(.60,.45,.24)); stitches(t,pa*(sidey>.6)*1.,S_,V_-sg*.0108,.0044,.00055,(.60,.45,.24))
    h,ma=braid(S_,V_,.030,.0052,.0021); kk=pa*(sidey>.6)*ss(.0082,.0078,np.abs(V_)); t.H+=kk*(h-1)*5e-4; t.lay(kk*(1-ma)*.75,(.012,.006,.004),.7,name='tooling')
    # arrows, in each arrow's own frame
    aw=M('ashwood'); PINE=[(0,(.66,.47,.26)),(.4,(.55,.36,.18)),(.75,(.36,.21,.095)),(1,(.18,.095,.040))]
    for n,(nm,x0,x1,y0,z0,roll,rz) in enumerate(gen.AR):
        m=Pt(nm+'_'); 
        if not m.any(): continue
        c0=np.array([(x0+x1)/2,y0,z0])/1e3; Lh=(x1-x0)/2e3; b=math.radians(rz); ro=math.radians(roll); d=t.P-c0.astype(f32); L=d[:,0]*math.cos(b)-d[:,2]*math.sin(b); zz=d[:,0]*math.sin(b)+d[:,2]*math.cos(b); yy=d[:,1]; ly=yy*math.cos(ro)+zz*math.sin(ro); lz_=-yy*math.sin(ro)+zz*math.cos(ro); r=np.hypot(ly,lz_); aa=np.arctan2(lz_,ly)
        sh=m&aw; wood(t,sh,(1,0,0),(0,0,1),c0,PINE,ring=.0018,rough=.40,seed=40+n,fig=.2,pore=.8)
        col=[(.24,.014,.010),(.014,.050,.13),(.030,.105,.050)][n%3]
        for a,b_,cc in((-.094+Lh-.094,-.094+Lh-.082,col),(Lh-.196,Lh-.193,(.70,.47,.18)),(Lh-.170,Lh-.167,(.70,.47,.18)),(Lh-.112,Lh-.108,(.02,.018,.016))): t.lay(sh*ss(a,a+.0004,L)*ss(b_,b_-.0004,L)*ss(.26,.40,sn(60,4,41)+.12)*.95,cc,.32,name='crest_paint')
        t.lay(sh*ss(Lh-.1660,Lh-.1655,L)*ss(Lh-.1130,Lh-.1135,L)*ss(.24,.38,sn(60,4,42)+.12)*.9,col,.32,name='crest_paint')
        fe=m&(M('feather','feather_grey','feather_cock')); ck=M('feather_cock'); gy=M('feather_grey'); br=(L-r*1.15); ln=np.sin(br/.00062*2*np.pi+sn(60,2,43)*4); bar=ss(-.15,.35,np.sin((L+r*.55)/.0125*2*np.pi+sn(12,3,44+n)*3)); base=np.where(ck[:,None],np.array([.40,.030,.018],f32),np.where(gy[:,None],np.array([.22,.20,.175],f32),np.array([.60,.53,.41],f32))); dk=np.where(ck[:,None],np.array([.12,.010,.008],f32),np.where(gy[:,None],np.array([.055,.048,.042],f32),np.array([.21,.135,.075],f32)))
        t.lay(fe,(base*(1-bar[:,None]*.85)+dk*bar[:,None]*.85)*(.82+.16*ln+(sn(40,3,45)-.5)*.4)[:,None],.62,0,name='feather_bars'); t.H+=fe*ln*3.5e-5; sp=ss(.90,.97,np.sin(br/.0085*2*np.pi+sn(30,2,46+n)*9))*(r>.0085); t.lay(fe*sp*.7,base*.25,.8,add_h=-1.5e-4,name='feather_splits'); t.lay(fe*ss(.0064,.0056,r)*.85,(.64,.54,.36),.35,add_h=1.4e-4,name='feather_quill')
        th=m&M('thread'); q_=(L/.00080+aa/(2*np.pi))%1; r_=np.sqrt(np.clip(1-(2*q_-1)**2,0,1)); t.lay(th,np.asarray((.20,.014,.010) if n%2 else (.40,.29,.15),f32)*(.45+.7*r_)[:,None],.45,0); t.H+=th*(r_-1)*1.8e-4
        no=m&M('horn'); st=fb(np.stack([L,ly,lz_],1),(40,420,420),3,47+n); t.lay(no,ramp(st,[(.25,(.018,.013,.010)),(.55,(.070,.043,.024)),(.8,(.32,.20,.095)),(1,(.55,.40,.22))]),.24,0)
        hd=Pt(nm+'_head$'); 
        if hd.any(): e=t.edge; gr=fb(np.stack([L+lz_*.3,ly,lz_],1),(1100,60,60),2,48); t.H*=1-hd*.5; t.lay(hd*.75,np.array([.30,.30,.305],f32)*(.7+.55*gr)[:,None],.32,1,name='whetstone'); t.lay(hd*ss(.25,.7,e)*.9,(.64,.64,.64),.2,1,name='edge_polish')
    ho=Pt('pouch_toggle'); st=fb(t.P,(60,420,420),3,55); t.lay(ho,ramp(st,[(.25,(.03,.02,.014)),(.55,(.13,.08,.04)),(.8,(.42,.28,.14)),(1,(.6,.45,.26))]),.24,0); tl_=Pt('pouch_loop'); rope(t,tl_,np.arctan2(Z-QZ+.015,X+.022)*.0075,np.arctan2(Y-(gen.QY-54.6)/1e3,np.hypot(X+.022,Z-QZ+.015)-.007),(.42,.30,.16),.0036,2,1.6e-4)
    e=(le|ld)*t.edge*(.5+.9*sn(38,4,23)); t.lay(ss(.40,.8,e)*.75,(.26,.135,.062),.62,name='scuffs'); wp=le*ss(.55,.8,sn(7,4,24)); t.lay(wp*.30,(.24,.115,.050),.58,name='sun_fade'); scratch(t,le|ld,.32,(.21,.10,.045),420,3,5,.80,None,.6)
wo=M('wool'); c,ci=t.cells(230,51); cu=t.warp(60,.02,2,52).noise(260,3,53); t.lay(wo,np.array([.50,.41,.29],f32)*(.30+.95*cu+(sn(30,3,54)-.5)*.4)[:,None],.95,0); t.H+=wo*((cu-.5)*1.5e-3-np.minimum(c,.7)*6e-4); t.lay(wo*ss(.45,.8,t.occ+t.crev*.4)*.6,(.20,.145,.090),.95,name='wool_shadow')
print('base %.1f'%(time.time()-t0),flush=True)
mt=M('iron','brass','silver','steel'); scratch(t,mt,.38,None,520,1,6,.80,1,.28); specks(t,M('iron','steel'),.55,140); q_=sn(34,5,80)+t.crev*.30; t.lay(M('iron')*ss(.55,.68,q_)*.65,(.055,.040,.033),.6,.75,name='rust_stain'); t.rust(M('iron')*ss(.67,.72,q_)*.85,.05,h=4e-5); t.lay(M('silver')*ss(.45,.8,sn(14,4,81)+t.crev*.35)*.6,(.075,.062,.052),.45,1,name='tarnish'); scratch(t,M('horn','leather','leather_dark'),.30,None,420,3,4,.81)
t.smudges(1,.10); t.grime(1-wo*.7,.95,(.017,.012,.008),.70); fe=M('feather','feather_grey','feather_cock','pearl')*.7; d=ss(.68,.82,sn(24,5,94)+t.crev*.30)*(1-fe); t.lay(d*.28,np.array([.10,.072,.046],f32)*(.6+.8*sn(220,3,95))[:,None],.93,0,name='dried_mud'); t.M*=1-.3*d
t.dust(1-fe,.22,(.27,.225,.165))
t.save(out,'Longbow_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
