# late 1990s office laser copier/printer on its paper cassette: flatbed with document feeder, sheets in the output tray, a jam half cleared
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../home_common'))
from hg import *
g=G(); W=.500; F=-.210; B=.220; D=B-F
def slab(x0,x1,y0,y1,z0,z1,r,R,Rb=.002,s=4,n=4,pre=''): return pillow(x1-x0,y1-y0,z1-z0,r,R,Rb,((x0+x1)/2,(y0+y1)/2,z0),s=s,n=n,pre=pre)
# ---------- feet and base cassettes ----------
for i,(x,y) in enumerate(((-.205,F+.045),(.205,F+.045),(-.205,B-.045),(.205,B-.045))): g(f'feet_{i}',rv([(0,0),(.015,0),(.017,.003),(.014,.012),(0,.012)],(x,y,0),n=20),'rubber')
g('base_frame',cut(slab(-W/2,W/2,F+.006,B,.010,.128,.014,.004),fb(-.215,.215,-.40,.16,.020,.066),fb(-.215,.215,-.40,.16,.072,.120)),'abs_beige')
def cassette(k,z0,dy):
    y=F-dy; z1=z0+.046
    g(f'tray{k}_front',cut(pillow(.440,.046,.024,.006,.004,.001,(0,y+.016,(z0+z1)/2),'-y',s=4,n=4),pillow(.150,.026,.040,.008,.003,at=(0,y+.004,z0+.0100),o='-y',s=4,n=3)),'abs_beige')
    g(f'tray{k}_grip',cut(fb(-.074,.074,y-.0020,y+.014,z0+.002,z0+.0235),fb(-.069,.069,y-.0100,y+.010,z0-.004,z0+.0190)),'abs_dark')
    g(f'tray{k}_box',cut(fb(-.212,.212,y+.014,y+.355,z0+.002,z0+.042),fb(-.206,.206,y+.020,y+.349,z0+.005,z0+.060)),'abs_dark')
    g(f'tray{k}_paper',f'box(.297,.300,.024,at=(0,{f(y+.190)},{f(z0+.0215)}))','paper_ream'); g(f'tray{k}_window',fb(.170,.182,y-.0085,y-.0070,z0+.010,z0+.036),'window_dark'); g(f'tray{k}_label',plate(.052,.016,.0006,.002,(-.168,y-.0079,z0+.026)),'label')
    g(f'tray{k}_guides',[fb(s*.153-.002,s*.153+.002,y+.10,y+.20,z0+.005,z0+.040) for s in(-1,1)]+[fb(-.03,.03,y+.343,y+.347,z0+.005,z0+.040)],'accent_blue')
cassette(0,.020,.0); cassette(1,.072,.075)
# ---------- engine body ----------
Z0,Z1=.130,.300
body=slab(-W/2,W/2,F,B,Z0,Z1,.016,.006,.003)
g('engine_shell',cut(body,fb(-.196,.176,F-.05,.130,.222,.320),fb(-.150,.150,F-.05,F+.05,.142,.204)),'abs_beige')
g('seam_band',ex(rr(W-.002,D-.002,.015,0,(F+B)/2),.2115,.2130),'abs_dark')
g('bay_floor',px([(F+.012,.2235),(F+.060,.2245),(.110,.2520),(.129,.2540),(.129,.2215),(F+.012,.2215)],-.1955,.1755),'abs_beige'); g('bay_ribs',[px([(F+.030,.2260),(F+.060,.2275),(.105,.2535),(.105,.2480),(F+.030,.2235)],x-.0015,x+.0015) for x in[-.170+i*.034 for i in range(11)]],'abs_beige')
g('bay_back',fb(-.1955,.1755,.1265,.1300,.254,.300),'abs_dark'); g('bay_slot',fb(-.160,.150,.1250,.1268,.262,.274),'black')
g('exit_rollers',[cyl(.0068,.016,(x,.1200,.2680),'+x',16) for x in(-.135,-.075,-.015,.045,.105)],'rubber'); g('exit_shaft',cyl(.0028,.320,(-.165,.1200,.2680),'+x',10),'steel',1); g('exit_brush',[fb(-.150+i*.010,-.1492+i*.010,.108,.1255,.2755,.2765) for i in range(30)],'black')
g('paper_stop',f'{fb(-.030,.030,F-.004,F+.022,.0,.003)} | bevel(vertical,.004) | rot(28,0,0){mv(0,-.075,.128)}' if 0 else px([(F+.016,.2235),(F+.0195,.2235),(F+.0085,.2480),(F+.0050,.2480)],-.040,.040),'accent_blue')
# printed sheets in the bay: slightly fanned, curled along the slope
def sheet_on_slope(dx,dy,dz,a,curl=0):
    P0=[]
    for j in range(10):
        v=j/9; yy=F+.028+v*.205; zz=.2262+max(0,(yy-(F+.060)))*.1525+dz+.0022*curl*math.sin(v*3.1)+(.010*curl*(1-v)**4)
        P0.append([(-.105+u*.030,yy,zz+.0015*curl*math.sin(u*.9+v*2)) for u in range(8)])
    return 'sheet(['+','.join(P(r) for r in P0)+f'],t=.0004) | rot(0,0,{a}){mv(dx,dy,0)}'
for i,(dx,dy,dz,a,c) in enumerate(((0,.0,.0022,0,.2),(.004,-.004,.0034,1.2,.3),(-.005,-.002,.0046,-1.4,.6),(.003,-.007,.0060,.8,1.0),(-.002,-.013,.0082,-2.6,1.8))): g(f'out_sheet_{i}',sheet_on_slope(dx,dy,dz,a,c),'sheet')
# front door with a caught, accordion-creased page
g('front_door',cut(pillow(.300,.064,.0080,.006,.003,at=(0,F+.0040,.173),o='-y',s=4,n=3),pillow(.070,.014,.02,.004,.002,at=(0,F+.0000,.1960),o='-y',s=3,n=2)),'abs_beige'); g('door_latch',pillow(.064,.009,.004,.003,.0015,at=(0,F+.0015,.1960),o='-y',s=3,n=2),'accent_green')
g('jam_page',f'sheet([{",".join(P([(.030+u*.017+(.004*v if 1 else 0),F-.002-.0085*v+(.0042 if v%2 else -.0042)*(1+.3*math.sin(u*1.7)),.2060-.0085*v+.0015*math.sin(u*1.3+v)) for u in range(8)]) for v in range(7))}],t=.0004)','sheet')
g('front_logo',plate(.108,.020,.0012,.002,(-.1935,F-.0002,.268),pre='') if 0 else plate(.090,.018,.0014,.003,(-.198+.0,F+.0006,.1480)),'badge',1)
g('usb_panel',plate(.030,.050,.0016,.003,(.205,F+.0006,.168)),'abs_dark'); g('usb_port',cut(plate(.0145,.0072,.0030,.0008,(.205,F+.0002,.176)),fb(.1988,.2112,F-.02,F-.0012,.1736,.1784)),'nickel',1); g('usb_tongue',fb(.1994,.2106,F-.0025,F-.0010,.1762,.1778),'window_dark')
g('power_rocker',[frame(.020,.013,.0022,.0024,.002,(.205,F-.0006,.154)),px([(F-.0002,.1480),(F-.0052,.1485),(F-.0026,.1540),(F-.0030,.1595),(F-.0002,.1600)],.1955,.2145)],'black_plastic')
# side details
for s,o,n in((-1,'-x','l'),(1,'+x','r')):
    X=s*W/2; g(f'side_vents_{n}',un([f'extrude2d(slot2d(.050,.0045,segs=6),0,.0014) | rot(0,0,90){ROT[o]}{mv(X-s*.0008,.060+i*.0095,.250-0)}' for i in range(13)]),'black')
    g(f'side_grip_{n}',cut(pillow(.110,.026,.004,.008,.002,at=(X-s*.0015,-.050,.160),o=o,s=4,n=3),pillow(.098,.016,.012,.006,.002,at=(X-s*.004,-.050,.158),o=o,s=4,n=2)),'abs_beige'); g(f'side_grip_dark_{n}',plate(.098,.016,.001,.006,(X-s*.0005,-.050,.158),o),'black')
    g.screws(f'side_scr_{n}','pan',[(X,y,z) for y,z in((-.185,.145),(.195,.145),(.195,.285))],o,'screw')
g('side_door_r',plate(.120,.090,.0028,.006,(W/2-.0004,.060,.182),'+x'),'abs_beige'); g('side_door_tab',pillow(.026,.012,.006,.004,.002,at=(W/2+.0018,.012,.182),o='+x',s=3,n=2),'accent_green')
# ---------- posts and scanner ----------
g('scan_post_l',slab(-W/2+.001,-.196,F+.004,B-.002,.298,.334,.012,.002),'abs_beige'); g('scan_post_r',slab(.176,W/2-.001,F+.004,B-.002,.298,.334,.012,.002),'abs_beige'); g('scan_post_b',fb(-.200,.180,.130,B-.004,.298,.334),'abs_beige')
g('scan_bed',slab(-W/2-.004,W/2+.004,F+.002,B+.002,.332,.374,.016,.005,.004,s=5),'abs_beige'); g('scan_seam',ex(rr(W+.002,D-.006,.015,0,(F+B)/2),.3735,.3760),'abs_dark')
# control panel wedge out front
CP=[(F+.016,.318),(F-.052,.300),(F-.066,.303),(F-.070,.310),(F-.066,.317),(F+.004,.3715),(F+.016,.3725)]
g('panel_wedge',px(CP,-.236,.236),'abs_dark'); g('panel_ends',[px(offs,s*.239-.004,s*.239+.004) for s,offs in((-1,[(y,z) for y,z in CP]),(1,[(y,z) for y,z in CP]))],'abs_beige')
an=math.degrees(math.atan2(.3715-.317,.070)); mx,mz=(F-.066+F+.004)/2,(.317+.3715)/2
def PN(e,x,s,n=0): return e+rt(an,0,0)+mv(x,mx+s*math.cos(math.radians(an))-n*math.sin(math.radians(an)),mz+s*math.sin(math.radians(an))+n*math.cos(math.radians(an)))
g('panel_face',PN(f'extrude2d(rect2d(.464,.080,r=.005,segs=3),0,.0016)',0,0,-.0004),'abs_grey'); g('lcd_bezel',PN('extrude2d(rect2d(.112,.052,r=.004,segs=3),0,.0040,holes=[rect2d(.094,.036,r=.001,segs=1)]) | bevel(top_rim,.001)',-.060,.004,.0010),'black_plastic'); g('lcd',PN('extrude2d(rect2d(.096,.038),0,.0016)',-.060,.004,.0010),'lcd')
def key(n,x,s,w,h,m,r=.0022,d=.0040): g(n,PN(pillow(w,h,d,r,.0012,s=3,n=3),x,s,.0010),m)
for i in range(4): key(f'soft_{i}',-.096+i*.024,-.0300,.0175,.0075,'key_light')
for i in range(12): key(f'num_{i:02d}',.050+(i%3)*.0190,.0265-(i//3)*.0165,.0150,.0112,'key_light')
for i in range(3): key(f'mode_{i}',-.190+i*.0275,.0235,.0235,.0120,'key_light' if i else 'key_lit')
for i in range(3): key(f'fn_{i}',-.190+i*.0275,-.0030,.0235,.0120,'key_light')
g('nav_ring',PN(rv([(.0085,0),(.0165,0),(.0160,.0030),(.0145,.0040),(.0105,.0036),(.0085,.0024),(.0085,0)],n=36),.026-.003,.004,.0010),'key_light') ; g('nav_ok',PN(rv([(0,0),(.0072,0),(.0070,.0036),(.0060,.0044),(0,.0046)],n=24),.026-.003,.004,.0010),'key_light')
for n,s,m,R in(('key_start',-.0110,'key_green',.0155),('key_stop',.0245,'key_red',.0098)): g(n,PN(rv([(0,0),(R,0),(R,.0040),(R*.92,.0056),(0,.0062)],n=36),.172,s,.0010),m); g(n+'_ring',PN(rv([(R*1.04,0),(R*1.22,0),(R*1.20,.0020),(R*1.06,.0026),(R*1.04,0)],n=36),.172,s,.0010),'black_plastic')
for i in range(2): key(f'aux_{i}',.133,.022-i*.022,.0180,.0110,'key_light')
g('led_ready',PN(cyl(.0024,.0024,n=12),-.190,-.0270,.0010),'led_green'); g('led_jam',PN(cyl(.0024,.0024,n=12),-.170,-.0270,.0010),'led_amber'); g('led_data',PN(cyl(.0024,.0024,n=12),-.150,-.0270,.0010),'led_off')
# ---------- lid with document feeder ----------
g('lid_plate',slab(-W/2+.002,W/2-.002,F+.010,B-.006,.3765,.394,.014,.004,.002,s=4),'abs_beige'); g('lid_lip',fb(-.200,-.080,F+.004,F+.014,.3790,.3860),'abs_dark')
g('adf_body',px([(-.140,.392),(-.146,.400),(-.146,.440),(-.138,.456),(-.120,.462),(.150,.462),(.168,.456),(.176,.440),(.176,.392)],-.244,-.104),'abs_beige')
g('adf_cover',px([(-.128,.458),(-.128,.4655),(-.120,.4680),(.150,.4680),(.158,.4655),(.158,.458)],-.232,-.112)+' | bevel(sharp,.0015)','abs_beige'); g('adf_cover_lip',fb(-.1135,-.1105,-.050,.080,.4600,.4665),'accent_green')
g('adf_slot',fb(-.1045,-.1030,-.118,.150,.424,.446),'black'); g('adf_low_slot',fb(-.1045,-.1030,-.118,.150,.400,.408),'black')
g('adf_rollers',[cyl(.0075,.022,(-.1010,y-.011,.4300),'+y',16) for y in(-.020,.050)],'rubber')
TA=9
def TR(e): return e+rt(0,-TA,0)+mv(-.100,.015,.4160)
g('adf_tray',TR(cut(pillow(.316,.250,.0060,.016,.002,.001,(.158,0,0),s=5,n=3),pillow(.050,.090,.03,.016,.002,at=(.316,0,-.010),s=4,n=2))),'abs_beige'); g('adf_guides',[TR(pillow(.130,.0060,.0170,.002,.0015,at=(.075,s*.1085,.005),s=2,n=2)) for s in(-1,1)],'accent_blue'); g('adf_tray_ribs',[TR(fb(.030,.290,y-.0012,y+.0012,.0055,.0070)) for y in(-.075,-.025,.025,.075)],'abs_beige'); g('adf_scale',[TR(fb(.160,.162,-.108+i*.012,-.106+i*.012,.0058,.0066)) for i in range(5)],'abs_dark')
g('adf_leg',[f'{fb(.080,.092,y-.010,y+.010,.392,.446)}' for y in(-.08,.11)],'abs_beige')
for i,(dx,dy,a) in enumerate(((0,0,0),(.004,.001,.5),(-.003,-.001,-.4),(.006,.002,.9),(.010,-.003,-1.3))):
    rows=[[(.000+u*.0330,-.1025+v*.0293,.0076+i*.0011+(.006*max(0,(u-7)/2)**2 if i>2 else 0)+.0006*math.sin(u*.8+v+i)) for v in range(8)] for u in range(10)]; g(f'adf_sheet_{i}',TR('sheet(['+','.join(P(r) for r in rows)+f'],t=.0004) | rot(0,0,{a}){mv(dx,dy,0)}'),'sheet')
g('adf_paperclip',TR(tube([(.250,.060,.0165),(.250,.060+.018,.0170),(.2535,.060+.0215,.0170),(.257,.060+.018,.0170),(.257,.056,.0165),(.2525,.0515,.0165),(.248,.056,.0165),(.248,.076,.0170),(.2515,.0785,.0170),(.2550,.076,.0170),(.2550,.061,.0165)],.00055,bez=False,s=6)),'accent_wire',1)
g('hinges',[pillow(.040,.030,.030,.004,.003,at=(x,B-.012,.372),s=3,n=2) for x in(-.170,.170)],'abs_dark')
# ---------- on top: stapler and mug-free sticky notes ----------
def ST(e): return e+rt(0,0,-62)+mv(-.176,.020,.4680)
g('stapler_base',ST(pillow(.034,.145,.0070,.008,.0020,s=4,n=2)),'black_plastic'); g('stapler_mag',ST(fb(-.0075,.0075,-.064,.060,.012,.022)),'steel',1); g('stapler_top',ST(px([(-.070,.020),(-.071,.030),(-.060,.038),(.020,.044),(.060,.040),(.066,.030),(.066,.008),(.050,.008),(.048,.020)],-.0125,.0125)+' | bevel(sharp,.002)'),'stapler_red'); g('stapler_pin',ST(cyl(.0032,.030,(-.015,.055,.022),'+x',12)),'steel',1); g('stapler_anvil',ST(fb(-.006,.006,-.066,-.052,.0068,.0078)),'steel',1)
g('note_a',f'sheet([{",".join(P([(-.038+u*.0127,-.0008-(.010*((3-v)/3)**2),-.038+v*.0253) for u in range(7)]) for v in range(4))}],t=.0004) | rot(0,-4,0){mv(.182,F-.0008+.0005,.2600) if 0 else mv(-.150,F-.0012,.185-.0+.000)}' if 0 else plate(.076,.076,.0005,0,(.212,F+.0002,.233),pre=rt(0,0,4)),'note_yellow')
# ---------- back ----------
g('back_panel',plate(.440,.150,.0016,.006,(0,B-.0004,.215),'+y'),'galv',1); g('back_fan',frame(.070,.070,.004,.004,.006,(.140,B+.0010,.230),'+y'),'abs_dark'); g('back_fan_dark',cyl(.0345,.0006,(.140,B+.0011,.230),'+y',30),'black')
g('back_fan_grille',[f'torus({f(r)},.0011,segs=36,rings=5) | rot(90,0,0){mv(.140,B+.0040,.230)}' for r in(.010,.018,.026,.0335)]+[rod((.140-.034*c,B+.0040,.230-.034*s),(.140+.034*c,B+.0040,.230+.034*s),.0011,5) for c,s in((.7071,.7071),(.7071,-.7071))],'steel',1)
g('back_fan_blades',[f'extrude2d({P([(.006,-.003),(.030,-.010),(.032,.004),(.007,.005)])},0,.0012) | rot(14,0,0) | rot(0,0,{k*360/7:.2f}){ROT["+y"]}{mv(.140,B+.0018,.230)}' for k in range(7)]+[cyl(.0095,.0022,(.140,B+.0012,.230),'+y',18)],'black_plastic')
g('port_plate',plate(.110,.060,.0014,.003,(-.010,B+.0010,.190),'+y'),'steel',1)
g('port_parallel',[plate(.054,.0125,.0060,.003,(-.010,B+.0020,.205),'+y')],'nickel',1); g('port_parallel_in',plate(.046,.0075,.0004,.002,(-.010,B+.0078,.205),'+y'),'black'); g('port_wings',[cyl(.0032,.009,(-.010+s*.034,B+.0020,.205),'+y',6) for s in(-1,1)],'nickel',1)
g('port_net',cut(plate(.0165,.0150,.0070,.001,(-.040,B+.0020,.178),'+y'),fb(-.0460,-.0340,B+.0050,B+.02,.1735,.1825)),'nickel',1); g('port_net_in',fb(-.0460,-.0340,B+.0028,B+.0036,.1735,.1825),'black'); g('port_usb_b',cut(plate(.0120,.0110,.0060,.001,(.015,B+.0020,.178),'+y'),fb(.0112,.0188,B+.0050,B+.02,.1745,.1815)),'nickel',1); g('port_usb_in',fb(.0112,.0188,B+.0024,B+.0034,.1745,.1815),'black')
g('inlet',cut(plate(.030,.026,.0050,.003,(-.150,B+.0010,.175),'+y'),fb(-.1615,-.1385,B+.0030,B+.02,.1655,.1845)),'black_plastic'); g('inlet_plug',[pillow(.0215,.0170,.026,.003,.002,at=(-.150,B+.0025,.175),o='+y',s=3,n=2),cyl(.0062,.018,(-.150,B+.026,.175),'+y',12)],'black_plastic')
g('back_rating',plate(.090,.058,.0006,.002,(-.140,B+.0014,.245),'+y'),'label'); g('back_warn',plate(.080,.040,.0006,.002,(.040,B+.0014,.262),'+y'),'label')
g.hexes('back_scr',[(x,B+.0012,z) for x in(-.208,.208) for z in(.150,.280)]+[(0,B+.0012,.283)],'+y',k=.6); g.screws('port_scr','tiny',[(-.010+s*.050,B+.0024,.190) for s in(-1,1)],'+y')
g('rear_duplex',pillow(.420,.070,.012,.008,.004,at=(0,B-.001,.070),o='+y',s=3,n=3),'abs_beige'); g('rear_duplex_tab',pillow(.060,.014,.005,.004,.002,at=(0,B+.0105,.092),o='+y',s=3,n=2),'accent_green')
cord(g,'cord',[(-.150,B+.043,.175),(-.150,B+.070,.150),(-.140,B+.085,.020),(-.090,B+.110,.0042),(.000,B+.075,.0042),(.090,B+.105,.0042),(.160,B+.085,.0110)],.0038,'cord_black'); plug(g,(.211,B+.075,0),ang=170)
cord(g,'netcable',[(-.040,B+.018,.178),(-.040,B+.050,.170),(-.035,B+.060,.060),(-.020,B+.055,.0035),(.040,B+.050,.0032),(.230,B+.045,.0032),(.262,B+.050,.0032)],.0030,'cable_blue'); g('net_plug_a',fb(-.0455,-.0345,B+.0060,B+.024,.1740,.1820),'plug_clear'); g('net_plug_b',fb(.262,.284,B+.0445,B+.0555,.0005,.0085),'plug_clear')
g.write()
