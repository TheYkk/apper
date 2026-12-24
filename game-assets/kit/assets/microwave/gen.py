# late 1970s countertop microwave: woodgrain wrap, brushed control panel, lit cavity with a slice of pizza. Door closed.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../home_common'))
from hg import *
g=G(); W=.540;H=.318;DP=.370; Y0=-.165; Y1=Y0+DP; Z0=.020
# ---------- case ----------
g('case_wrap',cut(ex(rr(W,H,.010,0,Z0+H/2,s=4),-Y1,-Y0,(0,0,0),'-y'),fb(-.232,.122,-.30,.155,.052,.310),fb(.150,.255,-.30,-.150,.030,.330)),'woodgrain')
g('case_front_trim',frame(W-.012,H-.012,.007,.006,.006,(0,Y0+.0005,Z0+H/2)),'chrome',1)
g('case_back_lip',frame(W-.030,H-.030,.004,.004,.004,(0,Y1-.0005,Z0+H/2),'+y'),'steel_dark',1)
g('base_pan',fb(-.255,.255,Y0+.012,Y1-.010,.0125,.0205),'galv',1)
for i,(x,y) in enumerate(((-.215,-.125),(.215,-.125),(-.215,.165),(.215,.165))): g(f'feet_{i}',rv([(0,0),(.013,0),(.015,.003),(.012,.014),(0,.014)],(x,y,0),n=18),'rubber')
for s,o in((-1,'-x'),(1,'+x')):
    X=s*W/2
    for r in range(3):
        g(f'side_vent_{"l" if s<0 else "r"}_{r}',un([f'extrude2d(slot2d(.036,.0052,segs=6),0,.0016) | rot(0,0,90){ROT[o]}{mv(X-s*.0009,.045+i*.0125,.235-r*.048)}' for i in range(10)]),'black')
    g.screws(f'side_scr_{"l" if s<0 else "r"}','dome',[(X,y,z) for y in(-.140,.185) for z in(.050,.300)],o,'screw')
g('top_vent',un([f'extrude2d(slot2d(.050,.0055,segs=6),0,.0012){mv(-.150+i*.017,.150,Z0+H-.0007)}' for i in range(14)]),'black')
# ---------- cavity ----------
g('cav_shell',[fb(-.2325,-.2300,-.148,.153,.052,.310),fb(.1200,.1225,-.148,.153,.052,.310),fb(-.232,.122,-.148,.153,.0520,.0545),fb(-.232,.122,-.148,.153,.3075,.3100),fb(-.232,.122,.1500,.1525,.052,.310)],'cavity')
g('cav_front_frame',ex(rr(.382,.286,.006,-.055,.181),0,.004,(0,-.1485,0),'-y',[rr(.350,.254,.008,-.055,.181)]),'steel_brushed',1)
g('cav_waveguide',plate(.070,.080,.0016,.004,(.1200,.030,.190),'-x'),'mica'); g.screws('mica_scr','tiny',[(.1184,.030+a*.028,.190+b*.033) for a in(-1,1) for b in(-1,1)],'-x')
g('cav_lamp_grid',[cyl(.0030,.0007,(-.2300,-.02+i*.010,.250+j*.010),'+x',8) for i in range(7) for j in range(5)],'lamp')
g('cav_vent_grid',[cyl(.0028,.0007,(-.100+i*.010,.1500,.268+j*.010),'-y',8) for i in range(9) for j in range(3)],'black')
g('stirrer_cover',rv([(0,0),(.055,0),(.055,.003),(.048,.0060),(0,.0072)],(-.055,.005,.3075),'-z',32),'plastic_clear')
g('coupler',rv([(0,0),(.012,0),(.010,.008),(0,.008)],(-.055,.005,.0545),n=18,pre=''),'ring_white')
g('roller_ring',[f'torus(.078,.0032,segs=40,rings=6){mv(-.055,.005,.0590)}']+[rod((-.055,.005,.0592),(-.055+.078*math.cos(a),.005+.078*math.sin(a),.0592),.0026,6) for a in(0.5,2.594,4.689)],'ring_white')
for i,a in enumerate((0.5,2.594,4.689)): g(f'roller_{i}',f'cyl(.0052,.007,segs=16) | rot(0,90,{math.degrees(a):.2f}){mv(-.055+.086*math.cos(a),.005+.086*math.sin(a),.0597)}','ring_white')
g('turntable',rv([(0,0),(.118,0),(.126,.0025),(.134,.0100),(.1375,.0108),(.1375,.0130),(.132,.0122),(.123,.0055),(0,.0040)],(-.055,.005,.0650),n=56),'glass_plate')
# plate + pizza + mug
PX,PY,PZ=-.072,-.012,.0690
g('plate',rv([(0,0),(.052,0),(.055,.003),(.070,.0050),(.0980,.0130),(.1000,.0142),(.0990,.0158),(.0700,.0088),(.0560,.0066),(0,.0060)],(PX,PY,PZ),n=52),'dish')
def slicep(R,z0,z1,at,ang,a=23): return ex([(0,0)]+[(R*math.cos(math.radians(-a+2*a*i/10)),R*math.sin(math.radians(-a+2*a*i/10))) for i in range(11)],z0,z1,(0,0,0))+rt(0,0,ang)+mv(*at)
for k,(ang,ax,ay) in enumerate(((114,-.010,-.058),(64,.014,-.062))):
    at=(PX+ax,PY+ay,PZ+.0072); g(f'pizza_base_{k}',slicep(.124,0,.0075,at,ang),'crust'); g(f'pizza_top_{k}',slicep(.112,.0072,.0112,at,ang,22.2)+' | bevel(top_rim,.0015)','pizza')
    g(f'pizza_crust_{k}',tube([(.1185*math.cos(math.radians(-23.5+47*i/12)),.1185*math.sin(math.radians(-23.5+47*i/12)),.0085+.0012*math.sin(i*2.1)) for i in range(13)],.0088,bez=False,s=10,cap='"round"')+rt(0,0,ang)+mv(*at),'crust')
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    for j,(u,v) in enumerate(((.040,.002),(.070,-.016),(.072,.017),(.097,.000),(.094,.028))): g(f'pepperoni_{k}_{j}',rv([(0,0),(.0088,0),(.0100,.0022),(.0092,.0026),(.0080,.0012),(0,.0010)],(at[0]+u*c-v*s,at[1]+u*s+v*c,at[2]+.0108),n=18),'pepperoni')
    for j,(u,v) in enumerate(((.056,.012),(.084,-.006),(.100,-.024),(.056,-.010))): g(f'olive_{k}_{j}',f'torus(.0034,.0015,segs=14,rings=6){mv(at[0]+u*c-v*s,at[1]+u*s+v*c,at[2]+.0118)}','olive_black')
MX,MY,MZ=.052,.060,.0690
g('mug',rv([(0,0),(.028,0),(.031,.003),(.0325,.020),(.0325,.080),(.0315,.083),(.0290,.082),(.0290,.012),(.026,.008),(0,.008)],(MX,MY,MZ),n=36),'mug'); g('mug_handle',tube([(MX-.030*math.cos(.9)*1,MY-.030*math.sin(.9),MZ+.068),(MX-.062*math.cos(.9),MY-.062*math.sin(.9),MZ+.074),(MX-.062*math.cos(.9),MY-.062*math.sin(.9),MZ+.014),(MX-.030*math.cos(.9),MY-.030*math.sin(.9),MZ+.022)],.0048,14,10),'mug'); g('coffee',cyl(.0292,.002,(MX,MY,MZ+.068),n=32),'coffee')
# ---------- door ----------
YD=-.1700; DX,DZ=-.0615,.179
g('door_core',ex(rr(.402,.300,.008,DX,DZ),0,.020,(0,YD+.0010,0),'-y',[rr(.286,.186,.014,DX,DZ+.006)]),'black_plastic')
g('door_face',ex(rr(.404,.302,.010,DX,DZ,5),0,.0050,(0,YD-.0190,0),'-y',[rr(.290,.190,.016,DX,DZ+.006,5)],' | bevel(top_rim,.0012)'),'black_gloss')
g('door_trim_out',frame(.392,.290,.0040,.0030,.010,(DX,YD-.0236,DZ)),'chrome',1)
g('door_trim_in',frame(.286,.186,.0050,.0050,.013,(DX,YD-.0205,DZ+.006),s=5),'chrome',1)
g('glass_door',plate(.288,.188,.0030,.013,(DX,YD-.0155,DZ+.006)),'glass')
g('mesh_plate',ex(rr(.300,.200,.008,DX,DZ+.006),0,.0012,(0,YD-.0030,0),'-y',[rr(.270,.170,.010,DX,DZ+.006)]),'black_plastic')
g('door_handle',px([(YD-.0225,.052),(YD-.0480,.056),(YD-.0530,.062),(YD-.0530,.296),(YD-.0480,.302),(YD-.0225,.306),(YD-.0225,.292),(YD-.0400,.288),(YD-.0420,.284),(YD-.0420,.074),(YD-.0400,.070),(YD-.0225,.066)],.1155,.1345)+' | bevel(sharp,.0015)','chrome',1)
g('door_handle_inlay',fb(.1195,.1305,YD-.0538,YD-.0522,.078,.280),'black_plastic')
g('door_hinge',[cyl(.0055,.024,(-.2640,YD-.0040,z),n=14) for z in(.036,.298)],'chrome',1)
g('door_brand',plate(.110,.016,.0010,.003,(DX,YD-.0238,.0475)),'steel_brushed',1)
g.screws('door_scr','tiny',[(DX+a*.186,YD-.0240,DZ+b*.135) for a in(-1,1) for b in(-1,1)])
# ---------- control panel ----------
CX=.2030; YP=-.1680
g('panel_box',fb(.146,.260,YP-.002,-.150,.029,.329),'black_plastic')
g('panel_plate',plate(.108,.296,.0045,.006,(CX,YP-.0010,.179),pre=' | bevel(top_rim,.0008)'),'steel_brushed',1)
g('panel_trim',frame(.108,.296,.0025,.0060,.006,(CX,YP-.0010,.179)),'chrome',1)
g('display_bezel',frame(.082,.030,.0045,.0050,.003,(CX,YP-.0050,.2940)),'black_gloss'); g('display',plate(.084,.032,.0022,.002,(CX,YP-.0050,.2940)),'vfd')
g('indicators',[cyl(.0024,.0022,(CX-.033+i*.022,YP-.0055,.2690),'-y',10) for i in range(4)],'led_red')
KEYS=[]
for r in range(4):
    for c in range(3): KEYS.append((CX-.029+c*.029,.2020-r*.0215,.0245,.0165))
for i,(x,z) in enumerate(((CX-.0215,.2470),(CX+.0215,.2470),(CX-.0215,.2270),(CX+.0215,.2270))): g(f'fkey_{i}',pillow(.038,.0150,.0048,.003,.0014,at=(x,YP-.0050,z),o='-y',s=3,n=3),'key_cream')
for i,(x,z,w,h) in enumerate(KEYS): g(f'nkey_{i:02d}',pillow(w,h,.0052,.003,.0014,at=(x,YP-.0050,z),o='-y',s=3,n=3),'key_cream' if i not in(9,11) else 'key_orange')
g('key_well',plate(.0920,.1580,.0008,.004,(CX,YP-.0052,.1880)),'black_plastic')
g('knob_ring',rv([(0,0),(.0225,0),(.0225,.0020),(.0205,.0032),(0,.0032)],(CX,YP-.0055,.0880),'-y',36),'chrome',1)
g('knob_dial',rv([(0,.003),(.0165,.003),(.0160,.0150),(.0148,.0170),(.0120,.0180),(0,.0175)],(CX,YP-.0055,.0880),'-y',36)+f' | cut({un([cyl(.0014,.03,(CX+.0170*math.cos(k*math.pi/12),YP-.0100,.0880+.0170*math.sin(k*math.pi/12)),"-y",6) for k in range(24)])})','black_plastic')
g('knob_cap',rv([(0,0),(.0112,0),(.0108,.0010),(0,.0014)],(CX,YP-.0230,.0880),'-y',28),'steel_brushed',1)
g('open_button',pillow(.086,.0230,.0085,.004,.0022,at=(CX,YP-.0050,.0480),o='-y',s=4,n=4),'key_cream')
# ---------- back ----------
g('back_plate_cover',plate(.500,.284,.0016,.006,(0,Y1,.179),'+y'),'galv',1)
g('back_box',cut(pillow(.190,.170,.030,.010,.006,at=(-.135,Y1+.0010,.150),o='+y',s=4,n=3),un([fb(-.205+i*.0140,-.1985+i*.0140,Y1+.024,Y1+.04,.100,.200) for i in range(11)])),'galv',1); g('back_dark',fb(-.215,-.055,Y1+.0220,Y1+.0235,.095,.205),'black')
g('back_louvres',un([f'extrude2d(slot2d(.060,.0060,segs=6),0,.0010){ROT["+y"]}{mv(.080+c*.075,Y1+.0014,.225+r*.0135)}' for r in range(5) for c in range(2)]),'black')
g('back_rating',plate(.105,.066,.0008,.003,(.120,Y1+.0014,.150),'+y'),'alu',1); g('back_warning',plate(.120,.052,.0005,0,(.120,Y1+.0014,.080),'+y'),'paper')
g.hexes('back_scr',[(x,Y1+.0014,z) for x in(-.238,0,.238) for z in(.048,.310)],'+y',k=.62)
g('cord_relief',rv([(0,0),(.0090,0),(.0090,.004),(.0062,.006),(.0048,.022),(0,.022)],(.200,Y1+.0014,.058),'+y',14),'rubber')
cord(g,'cord',[(.200,Y1+.021,.058),(.205,Y1+.045,.048),(.225,Y1+.070,.012),(.180,Y1+.105,.0038),(.080,Y1+.085,.0038),(.020,Y1+.110,.0038),(-.050,Y1+.090,.0038),(-.095,Y1+.096,.0110)],.0036,'cord_black')
plug(g,(-.146,Y1+.103,0),ang=-8)
# ---------- things that live on top ----------
g('mitt_book',pillow(.150,.205,.016,.003,.0015,at=(-.140,.030,Z0+H),s=2,n=2,pre=' | rot(0,0,14)'),'book_cover'); g('book_pages',f'extrude2d(rect2d(.147,.200),.0022,.0138) | move(.0030,0,0) | rot(0,0,14){mv(-.140,.030,Z0+H)}','book_pages')
def shaker(n,x,y,m): g(n+'_body',rv([(0,0),(.0165,0),(.0185,.003),(.0150,.040),(.0145,.050),(0,.050)],(x,y,Z0+H),n=20),m); g(n+'_cap',rv([(0,.049),(.0155,.049),(.0155,.060),(.0115,.068),(0,.0705)],(x,y,Z0+H),n=20),'steel',1)
shaker('salt',.150,-.040,'shaker_white'); shaker('pepper',.196,-.018,'shaker_brown')
g.write()
