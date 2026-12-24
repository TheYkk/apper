# mid 2000s field engineer's laptop: magnesium clamshell, seven row keyboard with pointing stick, stickers on the lid, lid modelled open
import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common'))
from hg import *
g=G(); W=.312; D=.255; HW=W/2; F=-D/2; B=D/2; Z0=.0045; ZT=.0290        # base body from Z0 to ZT
def slab(x0,x1,y0,y1,z0,z1,r,R,Rb=.002,s=4,n=4,pre=''): return pillow(x1-x0,y1-y0,z1-z0,r,R,Rb,((x0+x1)/2,(y0+y1)/2,z0),s=s,n=n,pre=pre)
HY,HZ=B-.0115,.0300; OPEN=112                     # hinge axis and opening angle
# ================================================================= base
KW0,KW1,KD0,KD1=-.1425,.1425,-.0105,.1010        # keyboard well
TX=0; TP=(-.0400,.0400,-.1010,-.0480); BT=(-.0400,.0400,-.0465,-.0290); PB=(-.0400,.0400,-.1140,-.1030)
side=[fb(-HW-.01,-HW+.0100,a,b,c,d) for a,b,c,d in((.0500,.0640,.0125,.0185),(.0700,.0840,.0125,.0185),(.0200,.0420,.0110,.0195),(-.0720,-.0140,.0170,.0225),(-.0720,-.0140,.0085,.0140))]
sider=[fb(HW-.0100,HW+.01,a,b,c,d) for a,b,c,d in((-.0880,.0420,.0085,.0215),(.0560,.0700,.0125,.0185))]
vents=[fb(-HW-.01,-HW+.0060,.0900+k*.0040,.0922+k*.0040,.0100,.0235) for k in range(6)]+[fb(-.1430+k*.0042,-.1408+k*.0042,B-.006,B+.01,.0090,.0215) for k in range(12)]
g('base_top',cut(slab(-HW,HW,F,B,.0165,ZT,.0085,.0024,.0004,s=5,n=4),fb(KW0,KW1,KD0,KD1,.0215,.05),fb(TP[0]-.0006,TP[1]+.0006,PB[2]-.0006,BT[3]+.0006,.0262,.05),*[fb(sx*.119-.0165,sx*.119+.0165,.1120,.1300,.0205,.05) for sx in(-1,1)],fb(-.05,.05,F-.01,F+.0045,.0245,.05) if 0 else fb(-.012,.012,F-.01,F+.0030,.0215,.05),*side,*sider,*vents),'mag_black')
g('base_bottom',cut(slab(-HW+.0006,HW-.0006,F+.0006,B-.0006,Z0,.0160,.0080,.0008,.0040,s=5,n=2),*side,*sider,*vents,fb(-.030,.045,F-.01,F+.0030,.0075,.0125)),'mag_dark')
g('base_seam',ex(rr(W-.0022,D-.0022,.0078,0,0,5),.0155,.0170),'black')
g('kb_tray',fb(KW0-.001,KW1+.001,KD0-.001,KD1+.001,.0205,.0218),'black')
g('deck_vent_dark',fb(-HW+.0050,-HW+.0056,.0880,.1140,.0090,.0245),'black'); g('rear_vent_dark',fb(-.1450,-.0920,B-.0060,B-.0054,.0080,.0225),'black')
g('heatsink_l',[fb(-HW+.0040,-HW+.0060,.0892+k*.0016,.0897+k*.0016,.0095,.0238) for k in range(16)],'copper',1); g('heatsink_r',[fb(-.1436+k*.0016,-.1431+k*.0016,B-.0050,B-.0030,.0085,.0218) for k in range(32)],'copper',1)
# speakers beside the keyboard front, status row, power
for s,n in((-1,'l'),(1,'r')):
    g(f'grille_{n}',plate(.0400,.0085,.0005,.0015,(s*.1230,-.0190,ZT-.0002),'z'),'grille_dark')
g('status_strip',plate(.0720,.0075,.0006,.0015,(-.1060,.1070,ZT-.0003),'z'),'black_gloss'); g('btn_power_ring',rv([(.0062,0),(.0080,0),(.0078,.0008),(.0062,.0008),(.0062,0)],(.1290,.1070,ZT-.0002),n=30),'steel',1); g('btn_power',rv([(0,-.001),(.0058,-.001),(.0056,.0010),(0,.0007)],(.1290,.1070,ZT-.0002),n=26),'key_black')
for i in range(3): g(f'btn_vol_{i}',pillow(.0125,.0052,.0022,.0022,.0007,at=(.0560+i*.0160,.1070,ZT-.0006),s=3,n=2),'key_black')
g('btn_blue',pillow(.0260,.0056,.0022,.0024,.0007,at=(.0180,.1070,ZT-.0006),s=3,n=2),'accent_orange')
# ---------- keyboard: seven rows, staggered, scooped caps
U=.0186; V=.0166; X0=-.1412; ROWS=[.0935,.0815,.0668,.0502,.0336,.0170,.0004]; kh=[.0095,.0105,.0150,.0150,.0150,.0150,.0150]; keys=[]
def row(r,x,l):
    for q in l:
        if isinstance(q,(int,float)): x+=q; continue
        t,w=q if isinstance(q,tuple) else (q,1); keys.append((r,x*U+X0,w,t)); x+=w
S_=lambda *l:[(t,.95) for t in l]
row(0,0,[('Esc',1.4)]+[2.1]+S_('PrtSc','ScrLk','Pause')+[.3]+S_('Ins','Home','PgUp')); row(1,0,S_('F1','F2','F3','F4')+[.13]+S_('F5','F6','F7','F8')+[.13]+S_('F9','F10','F11','F12')+[.13]+S_('Del','End','PgDn'))
row(2,0,[('~ `',.75),'! 1','@ 2','# 3','$ 4','% 5','^ 6','& 7','* 8','( 9',') 0','_ -','+ =',('Bksp',2.45)]); row(3,0,[('Tab',1.4)]+list('QWERTYUIOP')+['{ [','} ]',('| \\',1.8)]); row(4,0,[('Caps',1.75)]+list('ASDFGHJKL')+[': ;','" \'',('Enter',2.45)])
row(5,0,[('Shift',2.25)]+list('ZXCVBNM')+['< ,','> .','? /',('Shift',2.95)]); row(6,0,[('Fn',1),('Ctrl',1.2),('Alt',1.2),('',5.2),('Alt',1.2),('Ctrl',1.2)]+[.3]+[('\u2190',1.3),('\u2191\u2193',1.3),('\u2192',1.3)])
leg=[]
for i,(r,x,w,t) in enumerate(keys):
    kw=w*U-.0011; h=kh[r]-.0002; cx=x+w*U/2; cy=ROWS[r]; z=.0222; H=.0046 if r>1 else .0040
    if t=='\u2191\u2193':
        for j,(tt,dy) in enumerate((('\u2191',.0040),('\u2193',-.0040))):
            g(f'key_{i:03d}{"ab"[j]}','loft(['+','.join(f'({f(z+q)},{P([(cx+a,cy+dy+b) for a,b in rrp(kw-n,h/2-.0004-n,.0010,3)])})' for q,n in((0,0),(.0034,.0010),(.0040,.0018)))+'])','key_black'); leg.append((cx,cy+dy,w,tt,r,h/2))
        continue
    sec=[(0,0,.0010),(H*.72,.0007,.0014),(H*.94,.0018,.0020),(H,.0032,.0022),(H-.0004,.0062,.0018)]
    g(f'key_{i:03d}','loft(['+','.join(f'({f(z+q)},{P([(cx+a,cy+b) for a,b in rrp(kw-n,h-n,rad,3)])})' for q,n,rad in sec)+'])','key_black' if t!='Enter' else 'key_enter'); leg.append((cx,cy,w,t,r,h))
json.dump(leg,open(f'{HERE}/keys.json','w'))
gx=[k for k in leg if k[3]=='G'][0]; hx=[k for k in leg if k[3]=='H'][0]; bx=[k for k in leg if k[3]=='B'][0]; SX_,SY_=(gx[0]+hx[0])/2,(gx[1]+bx[1])/2+.0010
g('stick_nub',rv([(0,-.003),(.0030,-.003),(.0030,.0015),(.0041,.0020),(.0042,.0032),(.0030,.0040),(0,.0036)],(SX_,SY_,.0262),n=22),'nub_red')
# ---------- pointing: stick buttons, touch pad, pad buttons
g('tp_tray',fb(TP[0]-.0005,TP[1]+.0005,PB[2]-.0005,BT[3]+.0005,.0255,.0266),'black'); g('tp_pad',slab(TP[0],TP[1],TP[2]+.0004,TP[3]-.0004,.0262,.0282,.0022,.0004,.0002,s=3,n=2),'touchpad')
for i in range(3):
    a=TP[0]+i*.0268; g(f'tp_btn_{i}',slab(a+(.0003 if i else 0),a+.0262,BT[2]+.0004,BT[3],.0262,.0297 if i!=1 else .0291,.0022,.0012,.0002,s=3,n=3),'key_black')
g('tp_stripe',[fb(TP[0]+i*.0268+.003,TP[0]+i*.0268+.0232,BT[2]+.0012,BT[2]+.0022,.0286,.02985 if i!=1 else .0292) for i in range(3)],'accent_orange')
for i in range(2): a=TP[0]+i*.0402; g(f'tp_low_{i}',slab(a+(.0003 if i else 0),a+.0398,PB[2],PB[3],.0262,.0293,.0022,.0012,.0002,s=3,n=3),'key_black')
g('palm_badge',plate(.0520,.0120,.0009,.002,(.1140,-.1080,ZT-.0002),'z'),'badge',1); g('palm_reader',cut(plate(.0170,.0220,.0010,.002,(.0660,-.0820,ZT-.0003),'z'),fb(.0600,.0720,-.0850,-.0790,ZT-.0003,.04)),'black_gloss'); g('palm_reader_bar',fb(.0605,.0715,-.0830,-.0810,ZT-.0003,ZT+.0002),'gold',1)
g('latch_slot',fb(-.0115,.0115,F+.0026,F+.0032,.0220,.0280),'black'); g('latch_btn',pillow(.0200,.0042,.0030,.0014,.0007,at=(0,F+.0026,.0185),o='-y',s=3,n=2),'mag_dark')
for i,m in enumerate(('led_green','led_green','led_amber','led_off','led_blue')): g(f'led_{i}',f'cyl(.0011,.0007,segs=12,z0=0){mv(-.1330+i*.0105,.1070,ZT+.0001)}',m)
# ---------- ports: left
X=-HW
def usb(n,y,s=-1):
    x=s*HW; o='-x' if s<0 else '+x'; a,b=(x,x+.0125) if s<0 else (x-.0125,x)
    g(n+'_shell',cut(fb(a+.0004,b-.0004 if s>0 else b,y-.0070,y+.0070,.0125,.0185),fb(a-.01 if s<0 else a+.002,b-.002 if s<0 else b+.01,y-.0064,y+.0064,.0131,.0179)),'nickel',1); g(n+'_tongue',fb(a+.0015 if s<0 else a,b if s<0 else b-.0015,y-.0055,y+.0055,.0158,.0176),'tongue_white')
usb('usb_a',.0570); usb('usb_b',.0770); usb('usb_c',.0630,1)
g('vga_shell',cut(fb(X+.0010,X+.0090,.0205,.0415,.0112,.0193),fb(X-.01,X+.0030,.0220,.0400,.0122,.0183)),'nickel',1); g('vga_face',fb(X+.0022,X+.0032,.0215,.0405,.0118,.0187),'port_blue'); g('vga_holes',[cyl(.0006,.0004,(X+.0023,.0245+k*.0033+(j%2)*.0016,.0138+j*.0016),'-x',6) for j in range(3) for k in range(5)],'black')
g('pc_bay',[fb(X+.0090,X+.0100,-.0720,-.0140,.0084,.0226)],'black'); g('pc_card',cut(fb(X-.0005,X+.0120,-.0705,-.0155,.0176,.0219),fb(X-.01,X+.0010,-.030,-.020,.0170,.0195)),'card_steel',1); g('pc_door',slab(-.0275,.0275,-.0024,.0024,0,.0016,.0006,.0004,s=2,n=1)+rt(0,0,90)+rt(0,-84,0)+mv(X+.0030,-.0430,.0112),'mag_dark'); g('pc_eject',pillow(.0060,.0055,.0045,.001,.0007,at=(X+.0004,-.0105,.0200),o='-x',s=2,n=2),'key_black')
g('audio_rings',[rv([(.0018,0),(.0033,0),(.0031,.0006),(.0018,.0006),(.0018,0)],(X+.0004,y,.0125),'-x',18) for y in(-.0880,-.0980)],'nickel',1); g('audio_holes',[cyl(.0019,.0002,(X+.0002,y,.0125),'-x',14) for y in(-.0880,-.0980)],'black')
# right: optical drive, ethernet at the back
g('odd_body',fb(HW-.0100,HW-.0012,-.0875,.0415,.0089,.0211),'mag_dark'); g('odd_face',cut(pillow(.1280,.0114,.0016,.0010,.0006,at=(HW-.0014,-.0230,.0150),o='+x',s=2,n=2),fb(HW-.0002,HW+.01,-.0880,.0420,.0137,.0140)),'mag_black'); g('odd_btn',pillow(.0100,.0032,.0012,.0010,.0005,at=(HW,-.0060,.0118),o='+x',s=2,n=1),'key_black'); g('odd_led',plate(.0040,.0014,.0006,0,(HW,-.0260,.0118),'+x'),'led_green'); g('odd_hole',cyl(.0007,.0002,(HW+.0002,-.0380,.0118),'+x',8),'black')
# back: battery, power jack, lan
g('batt_pack',cut(slab(-.0680,.1250,B-.0070,B+.0145,Z0+.0010,.0262,.0050,.0030,.0030,s=4,n=4),fb(-.080,.14,B-.0004,B+.0002,.0,.05)),'mag_dark'); g('batt_label',plate(.0900,.0110,.0004,.001,(.0300,B+.0143,.0150),'+y'),'label_dark')
g('jack_ring',rv([(.0030,0),(.0058,0),(.0058,.0012),(.0030,.0012),(.0030,0)],(-.0810,B-.0006,.0150),'+y',22),'accent_yellow'); g('jack_hole',cyl(.0032,.0003,(-.0810,B-.0005,.0150),'+y',18),'black'); g('jack_pin',cyl(.0007,.0010,(-.0810,B-.0004,.0150),'+y',8),'nickel',1)
g('lan_shell',cut(plate(.0165,.0135,.0024,.0008,(.1390,B-.0016,.0150),'+y'),fb(.1325,.1455,B-.0004,B+.01,.0100,.0185)),'nickel',1); g('lan_dark',plate(.0135,.0095,.0003,0,(.1390,B-.0008,.0142),'+y'),'black'); g('lan_pins',[fb(.1345+k*.0012,.1350+k*.0012,B-.0006,B+.0003,.0165,.0183) for k in range(8)],'gold',1)
g('lock_slot',cut(plate(.0100,.0060,.0010,.0010,(-.0870+.018-.0045+.001,B-.0003,.0245) if 0 else (-.0810,B-.0003,.0238),'+y'),fb(-.0845,-.0775,B-.01,B+.01,.0226,.0250)),'steel',1)
# ---------- underside
for i,(x,y) in enumerate(((-.135,F+.018),(.135,F+.018),(-.135,B-.022),(.135,B-.030))): g(f'foot_{i}',rv([(0,0),(.0060,0),(.0068,.0012),(.0068,.0060),(0,.0060)],(x,y,0),n=20),'rubber')
def under(n,w,h,x,y,m,r=.003): g(n,plate(w,h,.0008,r,(x,y,Z0+.0003),'-z'),m)
under('hatch_ram',.070,.052,-.055,-.030,'mag_dark'); under('hatch_disk',.080,.100,.095,-.030,'mag_dark'); under('hatch_fan',.054,.054,-.105,.070,'mag_dark',.027)
g('hatch_slots',[f'extrude2d(rect2d(.0020,{f(L)},r=.0009,segs=2),0,.0003){ROT["-z"]}{mv(-.105+k*.0050,.070,Z0-.0006)}' for k,L in zip(range(-4,5),(.022,.034,.041,.045,.046,.045,.041,.034,.022))],'black')
under('plate_rating',.078,.050,.010,.060,'label_dark',.001); under('plate_licence',.056,.026,-.055,.022,'label_green',.001); under('batt_latch_a',.022,.008,.100,.088,'key_black',.002); under('batt_latch_b',.022,.008,-.040,.098,'key_black',.002); g('dock_port',plate(.050,.007,.0003,.001,(.020,.100,Z0),'-z'),'black'); g('dock_pins',[fb(-.002+k*.0020,-.0010+k*.0020,.0975,.1025,Z0-.0006,Z0) for k in range(23)],'gold',1)
g.screws('uscr','tiny',[(x,y,Z0-.0006) for x,y in((-.085,-.050),(-.025,-.050),(-.085,-.010),(.060,-.072),(.130,-.072),(.060,.012),(.130,.012))]+[(x,y,Z0+.0002) for x,y in((-.145,-.030),(.145,.045),(0,-.115),(-.070,-.110),(.075,-.112),(-.145,.110),(.0,.030),(-.145,-.100))],'-z','screw_black')
# ================================================================= hinges and lid. Lid is built closed (screen facing down), then turned about the hinge axis
for s,n in((-1,'l'),(1,'r')):
    g(f'hinge_base_{n}',[fb(s*.119-.0150,s*.119+.0150,.1125,.1290,.0190,.0236),f'cyl(.0052,.0110,segs=22,axis="x",at=({s*.119-.0095},{f(HY)},{f(HZ)}))',f'cyl(.0052,.0110,segs=22,axis="x",at=({s*.119+.0095},{f(HY)},{f(HZ)}))']+[fb(s*.119+q-.0055,s*.119+q+.0055,HY-.0030,HY+.0030,.0215,HZ) for q in(-.0095,.0095)],'hinge_steel',1)
def LX(e): return f'{e} | move(0,{f(-HY)},{f(-HZ)}) | rot({-OPEN},0,0) | move(0,{f(HY)},{f(HZ)})'
def L(n,e,m,metal=0): g('lid_'+n,LX(e) if isinstance(e,str) else un([LX(q) for q in e]),m,metal)
L0,L1=.0302,.0440      # closed lid from L0 (screen side) to L1
L('barrels',[f'cyl(.0050,.0076,segs=22,axis="x",at=({s*.119},{f(HY)},{f(HZ)}))' for s in(-1,1)]+[fb(s*.119-.0036,s*.119+.0036,HY-.0100,HY,HZ+.0005,HZ+.0050) for s in(-1,1)],'hinge_steel',1)
L('shell',cut(slab(-HW,HW,F,B-.0165,L0+.0052,L1,.0095,.0042,.0004,s=6,n=5),*[fb(s*.119-.0160,s*.119+.0160,B-.0220,B,.02,L0+.0100) for s in(-1,1)]),'lid_black'); L('chin',slab(-.098,.098,B-.0200,B-.0060,L0+.0040,L1-.0030,.0040,.0030,.0030,s=4,n=4),'lid_black')
SW,SH=.2720,.1720; SYc=(F+B-.0165)/2-.0010
bez='extrude2d(%s,%s,%s,holes=[%s])'%(rr(W-.0010,D-.0175,.0090,0,(F+B-.0165)/2,6),f(L0),f(L0+.0056),rr(SW,SH,.0010,0,SYc,2)); L('bezel',cut(bez+' | bevel(bottom_rim,.0012)',*[fb(s*.119-.0160,s*.119+.0160,B-.0220,B,.02,L0+.0100) for s in(-1,1)],fb(-.0045,.0045,F+.0020,F+.0050,.02,L0+.0030)),'bezel_black')
L('panel',fb(-SW/2-.001,SW/2+.001,SYc-SH/2-.001,SYc+SH/2+.001,L0+.0022,L0+.0040),'lcd')
L('hook',f'extrude2d({P([(0,0),(.0042,0),(.0042,-.0052),(.0016,-.0070),(.0016,-.0052),(0,-.0052)])},-.0035,.0035) | rot(90,0,90){mv(0,F+.0014,L0+.0026)}','steel',1)
for i,(x,y) in enumerate(((-.148,F+.010),(.148,F+.010),(-.148,-.010),(.148,-.010),(-.060,F+.0065),(.060,F+.0065),(-.075,B-.0235),(.075,B-.0235))): L(f'bump_{i}',pillow(.0080,.0050,.0012,.0024,.0006,at=(x,y,L0+.0002),o='-z',s=3,n=2),'rubber')
L('brand',plate(.0420,.0080,.0006,.0015,(-.1040,B-.0265,L0+.0002),'-z'),'badge',1); L('mic',[cyl(.0006,.0003,(.030+k*.003,F+.0070,L0+.0001),'-z',6) for k in range(3)],'black')
L('light',cyl(.0016,.0006,(-.0120,F+.0068,L0+.0001),'-z',12),'led_white')
L('logo',plate(.0560,.0130,.0006,.002,(-.1000,B-.0420,L1-.0002),'z'),'badge',1); L('lamps',[plate(.0060,.0022,.0005,.0008,(.100+k*.010,B-.0250,L1-.0002),'z') for k in range(3)],'led_green')
L('strip',plate(.0036,D-.060,.0007,.0012,(HW-.0200,(F+B-.0165)/2,L1-.0004),'z'),'accent_orange')
# ================================================================= clutter: usb stick, dongle cable, note
g('stick_body',cut(slab(.0,.0400,-.0085,.0085,-.0040,.0040,.0030,.0018,.0018,s=3,n=3))+mv(-.2090,.0770,.0155),'stick_shell'); g('stick_plug',fb(-.1700,-.1480,.0710,.0830,.0135,.0178),'nickel',1); g('stick_cap',f'torus(.0036,.0008,segs=20,rings=6){mv(-.2120,.0770,.0155)}','steel',1); g('stick_led',cyl(.0012,.0006,(-.1760,.0770,.0193),n=10),'led_blue')
cord(g,'lanyard',[(-.2150,.0770,.0150),(-.2240,.0740,.0090),(-.2420,.0560,.0018),(-.2500,.0250,.0018),(-.2380,.0020,.0018),(-.2250,.0220,.0020),(-.2280,.0520,.0022),(-.2200,.0700,.0080),(-.2140,.0762,.0145)],.0014,'accent_orange',s=6)
g('pwr_plug',rv([(0,0),(.0048,0),(.0052,.0030),(.0052,.0180),(.0040,.0230),(.0026,.0330),(0,.0330)],(-.0810,B-.0010,.0150),'+y',20),'cord_black'); cord(g,'pwr_cord',[(-.0810,B+.0300,.0150),(-.0830,B+.0460,.0110),(-.1000,B+.0700,.0024),(-.1500,B+.0760,.0022),(-.1950,B+.0450,.0022),(-.2080,B-.0050,.0022)],.0021,'cord_black',s=7); g('pwr_tie',[cyl(.0036,.010,(-.150,B+.0755,.0034),'+x',12)],'accent_orange')
cord(g,'pwr_cord_b',[(-.2080,B-.0050,.0022),(-.2150,B-.0350,.0022),(-.2500,B-.0450,.0022),(-.2700,B-.0100,.0022),(-.2620,B+.0350,.0070)],.0021,'cord_black',s=7)
g('brick_body',slab(-.029,.029,-.056,.056,0,.030,.006,.004,.004,s=4,n=4)+rt(0,0,8)+mv(-.2700,B+.0980,.0004),'brick'); g('brick_label',plate(.044,.080,.0004,.001,(0,0,.0300),'z')+rt(0,0,8)+mv(-.2700,B+.0980,.0004),'label_dark'); g('brick_led',cyl(.0012,.0008,(.020,-.049,.0298),n=10)+rt(0,0,8)+mv(-.2700,B+.0980,.0004),'led_green'); g('brick_relief',rv([(0,0),(.0050,0),(.0042,.006),(.0030,.016),(0,.016)],(0,-.0550,.0120),'-y',14)+rt(0,0,8)+mv(-.2700,B+.0980,.0004),'cord_black')
g.write()
