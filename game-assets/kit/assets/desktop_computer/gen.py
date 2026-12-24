# early 1990s desktop computer: CRT monitor on a swivel foot, flat case with open CD tray, 101 key keyboard, ball mouse, desk clutter
import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common'))
from hg import *
g=G()
def slab(x0,x1,y0,y1,z0,z1,r,R,Rb=.002,s=4,n=4,pre=''): return pillow(x1-x0,y1-y0,z1-z0,r,R,Rb,((x0+x1)/2,(y0+y1)/2,z0),s=s,n=n,pre=pre)
# ================================================================= case
F=-.140; CB=.262; W=.424; ZB=.012; ZT=.130; HW=W/2; ZM=(ZB+ZT)/2
for i,(x,y) in enumerate(((-.170,-.095),(.170,-.095),(-.170,.225),(.170,.225))): g(f'case_foot_{i}',rv([(0,0),(.013,0),(.0150,.003),(.0125,.0125),(0,.0125)],(x,y,0),n=20),'rubber')
g('case_chassis',cut(fb(-HW+.006,HW-.006,F+.016,CB-.004,ZB+.0005,ZB+.012),*[fb(x,x+.050,.02+k*.012,.026+k*.012,ZB-.01,ZB+.004) for x in(-.13,.08) for k in range(9)]),'galv')
g('case_lid',cut(slab(-HW+.003,HW-.003,F+.0185,CB,ZB+.004,ZT-.0015,.004,.0022,.0004,s=2,n=2),fb(-HW+.0045,HW-.0045,CB-.012,CB+.02,ZB-.01,ZT-.0032),*[f'extrude2d(slot2d(.034,.0036,segs=4),-.02,.02) | rot(90,0,90){mv(s*(HW-.003),-.045+k*.0125,ZB+.050)}'.replace('slot2d(.034,.0036,segs=4)','slot2d(.0036,.034,segs=4)' if 0 else 'rect2d(.0042,.036,r=.0018,segs=2)') for s in(-1,1) for k in range(13)]),'putty_metal')
g('case_vent_dark',[fb(s*(HW-.0085)-.001,s*(HW-.0085)+.001,-.060,.120,ZB+.028,ZB+.072) for s in(-1,1)],'black')
bays=[(.052,.200,.0735,.1160),(.094,.200,.0270,.0560)]
g('front_bezel',cut(pillow(W,ZT-ZB,.0200,.007,.0050,.001,(0,F+.0200,ZM),'-y',s=4,n=4),*[fb(a,b,F-.02,F+.05,c,d) for a,b,c,d in bays],*[fb(-.190+k*.0075,-.1865+k*.0075,F-.02,F+.004,.026,.058) for k in range(14)],pillow(.060,.0135,.02,.003,.001,at=(.020,F+.0030,.0405),o='-y',s=3,n=2)),'putty')
g('front_groove',cut(fb(-HW-.0004,HW+.0004,F+.0184,F+.0194,ZB,ZT+.0004)),'dark_plastic')
g('front_vent_dark',fb(-.194,-.084,F+.0038,F+.0046,.022,.062),'black')
g('front_badge',plate(.076,.017,.0014,.0025,(-.152,F+.0006,.1000)),'badge',1); g('front_stripe',fb(-.196,.044,F-.0005,F+.002,.0790,.0812),'accent_teal')
# power, reset, turbo, lock, speed display
g('btn_power_ring',frame(.0200,.0200,.0016,.0024,.004,(-.0550,F+.0006,.0420)),'dark_plastic'); g('btn_power',pillow(.0195,.0195,.0050,.0038,.0016,at=(-.0550,F+.0010,.0420),o='-y',s=4,n=3),'button_grey')
for i,(x,m) in enumerate(((-.0290,'button_grey'),(-.0290,'accent_teal'))):
    z=.0480-i*.0130; g(f'btn_small_{i}',pillow(.0150,.0080,.0040,.002,.0010,at=(x,F+.0008,z),o='-y',s=3,n=2),m)
g('speed_bezel',frame(.0300,.0150,.0030,.0030,.002,(.0160,F+.0008,.1000)),'dark_plastic'); g('speed_window',plate(.0305,.0155,.0012,0,(.0160,F+.0008,.1000)),'display')
g('lock_ring',rv([(.0040,0),(.0082,0),(.0082,.0016),(.0070,.0026),(.0040,.0026),(.0040,0)],(-.0560,F+.0005,.1000),'-y',26),'nickel',1); g('lock_core',cut(cyl(.0042,.0018,(-.0560,F+.0005,.1000),'-y',20),fb(-.0567,-.0553,F-.01,F-.0004,.0972,.1028)),'nickel',1)
for i,m in enumerate(('led_green','led_amber')): g(f'led_{i}',f'extrude2d(rect2d(.0065,.0026,r=.0006,segs=2),0,.0014){ROT["-y"]}{mv(-.0330,F+.0004,.1035-i*.0070)}',m)
# CD drive, tray out
bx0,bx1,bz0,bz1=bays[0]; bc=(bx0+bx1)/2
g('cd_cavity',cut(fb(bx0+.0002,bx1-.0002,F+.0040,F+.150,bz0+.0002,bz1-.0002),fb(bx0+.006,bx1-.006,F-.01,F+.145,bz0+.0150,bz1-.0090)),'black_plastic')
g('cd_face',cut(pillow(bx1-bx0-.001,bz1-bz0-.001,.0060,.0016,.0008,at=(bc,F+.0045,(bz0+bz1)/2),o='-y',s=2,n=2),fb(bc-.0665,bc+.0665,F-.02,F+.02,bz0+.0155,bz1-.0095)),'putty_drive')
g('cd_led',f'extrude2d(rect2d(.005,.0022),0,.0012){ROT["-y"]}{mv(bx0+.052,F-.0008,bz0+.0072)}','led_amber'); g('cd_eject',pillow(.0130,.0056,.0028,.0012,.0007,at=(bx1-.0140,F-.0008,bz0+.0075),o='-y',s=2,n=2),'putty_drive'); g('cd_wheel',f'cyl(.0052,.0026,segs=26,z0=-.0013){mv(bx0+.030,F-.0010,bz0+.0072)}','dark_plastic'); g('cd_jack',rv([(.0018,0),(.0040,0),(.0038,.0010),(.0018,.0010),(.0018,0)],(bx0+.0125,F-.0008,bz0+.0072),'-y',18),'black_plastic')
TY=.118; tz=bz0+.0165; ty=F-TY
g('cdtray_plate',cut(fb(bc-.0650,bc+.0650,ty+.004,ty+.180,tz,tz+.0070),cyl(.0605,.01,(bc,ty+.074,tz+.0040),n=56),cyl(.0405,.01,(bc,ty+.074,tz+.0025),n=40),fb(bc-.014,bc+.014,ty+.074,ty+.19,tz-.01,tz+.02)),'dark_plastic')
g('cdtray_front',cut(pillow(.1325,.0165,.0060,.0014,.0009,at=(bc,ty+.0045,tz+.0032),o='-y',s=2,n=2),fb(bc-.05,bc+.05,ty-.01,ty-.0008,tz-.0052,tz-.0040)),'putty_drive'); g('cdtray_rails',[fb(bc+s*.0640-.0012,bc+s*.0640+.0012,ty+.02,ty+.178,tz-.0016,tz) for s in(-1,1)],'black_plastic')
g('disc_cd',cut(cyl(.0600,.0013,(bc+.0003,ty+.0738,tz+.0042),n=72),cyl(.0075,.01,(bc+.0003,ty+.0738,tz),n=24)),'disc',1); g('disc_stack',f'torus(.0170,.0004,segs=40,rings=5){mv(bc+.0003,ty+.0738,tz+.0055)}','disc_clear')
# floppy drive with a disk half in
fx0,fx1,fz0,fz1=bays[1]; fc=(fx0+fx1)/2
g('fd_cavity',cut(fb(fx0+.0002,fx1-.0002,F+.0040,F+.100,fz0+.0002,fz1-.0002),fb(fc-.047,fc+.047,F-.01,F+.095,fz0+.0145,fz0+.0205)),'black_plastic')
g('fd_face',cut(pillow(fx1-fx0-.001,fz1-fz0-.001,.0060,.0016,.0008,at=(fc,F+.0045,(fz0+fz1)/2),o='-y',s=2,n=2),fb(fc-.0468,fc+.0468,F-.02,F+.02,fz0+.0145,fz0+.0205),fb(fc-.014,fc+.014,F-.02,F+.0008,fz0+.0105,fz0+.0250)),'putty_drive')
g('fd_eject',pillow(.0125,.0062,.0042,.0012,.0008,at=(fx1-.0140,F-.0008,fz0+.0070),o='-y',s=2,n=2),'putty_drive'); g('fd_led',f'extrude2d(rect2d(.005,.0022),0,.0012){ROT["-y"]}{mv(fx0+.012,F-.0008,fz0+.0070)}','led_green')
def floppy(n,X,m):
    """3.5 inch disk, local frame: 90 x 94 mm, shutter edge towards +y"""
    b=cut(f'extrude2d({P([(-.045,-.047),(.045,-.047),(.045,.0435),(.0415,.047),(-.045,.047)])},0,.0033)',fb(-.0400,-.0360,-.0430,-.0390,-.01,.02),fb(-.036,.036,-.0445,.0090,.0030,.01),fb(-.024,.026,.0170,.06,.0029,.01))
    g(n+'_body',b+X,m); g(n+'_label',fb(-.0355,.0355,-.0440,.0085,.0028,.00315)+X,'label'); g(n+'_shutter',cut(fb(-.0235,.0150,.0175,.0472,.0024,.0036),fb(-.0140,-.0040,.0220,.0440,-.01,.02))+X,'steel',1); g(n+'_core',cyl(.0110,.0004,(0,-.004,-.0002),n=20)+X,'steel',1)
floppy('floppy_in',mv(fc,F-.005,fz0+.0158),'floppy_black')
# ---------- back of the case
g('back_panel',cut(fb(-HW+.0048,HW-.0048,CB-.0075,CB-.0060,ZB+.005,ZT-.0034)),'galv')
g('back_psu',cut(fb(.052,.202,CB-.0065,CB-.0040,ZB+.020,ZT-.008),cyl(.0370,.02,(.150,CB+.01,ZB+.063),'-y',40)),'galv')
g('back_fan_dark',cyl(.0380,.001,(.150,CB-.0062,ZB+.063),'+y',32),'black'); g('back_fan_hub',cyl(.0140,.003,(.150,CB-.0058,ZB+.063),'+y',24),'black_plastic')
g('back_fan_blades',[f'box(.0200,.0010,.0150) | rot(38,0,0) | move(.0225,0,0) | rot(0,{k*360/7:.2f},0){mv(.150,CB-.0050,ZB+.063)}' for k in range(7)],'black_plastic')
g('back_fan_grill',[f'torus({r},.0008,segs=44,rings=5) | rot(90,0,0){mv(.150,CB-.0030,ZB+.063)}' for r in(.0100,.0170,.0240,.0310,.0380)]+[rod((.150+.040*math.cos(a),CB-.0036,ZB+.063+.040*math.sin(a)),(.150-.040*math.cos(a),CB-.0036,ZB+.063-.040*math.sin(a)),.0010,6) for a in(.785,2.356)],'zinc',1)
for i,(x,mm) in enumerate(((.082,1),(.082,0))):
    z=ZB+.078-i*.036; g(f'back_iec_{i}',cut(pillow(.0300,.0240,.0040,.004,.001,at=(x,CB-.0042,z),o='+y',s=3,n=2),f'extrude2d({P([(-.0115,-.0080),(.0115,-.0080),(.0115,.0040),(.0075,.0080),(-.0075,.0080),(-.0115,.0040)])},-.0030,.02){ROT["+y"]}{mv(x,CB-.0030,z)}'),'black_plastic')
    if i==0: g(f'back_iec_pins',[fb(x+dx-.0010,x+dx+.0010,CB-.0058,CB-.0014,z+dz-.0022,z+dz+.0022) for dx,dz in((-.0065,-.0025),(0,.0022),(.0065,-.0025))],'nickel',1)
g('back_volt',cut(plate(.0170,.0100,.0022,.001,(.108,CB-.0040,ZB+.024),'+y')),'mark_red')
for k in range(6):
    x=-.186+k*.0215; g(f'back_slot_{k}',cut(plate(.0180,.0920,.0014,.001,(x,CB-.0062,ZB+.060),'+y'),*( [fb(x-.0040,x+.0040,CB-.02,CB+.01,ZB+.032,ZB+.064)] if k in(1,3) else [])),'zinc' if k not in(4,) else 'galv_rust',1); 
    g.screws(f'back_slotscr_{k}','small',[(x,CB-.0048,ZB+.1010)],'+y','screw')
def dsub(n,x,z,w,mat='nickel',m2='black_plastic'):
    g(n+'_shell',f'extrude2d({P([(-w/2,.0045),(w/2,.0045),(w/2-.0022,-.0045),(-w/2+.0022,-.0045)])},0,.0065) | rot(90,0,0) | rot(0,0,180) | rot(0,90,0){mv(x,CB-.0062,z)}',mat,1); g(n+'_face',f'extrude2d({P([(-w/2+.0010,.0035),(w/2-.0010,.0035),(w/2-.0030,-.0035),(-w/2+.0030,-.0035)])},.0060,.0068) | rot(90,0,0) | rot(0,0,180) | rot(0,90,0){mv(x,CB-.0062,z)}',m2)
    g(n+'_nuts',[f'cyl(.0026,.0045,segs=6,z0=0){ROT["+y"]}{mv(x,CB-.0062,z+s*(w/2+.0055))}' for s in(-1,1)],'nickel',1)
dsub('port_vga',-.186+.0215,ZB+.048,.0170,m2='port_blue'); dsub('port_par',-.186+3*.0215,ZB+.048,.0300 if 0 else .0240,m2='port_pink')
for i,m in enumerate(('port_violet','port_green')): g(f'port_ps2_{i}',cut(rv([(0,0),(.0072,0),(.0072,.0035),(0,.0035)],(-.030,CB-.0062,ZB+.075-i*.022),'+y',22),cyl(.0048,.01,(-.030,CB-.0045,ZB+.075-i*.022),'+y',16)),m)
g('port_rj',cut(plate(.0150,.0130,.0030,.001,(.012,CB-.0062,ZB+.064),'+y'),fb(.0068,.0172,CB-.0055,CB+.02,ZB+.0600,ZB+.0680)),'nickel',1)
g.hexes('back_scr',[(x,CB-.0040,z) for x in(.060,.194) for z in(ZB+.028,ZT-.016)]+[(-.200+q*.400,CB-.0060,ZB+.0100) for q in(0,.5,1)],'+y',k=.62)
g('back_plate',plate(.078,.040,.0006,0,(.012,CB-.0060,ZB+.092),'+y') if 0 else plate(.070,.036,.0006,0,(.012,CB-.0060,ZB+.0945),'+y'),'label')
# ================================================================= monitor
MF=-.128; MW=.366; MH=.330; MZ0=.176; MC=MZ0+MH/2; SC=MC+.016; TV=mv(0,0,0)
g('mfoot_base',rv([(0,0),(.098,0),(.102,.0030),(.099,.0085),(.086,.0125),(.060,.0140),(0,.0140)],(0,.045,ZT-.0012),n=56),'putty'); g('mfoot_ring',f'torus(.0905,.0014,segs=56,rings=5){mv(0,.045,ZT+.0105)}','dark_plastic')
g('mfoot_cup',rv([(0,.012),(.054,.012),(.057,.017),(.050,.022),(0,.024)],(0,.045,ZT),n=44),'dark_plastic')
g('mon_ball',rv([(0,.018),(.044,.018),(.062,.029),(.072,.040),(.075,.049),(0,.049)],(0,.045,ZT),n=48),'putty')
bz=pillow(MW,MH,.0340,.014,.0090,.002,(0,MF+.0340,MC),'-y',s=6,n=6)
g('mon_bezel',cut(bz,ex(rr(.300,.236,.018,0,SC,6),-.10,.20,(0,0,0),'-y'),pillow(.310,.0024,.02,.001,.0004,at=(0,MF+.0012,MZ0+.0445),o='-y',s=2,n=1)),'putty')
def ring(w0,h0,r0,y0,w1,h1,r1,y1,s=8):
    a=rrp(w0,h0,r0,s); b=rrp(w1,h1,r1,s); a.append(a[0]); b.append(b[0]); return f'sheet([{P([(p[0],y0,SC+p[1]) for p in a])},{P([(p[0],y1,SC+p[1]) for p in b])}],t=.002)'
g('mon_funnel',ring(.3035,.2395,.0195,MF+.0008,.276,.208,.022,MF+.0220),'mask_grey')
def tubeface(w,h,r,y,b,n=8,s=8):
    L=[]
    for k in range(n+1): q=k/n; sc=1-q*.98; L.append((b*(1-sc*sc),[(p[0]*sc,p[1]*sc) for p in rrp(w,h,r,s)]))
    return 'loft(['+','.join(f'({f(z)},{P(p)})' for z,p in L)+f']) | rot(90,0,0){mv(0,y,SC)}'
g('mon_crt',tubeface(.2800,.2120,.024,MF+.0240,.0150),'crt')
sh=[(0,.350,.314,.012),(.090,.350,.314,.012),(.100,.342,.306,.014),(.105,.336,.300,.016),(.245,.262,.226,.022),(.262,.246,.210,.022),(.268,.232,.196,.020)]
def shell(o): return 'loft(['+','.join(f'({f(z)},{P(rrp(w-o,h-o,r,5))})' for z,w,h,r in sh)+f']){ROT["+y"]}{mv(0,MF+.0330,MC+.002)}'
ven=[f'box(.0032,.075,.03) | rot(-9.5,0,0){mv(-.090+k*.0075,MF+.0330+.170,MC+.002+.140)}' for k in range(25)]+[f'box(.03,.075,.0034) | rot(0,0,{-s*9.5}){mv(s*.158,MF+.0330+.170,MC-.040+k*.0085)}' for s in(-1,1) for k in range(11)]
g('mon_shell',cut(shell(0),*ven),'putty'); g('mon_inner',shell(.006).replace('.268','.267'),'black')
g('mon_seam',cut(plate(MW-.012,MH-.012,.0016,.012,(0,MF+.0345,MC))),'dark_plastic')
g('mon_back_recess',pillow(.150,.060,.0030,.004,.0012,at=(0,MF+.0330+.2675,MC-.040),o='+y',s=3,n=2),'dark_plastic'); g('mon_iec',cut(pillow(.0300,.0240,.0030,.004,.001,at=(-.045,MF+.0330+.2700,MC-.040),o='+y',s=3,n=2)),'black_plastic')
g('mon_label',plate(.100,.055,.0006,.001,(.0,MF+.0330+.2680,MC+.036),'+y'),'label')
YB=MF+.301
g('mon_plug',f'loft([(0,{P(rrp(.024,.018,.003,3))}),(.018,{P(rrp(.024,.018,.003,3))}),(.026,{P(rrp(.014,.012,.003,3))}),(.036,{P(rrp(.0095,.0095,.003,3))})]){ROT["+y"]}{mv(-.045,YB+.002,MC-.040)}','cord_black')
# controls under the screen
g('mon_badge',plate(.060,.0125,.0012,.002,(-.1230+.005,MF+.0006,MZ0+.0240)),'badge',1); g('mon_btn_ring',frame(.0230,.0125,.0012,.0016,.003,(.1440,MF+.0006,MZ0+.0240)),'dark_plastic'); g('mon_btn',pillow(.0225,.0120,.0040,.003,.0014,at=(.1440,MF+.0008,MZ0+.0240),o='-y',s=3,n=3),'button_grey'); g('mon_led',f'extrude2d(rect2d(.0070,.0026,r=.0006,segs=2),0,.0014){ROT["-y"]}{mv(.1210,MF+.0004,MZ0+.0240)}','led_green')
for i in range(4): g(f'mon_knob_{i}',cut(rv([(0,0),(.0062,0),(.0062,.0050),(.0054,.0064),(0,.0066)],(.018+i*.0215,MF+.0006,MZ0+.0240),'-y',20),un([cyl(.0007,.02,(.018+i*.0215+.0064*math.cos(k*math.pi/6),MF-.0012,MZ0+.0240+.0064*math.sin(k*math.pi/6)),'-y',5) for k in range(12)])),'dark_plastic')
# notes and a duck
g('note_a',f'sheet([{",".join(P([(-.1965+u*.0072+v*.0006,MF-.0010-.0075*(v/7)**2.2,MZ0+.1480-v*.0074) for u in range(9)]) for v in range(8))}],t=.0003) | move(.018,0,.170)','note_yellow')
g('note_b',f'sheet([{",".join(P([(.150+u*.0062,MF-.0010-.0060*(v/6)**2+.0008*math.sin(u),MZ0+.1650-v*.0085) for u in range(8)]) for v in range(7))}],t=.0003) | move(-.006,0,-.030)','note_pink')
DX,DY,DZ=.095,-.045,MZ0+MH-.0095+.0010
dk=lambda e: e+f' | rot(0,0,24){mv(DX,DY,DZ)}'
g('duck_body',dk('sphere(.0240,segs=28,rings=18) | scale(.92,1.18,.82) | move(0,0,.0190) | add(sphere(.0110,segs=16,rings=10) | scale(.8,1.2,.9) | move(0,.0240,.0280))'),'duck_yellow'); g('duck_head',dk('sphere(.0160,segs=26,rings=16) | move(0,-.0120,.0450)'),'duck_yellow'); g('duck_wings',[dk(f'sphere(.0130,segs=16,rings=10) | scale(.35,1.15,.75) | rot(-14,0,0) | move({s*.0205},.0040,.0225)') for s in(-1,1)],'duck_yellow')
g('duck_beak',dk('sphere(.0070,segs=16,rings=10) | scale(1.15,1.0,.42) | move(0,-.0285,.0435) | add(sphere(.0060,segs=14,rings=8) | scale(1.0,.9,.35) | move(0,-.0272,.0408))'),'duck_orange'); 
for i,s in enumerate((-1,1)): g(f'duck_eye_{i}',dk(f'sphere(.0021,segs=12,rings=8) | move({s*.0072},-.0258,.0490)'),'duck_eye')
# ================================================================= keyboard
KX,KY,TILT=-.040,-.315,5.5; U=.0185; KW,KD=.452,.166
KXF=rt(TILT,0,0)+mv(KX,KY,.0128); s0=len(g.L)
def K(n,e,m,metal=0): g(n,e+KXF if isinstance(e,str) else un([q+KXF for q in e]),m,metal)
ROWY=[.0525,.0265,.0080,-.0105,-.0290,-.0475]; X0=-.2085; keys=[]
def row(r,x,spec):
    for q in spec:
        if isinstance(q,(int,float)): x+=q; continue
        t,w=q if isinstance(q,tuple) else (q,1); keys.append((r,x*U+X0,w,t,1)); x+=w
row(0,0,['Esc',1,'F1','F2','F3','F4',.5,'F5','F6','F7','F8',.5,'F9','F10','F11','F12',.3,'PrtSc','ScrLk','Pause'])
row(1,0,['~ `','! 1','@ 2','# 3','$ 4','% 5','^ 6','& 7','* 8','( 9',') 0','_ -','+ =',('Backspace',2),.3,'Ins','Home','PgUp',.3,'Num','/','*','-'])
row(2,0,[('Tab',1.5)]+list('QWERTYUIOP')+['{ [','} ]',('| \\',1.5),.3,'Del','End','PgDn',.3,'7','8','9'])
row(3,0,[('Caps',1.75)]+list('ASDFGHJKL')+[': ;','" \'',('Enter',2.25),3.6,'4','5','6'])
row(4,0,[('Shift',2.25)]+list('ZXCVBNM')+['< ,','> .','? /',('Shift',2.75),1.3,'\u2191',1.3,'1','2','3'])
row(5,0,[('Ctrl',1.5),1,('Alt',1.5),('',7),('Alt',1.5),1,('Ctrl',1.5),.3,'\u2190','\u2193','\u2192',.3,('0',2),'.'])
keys+=[(2,21.6*U-0+X0-.0,1,'+',2),(4,21.6*U+X0,1,'Ent',2)]
wells=[(X0-.0012,15*U+X0+.0012,ROWY[5]-.0100,ROWY[1]+.0100),(15.3*U+X0-.0012,18.3*U+X0+.0012,ROWY[5]-.0100,ROWY[1]+.0100),(18.6*U+X0-.0012,22.6*U+X0+.0012,ROWY[5]-.0100,ROWY[1]+.0100),(X0-.0012,15*U+X0+.0012,ROWY[0]-.0100,ROWY[0]+.0100),(15.3*U+X0-.0012,18.3*U+X0+.0012,ROWY[0]-.0100,ROWY[0]+.0100)]
K('kb_body',cut(pillow(KW,KD,.0215,.010,.0050,.003,(0,0,0),s=5,n=5),*[fb(a,b,c,d,.0100,.05) for a,b,c,d in wells],pillow(.330,.0075,.02,.0035,.0015,at=(-.045,.0735,.0190),s=4,n=2)),'putty')
K('kb_wells',[fb(a-.001,b+.001,c-.001,d+.001,.0085,.0105) for a,b,c,d in wells],'kb_dark')
leg=[]
for i,(r,x,w,t,h) in enumerate(keys):
    kw=w*U-.0009; kh=(U if h==1 else 2*U)-.0009; cx=x+w*U/2; cy=ROWY[r]-(0 if h==1 else U/2); z=.0125; H=.0118+[.0014,.0010,.0004,0,.0004,.0008][r]
    S=[(0,0,0,.0014),(.0040,0.0002,0,.0015),(H*.86,.0050,.0006,.0022),(H*.965,.0056,.0007,.0024),(H,.0068,.0008,.0024)]
    K(f'key_{i:03d}','loft(['+','.join(f'({f(z+q)},{P([(cx+a,cy+b+up) for a,b in rrp(kw-ins,kh-ins*.86,rad,3)])})' for q,ins,up,rad in S)+'])','key_dark' if (len(t)>1 and ' ' not in t and not(t[0]=='F' and r==0 and 0)) or t in('\u2191','\u2193','\u2190','\u2192') or w>1 and t else 'key_light'); leg.append((cx,cy+.0008,w,t,h,r))
json.dump(dict(keys=leg,KX=KX,KY=KY,TILT=TILT,KW=KW,KD=KD),open(f'{HERE}/keys.json','w'))
K('kb_logo',plate(.046,.0100,.0008,.0015,(.185,.0715,.0212),'z'),'badge',1)
for i in range(3): K(f'kb_led_{i}',f'extrude2d(rect2d(.0050,.0024,r=.0005,segs=2),0,.0010){mv(.150+i*.0180,ROWY[0]+.002,.0212)}','led_green' if i<1 else 'led_off')
for i,x in enumerate((-.19,.19)): g(f'kb_foot_{i}',f'box(.024,.0065,.020,at=({x},0,0)) | rot(-12,0,0){mv(KX,KY+.0730,.0105)}','dark_plastic')
g('kb_pads',[fb(KX+x-.012,KX+x+.012,KY-.076,KY-.068,.0,.0075) for x in(-.19,.19)],'rubber')
K('pencil_wood',rod((-.170,.0735,.0245),(-.010,.0740,.0245),.0036,6),'pencil'); K('pencil_tip',f'cyl(.0036,.0160,segs=12,z0=0,r2=.0006) | rot(0,-90,0){mv(-.170,.0735,.0245)}' if 0 else f'revolve([(0,0),(.0035,0),(.0008,.0145),(0,.0170)],segs=12) | rot(0,-90,0){mv(-.1700,.0735,.0245)}','pencil_tip'); K('pencil_ferrule',rod((-.011,.0740,.0245),(.000,.0740,.0245),.0039,14),'brass',1); K('pencil_eraser',rod((-.001,.0740,.0245),(.008,.0740,.0245),.0036,14),'eraser')
# coiled cord: leaves the keyboard back, coils, goes round the case
cx0,cy0=KX-.120,KY+.083
g('kb_relief',rv([(0,0),(.0058,0),(.0050,.004),(.0040,.0140),(0,.0140)],(cx0,cy0-.003,.0210),'+y',14),'cord_grey')
h=[]; T_=17; a0=(cx0-.020,KY+.112); a1=(cx0-.142,KY+.150)
for i in range(T_*11+1):
    q=i/(T_*11); an=2*math.pi*q*T_; bx=a0[0]+(a1[0]-a0[0])*q; by=a0[1]+(a1[1]-a0[1])*q+.010*math.sin(q*3.1); dx,dy=.952,-.306; h.append((bx+dy*.0068*math.cos(an),by+dx*.0068*math.cos(an),.0094+.0068*math.sin(an)))
n_=3
for k in range(n_): a=len(h)//n_*k; b=len(h)//n_*(k+1)+1 if k<n_-1 else len(h); g(f'kb_coil_{k}',tube(h[a:b],.00235,bez=False,s=6),'cord_grey')
g('kb_cord_a',tube(crp([(cx0,cy0+.008,.0210),(cx0-.004,cy0+.018,.0140),(cx0-.012,cy0+.026,.0110),h[0]],.008),.0024,bez=False,s=7),'cord_grey')
cord(g,'kb_cord_b',[h[-1],(a1[0]-.016,a1[1]+.012,.0060),(-.330,-.090,.0026),(-.300,.060,.0026),(-.290,.230,.0026),(-.200,.330,.0040),(-.080,.330,.030),(-.030,CB+.030,ZB+.075),(-.030,CB+.014,ZB+.075)],.0024,'cord_grey',s=7)
g('kb_plug',rv([(0,0),(.0062,0),(.0062,.0120),(.0040,.0160),(.0028,.0230),(0,.0230)],(-.030,CB-.004,ZB+.075),'+y',18),'port_violet')
# ================================================================= mouse and pad
PX,PY=.318,-.300
g('pad_mat',f'extrude2d(rect2d(.215,.180,r=.012,segs=5),0,.0034) | rot(0,0,-4){mv(PX,PY,0)}','pad'); MXF=rt(0,0,9)+mv(PX+.006,PY-.010,.0036)
def mloop(w,l,sq=2.6,n=36): return [(w/2*math.copysign(abs(math.cos(a))**(2/sq),math.cos(a))*(1+.05*math.sin(a)*-1),l/2*math.copysign(abs(math.sin(a))**(2/sq),math.sin(a))) for a in [2*math.pi*k/n for k in range(n)]]
ms=[(0,.0560,.0980,0),(.0030,.0610,.1040,0),(.0100,.0625,.1050,0),(.0180,.0600,.0990,-.0012),(.0245,.0530,.0860,-.0040),(.0290,.0420,.0680,-.0070),(.0318,.0280,.0460,-.0095),(.0330,.0110,.0200,-.0110)]
mb='loft(['+','.join(f'({f(z)},{P([(a,b+o) for a,b in mloop(w,l)])})' for z,w,l,o in ms)+'])'
g('mouse_shell',cut(mb,fb(-.0005,.0005,.010,.06,.010,.05),fb(-.05,.05,.0096,.0106,.0105,.05),*[fb(s*.034-.006,s*.034+.006,-.05,.05,.0062,.0071) for s in(-1,1)])+MXF,'putty'); g('mouse_core','loft(['+','.join(f'({f(z*.97)},{P([(a,b+o) for a,b in mloop(w-.0022,l-.0022)])})' for z,w,l,o in ms)+'])'+MXF,'dark_plastic'); g('mouse_feet',[fb(-.012,.012,y-.003,y+.003,-.0004,.0006)+MXF for y in(-.036,.036)],'black_plastic')
g('mouse_logo',f'cyl(.0055,.0006,segs=24,z0=0) | rot(7,0,0){mv(0,-.030,.0300)}'+MXF,'accent_teal')
cord(g,'mouse_cord',[(PX-.002,PY+.040,.0100),(PX-.010,PY+.070,.0060),(PX+.012,PY+.110,.0024),(PX-.030,PY+.190,.0024),(PX-.052,.080,.0024),(PX-.070,.260,.0024),(.130,.345,.0050),(.010,.330,.022),(-.030,CB+.028,ZB+.053),(-.030,CB+.014,ZB+.053)],.0019,'cord_grey',s=6)
g('mouse_plug',rv([(0,0),(.0062,0),(.0062,.0120),(.0040,.0160),(.0024,.0230),(0,.0230)],(-.030,CB-.004,ZB+.053),'+y',18),'port_green')
# monitor cables
vx=-.186+.0215
g('vga_hood',f'loft([(0,{P(rrp(.030,.0145,.003,3))}),(.022,{P(rrp(.030,.0145,.003,3))}),(.032,{P(rrp(.016,.0125,.003,3))}),(.044,{P(rrp(.010,.010,.003,3))})]) | rot(90,0,0) | rot(0,0,180) | rot(0,90,0){mv(vx,CB-.0010,ZB+.048)}','cord_black'); g('vga_screws',[cyl(.0032,.012,(vx,CB+.018,ZB+.048+s*.0118),'+y',10) for s in(-1,1)],'nickel',1)
cord(g,'vga_cord',[(vx,CB+.040,ZB+.048),(vx+.002,CB+.066,ZB+.046),(vx+.030,CB+.074,ZB+.110),(-.040,CB+.030,.225),(.020,YB+.030,MC-.060),(.035,YB+.004,MC-.040)],.0042,'cord_black'); g('vga_relief',rv([(0,0),(.0080,0),(.0070,.006),(.0050,.016),(0,.016)],(.035,YB-.002,MC-.040),'+y',14),'cord_black')
cord(g,'pow_cord',[(-.045,YB+.034,MC-.040),(-.045,YB+.058,MC-.046),(-.010,YB+.066,.250),(.060,CB+.060,.160),(.082,CB+.050,ZB+.080),(.082,CB+.022,ZB+.078)],.0038,'cord_black'); g('pow_plug',f'loft([(0,{P(rrp(.024,.018,.003,3))}),(.018,{P(rrp(.024,.018,.003,3))}),(.026,{P(rrp(.0095,.0095,.003,3))})]){ROT["+y"]}{mv(.082,CB-.002,ZB+.078)}','cord_black')
# spare disks beside the keyboard
floppy('floppy_a',rt(0,0,14)+mv(-.330,-.330,.0000),'floppy_blue'); floppy('floppy_b',rt(0,0,-9)+mv(-.326,-.322,.0037),'floppy_grey')
g.write()
