# 1960s wooden table television on splayed legs, rabbit ears, working channel knobs. Picture tube is lit.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../home_common'))
from hg import *
g=G(); W=.780;H=.500;D0=.360; ZB=.300; F=-.190; B=F+D0; ZC=ZB+H/2
# ---------- cabinet: four mitred boards ----------
def board(p): return ex(p,-B,-F,(0,0,0),'-y')
T=.020; x0,x1,z0,z1=-W/2,W/2,ZB,ZB+H
g('cab_wrap',ex(rr(W,H,.026,0,ZC,s=7),-B,-F,(0,0,0),'-y',[rr(W-2*T,H-2*T,.012,0,ZC,s=4)]),'walnut')
g('cab_front_bead',frame(W-.014,H-.014,.0045,.0070,.020,(0,F+.0010,ZC),s=6),'brass',1)
g('cab_inner_lip',ex(rr(W-2*T+.002,H-2*T+.002,.012,0,ZC),0,.018,(0,F+.024,0),'-y',[rr(W-2*T-.012,H-2*T-.012,.008,0,ZC)]),'walnut_dark')
FY=F+.0120        # front board plane
g('front_board',cut(plate(W-2*T,H-2*T,.010,.010,(0,FY+.010,ZC)),ex(rr(.472,.372,.050,-.110,ZC+.006,8),-.05,.35,(0,0,0),'-y')),'front_cream')
g('mask_outer',ex(rr(.486,.386,.056,-.110,ZC+.006,10),0,.0100,(0,FY+.0010,0),'-y',[rr(.452,.352,.046,-.110,ZC+.006,10)],' | bevel(top_rim,.0030,segs=2)'),'brass',1)
# mask funnel: loft ring built from quads
def ring(w0,h0,r0,y0,w1,h1,r1,y1,s=9): 
    a=rrp(w0,h0,r0,s); b=rrp(w1,h1,r1,s); a.append(a[0]); b.append(b[0]); return f'sheet([{P([(-.110+p[0],y0,ZC+.006+p[1]) for p in a])},{P([(-.110+p[0],y1,ZC+.006+p[1]) for p in b])}],t=.002)'
g('mask_funnel',ring(.456,.356,.047,FY-.0060,.424,.324,.052,FY+.0140),'mask_grey')
# bulged picture tube
def tubeface(w,h,r,y,b,n=9,s=10):
    L=[]
    for k in range(n+1): q=k/n; i=q*.98; sc=1-i; L.append((b*(1-sc*sc),[(p[0]*sc,p[1]*sc) for p in rrp(w,h,r,s)]))
    return 'loft(['+','.join(f'({f(z)},{P(p)})' for z,p in L)+f']) | rot(90,0,0){mv(-.110,y,ZC+.006)}'
g('crt',tubeface(.428,.328,.054,FY+.0160,.0220),'crt')
# ---------- control column ----------
CX=.247
g('ctl_plate',plate(.168,.396,.0030,.012,(CX,FY+.0005,ZC+.006),s=5),'steel_brushed',1); g('ctl_trim',frame(.168,.396,.0040,.0050,.012,(CX,FY+.0005,ZC+.006),s=5),'brass',1)
def knob(n,z,R,seg,flat=True):
    g(n+'_dial',rv([(0,0),(R*1.35,0),(R*1.35,.0030),(R*1.28,.0045),(0,.0045)],(CX,FY-.0025,z),'-y',48),'dial_black')
    g(n+'_knob',cut(rv([(0,.004),(R,.004),(R*.97,.017),(R*.90,.0205),(0,.0205)],(CX,FY-.0025,z),'-y',40),un([cyl(R*.055,.03,(CX+R*1.02*math.cos(k*2*math.pi/seg),FY-.012,z+R*1.02*math.sin(k*2*math.pi/seg)),'-y',6) for k in range(seg)])),'knob_cream')
    g(n+'_cap',rv([(0,.0200),(R*.80,.0200),(R*.76,.0222),(R*.3,.0212),(0,.0210)],(CX,FY-.0025,z),'-y',36),'brass_brushed',1)
    g(n+'_bar',f'{fb(-R*.16,R*.16,-.0315,-.021,-R*.86,R*.86)} | bevel(sharp,.0015) | rot(0,{ {"vhf":-60,"uhf":35}[n] },0){mv(CX,FY-.0025,z)}','knob_cream'); g(n+'_mark',f'{fb(-R*.045,R*.045,-.0322,-.0312,R*.35,R*.82)} | rot(0,{ {"vhf":-60,"uhf":35}[n] },0){mv(CX,FY-.0025,z)}','mark_red')
knob('vhf',ZC+.138,.0310,28); knob('uhf',ZC+.046,.0230,24)
for i,x in enumerate((-.056,-.0187,.0187,.056)):
    g(f'sknob_{i}',cut(rv([(0,0),(.0120,0),(.0120,.0016),(.0088,.0026),(.0084,.0130),(.0072,.0148),(0,.0150)],(CX+x,FY-.0025,ZC-.0200),'-y',22),un([cyl(.0009,.02,(CX+x+.0090*math.cos(k*math.pi/8),FY-.0056,ZC-.0200+.0090*math.sin(k*math.pi/8)),'-y',5) for k in range(16)])),'knob_cream')
g('spk_dark',fb(CX-.076,CX+.076,FY-.0030,FY-.0022,ZC-.182,ZC-.050),'speaker_cloth')
g('spk_slats',[pillow(.150,.0048,.0060,.0022,.0015,at=(CX,FY-.0025,ZC-.176+i*.0112),o='-y',s=2,n=2) for i in range(12)],'brass_brushed',1)
g('spk_frame',frame(.150,.132,.0035,.0075,.004,(CX,FY-.0022,ZC-.1155)),'brass',1)
g('badge',[plate(.092,.018,.0030,.004,(-.110,FY-.0002,ZC-.2040))],'brass_brushed',1); g('pilot',rv([(0,0),(.0050,0),(.0050,.0020),(.0036,.0024),(.0032,.0046),(0,.0056)],(-.010,FY-.0002,ZC-.2040),'-y',16),'led_red'); g('power_btn',rv([(0,0),(.0090,0),(.0090,.0026),(.0066,.0032),(.0066,.0080),(0,.0088)],(-.205,FY-.0002,ZC-.2040),'-y',20),'knob_cream')
g.screws('ctl_scr','small',[(CX+a*.076,FY-.0024,ZC+.006+b*.190) for a in(-1,1) for b in(-1,1)],mat='brass')
# ---------- legs ----------
for i,(sx,y,sy) in enumerate(((-1,F+.055,-1),(1,F+.055,-1),(-1,B-.055,1),(1,B-.055,1))):
    x=sx*.300; g(f'leg_plate_{i}',f'extrude2d(rect2d(.064,.064,r=.008,segs=3),0,.004){mv(x,y,ZB-.0040)}','steel',1); 
    a=math.radians(13); n=(sx*.70,sy*.35,-1); L=ZB-.018
    p=lambda t:(x+sx*.066*t,y+sy*.030*t,ZB-.004-(ZB-.004)*t)
    g(f'leg_wood_{i}',f'sweep(circle2d(.0190,segs=18),{P([p(k/7*.86) for k in range(8)])},scale_end=.50)','walnut_leg')
    g(f'leg_ferrule_{i}',f'sweep(circle2d(.0112,segs=16),{P([p(.80),p(.90),p(.975)])},scale_end=.80)','brass',1); g(f'leg_glide_{i}',rv([(0,0),(.0100,0),(.0110,.0025),(.0080,.008),(0,.008)],(p(1)[0],p(1)[1],0),n=16),'rubber')
    g.screws(f'leg_scr_{i}','small',[(x+a_*.024,y+b_*.024,ZB-.0040) for a_ in(-1,1) for b_ in(-1,1)],'-z')
# ---------- back ----------
g('back_board',cut(ex(rr(W-2*T-.002,H-2*T-.002,.010,0,ZC),0,.004,(0,B-.010,0),'+y',[rr(.300,.260,.030,.090,ZC+.010,5)]),*[un([fb(-.330+i*.016,-.323+i*.016,B-.02,B+.01,zc-.032,zc+.032) for i in range(11)]) for zc in(ZC+.140,ZC-.120)]),'hardboard')
g('back_dark',fb(-.360,.360,B-.0300,B-.0290,ZB+.03,ZB+H-.03),'black')
g('back_hump',cut(f'loft([(0,{P(rrp(.320,.280,.036,5))}),(.004,{P(rrp(.320,.280,.036,5))}),(.0045,{P(rrp(.296,.256,.030,5))}),(.060,{P(rrp(.250,.210,.030,5))}),(.075,{P(rrp(.150,.130,.026,5))}),(.110,{P(rrp(.120,.104,.022,5))}),(.114,{P(rrp(.112,.096,.020,5))})]){ROT["+y"]}{mv(-.090,B-.008,ZC+.010)}',un([fb(-.090-.045+i*.015-.003,-.090-.045+i*.015+.003,B+.098,B+.12,ZC-.022,ZC+.042) for i in range(7)])),'hardboard')
g.hexes('back_scr',[(x,B-.006,z) for x in(-.350,0,.350) for z in(ZB+.034,ZB+H-.034)]+[(-.350,B-.006,ZC),(.350,B-.006,ZC)],'+y',k=.66)
g('ant_board',plate(.082,.050,.004,.003,(.235,B-.006,ZC+.140),'+y'),'bakelite')
for i,x in enumerate((.208,.226,.246,.264)): g(f'ant_post_{i}',f'cyl(.0045,.010,segs=10,z0=0) | add(cyl(.0062,.004,segs=6,z0=.004)){ROT["+y"]}{mv(x,B-.002,ZC+.146)}','brass',1)
g('back_ctl',[cyl(.0060,.010,(.205+i*.022,B-.006,ZC+.060),'+y',14) for i in range(4)],'knob_cream'); g('back_label',plate(.120,.078,.0006,0,(.245,B-.006,ZC-.020),'+y'),'paper'); g('back_warn',plate(.150,.062,.0006,0,(.235,B-.006,ZC-.115),'+y'),'paper'); g('back_fuse',rv([(0,0),(.0090,0),(.0090,.004),(.0068,.006),(.0068,.012),(0,.013)],(.190,B-.006,ZC-.180),'+y',16),'bakelite')
# twin lead from the terminal board up to the rabbit ears
g('twin_lead',[tube(crp([(q[0]+o,q[1]+.6*o,q[2]) for q in((.236,B+.006,ZC+.150),(.236,B+.026,ZC+.170),(.225,B+.020,ZC+.225),(.180,B+.004,ZB+H+.006),(.110,B-.050,ZB+H+.0028),(.052,B-.085,ZB+H+.0040))]),.0021,bez=False,s=7) for o in(0,.0033,.0066)],'cord_brown')
g('cord_relief',rv([(0,0),(.0100,0),(.0100,.005),(.0065,.008),(.0050,.024),(0,.024)],(.290,B-.006,ZB+.050),'+y',14),'rubber')
cord(g,'cord',[(.290,B+.016,ZB+.050),(.295,B+.060,ZB+.020),(.300,B+.090,.150),(.290,B+.110,.020),(.220,B+.130,.0040),(.110,B+.080,.0040),(.040,B+.130,.0040),(-.060,B+.120,.0110)],.0038,'cord_brown')
plug(g,(-.111,B+.124,0),ang=-6)
# ---------- rabbit ears ----------
AX,AY,AZ=.030,.060,ZB+H
g('ant_base',rv([(0,0),(.058,0),(.062,.004),(.058,.014),(.040,.026),(.026,.034),(.020,.040),(0,.040)],(AX,AY,AZ),n=40),'dial_black'); g('ant_felt',cyl(.055,.0010,(AX,AY,AZ-.0004),n=32),'felt'); g('ant_ring',f'torus(.0595,.0022,segs=44,rings=6){mv(AX,AY,AZ+.0055)}','brass',1)
g('ant_ball',f'sphere(.0185,segs=24,rings=14){mv(AX,AY,AZ+.048)}','brass',1); g('ant_dial',rv([(0,0),(.013,0),(.012,.008),(0,.009)],(AX,AY-.044,AZ+.018),'-y',20,pre=''),'knob_cream')
for i,(tx,L) in enumerate(((-34,.52),(27,.60))):
    d=lambda l:(AX+math.sin(math.radians(tx))*l,AY+.02*l,AZ+.048+math.cos(math.radians(tx))*l)
    g(f'ant_sleeve_{i}',rod(d(.012),d(.055),.0062,14),'dial_black')
    for k,(a,b,r) in enumerate(((.05,.20,.0036),(.19,.36,.0028),(.35,L,.0020))): g(f'ant_rod_{i}_{k}',rod(d(a),d(b),r,10),'chrome',1)
    for k,(a,r) in enumerate(((.198,.0042),(.358,.0034))): g(f'ant_collar_{i}_{k}',rod(d(a),d(a+.004),r,10),'chrome',1)
    q=d(L+.004); g(f'ant_tip_{i}',f'sphere(.0062,segs=14,rings=9){mv(*q)}','mark_red')
g('foil_flag',f'sheet([{",".join(P([tuple(d(.40+.018*v)[j]+(.028*(u-1.5),.006*math.sin(u*2.3+v*1.7),.004*math.sin(u*3+v))[j] for j in range(3)) for u in range(4)]) for v in range(6))}],t=.0012)','foil',1)
# ---------- top dressing ----------
g('doily',f'extrude2d({P([((.115+.009*abs(math.sin(k*math.pi/72*18)))*math.cos(k*2*math.pi/144),(.095+.008*abs(math.sin(k*math.pi/72*18)))*math.sin(k*2*math.pi/144)) for k in range(144)])},0,.0012){mv(-.200,-.010,ZB+H)}','lace')
def pf(m): return m+rt(-12,0,0)+rt(0,0,-14)+mv(-.205,.000,ZB+H+.0010)
g('frame_wood',pf('extrude2d(rect2d(.118,.148,at=(0,.076),r=.004,segs=2),0,.010,holes=[rect2d(.088,.118,at=(0,.076))]) | bevel(top_rim,.003) | rot(90,0,0)'),'brass',1); g('frame_photo',pf('extrude2d(rect2d(.092,.122,at=(0,.076)),0,.004) | rot(90,0,0)'),'photo'); g('frame_back',pf('extrude2d(rect2d(.100,.130,at=(0,.076)),-.003,.001) | rot(90,0,0)'),'bakelite'); g('frame_strut',pf('box(.030,.0020,.120,at=(0,0.0,.062)) | rot(-24,0,0) | move(0,.026,0)'),'bakelite')
g('guide_mag',f'extrude2d(rect2d(.135,.190,r=.002,segs=1),0,.0045) | rot(0,0,-17){mv(.250,-.040,ZB+H)}','magazine')
g.write()
