import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.expanduser('~/kit'))
from wx import *
import gen
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=111); t.rescale(2.6); M=t.mat; Pt=t.part; X,Y,Z=t.P.T; sn=t.noise; hi=t.S>2000; ppm=40 if hi else 22; sidey=np.abs(t.N[:,1])
ZB=gen.ZB/1e3; ST=gen.ST/1e3; SB=gen.SB/1e3; OZ=gen.OZ/1e3; LZ=gen.LZ/1e3; WH=(.60,.585,.54)
# 1 base finishes
cs=M('coat_slide'); cf=M('coat_frame'); coat(t,cs,(.030,.032,.036),.42,.58,bias=.05*ss(.12,.146,X)+.03*Pt('slide')*ss(ST-.002,ST,Z)); coat(t,cf,(.105,.108,.110),.50,.46,seed=3,metal_c=(.55,.55,.545))
bk_=M('black_steel'); park(t,bk_,(.034,.034,.036),.46,.55); bright(t,M('steel'),(.44,.43,.41),.28); coat(t,M('alu'),(.022,.023,.025),.44,.50,metal_c=(.60,.60,.60),seed=5); coat(t,M('red_alu'),(.42,.020,.012),.30,.50,metal_c=(.62,.60,.58),rim=(.10,.01,.01),seed=7); t.M=np.where(M('red_alu')&(t.M<.5),.75,t.M)
ba=M('barrel'); bright(t,ba,(.86,.58,.20),.20,sq=(.06,1,1)); hv=ss(.42,.66,sn(5,3,3)); t.lay(ba*hv*.35,(.62,.30,.13),.22,1,name='heat_tint'); t.lay(ba*ss(.135,.152,X)*.55,(.20,.11,.16),.26,1,name='heat_tint')
brass(t,M('brass')); bright(t,M('copper'),(.70,.32,.16),.26); patina(t,M('copper'),.45,(.16,.065,.030)); bright(t,M('chrome'),(.80,.80,.80),.08)
polymer(t,M('polymer'),(.022,.022,.023)); t.base(M('rubber'),(.019,.019,.019),.78,grain=5e-5,grain_f=1100); t.base(M('void'),(.004,.004,.004),.95); t.base(M('red_paint'),(.60,.02,.012),.35); t.base(M('paint_white'),(.75,.74,.70),.4); t.base(M('fiber'),(.10,.75,.06),.12); t.Em+=M('fiber')[:,None]*np.array([.03,.5,.02],f32); t.base(M('led_white'),(.85,.82,.62),.3); t.Em+=M('led_white')[:,None]*np.array([1.,.95,.8],f32); t.base(M('led_red'),(.8,.02,.01),.2); t.Em+=M('led_red')[:,None]*np.array([1.,.03,.01],f32); lens(t,M('lens'))
# grip panels : layered laminate milled with diagonal scallops around the medal
g=M('g10'); ax_,az_=.29,.957; u=(X+.0276)*az_-(Z-.055)*(-ax_)*-1; v=(X+.0276)*ax_*1.+(Z-.055)*az_; u=(X+.0276)*az_-(Z-.055)*ax_; ds=np.hypot(u*1.25,v*.62); face=g*(sidey>.72); wv=np.abs(((v+np.abs(u)*.75)/.0052)%1-.5)*2; clear=ss(.0078,.0088,np.hypot(X+.0276,Z-.055)); s1=np.minimum(np.hypot(X+.020,Z-.076),np.hypot(X+.036,Z-.024)); clear*=ss(.0044,.0052,s1); rel=face*clear*(1-wv**1.6); t.H-=rel*7.5e-4; dist=np.abs(Y)*0+np.clip(.0174-np.abs(Y),0,.01)+rel*.00105+ds*.022; g10(t,g,dist,[(.022,.024,.022),(.095,.105,.060),(.030,.032,.028),(.17,.165,.105)],.00034)
fn=np.minimum(np.abs(((u+v*.35)/.0011)%1-.5),np.abs(((u-v*.35)/.0011)%1-.5)); t.H-=face*clear*ss(.12,.04,fn)*wv*1.0e-4
# swell : stippled polymer, front strap grooves on the frame
sw=Pt('grip_swell'); stipple(t,sw,330,3.6e-4); fs=cf*(Z<.090)*(Z>.016)*(X<.018); st=fs*(sidey<.55); ck1=np.abs((Z/.00125)%1-.5)*2; ck2=np.abs((Y/.00125)%1-.5)*2; dm=np.minimum(1-ck1,1-ck2); bd=st*ss(.0088,.0084,np.abs(Y)); t.H+=bd*(np.minimum(dm*2,1)-1)*3.4e-4; t.lay(bd*ss(.35,.1,dm)*.6,(.018,.018,.018),.7,name='checker_cuts')
# 2 markings
sl=Pt('slide$'); fr=Pt('frame$'); star_=star(ppm)
a=ink_text(['HARROWGATE'],62,12.4,ppm,8.0,anchor='mm'); mark(t,a,(.0235,.0126,ZB-.0032),LS,.050,sl&(sidey>.8)); a=ink_text(['HG-9 SENTRY   9 MM'],62,5,ppm,3.7,anchor='mm'); mark(t,a,(.0235,.0126,ZB-.0095),LS,.050,sl&(sidey>.8))
a=ink_text(['HG-9'],16,8,ppm,7,anchor='mm'); mark(t,a,(.0125-.019,-.0126,ZB-.0082),RS,.013,sl&(sidey>.8)&(X<.005)&(X>-.016)*1>0) if 0 else None
mark(t,ink_text(['CAL. 9 MM','PROOF 2247'],22,8,ppm,3.0),(.040,-.0126,SB+.0052),RS,.022,sl&(sidey>.8)); mark(t,star_,(.0602,-.0126,ZB-.0060),RS,.0072,sl&(sidey>.8)); mark(t,star_,(.0615,.0126,ZB-.0042),LS,.0085,sl&(sidey>.8))
mark(t,ink_text(['SENTRY TACTICAL'],44,5,ppm,3.6),(-.006,-.0122,.0985),RS,.030,fr&(sidey>.8)&(X>-.022)); mark(t,ink_text(['HARROWGATE ARMS WORKS'],44,6,ppm,3.6,anchor='mm'),(.103,.0118,gen.FT/1e3-.0044),LS,.026,fr&(sidey>.8)); mark(t,ink_text(['HG9-20714'],24,5,ppm,3.8,'ShareTechMono',anchor='mm'),(.103,-.0120,gen.FT/1e3-.004),RS,.0185,Pt('serial_plate'),(.02,.02,.02),1.6e-4,.3)
mark(t,ink_text(['9 MM  +P'],24,5,ppm,4.0,anchor='mm'),(.0394,-.0077,ZB+.0062),RS,.022,Pt('barrel_hood'),(.05,.03,.015),1.4e-4,.3)
for s_,o in((-1,RS),(1,LS)):
    r=star(ppm,10); s=samp(t,r,(-.0276,s_*.018,.055),*o,.0118,m=Pt('grip_medal'),depth=.003,cosmin=.8); t.H-=s*1.6e-4; t.lay(s,(.022,.016,.010),.55,.3,name='engraving'); 
    a=ink_text(['VARDE','RDS-1'],16,9,ppm,3.6); mark(t,a,(-.0085,s_*.0128,OZ+.0085),o,.0085,Pt('optic_hood'),WH,8e-5,.12)
    a=ink_text(['VARDE  WL-8','800 LUMEN   CR123'],30,8,ppm,3.1); mark(t,a,(.1095,s_*.0116,LZ-.0005),o,.0110,Pt('light_body')&(X>.1035),WH,8e-5,.12)
mark(t,ink_text(['F'],5,5,ppm,4,anchor='mm'),(-.0155,.0123,.1045),LS,.0042,fr,(.65,.03,.02)); mark(t,ink_text(['S'],5,5,ppm,4,anchor='mm'),(-.0175,.0123,.1130),LS,.0036,fr,WH)
a=Art(12,12,ppm); a.warn(6,6.6,5.4,kind='hot'); t.decal(a.im,(.1285,-.0128,LZ),*RS,.0070,m=Pt('light_bezel'),depth=.006,rough=.45,wear=.24)
# spare magazine : window numbers, feed scratches ; base pad code
mb=Pt('mag2_body'); ca=math.cos(math.radians(4)); sa=math.sin(math.radians(4)); ox,oz=.082,gen.MZ/1e3; rx=lambda x,z:(ox+(x*ca-z*sa*1)/1e3,oz+(z*ca+x*sa)/1e3); up=(-sa,0,ca)
for i,n in enumerate(('17','14','11','8','5')): x_,z_=rx(-34+i*15+5.2,-8.4); s=samp(t,ink_text([n],6,5,ppm,4.4,anchor='mm').im,(x_,-.0104,z_),(0,-1,0),up,.0046,m=mb,depth=.003,cosmin=.8); t.H-=s*1e-4; t.lay(s*.95,WH,.5,0,name='markings')
x_,z_=rx(-26,-1.6); s=samp(t,ink_text(['HARROWGATE  9 MM  17 RD'],44,5,ppm,3.8).im,(x_+.012,-.0104,z_+.0008),(0,-1,0),up,.040,m=mb,depth=.003,cosmin=.8); t.H-=s*1e-4; t.lay(s*ss(.24,.38,sn(70,4,9)+.1)*.95,WH,.5,0,name='markings'); lx_=(X-ox)*ca+(Z-oz)*sa; dr=fb(np.stack([lx_,(Z-oz)-(X-ox)*sa,Y],1),(10,2600,2600),2,10); t.lay(mb*ss(.60,.76,dr)*ss(-.045,-.02,lx_)*.75,(.42,.41,.39),.25,1,add_h=-8e-6,name='feed_scratches')
# rounds : headstamps, seating ring, fingerprints
for nm in('round0','round1','round2','round3'): pass
cr=Pt('.*_case'); t.lay(cr*ss(.4,.75,t.crev)*.6,(.10,.055,.02),.5,1,name='tarnish')
# optic glass dot, light reflector rings, serration dirt
rf=Pt('light_reflector'); r=np.hypot(Y,Z-LZ); t.H+=rf*np.sin(r/.00045*2*np.pi)*3e-5
print('base %.1f'%(time.time()-t0),flush=True)
# 3 wear : slide rails, holster rub near the muzzle, muzzle soot, hand polish
hol=cs*(sidey>.8)*ss(.60,.74,fb(np.stack([X,Z,Y],1),(18,1500,1),2,11)*.55+sn(7,3,12)*.5)*ss(.03,.11,X); t.lay(hol*.45,(.20,.20,.20),.32,.95,name='holster_wear'); mt=cs|cf|bk_|M('steel','alu','red_alu')
scratch(t,cs|cf|bk_|M('alu'),.15,(.20,.20,.197),900,1,5,.83,1,.30,1.2e-5); scratch(t,M('steel','barrel','brass','copper','chrome'),.35,None,560,2,5,.81,1,.22,8e-6); scratch(t,M('g10','polymer','rubber'),.35,None,460,3,4,.81)
sr=np.abs(Z-(SB+.0008)); t.lay(cf*ss(.0016,.0006,np.abs(Z-gen.FT/1e3))*ss(.45,.7,sn(80,3,13))*.7,(.50,.50,.49),.28,1,name='edge_polish')
mz=ss(.134,.160,X)*ss(.018,.008,np.hypot(Y,Z-ZB))*ss(.25,.6,sn(45,4,14)+.15); pk=np.exp(-((X-.040)/.022)**2)*np.exp(-((Z-ZB-.004)/.012)**2)*(Y<.004); t.lay(np.maximum(mz*.75,pk*.55*ss(.3,.65,sn(40,4,15)+.1))*(1-M('lens','led_white')),(.012,.011,.010),.65,.25,name='soot')
oil=ss(.62,.8,sn(10,4,16)+t.crev*.35)*mt; t.lay(oil*.35,t.C*.55,.16,name='oil_film'); specks(t,bk_|M('steel'),.22,170)
# 4 dirt
cl=1-M('lens','led_white','fiber','led_red')*.9; t.smudges(cl,.10); t.grime(cl,.95,(.020,.016,.012),.72); t.lay((g|sw)*ss(.45,.75,sn(12,4,17))*.35,(.030,.022,.015),.36,name='hand_grime'); t.dust(cl,.26,(.29,.25,.19)); lt=ss(.80,.85,sn(360,2,18,sq=(1,.15,.4)))*ss(.4,.7,t.crev+.25*sn(12,3,19)); t.lay(lt*.35*cl,(.42,.40,.36),.9,name='lint')
t.save(out,'Pistol_'+setn.capitalize(),masks='--masks' in sys.argv); print('done %.1f'%(time.time()-t0))
