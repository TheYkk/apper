import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wtex import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=31 if setn=='rear' else 37); t.rescale(1.5); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise
B,T=.160,.1305; RS=((0,-1,0),(0,0,1)); LS=((0,1,0),(0,0,1)); W='#efe9dc'; rad=np.hypot(Y,Z-B)
steel=M('steel'); lin=lambda c,w:ss(w,w*.6,np.abs(X-c))
# 1 finishes
hand=(t.near((.38,0,T),.13) if setn=='front' else np.maximum(t.near((.05,0,.10),.07),t.near((-.07,0,.12),.08)))
park(t,M('park'),wear=.52,bias=.10*Pt('heat_shield|shield')+.05*Pt('clamp')); blued(t,M('blued'),wear=.46,bias=.08*ss(.60,.67,X)+.05*Pt('mag_tube')*ss(.44,.47,X)); bright(t,steel,(.42,.41,.39),.32)
bright(t,M('bolt'),(.52,.52,.51),.22,sq=(.05,1,1)); bright(t,M('brass'),(.74,.49,.19),.28); t.base(M('alu'),(.030,.031,.033),.46,.55,var=.12,grain=4e-5,grain_f=1100)
t.base(M('sightblack'),(.020,.020,.022),.55,.4,grain=5e-5); t.base(M('void'),(.006,.006,.006),.9); t.base(M('rubber'),(.022,.021,.021),.80,var=.2,grain=9e-5,grain_f=1100); t.base(M('elastomer'),(.028,.028,.029),.72,var=.15,grain=7e-5,grain_f=1200)
t.base(M('black_plastic'),(.018,.018,.019),.45,grain=5e-5); t.base(M('white_plastic'),(.55,.51,.42),.45,var=.1); t.base(M('red_paint'),(.55,.02,.012),.35); t.base(M('follower_orange'),(.75,.16,.015),.42,grain=3e-5)
t.base(M('fiber'),(.75,.05,.02),.12); t.Em+=M('fiber')[:,None]*np.array([.55,.03,.01],f32)
wd=M('walnut')
wood(t,wd&(Y<0),(1,0,.10),(0,0,1),(-.17,0,.10) if setn=='rear' else (.38,0,T),WALNUT,ring=.0046,rough=.36,seed=3,fig=.9); wood(t,wd&(Y>=0),(1,0,.10),(0,0,1),(-.17,0,.10) if setn=='rear' else (.38,0,T),WALNUT,ring=.0046,rough=.36,seed=4,fig=.9)
def cut(a,c,o,wd_,rx,fill=None,dp=2.2e-4,**k):
    s=samp(t,a.im if hasattr(a,'im') else a,c,*o,wd_,m=Pt(rx),**{'depth':.008,**k})
    if fill:
        fill=hexc(fill)
        w=ss(.35,.5,sn(70,4,95)+.12); t.H-=s*dp; t.lay(s*w,fill,.5,0,name='decals'); t.lay(s*(1-w)*.8,(.012,.011,.010),.6)
    else: engrave(t,s,dp)
    return s
ppm=22 if t.S>2000 else 12
# 2 relief and markings
if setn=='rear':
    # receiver right : border line, scroll corners, maker's mark
    reg=region(196,56,ppm,[[(0,0),(196,0),(196,56),(0,56)]],[[(38,14),(182,14),(182,47),(38,47)]],[(18,42,6.5),(26,51.5,5),(84,53,5),(192,50,6.5)]); reg=np.asarray(reg).copy(); g=scroll(Image.fromarray(reg),ppm,5,8.,1.3,.28,(1.2,.34)); 
    eng=samp(t,g,(.105,-.017,.1390),*RS,.196,m=Pt('receiver$')&(X>.004)&(np.abs(t.N[:,1])>.8)&~((np.abs(X-.150)<.043)&(np.abs(Z-B)<.016)),depth=.0015); engrave(t,eng,2.4e-4)
    a=Art(100,26,20); a.text(50,8.5,'HARROWGATE',15,W); a.line([(4,17),(96,17)],W,.45); a.text(50,21.8,'ARMS WORKS   MODEL 12 TRENCHER',4.6,W); cut(a,(.068,-.017,.1365),RS,.050,'receiver$','#cfc8b6',2.4e-4,depth=.0015)
    a=Art(60,14,24); a.text(30,3.6,'12 GAUGE   2 3/4 & 3 IN.',4.6,W); a.text(30,10.2,'S/N HG12-004417',4.4,W,'ShareTechMono'); cut(a,(.128,-.017,.1330),RS,.050,'receiver$','#cfc8b6',2.0e-4,depth=.0015)
    a=Art(20,20,24); a.circ(10,10,8.6,outline=W,lw=.7)
    for i in range(8): an=i*math.pi/4; r_=7.6 if i%2==0 else 4.8; P_=lambda r,d:(10+r*math.cos(an+d),10+r*math.sin(an+d)); a.poly([P_(r_,0),P_(2.2,.39),(10,10)],W); a.line([P_(r_,0),P_(2.2,-.39)],W,.35)
    cut(a,(.176,-.017,.1330),RS,.015,'receiver$','#cfc8b6',2.4e-4,depth=.0015)
    a=Art(30,6,30); a.text(3,3,'F',5,W); a.text(27,3,'S',5,W); cut(a,(.008,-.0095,.1055),RS,.020,'trigger_plate','#d8d2c4',1.5e-4,depth=.003)
    # rail numbers, trigger face lines
    for i in range(7): a=Art(6,5,40); a.text(3,2.5,str(i*2+1),4.2,W); cut(a,(.0615+i*.020,-.0072,.1839),((0,0,1),(0,1,0)),.0042,'rail$','#d8d2c4',5e-5,depth=.002)
    tr=Pt('trigger$')&(np.abs(t.N[:,1])<.6); t.H+=tr*(np.abs(((Z/.0021)%1)-.5)*2-1)*2.2e-4
    # stock : pressed checkering on the wrist flank behind the cord, brand burn, tallies, stencil
    st=Pt('stock$'); u=X+.14; v=(Z-(.105+.10*u)); inside=np.minimum(np.minimum(.032-np.abs(u),.026-np.abs(v)),(.047-np.abs(u)-np.abs(v))*.7); ck=ss(0,.00025,inside)*st*(np.abs(t.N[:,1])>.35); checker(t,ck,u,v,.0019,32,3.2e-4,worn=ss(.4,.7,sn(8,3,61)))
    bo=st*(np.abs(t.N[:,1])>.35)*np.maximum(ss(.0021,.0018,-inside)*ss(.0006,.0009,-inside),ss(.0036,.0034,-inside)*ss(.0028,.0030,-inside)); t.H-=bo*2.4e-4; t.lay(bo*.75,(.015,.008,.004),.7,name='checker_cuts')
    a=Art(70,70,14); a.circ(35,35,33,outline=W,lw=2.2); a.circ(35,35,28,outline=W,lw=.8)
    for i in range(8): an=i*math.pi/4; r_=24 if i%2==0 else 15; P_=lambda r,d:(35+r*math.cos(an+d),35+r*math.sin(an+d)); a.poly([P_(r_,0),P_(7,.39),(35,35)],W); a.line([P_(r_,0),P_(7,-.39)],W,1.1)
    burn=samp(t,a.im,(-.262,-.021,.092),*RS,.044,m=st,depth=.012); bl_=samp(t,a.im.filter(ImageFilter.GaussianBlur(22)),(-.262,-.021,.092),*RS,.044,m=st,depth=.012); t.lay(bl_*.55,(.020,.009,.004),.6,name='brand_burn'); t.lay(burn*.93,(.006,.004,.003),.75,add_h=-4e-4,name='brand_burn')
    a=Art(120,34,14); r_=np.random.default_rng(3)
    for k in range(17):
        g,i=divmod(k,5); x=6+g*31+i*5.4
        if i<4: a.line([(x+r_.normal(0,.5),4+r_.normal(0,1.2)),(x+r_.normal(0,.7),29+r_.normal(0,1.5))],W,1.5)
        else: a.line([(x-25.5,25+r_.normal(0,1)),(x-1.5,8+r_.normal(0,1))],W,1.5)
    s=samp(t,a.im,(-.270,.021,.100),*LS,.070,m=st,depth=.012); t.lay(s*.85,(.060,.026,.010),.8,add_h=-7e-4,name='tally_cuts'); t.lay(samp(t,a.im.filter(ImageFilter.GaussianBlur(7)),(-.270,.021,.100),*LS,.070,m=st,depth=.012)*(1-s)*.35,(.25,.13,.055),.6)
    a=Art(80,24,14); a.text(40,12,'UNIT 04',20,W,'SairaStencilOne'); t.decal(a.im,(-.268,.021,.058),*LS,.060,m=st,rough=.55,wear=.44,opacity=.8,height=2e-5)
    # cord braid
    c=M('cord'); an=np.arctan2(Z-.118,Y); ph=(X+.098)/.00415-an/(2*np.pi); ac=(ph-np.round(ph))*4.15e-3/2.05e-3; L_=an*.030; ta=Pt('cord_(knot|tails)'); L_=np.where(ta,Z,L_); ac=np.where(ta,(Y+X*2)/.002,ac); q=L_/.0021; w1=np.sin(2*np.pi*(q+ac*.5)); w2=np.sin(2*np.pi*(q-ac*.5)); wv=np.maximum(w1,w2)
    t.lay(c,np.array([.105,.108,.052],f32)*(.55+.45*wv+(t.rnd-.5)*.1+(sn(9,4,96)-.5)*.6)[:,None],.85,0); t.H+=c*(wv*1.7e-4+(sn(1400,2,97)-.5)*6e-5); t.lay(c*(w1*w2<-.55)*.7,(.35,.31,.16),.85); t.lay(c*ss(.5,.75,sn(12,4,98))*.5,(.045,.036,.022),.9)
    # shells : printed hulls
    h=M('hull_red','hull_blue'); t.base(M('hull_red'),(.42,.018,.012),.36,var=.10,grain=2e-5); t.base(M('hull_blue'),(.016,.055,.20),.36,var=.1,grain=2e-5)
    for i in (0,1,2,3,5):
        cx_=.038+i*.025; h_=Pt('shell_hull_%d'%i); an=np.arctan2(X-cx_,Y-.031); t.H+=h_*np.cos(an*44)*2.2e-5*(Z<.166); z0=(108+[0,2,0,1,3,0][i])/1e3
        a=Art(18,30,30); a.text(9,4.5,'12',9,W); a.text(9,12,'HARROWGATE',3.4,W); a.text(9,16.6,'00 BUCK' if i!=2 else 'SLUG',4.6,W); a.line([(1,19.8),(17,19.8)],W,.5); a.text(9,22.6,'2 3/4 IN  9 PELLET' if i!=2 else '1 OZ  RIFLED',2.8,W,'BarlowCondensed-Medium')
        t.decal(a.im,(cx_,.0414,z0+.049),(0,1,0),(0,0,1),.0150,m=h_,rough=.4,wear=.28,depth=.004)
    a=Art(60,8,20); a.text(30,4,'HG  SIDE SADDLE  6',5,W); t.decal(a.im,(.1005,.020,.1625),*LS,.06,m=Pt('saddle_plate'),rough=.5,wear=.3,depth=.003)
    a=Art(24,100,14); a.text(12,50,'HG',14,W); s=samp(t,a.im,(-.375,0,.075),*((-1,0,0),(0,0,1)),.024,m=Pt('recoil_pad'),depth=.005); t.H+=s*4e-4
    rp=Pt('recoil_pad')&(t.N[:,0]<-.7); t.H+=rp*(1-s)*(np.sin((Z+Y)*2*np.pi/.0032)*np.sin((Z-Y)*2*np.pi/.0032)>0)*2.2e-4
else:
    a=Art(90,8,22); a.text(45,4,'12 GA   3 IN. CHAMBER   CYL BORE   PROVED',5.4,W); 
    a=Art(60,8,22); a.text(30,4,'12 GA  3 IN.  CYL BORE',5.6,W); cut(a,(.6135,-.0109,B),RS,.030,'barrel$','#cfc8b6',1.6e-4,depth=.004); a=Art(60,8,22); a.text(30,4,'HARROWGATE ARMS',5.6,W); cut(a,(.6135,.0109,B),LS,.030,'barrel$',None,1.6e-4,depth=.004)
    kn=Pt('mag_cap_ring|forend_nut'); fr=Pt('forend$'); an=np.arctan2(Y,Z-T); t.H+=fr*np.cos(an*60)*0
    # corn-cob grooves hold dirt and the ribs are palm polished
    r=np.hypot(Y,Z-T); gr=fr*ss(.0232,.0214,r); t.lay(gr*.72,(.014,.008,.005),.75,name='groove_dirt'); t.lay(fr*ss(.0238,.0246,r)*(.3+.7*sn(20,4,62))*.55,t.C*1.7+.015,.26,name='hand_polish')
    # heat bloom and louvre burrs on the shield, straw to blue near the muzzle end
    hs=Pt('heat_shield'); x=np.clip((X-.36)/.20+(sn(9,3,63)-.5)*.5,0,1); hc=ramp(x,[(0,(.05,.05,.05)),(.35,(.11,.080,.045)),(.6,(.10,.055,.060)),(.8,(.055,.060,.115)),(1,(.06,.075,.10))]); t.lay(hs*ss(.05,.5,x)*.55,hc,.42,.95,name='heat_tint')
    # travel marks of the pump on the magazine tube
    mt_=Pt('mag_tube'); tv=mt_*ss(.462,.468,X)*ss(.572,.56,X); s=ss(.52,.70,sn(300,2,64,sq=(.012,1,1))+.12*sn(8,3,65)); t.lay(tv*s*.7,(.34,.33,.31),.25,1,add_h=-1e-5,name='travel_marks'); ab=Pt('action_bars'); t.lay(ab*ss(.45,.7,sn(300,2,66,sq=(.012,1,1)))*.6,(.60,.59,.56),.2,1)
woodwear(t,wd,(.19,.095,.040),.55,0,.38)
print('base %.1f'%(time.time()-t0),flush=True)
# 3 wear
mt=M('park','blued','steel','bolt','brass','alu','sightblack')
t.chips(M('alu'),.56,primer=(.05,.05,.05),metal_c=(.56,.56,.55),rust=0,flat=.12,thick=3e-5); e=M('sightblack')*ss(.45,.75,t.edge*(.5+.9*sn(50,4,67))); t.lay(e*.85,(.42,.41,.39),.3,1,name='edge_polish')
scratch(t,M('park','blued'),.30,(.20,.195,.185),820,1,5,.82,1,.32); scratch(t,M('park','blued'),.22,(.18,.175,.165),380,6,2,.84,1,.32); scratch(t,steel|M('bolt','brass'),.45,None,420,2,5,.80,1,.25); scratch(t,M('rubber','elastomer','hull_red','hull_blue','black_plastic'),.4,None,420,3,4,.81)
t.lay(M('rubber','elastomer')*ss(.4,.8,t.edge*(.5+.8*sn(40,3,68)))*.5,(.075,.072,.068),.75,name='scuffs')
if setn=='rear':
    rc=Pt('receiver')&(np.abs(t.N[:,1])>.5); hr=rc*ss(.60,.74,sn(46,5,69)*.75+sn(5,3,70)*.42); t.lay(hr*.22,(.21,.20,.185),.38,.95,name='holster_wear'); br=Pt('bolt$'); t.lay(br*ss(.5,.7,sn(300,2,71,sq=(.012,1,1)))*.6,(.72,.71,.69),.16,1)
    t.lay(Pt('trigger$|slide|safety$')*ss(.3,.7,sn(30,4,72)+t.edge*.3)*.6,(.60,.59,.56),.2,1,name='hand_polish')
    pk=np.exp(-((X-.190)/.035)**2)*np.exp(-((Z-B)/.020)**2)*(Y<0); t.lay(pk*ss(.25,.6,sn(40,4,73)+.15)*.7*mt,(.013,.012,.011),.7,.3,name='soot')
else:
    mz=np.maximum(ss(.655,.672,X)*ss(.0125,.010,rad)*.85,Pt('bore')*.8)*ss(.25,.6,sn(45,4,74)+.2); t.lay(mz,(.011,.010,.010),.75,.2,name='soot')
specks(t,M('park'),.45,130); specks(t,M('blued'),.22,170,2); specks(t,steel,.62,120,3); rs=ss(.62,.76,sn(34,5,75)+t.crev*.20)*Pt('.*(screw|nut|loop|swivel|stud|clamp|shield_ends|band)')*mt; t.rust(rs*.65,.05,h=5e-5)
patina(t,M('brass'),.6,(.13,.066,.026))
# 4 dirt
t.smudges(1,.12); t.grime(1,.95,(.019,.014,.010),.74); g=hand*mt*ss(.4,.7,sn(16,4,76)); t.lay(g*.35,(.030,.024,.018),.38,name='hand_grime')
mud=ss(.66,.80,sn(24,5,77)+t.crev*.34+t.occ*.10)*(1-.85*M('void','fiber')); t.lay(mud*.55,np.array([.115,.082,.052],f32)*(.6+.8*sn(220,3,78))[:,None],.93,0,name='dried_mud'); t.H+=mud*(sn(260,3,79)-.3)*1.2e-4; t.M*=1-.5*mud
t.dust(1-.9*M('void','fiber'),.40,(.27,.225,.165))
t.save(out,'PumpShotgun_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
