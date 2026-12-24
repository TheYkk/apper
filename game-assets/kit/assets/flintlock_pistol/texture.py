import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=171); t.rescale(1.9); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=36 if hi else 18; sidey=np.abs(t.N[:,1]); B=gen.B/1e3; G=(.085,.045,.018); an=np.arctan2(Z-B,Y); SIL=(.72,.71,.68)
ba=M('barrel'); lk=M('lock'); br=M('brass'); st=M('steel'); si=M('silver'); go=M('gold'); wa=M('walnut')
def alpha(a): return rgba(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)))
def rings(poly,cx,cz,w,h,k,rs,inside=True):
    "lines that follow a drawn outline at the given distances (inside or outside), plus the distance field"
    im=Image.new('L',(int(w*k),int(h*k)),0); ImageDraw.Draw(im).polygon([((x-cx+w/2)*k,(cz+h/2-z)*k) for x,z in poly],fill=255); a=np.asarray(im)>0; d=ndi.distance_transform_edt(a if inside else ~a)/k; ln=np.zeros(a.shape,f32)
    for r,lw in rs: ln=np.maximum(ln,ss(lw,lw*.6,np.abs(d-r))*(d>0))
    return ln,d
# ---- walnut : figure follows the bend of the stock, oil finish, carved and wired ----
from scipy.spatial import cKDTree
u_=np.linspace(0,1,len(gen.SC)); uu=np.linspace(0,1,6000); cs_=np.stack([np.interp(uu,u_,ndi.gaussian_filter1d(np.interp(np.linspace(0,1,400),u_,gen.SC[:,k_]),4,mode='nearest')[np.clip((u_*399).round().astype(int),0,399)]) for k_ in(0,1)],1)/1e3; cs_[:,0]=ndi.gaussian_filter1d(cs_[:,0],120,mode='nearest'); cs_[:,1]=ndi.gaussian_filter1d(cs_[:,1],120,mode='nearest'); Lc=np.r_[0,np.cumsum(np.hypot(*np.diff(cs_,axis=0).T))]; tg_=np.gradient(cs_,axis=0); tg_/=np.linalg.norm(tg_,axis=1)[:,None]; iw=np.flatnonzero(wa); _,ii=cKDTree(cs_).query(t.P[iw][:,[0,2]],workers=-1); dq=t.P[iw][:,[0,2]]-cs_[ii]; Sx=X.copy(); No=Z-.03; Sx[iw]=Lc[ii]+np.einsum('ij,ij->i',dq,tg_[ii]); No[iw]=dq[:,1]*-tg_[ii,0]+dq[:,0]*tg_[ii,1]
P0=t.P; t.P=np.stack([Sx,Y,No],1).astype(f32)
wood(t,wa,(1,.05,.03),(0,1,.3),(0,0,0),[(0,(.125,.054,.020)),(.25,(.078,.031,.0115)),(.5,(.043,.0165,.0066)),(.75,(.021,.0083,.0040)),(1,(.008,.0036,.002))],ring=.0040,rough=.30,relief=3.5e-5,seed=4,fig=1.1,bend=1.7); t.P=P0; fg=fb(np.stack([Sx,Y*.2,No*.2],1),(150,30,30),3,5); t.lay(wa*ss(.52,.72,fg)*ss(.03,.10,np.abs(X-.02))*.30,(.17,.078,.030),.24,name='curl_figure')
# raised beads around lock and side plate mortises, carved shell scrolls behind them
k=ppm
for poly,sy in((gen.lp,-1),(gen.sdp,1)):
    ln,d=rings(poly,0,26,150,56,k,[(2.4,.55),(4.6,.35)],False); m=wa&(Y*sy>0)&(sidey>.45); o=RS if sy<0 else LS; f=lambda a:a if sy<0 else mir(a); s=samp(t,f(alpha(ln)),(0,sy*.0165,.026),*o,.150,m=m,depth=.012,cosmin=.45); t.H+=s*3.4e-4; g_=samp(t,f(alpha(ss(2.2,1.9,np.abs(d-3.4)))),(0,sy*.0165,.026),*o,.150,m=m,depth=.012,cosmin=.45)*(1-s); t.H-=g_*2.2e-4; t.lay(g_*.6,(.020,.009,.004),.55,name='carving')
leaf=[(4,15),(16,5),(34,2),(50,8),(58,15),(50,22),(34,28),(16,25)]; s=both(t,scroll(region(62,30,k,[leaf]),k,91,7.6,1.3,.5,None,gap=.6,stipple=False).rotate(24,expand=True,resample=Image.BICUBIC),(-.082,.0135,.000),.069,wa&(sidey>.35)&(X<-.058),depth=.012,cosmin=.3); w_=ss(.22,.32,sn(70,4,6)+.1); t.H-=s*2.0e-4; t.lay(s*(1-w_)*.8,(.012,.006,.003),.6); t.lay(s*w_,SIL,.24,1,add_h=2.2e-4,name='silver_wire')
s=both(t,scroll(region(104,15,k,[[(0,7),(14,2),(90,1),(104,7.5),(90,14),(14,13)]],[],[(20.4,11.4,9.5),(88.4,11.4,9.5)]),k,92,5.2,1.1,.42,(.9,.36),gap=.5,stipple=False),(.150,.0130,.0315),.104,wa&(sidey>.35)&(X>.095),depth=.008,cosmin=.4); t.H-=s*2e-4; t.lay(s*(1-w_)*.8,(.012,.006,.003),.6); t.lay(s*w_,SIL,.24,1,add_h=2.2e-4,name='silver_wire')
woodwear(t,wa,(.17,.080,.034),.62,5,.40); hd=wa*np.exp(-((X+.085)/.035)**2); t.lay(hd*ss(.35,.65,sn(14,4,7))*.45,(.026,.012,.005),.20,name='hand_grime'); cr=np.abs(fb(np.stack([Sx,Y,Z],1),(12,230,230),3,8)-.5); t.lay(wa*ss(.008,.003,cr)*ss(.55,.68,sn(8,3,9))*.85,(.010,.005,.003),.8,add_h=-2.2e-4,name='wood_cracks')
# ---- barrel : browned twist steel with gold at breech and muzzle ----
damascus(t,ba,(X*.80+an*.0040),.0042,(.034,.019,.012),(.165,.098,.062),1.,3e-5,3,.34); t.lay(ba*ss(.5,.8,sn(12,4,11))*.25,(.055,.022,.014),.42,.8,name='browning'); rb=ba&(Z>B-.003); e=t.edge*(.5+.8*sn(40,4,12))+(sn(170,3,13)-.5)*.3; t.lay(ba*ss(.50,.66,e)*.85,(.42,.40,.37),.27,1,name='edge_polish')
def gold(s): w=ss(.25,.38,sn(70,4,14)+.10); t.H-=s*1.2e-4; t.lay(s,(.025,.015,.010),.55,.6,name='engraving'); t.lay(s*w,GOLD,.23,1,add_h=8e-5,name='gold_inlay')
UP=((0,0,1),(0,1,0)); brm=Pt('barrel_breech$')
a=Art(60,9,k*1.6); a.text(30,4.6,'HOLLIN & VANE * NORTHREACH',5.0,W,'BarlowCondensed-Bold'); gold(samp(t,a.im,(.058,0,B+.0118),*UP,.060,m=brm,depth=.004,cosmin=.9))
q=math.pi/4
for sy in(-1,1): gold(samp(t,scroll(region(74,8.6,k*1.4,[[(0,0),(62,0),(74,4.3),(62,8.6),(0,8.6)]]),k*1.4,93,3.6,.7,.26,(.3,.28),gap=.3,stipple=False) if sy<0 else mir(scroll(region(74,8.6,k*1.4,[[(0,0),(62,0),(74,4.3),(62,8.6),(0,8.6)]]),k*1.4,93,3.6,.7,.26,(.3,.28),gap=.3,stipple=False)),(.049,sy*.0084,B+.0084),(0,sy*math.sin(q),math.cos(q)),(0,-sy*math.cos(q),math.sin(q)),.074,m=brm,depth=.004,cosmin=.9))
a=Art(30,9,k*1.6)
for i,ch in enumerate(('V','P')): a.circ(6+i*10,4.5,3.4,outline=W,lw=.6); a.text(6+i*10,4.6,ch,3.6,W); a.poly([(4+i*10,1.0),(5+i*10,2),(6+i*10,.4),(7+i*10,2),(8+i*10,1.0),(7.6+i*10,2.6),(4.4+i*10,2.6)],W)
a.text(25,4.6,'22',4.4,W); s=samp(t,a.im,(.036,.0121,B-.0002),*LS,.024,m=brm,depth=.003,cosmin=.9); engrave(t,s,2.4e-4)
rg=Pt('barrel$'); u=(an*.0092); gold(rg*ss(.150,.146,np.abs(X-.1295)*8)*ss(.12,.05,np.abs(np.abs(((an*12/(2*np.pi))%1)-.5)*2-np.clip((X-.111)/.022,0,1)))*(X>.112)*(X<.134)); gold(rg*(X>.231)*(X<.2445)*ss(.12,.05,np.abs(np.abs(((an*12/(2*np.pi))%1)-.5)*2-np.clip((.2445-X)/.013,0,1)))); engrave(t,Pt('barrel_rings')*ss(.16,.06,np.abs((an*40/(2*np.pi))%1-.5))*(np.abs(X-.0955)<.0011),1.6e-4)
# ---- lock : colour case hardened, scroll engraved, border lines, signature ----
casehard(t,lk,.30,.45,1.6); ln,d=rings(gen.lp,0,26,130,40,k*1.4,[(1.7,.26),(2.5,.16)]); lpm=Pt('lock_plate$')&(sidey>.8); P1=(0,-.0194,.026); s=samp(t,alpha(ln),P1,*RS,.130,m=lpm,depth=.004,cosmin=.8); engrave(t,s,2.2e-4)
im=Image.new('L',(int(130*k*1.4),int(40*k*1.4)),0); ImageDraw.Draw(im).polygon([((x+65)*k*1.4,(46-z)*k*1.4) for x,z in gen.lp],fill=255); a_=np.asarray(im)>0; gx=np.arange(a_.shape[1])[None]/(k*1.4)-65; gz=46-np.arange(a_.shape[0])[:,None]/(k*1.4); hh=min(a_.shape[0],d.shape[0]); a_=a_[:hh]; d=d[:hh]; gz=gz[:hh]; fld=a_&(d>3.0)&((gx<-26)|(gx>24))&(np.hypot(gx+39,gz-18)>3.6)
s=samp(t,scroll(Image.fromarray((fld*255).astype(np.uint8)),k*1.4,94,4.4,.8,.26,None,gap=.32),P1,*RS,.130,m=lpm,depth=.004,cosmin=.8); engrave(t,s,2.2e-4)
a=Art(26,6,k*1.8); a.text(13,3.1,'HOLLIN',5.0,W); s=samp(t,a.im,(.0085,-.0194,.0192),*RS,.022,m=lpm,depth=.004,cosmin=.8); engrave(t,s,2.6e-4)
ln,d=rings(gen.ck,-8,46,60,70,k*1.4,[(1.7,.24)]); im=(d>2.6); ck=Pt('cock$')&(sidey>.8); PC=(-.008,-.0272,.046); engrave(t,samp(t,alpha(ln),PC,*RS,.060,m=ck,depth=.004,cosmin=.8),2.2e-4); engrave(t,samp(t,scroll(Image.fromarray((im*255).astype(np.uint8)),k*1.4,95,3.2,.7,.24,None,gap=.3),PC,*RS,.060,m=ck,depth=.004,cosmin=.8),2.2e-4)
cb=Pt('cock_boss'); r=np.hypot(X-gen.PV[0]/1e3,Z-gen.PV[1]/1e3); aa=np.arctan2(Z-gen.PV[1]/1e3,X-gen.PV[0]/1e3); engrave(t,cb*(sidey>.7)*ss(.0046,.0049,r)*ss(.18,.07,np.abs((aa*24/(2*np.pi))%1-.5)),1.7e-4)
fr=Pt('frizzen$'); face=fr*(t.N[:,0]<-.35)*(Z>.044); stv=fb(np.stack([Y,Z,X*0],1),(1500,45,1),2,21); g=ss(.60,.72,stv); t.lay(face*.75,(.36,.355,.35),.30,1,name='struck_steel'); t.lay(face*g,(.62,.61,.60),.20,1,add_h=-1.2e-4,name='flint_strikes'); t.lay(face*ss(.60,.70,fb(np.stack([Y,Z,X*0],1),(900,30,1),2,22))*.8,(.05,.045,.04),.5,.8,add_h=-1.6e-4)
# steel screws and hook, niter blue
blued(t,st,(.040,.070,.160),.24,.45); hk=Pt('belt_hook'); bright(t,hk,(.40,.395,.385),.30); engrave(t,hk*ss(.0004,.0002,np.abs(np.abs(Z-np.interp(X,[-.042,-.024,.020,.070,.110,.136],[.0185,.0214,.025,.026,.0256,.026]))-.0026))*(X<.09)*(sidey>.6),1.6e-4)
# ---- brass : cast, filed and engraved ----
brass(t,br,.8); ln,d=rings(gen.sdp,0,26,130,40,k*1.4,[(1.4,.24)]); sp=Pt('side_plate$')&(sidey>.8); P2=(0,.0183,.026); engrave(t,samp(t,mir(alpha(ln)),P2,*LS,.130,m=sp,depth=.004,cosmin=.8),2.2e-4,G); engrave(t,samp(t,mir(scroll(Image.fromarray(((d>2.0)*255).astype(np.uint8)),k*1.4,96,3.4,.7,.24,None,gap=.3)),P2,*LS,.130,m=sp,depth=.004,cosmin=.8),2.2e-4,G)
tl=math.radians(gen.tilt); E=gen.E/1e3; q=t.P-np.array([E[0],0,E[1]],f32); lx_=q[:,0]*math.cos(tl)-q[:,2]*math.sin(tl); lz_=q[:,0]*math.sin(tl)+q[:,2]*math.cos(tl); al=np.arctan2(Y,lx_); bc=Pt('butt_cap$'); sec=np.abs((al*12/(2*np.pi))%1-.5); engrave(t,bc*ss(.05,.02,sec)*(lz_<-.0045)*(lz_>-.0165),2.2e-4,G); engrave(t,bc*np.maximum(ss(.0003,.00015,np.abs(lz_+.0042)),ss(.0003,.00015,np.abs(lz_+.0052))),2.2e-4,G); engrave(t,bc*(lz_>-.0038)*ss(.16,.06,np.abs(((al*40/(2*np.pi))+lz_/.0050)%1-.5)),1.7e-4,G); engrave(t,Pt('butt_petals')*ss(.12,.04,np.abs(((lz_+.0128)*320+np.abs((al*12/(2*np.pi)+.5)%1-.5)*5)%1-.5)),1.2e-4,G)
cs=Pt('cap_strap'); ph=lz_/.0056; engrave(t,cs*(sidey>.6)*ss(.13,.05,np.abs((ph+np.abs(lx_)/.007)%1-.5)),1.9e-4,G); gu=Pt('guard$'); dn=gu*(t.N[:,2]<-.55)*(Z<-.004); engrave(t,dn*np.maximum(ss(.10,.04,np.abs(((X+Y)/.0033)%1-.5)),ss(.10,.04,np.abs(((X-Y)/.0033)%1-.5)))*ss(.014,.010,np.abs(X)),2e-4,G); engrave(t,gu*(t.N[:,2]<-.4)*ss(.0003,.00015,np.abs(np.abs(Y)-.0036)),1.8e-4,G)
kp=Pt(r'key_\d'); 
for x in(196,128): z=gen.sc(x)[0]+4; rr=((X-x/1e3)/.0084)**2+((Z-z/1e3)/.0036)**2; engrave(t,kp*ss(.12,.05,np.abs(rr-.66)),1.8e-4,G)
nc=Pt('nose_cap'); engrave(t,nc*np.maximum(ss(.0003,.00015,np.abs(X-.2368)),ss(.0003,.00015,np.abs(X-.2380))),2.2e-4,G); a2=np.arctan2(Z-.0325,Y); engrave(t,nc*(X>.2384)*(X<.2500)*ss(.10,.04,np.abs(np.abs(((a2*16/(2*np.pi))%1)-.5)*2-np.clip((X-.2390)/.0095,0,1))),1.8e-4,G)
# silver
bright(t,si,(.62,.605,.57),.26); tp=Pt('thumb_plate'); a=Art(26,16,k*2); a.circ(13,8,5.2,outline=W,lw=.45); a.text(13,8.3,'A V',5.2,W); a.poly([(10,2.0),(11.4,2.9),(13,.9),(14.6,2.9),(16,2.0),(15.4,3.6),(10.6,3.6)],W); [a.line([(13+sx*6.2,8+dz),(13+sx*(9.4-abs(dz)*.6),8+dz*.4)],W,.35) for sx in(-1,1) for dz in(-3,-1.5,0,1.5,3)]; ar=math.radians(gen.onwrist(-68)[2]); nn=(math.sin(ar),0,math.cos(ar)); s=samp(t,a.im,tuple(np.array(gen.onwrist(-68,.6)[:2])[[0,0,1]]*np.array([1,0,1])/1e3),nn,(0,1,0),.026,m=tp,depth=.004,cosmin=.8); engrave(t,s,2.4e-4,(.03,.025,.022))
bb=Pt('butt_boss'); r=np.hypot(lx_,Y); engrave(t,bb*(r>.0052)*(r<.0086)*ss(.16,.06,np.abs((al*24/(2*np.pi))%1-.5)),1.8e-4,(.03,.025,.022)); gilt(t,go,.35)
# ---- flint, leather, powder, rod ----
fl=M('flint'); v=sn(26,5,31); c,_=t.cells(75,32); t.lay(fl,ramp(v,[(.25,(.022,.020,.019)),(.5,(.070,.060,.050)),(.75,(.20,.165,.125))]),.26+.2*v,0); t.H+=fl*(np.sin(c*42)*.5*3e-5+np.minimum(c,.8)**2*6e-4); t.lay(fl*ss(.4,.8,t.edge)*.6,(.34,.30,.25),.35,name='flint_edges'); t.lay(fl*ss(.70,.76,sn(60,4,33))*.7,(.52,.47,.38),.75,name='chalk_cortex')
leather(t,M('leather'),(.115,.052,.024),.7); pw=M('powder'); c,ci=t.cells(1000,34); t.lay(pw,np.array([.020,.020,.021],f32)*(.5+1.2*ci)[:,None],.55,.2); t.H+=pw*(.5-c)*7e-4; rw=M('ramwood'); wood(t,rw,(1,0,0),(0,0,1),(0,0,.0195),WALNUT,ring=.0022,rough=.36,seed=9); ho=M('horn'); t.base(ho,(.045,.034,.024),.22,var=.3); t.lay(ho*ss(.5,.75,sn(24,4,35,sq=(.2,1,1)))*.7,(.36,.25,.13),.22,name='horn_streaks')
print('base %.1f'%(time.time()-t0),flush=True)
mt=(ba|lk|br|st|si|go)*1.; scratch(t,mt,.34,None,640,2,6,.80,1,.26,1e-5); nicks(t,mt*(1-ba),.28,95,5,2.4e-4); t.lay(br*ss(.62,.78,sn(26,4,41)+t.crev*.38)*.5,(.07,.18,.12),.8,.1,name='verdigris'); t.lay(si*ss(.4,.9,t.crev+(sn(24,4,42)-.5)*.7)*.7,(.055,.048,.044),.5,.8,name='tarnish'); specks(t,ba|lk|st,.36,170)
# burnt powder round the pan, vent, frizzen and muzzle
so=np.maximum.reduce([t.near((.021,-.022,.043),.030)*(lk|br|ba|wa|go|fl),t.near((.020,-.013,.044),.034)*(ba|go),ss(.254,.264,X)*Pt('barrel$')]); q_=ss(.30,.72,so*(.55+.9*sn(34,5,43))+t.crev*.12*(so>.05)); t.lay(q_*.80,(.012,.011,.010),.78,.15,name='powder_soot'); t.lay(ss(.05,.35,so)*(ba|lk)*ss(.45,.7,sn(50,4,44))*.35,(.17,.12,.075),.6,.5,name='powder_burn')
gr=(1-fl*.7); t.smudges(gr,.08); t.grime(gr,.90,(.018,.012,.008),.66); t.dust(gr,.20,(.28,.235,.17)); t.base(M('void'),(.004,.004,.004),.95)
t.save(out,'FlintlockPistol_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
