import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets'))
from scifi_common import *
bk,out,setn=sys.argv[1:4]; t0=time.time(); t=Tex(bk,setn,seed=61); t.rescale(.95); M=t.mat; Pt=t.part; X,Y,Z=t.P.T
W='#e4e1d5'; INK='#1d2124'; YE='#e0a80c'; vac=ss(-.02,.02,Y)          # vac = 1 on the vacuum side
bases(t,dict(paint_light=('#bfc2bd',.44),paint_grey=('#69737a',.46),lip=('#7d868b',.44)))
def stripes(m,c,step,dirt_c=(.013,.014,.015)): t.lay(m,hexc(YE),.44,name='decals'); t.lay(m*(((c/step)%2)<1),dirt_c,.48,name='decals')
def side(s,x,y,z): return (-s*x,s*y,z)                                 # frame parts are the same object turned 180 degrees
def dec(im,s,x,y,z,w,m,h=None,**k): t.decal(im,side(s,x,y,z),(0,s,0),UP,w,h,m=m,depth=k.pop('depth',.012),**k)
tr=M('tread'); t.base(tr,(.33,.34,.35),.40,1,var=.12,hue=(.25,.24,.23)); u=((X+Y)/.040)%2; v=((X-Y)/.040)%2; loz=np.where((u<1)^(v<1),1-ss(.5,.8,np.hypot((u%1-.5)*1.15,(v%1-.5)*3.6)*2),1-ss(.5,.8,np.hypot((u%1-.5)*3.6,(v%1-.5)*1.15)*2))*tr*(t.N[:,2]>.6); t.H+=loz*1.1e-3; t.lay(loz*.55,(.60,.61,.61),.26,1)
t.base(M('gauge_face'),(.78,.77,.72),.3); t.lay(M('btn_green'),hexc('#1c9a4a'),.36)
if setn.startswith('door'):
    lf=setn=='doorleft'; sx=-1 if lf else 1; q='l' if lf else 'r'; mid=Pt('d_mid'); stripes(mid*(np.abs(t.N[:,1])>.5),X*np.where(Y<0,1,-1)+Z,.075)
    up,lo=Pt('d_up_'),Pt('d_lo_')
    for s in(-1,1):
        n=(0,s,0); c=(0,s*.112,1.2); f=lambda x,z,s=s:(1000-s*x*1000,1200-(z-1.2)*1000)
        a=Art(2000,2400,2.6); L=lambda *p:a.line([f(*v) for v in p],'#fff',2.4)
        if lf:
            L((-.90,1.62),(-.66,1.62),(-.60,1.56),(-.18,1.56)); L((-.60,1.56),(-.60,1.33)); L((-.42,2.225),(-.42,2.05)); L((-.90,2.02),(-.62,2.02)); L((-.90,.86),(-.40,.86),(-.33,.79),(-.18,.79)); L((-.78,.42),(-.03,.42)); L((-.42,.42),(-.42,.215)); [a.rect(f(-.80,.70)[0]-7,f(-.80,.70)[1]+i*26,14,14,'#fff',r=3) for i in range(5)]; [a.rect(f(-.20,2.12)[0]-60,f(-.20,2.12)[1]+i*20,120,8,'#fff',r=4) for i in range(5)]
        else:
            L((.90,1.62),(.66,1.62),(.60,1.56),(.33,1.56)); L((.42,2.225),(.42,2.05)); L((.90,2.02),(.62,2.02)); L((.90,.86),(.48,.86),(.42,.80),(.33,.80)); L((.78,.42),(.03,.42)); L((.42,.42),(.42,.215)); [a.rect(f(.80,.70)[0]-7,f(.80,.70)[1]+i*26,14,14,'#fff',r=3) for i in range(5)]; [a.rect(f(.20,2.12)[0]-60,f(.20,2.12)[1]+i*20,120,8,'#fff',r=4) for i in range(5)]
        engrave(t,a.im,c,n,UP,2.,2.4,m=up|lo,cut=8e-4,depth=.02)
        a=Art(2000,2400,3.2); T=lambda x,z,s_,z_,col=INK,ff=BOLD:a.text(*f(x,z),s_,z_,col,ff)
        # which leaf is on the left depends on where you stand
        first=(lf and s<0) or (not lf and s>0); cx=sx*.56
        T(cx,.925,'07',100,INK,STEN); T(sx*.40,.318,'STAND CLEAR' if first else 'DOORS SLIDE',58,INK,STEN); T(sx*(.47 if s<0 else .52),1.445,('PRESSURE' if s<0 else 'VACUUM') if first else ('DOOR' if s<0 else 'SIDE'),54,INK,STEN); T(sx*.625,2.085,BRAND,29,INK); a.rect(f(sx*.625,2.045)[0]-70,f(sx*.625,2.045)[1],140,9,'#cf4d0c')
        x_,y_=f(sx*.835,1.80); a.poly([(x_-22,y_+60),(x_+22,y_+60),(x_,y_-10)],'#cf4d0c'); t.decal(a.im,c,n,UP,2.,2.4,m=up|lo,rough=.48,wear=.40,depth=.02)
        t.decal(warnlabel(130,64,'DANGER' if s<0 else 'WARNING',['Vacuum behind this door' if s<0 else 'Check suit seal','Check both gauges','before you turn the wheel'],'!',bar='#b3170f' if s<0 else '#d8690a'),(sx*.118,s*.112,1.83),n,UP,.15,m=up,rough=.35,height=1.2e-4,wear=.25,depth=.02)
        if lf:
            a=Art(460,460,8); 
            for i in range(60): an=i*math.pi/30; r0=207 if i%5 else 200; a.line([(230+r0*math.cos(an),230+r0*math.sin(an)),(230+213*math.cos(an),230+213*math.sin(an))],W,2)
            for tx,st in(('OPEN',-64),('LOCKED',26)):
                for i,ch in enumerate(tx):
                    an=math.radians(st+i*8); g=Image.new('RGBA',(260,260),(0,0,0,0)); ImageDraw.Draw(g).text((130,130),ch,fill=W if tx=='OPEN' else '#ff8a2b',font=font(BOLD,190),anchor='mm'); g=g.rotate(-math.degrees(an),resample=Image.BICUBIC); a.im.alpha_composite(g,(int(1840+1130*math.sin(an)-130),int(1840-1130*math.cos(an)-130)))
            t.decal(a.im,(.075,s*.130,1.15),n,UP,.46,m=Pt('d_hub$'),rough=.45,wear=.25,depth=.02)
    # windows: stars seen from the corridor, warm corridor light seen from outside
    w=M('window'); t.lay(w,(.008,.012,.022),.05); st,_=t.cells(75,9); neb=t.noise(7,4,12); front=w*(Y<0); t.Em+=(front*(1-ss(.05,.10,st)))[:,None]*np.array([.9,.95,1.],f32)*.8+(front*ss(.5,.8,neb)*.10)[:,None]*np.array([.35,.45,1.],f32); bk_=w*(Y>0)*ss(1.68,2.02,Z); t.Em+=bk_[:,None]*np.array([1.,.62,.28],f32)*.42
    ed=np.maximum(np.abs(X-sx*.42),np.abs(Z-1.83)); t.lay(w*ss(.09,.155,ed+(t.noise(30,4,13)-.5)*.06)*.55,(.62,.70,.74),.7,name='frost'); glow(t,M('strip_ring'),hexc('#ff8a2b'),.9,.3)
elif setn=='frame':
    lip=M('lip'); an=X*np.where(Y<0,1,-1)+Z; fl=lip*(np.abs(t.N[:,1])>.25)*(np.abs(Y)>.215); stripes(fl,an,.075); glow(t,M('strip_ring'),hexc('#7fe6f2'),.9,.3)
    for s in(-1,1):
        n=(0,s,0); c=(0,s*.215,1.43); a=Art(2950,2900,1.8); f=lambda x,z:(1475+x*1000,1450-(z-1.43)*1000); L=lambda *p:a.line([f(*v) for v in p],'#fff',2.6)
        for k in(-1,1):
            L((k*1.42,2.18),(k*1.30,2.18),(k*1.25,2.13),(k*1.25,2.02),(k*1.09,2.02)); L((k*1.25,2.13),(k*1.05,2.40)); L((k*1.09,1.76),(k*1.16,1.76),(k*1.20,1.72),(k*1.42,1.72)); L((k*1.42,.46),(k*1.09,.46)); L((k*1.20,.89),(k*1.20,.72),(k*1.42,.72)); L((k*.52,2.47),(k*.52,2.52),(k*.60,2.60),(k*.60,2.82)); L((k*.60,2.70),(k*1.15,2.70)); [a.rect(f(k*1.34,2.45)[0]-26,f(k*1.34,2.30)[1]+i*20,52,8,'#fff',r=4) for i in range(4)]
        engrave(t,a.im,c,n,UP,2.95,2.9,m=Pt('f_col|f_header'),cut=8e-4,depth=.05)
        a=Art(2950,2900,2.6); T=lambda x,z,s_,z_,col=INK,ff=BOLD:a.text(*f(x,z),s_,z_,col,ff)
        T(-1.27,2.27,'A7',94,INK,STEN); T(1.27,2.20,'HV',66,'#cf4d0c'); T(1.27,2.13,'SECTION C',22,INK,MED); T(-1.26,1.665,'EMERGENCY',30,'#b3170f'); T(-1.26,1.625,'VENT',30,'#b3170f'); T(1.25,1.655,'CONTROL',30,INK); T(.93,2.535,'14 t',30,INK); T(-.95,2.535,'REV C',24,INK); T(-.62,2.50,'KEEP TRACK FREE OF DUST',20,INK,MED); t.decal(a.im,c,n,UP,2.95,2.9,m=Pt('f_col|f_header'),rough=.48,wear=.37,depth=.05)
        t.decal(hazard(1560,60,60,ppm=3),(0,s*.281,.075),n,UP,1.70,.075,m=Pt('f_sill'),rough=.46,wear=.42,depth=.02)
    a=Art(1500,160,5); a.text(750,85,'WATCH YOUR STEP',96,YE,STEN)
    for s in(-1,1): t.decal(a.im,(0,s*.335,.07),(0,s*.6,.8),(0,-s*.8,.6),1.3,m=tr,rough=.5,metal=0,wear=.45,depth=.08,cosmin=.5)
    for k in(-1,1): a=Art(240,1800,3); [a.line([(0,y),(240,y)],'#fff',2.4) for y in range(150,1800,310)]; a.line([(120,0),(120,1800)],'#fff',2); engrave(t,a.im,(k*1.47,0,1.18),(k,0,0),UP,.24,1.8,m=Pt('f_side$'),cut=7e-4)
    glow(t,M('strip_white'),(1.,.86,.66),.9,.3)
else:
    for s in(-1,1):
        ok=s<0; a=scr(840,140,6,'#03090c'); C_=GR if ok else RE; a.rect(8,8,200,124,'#0a2a31' if ok else '#3a0f0a',C_,2,6); a.text(108,70,'A7',104,C_,STEN); a.text(232,44,'AIRLOCK 07',62,'#eaffff',BOLD,'lm'); a.text(234,100,'EQUALIZED  SAFE TO ENTER' if ok else 'VACUUM  SUIT REQUIRED',25,C_,BOLD,'lm'); a.line([(615,16),(615,124)],DIM,1.5); a.text(822,50,'101.3' if ok else '0.0',64,C_,MONO,'rm'); a.text(822,102,'kPa  21.4 C' if ok else 'kPa  -154 C',27,CY,MONO,'rm')
        dec(a.im,s,0,.279,2.640,.840,Pt('x_sign_scr'),h=.140)
        a=scr(206,156,14); a.rect(0,0,206,18,'#0a2a31'); a.text(6,9.5,'CYCLE CONTROL',11,CY,BOLD,'lm'); a.text(200,9.5,'07',11,OR,BOLD,'rm'); a.circ(52,72,38,'#04161b',DIM,1); k=a.k; a.d.arc([16*k,36*k,88*k,108*k],-220,-220+(255 if ok else 20),fill=C_,width=int(7*k)); a.text(52,68,'101' if ok else '0',26,'#eaffff',MONO); a.text(52,86,'kPa',9,CY)
        table(a,102,34,96,[('INNER','SHUT' if ok else 'LOCK',GR),('OUTER','LOCK' if ok else 'SHUT',GR if ok else OR),('O2','20.9' if ok else '0.0',CY),('SUIT','--' if ok else 'REQ',OR)],10.5,CY,1.5); a.rect(6,118,94,32,'#0d4650',CY,1,3); a.text(53,134.5,'EQUALISE',14,'#fff'); a.rect(106,118,94,32,'#4a1210',RE,1,3); a.text(153,134.5,'PURGE',14,'#fff'); dec(a.im,s,1.252,.2525,1.345,.206,Pt('x_panel_scr$'),h=.156)
        a=Art(260,480,10); a.text(130,24,BRAND+' ACCESS',14,W); a.text(208,297,'OPEN',0.1,W); a.text(208+0,208,'OPEN',11,W); a.text(208,342,'CLOSE',11,W); a.text(110,362,'CREW CARD',11,W); a.text(130,432,'HOLD WHEEL UNTIL GREEN',10.5,'#a9a79c',MED); a.rect(20,452,220,8,'#cf4d0c')
        dec(a.im,s,1.252,.262,1.225,.260,Pt('x_panel$'),h=.480,rough=.45,wear=.2)
        a=Art(120,120,14); [a.text(24+i*36,22+j*29,('1','2','3','4','5','6','7','8','9','*','0','#')[j*3+i],16,W) for i in range(3) for j in range(4)]; dec(a.im,s,1.232,.269,1.1865+.0220,.120,Pt('x_keys')) if 0 else None
        for i in range(3):
            for j in range(4): g=Art(28,20,16); g.text(14,10,('1','2','3','4','5','6','7','8','9','*','0','#')[j*3+i],15,W); dec(g.im,s,1.196+i*.036,.269,1.230-j*.029,.028,Pt('x_keys'),rough=.5,wear=.12)
        a=Art(270,330,8); a.text(135,14,'EMERGENCY VENT',15,W); a.text(135,317,'BREAK SEAL  PULL DOWN',12,W); dec(a.im,s,-1.252,.250,1.320,.270,Pt('x_box$'),h=.330,rough=.42,wear=.25)
        a=Art(220,280,8); a.d.arc([30*8,40*8,190*8,200*8],-120,30,fill='#e4e1d5',width=20); a.text(62,40,'SHUT',16,W); a.text(178,150,'VENT',16,'#ff8a2b'); a.warn(170,235,24,kind='!'); dec(a.im,s,-1.252,.212,1.320,.220,Pt('x_box_back'),h=.280,rough=.5)
        for x,tt,an in((-1.312,'IN',.55 if ok else 2.4),(-1.190,'OUT',2.4 if ok else .55)):
            a=Art(86,86,20,'#e6e2d2'); [a.line([(43+31*math.cos(v_),43+31*math.sin(v_)),(43+(39 if i%5==0 else 36)*math.cos(v_),43+(39 if i%5==0 else 36)*math.sin(v_))],'#b3170f' if i>24 else '#141414',1) for i,v_ in enumerate(np.linspace(2.4,7.0,31))]; a.line([(43,43),(43+30*math.cos(an-3.0 if an<1 else an),43+30*math.sin(an-3.0 if an<1 else an))],'#c01810',2.2); a.circ(43,43,5,'#141414'); a.text(43,60,'kPa',8,'#141414'); a.text(43,72,tt,9,'#141414'); dec(a.im,s,x,.2375,1.040,.086,Pt('x_dials'),rough=.22)
        t.decal(plate(200,100,BRAND+' AIRLOCK MODULE',[('MODEL','HV-AL 474'),('SERIAL','474-00007-A'),('RATED','150 kPa  270 V DC'),('MASS','3 850 kg')]),side(s,1.25,.2244,.785),(0,s,0),UP,.198,.098,m=Pt('x_plate'),rough=.42,metal=.5,height=2e-4)
        a=Art(170,180,10); a.text(85,95,'SUIT',19,W); a.text(85,120,'AIR + POWER',14,W,MED); a.rect(20,140,130,7,'#cf4d0c'); a.text(45,18,'A',16,W); a.text(125,18,'B',16,W); dec(a.im,s,1.23,.265,.600,.170,Pt('x_jack$'),h=.180,rough=.48,wear=.3)
        for i,(tx,bg) in enumerate((('N2','#5b5b5b'),('O2','#1f5fa8'),('AIR','#3a8f55'),('H2O','#2a7d8c'),('VAC','#8a4210'))):
            g=Art(60,26,14,bg); g.text(30,13,tx+' >',15,W); t.decal(g.im,side(s,-1.360+i*.055,.259,.545),(0,s,0),(1,0,0) if s<0 else (-1,0,0),.075,.027,m=Pt('x_pipes'),rough=.4,depth=.02,wear=.2,cosmin=.2)
        rm=Pt('x_rams'); dr=(Z*1000)%0.1
    stripes(Pt('x_rams')*(np.abs(Z-1.98)<.05),X*np.sign(X)*.4+Z,.02)
    glow(t,M('lamp_amber'),hexc('#ff9a1a'),.6,.15,ss(-.5,.5,np.sin(Z*600))); glow(t,M('lamp_red'),hexc('#ff2a18'),.5,.15,ss(-.5,.5,np.sin(Z*600))); glow(t,M('strip_cyan'),hexc(CY),.85,.3); t.lay(M('lens_glass'),(.012,.01,.05),.05); b=M('btn_green'); t.Em+=hexc(GR)*(b*np.clip(np.abs(t.N[:,1]),0,1)*.45)[:,None]
print('base+decals %.1f'%(time.time()-t0),flush=True)
low=1-ss(.05,.7,Z); hand=np.exp(-(((np.abs(X)-.06)/.25)**2+((Z-1.15)/.25)**2)) if setn.startswith('door') else 0
wear(t,.54,rust=.34,primer=(.42,.22,.10),bias=low*.07+vac*.05+np.asarray(hand)*.04,streak=.40,flat=.10,paints=PAINTS+('lip',))
handgrease(t,[((.075,s*.2,1.15),.20) for s in(-1,1)]+[((k*.78,s*.18,1.53),.13) for s in(-1,1) for k in(-1,1)]+[((-s*1.30,s*.265,1.19),.09) for s in(-1,1)],1-M('screen','window'),.42)
# vacuum side: fine pitting from dust impacts, bleached paint and thruster soot fanning up from the sill
pt_=M('paint_.*','hazard','lip'); c1,cid=t.cells(95,17); pit=(1-ss(.10,.17,c1))*(cid>.72)*vac*pt_; t.lay(pit,(.40,.40,.40),.4,1,name='micro_impacts'); t.H-=pit*6e-4; t.lay((1-ss(.17,.32,c1))*(cid>.72)*vac*pt_*.5,(.06,.05,.045),.8,name='micro_impacts'); t.lay(vac*pt_*.18*ss(.3,.7,t.noise(3,4,18)),(.62,.62,.60),.65)
so=vac*ss(.30,.95,(1-ss(.0,1.7,Z+np.abs(X)*.55))*1.1+(t.noise(5,5,19)-.5)*.9); t.lay(so*.72*(1-M('screen','window')),(.022,.020,.019),.86,name='soot')
if setn=='details': t.oil([(side(s,k*1.02,.27,2.17),.035,.22) for s in(-1,1) for k in(-1,1)],1,.7)
if setn=='doorleft': t.oil([((.075,s*.16,1.10),.06,.22) for s in(-1,1)],1,.5)
lit=M('screen','window','strip.*','lamp_.*','gauge_face'); dirt(t,lit*.92,.80,.55,low=.42,dcol=(.30,.285,.26))
screen(t,M('screen'),.14)
finish(t,out,'Airlock_'+setn.capitalize()); print('done %.1f'%(time.time()-t0))
