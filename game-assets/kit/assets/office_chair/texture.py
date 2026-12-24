import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common')); sys.path.insert(0,HERE)
from homewear import *
import shape as SH
from scipy.spatial import cKDTree
t=start('OfficeChair',631,{'soft':1.15,'hard':1.4}); setn=t.setn; M=t.mat; Pt=t.part; prep(t); X,Y,Z=t.P.T; rg=np.random.default_rng(41); LE=hexc('#4a1c14')
if setn=='soft':
    # ======================================================================= 1 leather: colour, pebble grain, wrinkles
    lt=M('leather','leather_pipe','leather_btn'); t.base(lt,LE,.40,0,var=.16,var_f=5,hue=tuple(LE*np.array([1.5,1.25,1.0],f32)),part_var=.03)
    q,i_=t.cells(420,20); q2,i2=t.cells(190,21); peb=ss(.10,.55,q)*.6+ss(.08,.5,q2)*.5; t.H+=lt*(.55-peb)*1.0e-4; t.lay(lt*ss(.45,.70,q)*.35,LE*.45,.55,name='grain_valleys')
    wv=t.warp(9,.10,3,22); w1=np.abs(wv.noise(13,4,23)-.5); use=ss(.40,.68,t.noise(4,3,24)); t.H-=lt*(1-ss(.0,.022,w1))*use*2.2e-4; t.lay(lt*(1-ss(.0,.016,w1))*use*.5,LE*.42,.5,name='wrinkles')
    plastics(t,dict(tag=('#e9e4d6',.85,0)))
    seat=Pt('seat_cushion'); bk=Pt('back_cushion'); hr=Pt('back_headroll'); ap=Pt('arm_pad'); top=seat*(t.N[:,2]>.25); fr=bk*(t.N[:,1]<-.25)
    # ---- diamond tufting: folds run from button to button, with puckers round each button
    def folds(m,a,b,B,dx,dy):
        B=np.array(B); d=np.full(t.n,9.,f32); i=np.flatnonzero(m); seg=[]
        for u in range(len(B)):
            for v in range(u+1,len(B)):
                e=B[v]-B[u]
                if abs(abs(e[0])-dx/2)<.004 and abs(abs(e[1])-dy)<.004: seg.append((B[u],B[v]))
        P2=np.stack([a[i],b[i]],1)
        for p,q_ in seg: e=q_-p; k=np.clip(((P2-p)@e)/(e@e),0,1); d[i]=np.minimum(d[i],np.hypot(*(P2-p-k[:,None]*e).T))
        db,j=cKDTree(B).query(P2); D0=np.full(t.n,9.,f32); D0[i]=db; an=np.zeros(t.n,f32); an[i]=np.arctan2(P2[:,1]-B[j,1],P2[:,0]-B[j,0]); return d,D0,an
    for m,a,b,B,dx,dy in((top,X,Y,SH.SB,.118,.088),(fr,X,Z-SH.BZ,SH.BB,.112,.082)):
        if not m.any(): continue
        d,d0,an=folds(m,a,b,B,dx,dy); t.H-=m*np.exp(-(d/.0040)**2)*1.5e-3; t.H-=m*np.exp(-(d/.011)**2)*1.0e-3; t.lay(m*(1-ss(.0004,.0030,d))*.75,LE*.30,.6,name='tuft_folds'); pk=(.5+.5*np.cos(an*9+t.noise(20,2,25)*5))*np.exp(-(d0/.020)**2); t.H-=m*pk*7e-4; t.lay(m*pk*.45,LE*.45,.5,name='button_puckers'); t.lay(m*np.exp(-(np.maximum(d0-.008,0)/.004)**2)*.5,(.045,.025,.018),.7,name='button_grime')
    # panel seams with a double row of saddle stitches
    def seam(m,s,along,off=(.0042,),pitch=.0052,name='stitches',col=hexc('#c9a26a')):
        t.H-=m*np.exp(-(s/.0011)**2)*7e-4; t.lay(m*(1-ss(.0004,.0014,np.abs(s)))*.85,LE*.22,.7,name='seams')
        for o in off:
            ph=(along/pitch)%1; k=m*(1-ss(.00035,.00065,np.abs(s-o)))*ss(.10,.18,ph)*(1-ss(.72,.80,ph)); t.lay(k,col*(.75+.5*t.noise(200,2,26)[:,None]),.7,add_h=3.0e-4,name=name); ho=m*(1-ss(.0004,.0008,np.hypot(s-o,((ph-.95+.5)%1-.5)*pitch))); t.lay(ho*.9,(.02,.012,.01),.8,add_h=-3e-4,name='stitch_holes')
    for s_ in(-1,1): seam(top*(np.sign(X)==s_),(np.abs(X)-.205)*1.,Y,(-.0042,.0042)); seam(fr*(np.sign(X)==s_),np.abs(X)-.196+.10*np.maximum(Z-SH.BZ-.02,0)**2*.4,Z,(-.0042,.0042))
    hf=hr*(np.abs(t.N[:,1])>.3)
    for c in(-.1024,-.0341,.0341,.1024): seam(hf,X-c,Z,(-.0040,.0040))
    pit=np.arctan2(X-np.sign(X)*.306,Y+.01); pi_=M('leather_pipe'); t.H+=pi_*np.sin((X+Y+Z)*2*np.pi/.0060)*4e-5; 
    # ======================================================================= 3 wear: sat-on shine, dye loss, cracks, splits, foam, tape
    n=t.noise(14,5,50); sx=np.exp(-((np.abs(X)-.085)/.075)**2-((Y-.0)/.13)**2)*top; bx_=np.exp(-(X/.15)**2-((Z-.86)/.16)**2)*fr; hx_=np.exp(-(X/.10)**2)*hf*(t.N[:,1]<0); ax_=ap*t.up*np.exp(-((Y+.05)/.09)**2); fe=top*np.exp(-((Y+.235)/.030)**2); use=np.clip(sx+.7*bx_+.8*hx_+ax_+.8*fe,0,1); t.R-=lt*use*ss(.2,.6,n)*.17; t.C*=(1+lt*use*.22)[:,None]
    e=t.edge*.8*(M('leather_pipe','leather_btn'))+use*.55+.35*(t.noise(26,4,51)-.5)+.25*(t.noise(6,3,52)-.5); dl=ss(.50,.66,e)*lt; t.lay(dl*.62,hexc('#8a5636'),.56,name='dye_loss'); t.lay(ss(.70,.80,e+.12*(t.noise(90,3,53)-.5))*lt*.75,hexc('#b48a62'),.75,add_h=-5e-5,name='raw_leather')
    cw=t.warp(26,.03,3,54); k1=np.abs(cw.noise(44,3,55)-.5); k2=np.abs(cw.noise(95,2,56)-.5); cz=ss(.34,.62,use+.45*(t.noise(8,3,57)-.5)); ck=np.maximum((1-ss(.003,.012,k1)),(1-ss(.003,.012,k2))*.7)*cz*lt; t.lay(ck*.85,hexc('#c09a72'),.85,add_h=-1.6e-4,name='cracks')
    # one split on the front edge with foam showing, one on the left arm pad
    def split(m,c,L,W,ang,axes,seed):
        a,b=axes; u=(a-c[0])*C_(ang)+(b-c[1])*S_(ang); v=-(a-c[0])*S_(ang)+(b-c[1])*C_(ang); ed=(t.noise(50,3,seed)-.5)*.012; w=W*np.sqrt(np.clip(1-(u/L)**2,0,1))+ed*(np.abs(u)<L); r=np.abs(v)-w; ins=m*(1-ss(-.0012,.0,r))*(np.abs(u)<L); rim=m*(1-ss(.0,.004,np.abs(r)))*(np.abs(u)<L*1.04); q,_i=t.cells(520,seed+1)
        t.lay(rim*.9,hexc('#c7a47c'),.85,add_h=5e-4,name='torn_rim'); fo=hexc('#cfa050')*(.55+.6*t.noise(60,3,seed+2)[:,None]); t.lay(ins,fo,.95,add_h=-1.6e-3,name='foam'); t.H-=ins*(1-ss(.15,.45,q))*6e-4; t.lay(ins*(1-ss(.10,.34,q))*.7,(.22,.12,.03),.95,name='foam_pores')
    split(seat*(t.N[:,1]<-.2)*(Z<.512),(.120,.482),.050,.0062,.10,(X,Z),60); split(ap*(X<0),(-.306,-.095),.030,.0046,1.35,(X,Y),64)
    # silver cloth tape over an older tear on the seat's front corner, and a strip round the right arm pad
    def tape(m,u,v,L,W,seed):
        fray=(t.noise(300,2,seed,sq=(1,1,1))-.5)*.0016; k=m*(1-ss(-.0003,.0003,np.abs(u)-L/2+fray))*(1-ss(-.0003,.0003,np.abs(v)-W/2+fray*.4)); wv_=np.sin(u*2*np.pi/.0013)*np.sin(v*2*np.pi/.0013); t.lay(k,hexc('#8f9294')*(.82+.36*t.noise(18,3,seed+1)[:,None]),.36,.35,add_h=2.6e-4,name='cloth_tape'); t.H+=k*wv_*3e-5; cr=np.abs(t.warp(30,.02,2,seed+2).noise(30,2,seed+3)-.5); t.H+=k*(1-ss(.0,.02,cr))*2.4e-4; eg=k*ss(-.004,0,np.maximum(np.abs(u)-L/2,np.abs(v)-W/2)); t.lay(eg*.6,(.06,.05,.045),.8,name='tape_glue'); t.lay(k*ss(.5,.75,t.noise(30,4,seed+4))*.4,(.10,.085,.07),.7,name='tape_grime')
    yv=Y+(.50-Z)*.8*(Y<-.16)
    for an_,c in((.05,(-.050,-.204)),(-.16,(-.028,-.200))): u=(X-c[0])*C_(an_)+(Y-c[1])*S_(an_); v=-(X-c[0])*S_(an_)+(Y-c[1])*C_(an_); tape(seat*(t.N[:,2]>.05),u,v,.170 if an_>0 else .125,.046,70 if an_>0 else 76)
    tape((ap&(X>0))*1.,(X-.306)*0,Y-.060,.30,.050,82)
    spots(t,top,34,.90,(.022,.010,.007),.30,.6,-1e-5,90,'coffee_drops',.22); rr=np.hypot(X-.070,(Y-.120)); t.lay(top*(1-ss(.045,.058,rr+(n-.5)*.03))*.35,LE*.42,.46,name='spill_stain'); t.lay(top*(1-ss(.0,.004,np.abs(rr+(n-.5)*.03-.055)))*.45,(.05,.022,.012),.5,name='spill_ring')
    a=img(72,69,'#e9e4d6',16); a.rect(1,1,70,67,None,'#1a1a1a',.5); a.text(36,8,'UNDER PENALTY OF LAW',5.6,'#1a1a1a'); a.text(36,14,'THIS TAG NOT TO BE REMOVED',4.6,'#1a1a1a'); [a.text(6,24+i*7,q,5,'#1a1a1a',MED,'lm') for i,q in enumerate(('ALL NEW MATERIAL','Polyurethane foam 88%','Bonded leather 12%','MONARCH SEATING Co.','Model 900 Regent'))]; p=pids(t,'law_tag')
    if p: D(t,'law_tag',a,tuple(t.pc[p[0]]),.072,.069,n=BK,depth=.03,cosmin=.0,rough=.85,name='law_tag'); D(t,'law_tag',a,tuple(t.pc[p[0]]),.072,.069,n=FR,depth=.03,cosmin=.0,rough=.85,name='law_tag'); paperfibre(t,M('tag'))
    dm=lt*(t.crev*.8+t.occ*.4); t.lay(np.clip(dm,0,1)*ss(.35,.7,n)*.45,(.045,.032,.024),.8,name='crevice_dirt'); q,i3=t.cells(130,92); t.lay((top+ap*t.up)*(1-ss(.06,.16,q))*(i3>.88)*.8,(.42,.33,.22),.9,add_h=2.5e-4,name='crumbs')
    finish(t,M('tag'),.50,.30,0.,gcol=(.034,.024,.018),dcol=(.36,.32,.27),smudge=.07); sys.exit()
# ======================================================================= hard parts
metals(t,alu_cast=((.60,.60,.60),.27,.08,(.50,.49,.47)),chrome=((.74,.74,.75),.09,.03,None),steel_black=((.045,.045,.048),.42,.12,None)); t.M[M('steel_black')]=0
plastics(t,dict(plastic_black=('#1b1b1d',.48,0),caster_black=('#19191b',.44,4e-5),wheel_black=('#222224',.50,5e-5),rubber_step=('#161616',.80,6e-5),pan_black=('#141414',.90,1.2e-4),strap=('#201a17',.85,0)))
pb=M('plastic_black'); abs_grain(t,pb,7e-5,480); q,i_=t.cells(620,20); t.H-=pb*(1-ss(.15,.34,q))*5e-5; al=M('alu_cast'); t.H+=al*(t.noise(240,3,21)-.5)*5e-5; rad=np.hypot(X,Y); brush(t,al,0,.5); sb=M('steel_black'); t.H+=sb*(t.noise(330,2,22)-.5)*7e-5; sp=M('strap'); wv=np.sin(X*2*np.pi/.0018)*np.sin(Z*2*np.pi/.0018); t.H+=sp*wv*1.6e-4; t.C*=(1+sp*wv*.3)[:,None]
rs=M('rubber_step'); an=np.arctan2(Y,X); t.H+=rs*(np.sin(rad*2*np.pi/.0044)>0)*3.5e-4; screws(t,'back_strapscr',.0028,.0005,'cross')
# prints and labels
a=img(120,34,ppm=22); a.poly([(17,6),(21,14),(29,9),(26,24),(8,24),(5,9),(13,14)],'#9a9a98'); a.rect(8,25.6,18,2.4,'#9a9a98'); fit(a,34,13,'MONARCH',14,'#9a9a98',f2('PlayfairDisplaySC'),80); a.text(34,26,'REGENT 900',7,'#9a9a98',anchor='lm'); D(t,'back_shell',a,(0,SH.spine(.80)+.017,SH.BZ+SH.BH*.76),.130,n=BK,depth=.03,rough=.36,height=-1.2e-4,wear=.10,name='moulded_logo')
a=img(74,44,'#e4e1d6',20); a.rect(0,0,74,9,'#5e1a14'); a.text(37,4.7,'MONARCH SEATING Co.',5.6,'#fff'); [a.text(5,15+i*6,q,4.6,'#1a1a1a',MED,'lm') for i,q in enumerate(('Regent 900   max 120 kg','Class 4 gas lift','Do not open the cylinder'))]; barcode(a,5,32.5,40,10,6); D(t,'back_shell',a,(.140,SH.spine(.20)+.017,SH.BZ+SH.BH*.20),.074,n=BK,depth=.03,rough=.4,height=9e-5,wear=.13,name='labels')
a=img(66,24,'#d8dad6',20); a.text(33,7,'PROPERTY OF FLOOR 7',6,'#1a1a1a'); a.text(33,16,'hands off! - Bev',8,'#b01818',PEN); D(t,'back_shell',a,(-.120,SH.spine(.60)+.017,SH.BZ+SH.BH*.60),.066,n=BK,depth=.03,rough=.4,metal=.2,height=9e-5,wear=.16,rot=-4,name='labels')
a=img(20,30,ppm=24); a.poly([(10,2),(15,9),(5,9)],'#c9c9c6'); a.poly([(10,28),(15,21),(5,21)],'#c9c9c6'); a.rect(5,12,10,6,None,'#c9c9c6',1); D(t,'sw_paddle_0',a,tuple(t.pc[pids(t,'sw_paddle_0')[0]]+np.array([0,0,.005],f32)),.012,n=(0,0,1),up=(0,1,0),depth=.02,rough=.4,wear=.15,name='pictogram')
a=img(60,60,'#f0c419',18); a.warn(30,24,17); a.text(30,46,'PRESSURISED',7.4,'#111'); a.text(30,54,'do not puncture',5,'#111',MED); D(t,'lift_shroud_a',a,(0,-.0335,.170),.034,n=FR,depth=.012,cosmin=.4,rough=.4,height=9e-5,wear=.14,name='labels')
# wear
n=t.noise(20,5,50); wear_plastic(t,M('plastic_black','caster_black','wheel_black','rubber_step','strap'),.5,.42,.83); t.lay(pb*t.scratches(230,7,4,.88)*.45,(.30,.30,.30),.5,add_h=-3e-5,name='scuffs'); t.chips(sb,.40,primer=(.10,.10,.10),metal_c=(.42,.41,.40),rust=.55,flat=-.08); wear_metal(t,M('alu_cast','steel','zinc','screw'),.5,.42,.82); chrome_wear(t,M('chrome'),.74,.40); rusty(t,M('steel','zinc','screw'),.62,.7)
# star base: shoe scuffs, polished tops, black marks
st=Pt('star_'); up=st*(t.N[:,2]>.4); far=ss(.10,.22,rad); t.lay(al*up*far*ss(.50,.68,t.noise(30,5,51))*.55,(.17,.165,.16),.55,.6,name='shoe_scuffs'); t.lay(al*st*t.scratches(150,9,6,.85)*far*.7,(.035,.033,.032),.6,.1,name='heel_marks'); t.lay(al*ss(.60,.78,t.noise(34,4,52)+.35*t.crev)*.45,(.30,.29,.28),.62,.75,name='oxide'); t.R-=rs*ss(.4,.7,n)*.25
# casters: hair and lint wound round the axles, floor dirt on the treads
wh=Pt('wheel'); axl=np.zeros(t.n,f32)
for p in pids(t,'wheel._tyre'): s=t.order[t.starts[p]:t.starts[p+1]]; r=np.hypot(Y[s]-np.median(Y[s]) if 0 else Y[s]-(Y[s].max()+Y[s].min())/2,Z[s]-.029); axl[s]=1-ss(.010,.019,r); tr=ss(.0268,.0285,r)*(np.abs(t.N[s,0])<.6); t.C[s]+=(np.array([.20,.18,.155],f32)-t.C[s])*(tr*ss(.3,.62,t.noise(60,4,53)[s])*.65)[:,None]
t.lay(wh*axl*ss(.42,.62,t.noise(300,2,54,sq=(.1,1,1)))*.7,(.09,.07,.055),.95,add_h=3e-4,name='hair_and_lint'); t.lay(Pt('cast')*ss(.45,.7,n+.5*t.crev)*.5,(.24,.215,.18),.95,name='lint')
# hands
HG=(.10,.075,.05); t.lay(Pt('sw_(paddle|knob$)')*ss(.4,.7,n+.3*t.crev)*.45,HG,.36,name='hand_grease'); prints(t,'arm_loop',[((s*.306+s*.0115,rg.uniform(-.13,.10),rg.uniform(.52,.64)),(s,0,0)) for s in(-1,1) for _ in range(5)],4,.9,.010); prints(t,'back_shell',[((rg.uniform(-.19,.19),SH.spine(.9)+.017,SH.BZ+SH.BH*rg.uniform(.8,.95)),BK) for _ in range(10)],5,.8,.010)
t.lay(M('chrome')*ss(.50,.75,t.noise(26,4,55)+.4*t.crev)*.30,(.30,.27,.22),.5,.6,name='chrome_haze'); gr=Pt('(sw_rod|sw_cone|lift_shroud_c)'); t.lay(gr*ss(.42,.66,n+.3*t.crev)*.75,(.022,.018,.012),.25,.1,name='grease')
finish(t,None,.60,.50,.0,gcol=(.036,.031,.026),dcol=(.36,.34,.30))
