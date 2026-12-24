# office bottle water cooler: hot and cold taps, half full bottle, paper cup tube on the side, small fridge door below
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../home_common'))
from hg import *
g=G(); W=.310; F=-.155; B=.165; D=B-F; YM=(F+B)/2; ZT=.960
for i,(x,y) in enumerate(((-.12,F+.035),(.12,F+.035),(-.12,B-.035),(.12,B-.035))): g(f'feet_{i}',f'cyl(.017,.008,segs=20,z0=0) | add(cyl(.006,.026,segs=10,z0=.006)) | add(cyl(.0105,.006,segs=6,z0=.010)){mv(x,y,0)}','zinc',1)
# ---------- cabinet ----------
def sect(w,d,r): return rrp(w,d,r,5)
g('cab_shell',cut(pillow(W,D,.905,.028,.006,.006,(0,YM,.020),s=6,n=4),fb(-.126,.126,F-.05,F+.150,.655,.860)),'steel_white')
g('cab_base_band',ex(P(rrp(W+.004,D+.004,.030,6)),.0205,.0600,(0,YM,0),holes=[rrp(W-.004,D-.004,.026,6)]),'plastic_grey')
g('cab_top',cut(pillow(W+.006,D+.006,.038,.031,.012,.003,(0,YM,.922),s=6,n=5),f'cyl(.112,.1,segs=48,at=(0,{f(YM)},.985))'),'plastic_grey')
g('side_seams',[fb(s*.1546-.0011,s*.1546+.0011,YM-.0015+q,YM+.0015+q,.070,.915) for s in(-1,1) for q in(.095,)],'plastic_dark')
for s,o,n in((-1,'-x','l'),(1,'+x','r')):
    g(f'side_vents_{n}',un([f'extrude2d(slot2d(.075,.0055,segs=6),0,.0014){ROT[o]}{mv(s*(W/2-.0008),.035,.115+i*.0125)}' for i in range(9)]),'black'); g.screws(f'side_scr_{n}','pan',[(s*W/2,.125,z) for z in(.085,.480,.890)],o,'screw')
# ---------- dispensing alcove ----------
g('alcove',[fb(-.1275,-.1250,F+.004,F+.151,.654,.861),fb(.1250,.1275,F+.004,F+.151,.654,.861),fb(-.126,.126,F+.1485,F+.151,.654,.861),fb(-.126,.126,F+.004,F+.151,.859,.8615),fb(-.126,.126,F+.004,F+.151,.6535,.656)],'alcove_plastic')
g('alcove_frame',ex(rr(.262,.216,.014,0,.7575,5),0,.0070,(0,F+.0010,0),'-y',[rr(.244,.198,.010,0,.7575,5)]),'plastic_dark')
g('splash_plate',plate(.200,.150,.0016,.006,(0,F+.1480,.765)),'steel_brushed',1); g.screws('splash_scr','small',[(a*.090,F+.1464,.765+b*.066) for a in(-1,1) for b in(-1,1)])
for n,x,m in(('hot',-.052,'tap_red'),('cold',.052,'tap_blue')):
    yb=F+.147; z=.800
    g(f'{n}_flange',rv([(0,0),(.0190,0),(.0190,.0040),(.0165,.0070),(.0120,.0085),(0,.0085)],(x,yb,z),'-y',28),'plastic_white'); g(f'{n}_nut',cyl(.0145,.0090,(x,yb-.0085,z),'-y',6),'plastic_white')
    g(f'{n}_barrel',cyl(.0105,.052,(x,yb-.014,z),'-y',22),'plastic_white'); g(f'{n}_head',rv([(0,-.030),(.0085,-.030),(.0105,-.028),(.0150,-.006),(.0165,.004),(.0165,.022),(.0140,.027),(0,.0275)],(x,yb-.066,z),n=28),'plastic_white')
    g(f'{n}_nozzle',f'cyl(.0078,.016,segs=20,z0=-.045) | cut(cyl(.0056,.03,segs=16,z0=-.050)){mv(x,yb-.066,z)}','plastic_white'); g(f'{n}_ring',rv([(.0085,-.0315),(.0100,-.0315),(.0100,-.0290),(.0085,-.0290),(.0085,-.0315)],(x,yb-.066,z),n=24),m)
    g(f'{n}_lever',px([(yb-.054,z+.0265),(yb-.052,z+.0345),(yb-.064,z+.0385),(yb-.082,z+.0345),(yb-.100,z+.0160),(yb-.1060,z-.0080),(yb-.1030,z-.0100),(yb-.0960,z+.0120),(yb-.0800,z+.0265)],x-.0120,x+.0120)+' | bevel(sharp,.0020)',m)
    if n=='hot': g('hot_safety',pillow(.0130,.0110,.0070,.003,.0015,at=(x,yb-.064,z+.0365),s=3,n=3),'tap_red_dark')
    g(f'{n}_lever_ribs',[fb(x-.0085,x+.0085,yb-.1055+i*.0008,yb-.1015+i*.0010,z-.0050+i*.0045,z-.0032+i*.0045) for i in range(4)],m)
g('water_drop',rv([(0,-.0075),(.0022,-.0068),(.0032,-.0045),(.0028,-.0020),(.0012,.0015),(0,.0040)],(.052,yb-.066,.750),n=14),'water_solid')
# drip tray
g('tray_box',cut(pillow(.214,.150,.024,.012,.003,.004,(0,F+.055,.6560),s=5,n=3),pillow(.204,.140,.03,.009,.002,.004,(0,F+.055,.6600),s=5,n=3)),'plastic_dark')
g('tray_grille',[fb(-.099+i*.0110,-.0962+i*.0110,F-.012,F+.122,.6755,.6785) for i in range(19)]+[fb(-.101,.101,y,y+.003,.6735,.6765) for y in(F-.010,F+.030,F+.075,F+.117)],'steel',1); g('tray_water',fb(-.100,.100,F-.012,F+.122,.6610,.6640),'water_dirty')
g('tray_lip',px([(F-.022,.664),(F-.026,.668),(F-.026,.6790),(F-.022,.6805),(F-.0185,.6785)],-.100,.100),'plastic_dark')
def cup(n,x,y,z,k=1.,tilt='',m='paper_cup',water=None):
    H=.078*k; g(n,rv([(0,.0040),(.0215*k,.0040),(.0222*k,0),(.0236*k,0),(.0338*k,H-.002),(.0352*k,H-.0015),(.0356*k,H),(.0348*k,H+.0012),(.0334*k,H),(.0230*k,.0060),(0,.0060)],(0,0,0),n=36)+tilt+mv(x,y,z),m)
    if water: g(n+'_water',cyl(.0300*k,.0008,(x,y,z+water),n=30),'water_solid')
cup('cup_filling',.052,yb-.066,.6788,1.,water=.052)
# indicator strip above alcove
g('ind_panel',plate(.190,.030,.0030,.006,(0,F+.0004,.8900)),'plastic_dark'); g('ind_leds',[cyl(.0026,.0024,(x,F-.0024,.8860),'-y',12) for x in(-.070,-.045,-.020)],'led_off'); g('ind_led_on',cyl(.0026,.0026,(-.070,F-.0024,.8860),'-y',12),'led_red'); g('ind_led_cold',cyl(.0026,.0026,(-.045,F-.0024,.8860),'-y',12),'led_green')
g('ind_logo',plate(.090,.020,.0010,.003,(.042,F-.0026,.8900)),'badge',1)
# ---------- lower door ----------
g('door_skin',pillow(.284,.510,.0180,.016,.006,.002,(0,F+.0010,.360),'-y',s=5,n=5),'steel_white'); g('door_gasket',frame(.262,.488,.006,.005,.012,(0,F+.0030,.360)),'rubber')
g('door_groove',frame(.236,.430,.0030,.0012,.010,(0,F-.0170,.348)),'plastic_grey')
g('door_handle_rec',ex(rr(.120,.030,.008,0,.585,4),0,.0026,(0,F-.0166,0),'-y',[rr(.108,.018,.005,0,.585,4)]),'plastic_dark'); g('door_handle_dark',plate(.110,.020,.0010,.005,(0,F-.0166,.585)),'black'); g('door_handle_grip',px([(F-.0170,.5945),(F-.0225,.5945),(F-.0245,.5915),(F-.0225,.5880),(F-.0170,.5895)],-.054,.054),'plastic_dark')
g('door_hinges',[cyl(.0050,.016,(.1400,F-.0060,z),n=14) for z in(.096,.608)]+[fb(.1300,.1450,F-.0110,F+.0020,z,z+.003) for z in(.0985,.6165)],'steel',1); g('door_lock',rv([(0,0),(.0080,0),(.0080,.0024),(.0062,.0036),(0,.0036)],(-.118,F-.0168,.585),'-y',20),'nickel',1); g('door_lock_slot',fb(-.1186,-.1174,F-.0208,F-.0200,.5815,.5885),'black')
g('door_notice',plate(.105,.148,.0005,0,(-.045,F-.0172,.440),pre=rt(0,0,-1.5)),'paper'); g('door_tape',[plate(.030,.012,.0003,0,(x,F-.0177,z),pre=rt(0,0,a)) for x,z,a in((-.098,.512,42),(.012,.514,-40))],'tape'); g('door_sticker',plate(.060,.060,.0004,.029,(.090,F-.0170,.500),s=7),'sticker')
# ---------- cup dispenser on the right side ----------
CX,CY=W/2+.047,-.050
g('disp_bracket',[fb(W/2-.001,W/2+.0025,CY-.024,CY+.024,z,z+.032) for z in(.560,.795)]+[fb(W/2,W/2+.012,CY-.009,CY+.009,z+.008,z+.024) for z in(.560,.795)],'plastic_dark')
g('disp_tube',f'cyl(.0400,.330,segs=40,z0=.530) | cut(cyl(.0378,.4,segs=40,z0=.50)) | cut(box(.012,.10,.250,at=(0,-.04,.700))){mv(CX,CY,0)}','disp_smoke'); g('disp_collar',rv([(.0350,.505),(.0425,.505),(.0440,.510),(.0440,.535),(.0425,.540),(.0405,.540),(.0405,.515),(.0350,.515),(.0350,.505)],(CX,CY,0),n=40),'plastic_dark'); g('disp_cap',rv([(0,.858),(.0420,.858),(.0420,.870),(.0400,.875),(.0120,.879),(.0100,.886),(0,.888)],(CX,CY,0),n=40),'plastic_dark'); g('disp_rings',[f'torus(.0402,.0009,segs=40,rings=5){mv(CX,CY,z)}' for z in(.575,.822)],'plastic_dark')
R_=' | rot(180,0,0)'
for i in range(17):
    z=.488+i*.0165; full=i==0
    if full: g('stack_cup_00',rv([(0,0),(.0222,0),(.0236,.002),(.0345,.076),(.0356,.078),(.0348,.0792),(.0334,.078),(.0230,.004),(0,.004)],(CX,CY,z),n=32),'paper_cup')
    else: g(f'stack_cup_{i:02d}',rv([(.0312,.0585),(.0345,.076),(.0356,.078),(.0348,.0792),(.0330,.078),(.0312,.0585)],(CX,CY,z),n=32),'paper_cup')
# ---------- bottle ----------
ZB=.952
g('collar_funnel',rv([(.1125,-.002),(.1125,.010),(.1040,.016),(.0920,.014),(.0600,-.012),(.0420,-.030),(.0420,-.036),(.0600,-.020),(.0920,.004),(.1050,.004),(.1050,-.002),(.1125,-.002)],(0,YM,ZB),n=48),'plastic_white')
BP=[(.0265,-.034),(.0275,-.030),(.0275,.002),(.0300,.0095)]+[(.033+.1015*math.sin(q),.112-.100*math.cos(q)) for q in[k*math.pi/20 for k in range(11)]]
z=.112
for k in range(4): BP+=[(.1345,z+.040),(.1325,z+.046),(.1285,z+.050),(.1285,z+.058),(.1325,z+.062),(.1345,z+.068)]; z+=.068
BP+=[(.1345,.420),(.1320,.436),(.1230,.450),(.1080,.457),(.0920,.454),(.0850,.447),(0,.444)]
g('bottle_shell','revolve('+P(BP)+f',segs=64){mv(0,YM,ZB)}','bottle')
WL=.285
g('bottle_surface',rv([(0,0),(.060,.0004),(.110,.0002),(.1322,.0016),(.1322,-.0006),(0,-.0010)],(0,YM,ZB+WL),n=48),'bottle')
import random; random.seed(4)
for i in range(9):
    a=random.uniform(0,6.28); r=random.uniform(.02,.10) if i<5 else random.uniform(.03,.11); zz=random.uniform(.10,.27) if i<6 else WL-.003; R=random.uniform(.0035,.0085); g(f'bottle_bubble_{i}',f'sphere({f(R)},segs=14,rings=9){mv(r*math.cos(a),YM+r*math.sin(a),ZB+zz)}','bubble')
g('bottle_grip',tube([(.1230*math.cos(q),YM+.1230*math.sin(q),ZB+z_) for q,z_ in((0,0),)]+[(0,0,1)],.01) if 0 else f'torus(.0290,.0030,segs=36,rings=8){mv(0,YM,ZB+.004)}','cap_blue')
# ---------- back ----------
g('back_panel',plate(.270,.560,.0018,.006,(0,B-.0006,.610),'+y'),'galv',1); g.hexes('back_scr',[(s*.124,B+.0010,z) for s in(-1,1) for z in(.350,.610,.872)],'+y',k=.62)
Y=B+.024; zt=.850;dz=.036;n=12
g('coil_tubes',[rod((-.098,Y,zt-i*dz),(.098,Y,zt-i*dz),.0030,8) for i in range(n)],'coil_black'); g('coil_bends',[tube([((1 if i%2==0 else -1)*(.098+.018*math.sin(math.pi*k/8)),Y,zt-i*dz-dz/2+dz/2*math.cos(math.pi*k/8)) for k in range(9)],.0030,bez=False) for i in range(n-1)],'coil_black')
g('coil_wires',[rod((-.090+i*.0129,Y+j*.0036,zt+.010),(-.090+i*.0129,Y+j*.0036,zt-(n-1)*dz-.010),.0009,5) for i in range(15) for j in(-1,1)],'coil_black'); g('coil_brackets',[fb(s*.080-.008,s*.080+.008,B,Y+.005,z-.002,z+.002) for s in(-1,1) for z in(.868,.440)],'galv',1)
g('comp_bay',fb(-.130,.130,B-.0005,B+.0004,.060,.315),'black'); g('comp_shelf',[fb(-.130,.130,B-.02,B+.090,.062,.0655),fb(-.130,.130,B+.0875,B+.090,.062,.080)],'galv',1)
g('compressor',rv([(0,0),(.040,0),(.048,.008),(.050,.030),(.052,.034),(.052,.038),(.050,.042),(.047,.075),(.034,.094),(.015,.101),(0,.102)],(-.050,B+.040,.074),n=32),'coil_black'); g('comp_feet',[cyl(.007,.010,(-.050+a*.042,B+.040+b*.030,.0650),'z',12) for a in(-1,1) for b in(-1,1)]+[fb(-.100,0,B+.004,B+.076,.0715,.0745)],'galv',1)
g('comp_pipes',[tube(corner([(-.030,B+.040,.160),(-.030,B+.040,.205),(.110,Y,.205),(.110,Y,.454),(.080,Y,.454)],.014),.0028,bez=False),tube(corner([(-.068,B+.040,.160),(-.068,B+.040,.225),(-.118,Y,.225),(-.118,Y,.850),(-.085,Y,.850)],.014),.0028,bez=False),tube(corner([(-.004,B+.040,.105),(.040,B+.045,.105),(.080,B+.030,.110),(.080,B+.002,.180)],.012),.0034,bez=False)],'copper',1); g('drier',rv([(0,0),(.003,.0015),(.0085,.010),(.0085,.060),(.003,.070),(0,.071)],(.110,Y,.300),n=16),'copper',1)
g('thermo_box',pillow(.060,.050,.022,.004,.002,at=(.085,B+.0004,.265),o='+y',s=3,n=3),'plastic_dark'); g('thermo_dial',rv([(0,0),(.0085,0),(.0080,.005),(0,.0055)],(.085,B+.0220,.270),'+y',18),'plastic_white'); g('rocker_hot',[frame(.018,.012,.002,.002,.0015,(-.095,B+.0010,.335),'+y'),fb(-.1035,-.0865,B+.0010,B+.0045,.3295,.3405)],'tap_red')
g('back_rating',plate(.090,.058,.0006,.002,(.060,B+.0010,.372),'+y'),'label'); g('back_warn',plate(.080,.036,.0006,.002,(-.050,B+.0010,.372),'+y'),'label')
g('drain_plug',[cyl(.0125,.010,(.090,B+.0004,.130),'+y',6),cyl(.0090,.014,(.090,B+.0050,.130),'+y',18)],'plastic_white')
g('cord_relief',rv([(0,0),(.0085,0),(.0085,.004),(.0060,.006),(.0045,.020),(0,.020)],(.110,B+.0010,.100),'+y',14),'rubber')
cord(g,'cord',[(.110,B+.018,.100),(.115,B+.060,.085),(.130,B+.105,.012),(.080,B+.135,.0040),(.000,B+.110,.0040),(-.080,B+.140,.0110)],.0038,'cord_grey'); plug(g,(-.131,B+.146,0),ang=-6)
# crumpled cup and a dropped cup on the floor
cup('floor_cup',-.105,F-.115,.0236,1.,' | rot(81.3,0,0) | rot(0,0,52)')
g('floor_puddle',f'extrude2d({P([((.070+.018*math.sin(3*a)+.010*math.sin(5*a+1)+.006*math.sin(9*a))*math.cos(a)+.035,(.046+.010*math.cos(4*a)+.008*math.sin(7*a))*math.sin(a)+F-.090) for a in[k*math.pi/36 for k in range(72)]])},0,.0012) | bevel(top_rim,.0008)','bottle')
g.write()
