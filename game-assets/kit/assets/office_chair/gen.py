# worn executive swivel chair: tufted leather seat and back, steel loop arms, gas lift, die cast five star base, twin wheel casters
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'../home_common')); sys.path.insert(0,HERE)
from hg import *
from shape import *
g=G(); C=lambda a:math.cos(math.radians(a)); S=lambda a:math.sin(math.radians(a))
def loop(nt=46,nb=12): return [math.pi*k/nt for k in range(nt)]+[math.pi+math.pi*k/nb for k in range(nb)]
V=[0,.006,.018,.035]+[.06+.88*k/35 for k in range(36)]+[.965,.982,.994,1]
# ================================================================= base (static)
CR=.300; WR=.0290
def armsec(r,w,h,z): return r,[(-w/2,z-h*.5),(w/2,z-h*.5),(w/2*1.0,z),(w/2*.80,z+h*.38),(w/2*.42,z+h*.5),(-w/2*.42,z+h*.5),(-w/2*.80,z+h*.38),(-w/2,z)]
for k in range(5):
    a=-90+36+k*72; X=f' | rot(90,0,90) | rot(0,0,{a})'
    L=[armsec(*q) for q in((.030,.060,.048,.1020),(.060,.054,.044,.1020),(.120,.047,.036,.0985),(.190,.041,.030,.0930),(.250,.037,.026,.0880),(.285,.036,.024,.0860),(.312,.034,.022,.0855),(.324,.024,.014,.0845))]
    g(f'star_arm_{k}','loft(['+','.join(f'({f(r)},{P(p)})' for r,p in L)+f'])'+X,'alu_cast',1)
    g(f'star_rib_{k}',f'sweep({P([(-.0040,-.0022),(.0040,-.0022),(.0040,.0022),(-.0040,.0022)])},{P([(.062,0,.1246),(.120,0,.1172),(.190,0,.1088),(.250,0,.1018)])},up=(0,0,1)) | rot(0,0,{a})','alu_cast',1)
    g(f'star_step_{k}',pillow(.085,.024,.0030,.008,.0012,at=(0,0,0),s=4,n=2)+' | rot(0,6.6,0) | move(.232,0,.1022)'+f' | rot(0,0,{a})','rubber_step')
    cx,cy=CR*C(a),CR*S(a); g(f'star_cup_{k}',rv([(0,.0660),(.0135,.0660),(.0150,.0690),(.0150,.0760),(0,.0760)],(cx,cy,0),n=24),'alu_cast',1)
    # caster: trails towards +y, axle along x, so every wheel spins about the x axis
    p=f'cast{k}_'; ay=cy+.0200
    g(p+'stem',rv([(0,.0560),(.0056,.0560),(.0056,.0700),(0,.0700)],(cx,cy,0),n=16),'steel',1); g(p+'collar',rv([(0,.0540),(.0120,.0540),(.0125,.0560),(.0115,.0610),(0,.0615)],(cx,cy,0),n=22),'caster_black')
    hood=[(ay+(WR+.0045)*C(t),WR+(WR+.0045)*S(t)) for t in range(-8,189,14)]; inn=[(ay+(WR+.0015)*C(t),WR+(WR+.0015)*S(t)) for t in range(188,-9,-14)]
    g(p+'hood',[f'extrude2d({P(hood+inn)},{f(cx-.0215)},{f(cx+.0215)}) | rot(90,0,90)',fb(cx-.0030,cx+.0030,ay-.0220,ay+.0220,.0060,.0560),cyl(.0125,.0300,(cx,cy,.0270),n=22)],'caster_black')
    for s in(-1,1): g(f'wheel{k}_tyre_{"lr"[s>0]}',rv([(.0060,0),(.0225,0),(.0262,.0010),(.0286,.0032),(WR,.0062),(WR,.0110),(.0284,.0142),(.0262,.0160),(.0240,.0164),(.0232,.0146),(.0130,.0138),(.0112,.0152),(0,.0156),(0,.0020),(.0060,0)],(cx+s*.0042,ay,WR),'+x' if s>0 else '-x',30),'wheel_black'); g(f'wheel{k}_cap_{"lr"[s>0]}',rv([(0,0),(.0075,0),(.0068,.0014),(0,.0018)],(cx+s*(.0042+.0154),ay,WR),'+x' if s>0 else '-x',18),'steel',1)
g('hub_body',rv([(0,.0760),(.0360,.0760),(.0390,.0790),(.0390,.1180),(.0365,.1255),(.0310,.1290),(0,.1290)],n=44),'alu_cast',1); g('hub_clip',rv([(0,.0700),(.0130,.0700),(.0130,.0770),(0,.0770)],n=20),'steel',1); g('hub_ring',f'torus(.0385,.0016,segs=44,rings=6){mv(0,0,.1185)}','alu_cast',1)
g('lift_outer',rv([(0,.0780),(.0250,.0780),(.0250,.2380),(.0240,.2400),(0,.2400)],n=36),'steel_black',1)
g('lift_shroud_a',rv([(0,.1280),(.0330,.1280),(.0335,.1300),(.0335,.2050),(.0315,.2075),(0,.2075)],n=40),'plastic_black'); g('lift_shroud_b',rv([(0,.2050),(.0300,.2050),(.0300,.2660),(.0282,.2680),(0,.2680)],n=40),'plastic_black'); g('lift_shroud_c',rv([(0,.2660),(.0265,.2660),(.0265,.3180),(.0245,.3200),(0,.3200)],n=36),'plastic_black')
# ================================================================= swivel part
g('sw_rod',cyl(.0140,.0900,(0,0,.3150),n=30),'chrome',1); g('sw_cone',rv([(0,.3780),(.0190,.3780),(.0210,.4000),(.0320,.4020),(.0320,.4080),(0,.4080)],n=32),'steel_black',1)
g('sw_mech',cut(pillow(.170,.250,.0360,.014,.0050,.003,(0,.020,.4040),s=4,n=3),*[fb(s*.060-.010,s*.060+.010,-.075+k*.050,-.045+k*.050,.38,.4070) for s in(-1,1) for k in range(4)]),'steel_black',1); g('sw_plate',plate(.300,.320,.0040,.012,(0,.010,.4390),'z'),'steel_black',1)
g('sw_rails',[fb(s*.140-.016,s*.140+.016,-.160,.180,.4400,.4470) for s in(-1,1)],'steel_black',1); g.hexes('sw_bolt',[(sx*.140,y,.4400) for sx in(-1,1) for y in(-.140,.160)]+[(sx*.070,.020+sy*.110,.4040) for sx in(-1,1) for sy in(-1,1)],'-z',k=.85)
g('sw_knob',cut(rv([(0,0),(.0260,0),(.0275,.0020),(.0275,.0230),(.0255,.0260),(0,.0265)],(0,-.1050,.4180),'-y',32),un([cyl(.0022,.05,(.0287*C(k*20),-.100,.4180+.0287*S(k*20)),'-y',7) for k in range(18)])),'plastic_black'); g('sw_knobstem',cyl(.0080,.030,(0,-.0800,.4180),'-y',14),'steel',1)
for i,(s,y) in enumerate(((1,-.030),(-1,.050))):
    q=crp([(s*.070,y,.4200),(s*.150,y-.004,.4200),(s*.215,y-.010,.4160),(s*.250,y-.014,.4100)],.02); g(f'sw_lever_{i}',tube(q,.0042,bez=False,s=10),'chrome',1); g(f'sw_paddle_{i}',pillow(.0620,.0200,.0100,.0090,.0035,.0035,s=4,n=3)+f' | rot(0,{s*10},{-s*4}) | move({f(s*.272)},{f(y-.016)},.4020)','plastic_black')
def L2(sec,ax): 
    return sec
seatL=[]
for v in V:
    p=[seat(v,u) for u in loop()]; seatL.append((p[0][1],[(-x,z) for x,y,z in p]))        # loft axis is y
# profile (x,z) lofted along +y:  local (a,b,c) -> world (-a, c, b)
g('seat_cushion','loft(['+','.join(f'({f(y)},{P(l[::-1])})' for y,l in seatL)+']) | rot(90,0,0) | rot(0,0,180)','leather')
g('seat_pan',pillow(SW-.050,SD-.060,.0140,.050,.0010,.0080,(0,SY0+SD/2+.004,SZ-.0150),s=6,n=2),'pan_black')
def ringpath(fn,off,n=26):
    """edge seam: the widest line of the cushion, both sides and round the ends"""
    A=[fn(v,0.0) for v in [.035+.93*k/n for k in range(n+1)]]; B=[(-x,y,z) for x,y,z in A[::-1]]; return A,B
for nme,fn,up in(('seat',seat,2),('back',back,1)):
    vs=[.03+.94*k/22 for k in range(23)]; rs=[fn(v,.05) for v in vs]; ls=[(-x,y,z) for x,y,z in rs]
    d=.0030; rs=[(x+d,y,z) for x,y,z in rs]; ls=[(x-d,y,z) for x,y,z in ls]
    fr=fn(0,.05); fr2=fn(0,math.pi/2); bk=fn(1,.05)
    if nme=='seat': front=[(x,fr[1]-.0030+.0*x,fr[2]) for x in [rs[0][0]*.93*(1-k/6) for k in range(13)]]; rear=[(x,bk[1]+.0030,bk[2]) for x in [ls[-1][0]*.93*(1-k/6) for k in range(13)]]
    else: 
        yy=lambda x,w,b: b-.030*(abs(x)/w)**2.2+.030*(1)
        front=[(x,fr[1]+.030-.030*(abs(x)/abs(fr[0]))**2.2,fr[2]-.0030) for x in [rs[0][0]*.93*(1-k/6) for k in range(13)]]; rear=[(x,bk[1]+.030-.030*(abs(x)/abs(bk[0]))**2.2,bk[2]+.0030) for x in [ls[-1][0]*.93*(1-k/6) for k in range(13)]]
    full=rs[::-1]+front+ls+rear+[rs[-1]]; m=len(full)
    for i in range(4): g(f'{nme}_piping_{i}',tube(full[m*i//4:m*(i+1)//4+1],.0038,bez=False,s=8),'leather_pipe')
def button(n,p,o):
    g(n,rv([(0,-.004),(.0082,-.004),(.0088,0),(.0080,.0026),(.0045,.0044),(0,.0050)],n=16)+o+mv(*p),'leather_btn')
for i,(x,y) in enumerate(SB):
    v=(y-SY0)/SD; u=min([k*math.pi/400 for k in range(1,400)],key=lambda u:abs(seat(v,u)[0]-x)); p=seat(v,u); button(f'seat_btn_{i:02d}',(p[0],p[1],p[2]+.0005),'')
# ================================================================= back (reclines)
backL=[]
for v in V: p=[back(v,u) for u in loop()]; backL.append((p[0][2],[(x,y) for x,y,z in p]))
g('back_cushion','loft(['+','.join(f'({f(z)},{P(l[::-1])})' for z,l in backL)+'])','leather')
for i,(x,h_) in enumerate(BB):
    v=h_/BH; u=min([k*math.pi/400 for k in range(1,400)],key=lambda u:abs(back(v,u)[0]-x)); p=back(v,u); button(f'back_btn_{i:02d}',(p[0],p[1]-.0005,p[2]),' | rot(90,0,0)')
# rear shell, follows the back
def bsec(v,ins,th): 
    hw=BW/2*(.93)*(1-.10*v*v)-ins; n=14; q=[]
    for k in range(n+1): x=-hw+2*hw*k/n; q.append((x,spine(v)+.0045-.030*(abs(x)/(hw+ins))**2.2))
    return q+[(x,y+th*(1-.30*(abs(x)/hw)**4)) for x,y in q[::-1]]
g('back_shell','loft(['+','.join(f'({f(BZ+BH*v)},{P(bsec(v,i,t))})' for v,i,t in((.02,.040,.006),(.035,.020,.010),(.07,.008,.0125),(.2,.004,.0135),(.35,.004,.0135),(.5,.004,.0135),(.65,.004,.0135),(.8,.004,.0135),(.92,.008,.0125),(.965,.020,.010),(.98,.040,.006)))+'])','plastic_black')
def bol(v):   # head roll
    return v
hr=[]; HZ,HH,HT=BZ+BH-.006,.128,.080
for k in range(25):
    q=k/24; e=(1-abs(2*q-1)**4)**(1/2.4) if 0<q<1 else 0; w=.205*(.90+.10*e); t=HT*(.30+.70*e); yc=spine(1)+.012+.020*q; pr=[]
    for u in loop(30,10): c,s=math.cos(u),math.sin(u); x=w*math.copysign(abs(c)**.45,c); rib=1-.10*abs(math.sin(math.pi*x/.0683))**.3*0; ch=.0050*math.exp(-(((abs(x)+.0342)%.0683-.0342)/.0055)**2) if abs(x)<.17 else 0; y=yc-(t*(.70+.30*max(0,1-(x/w)**4))*abs(s)**.6-ch*e if s>=0 else -.004-.018*e*abs(s)**.6)-.022*(abs(x)/w)**2.2; pr.append((x,y))
    hr.append((HZ+HH*q,pr))
g('back_headroll','loft(['+','.join(f'({f(z)},{P(l[::-1])})' for z,l in hr)+'])','leather')
g('back_headstraps',[fb(s*.110-.014,s*.110+.014,spine(.93)+.012,spine(.93)+.0195,BZ+BH*.86,BZ+BH+.050) for s in(-1,1)],'strap'); g.screws('back_strapscr','pan',[(s*.110,spine(.93)+.0195,BZ+BH*.885) for s in(-1,1)],'+y','screw')
g('back_bar',f'sweep({P([(-.040,-.004),(.040,-.004),(.040,.004),(-.040,.004)])},{P(corner([(0,.080,.4180),(0,.262,.4180),(0,.272,.560),(0,spine(.42)+.022,BZ+BH*.42)],.050,6))},up=(1,0,0))' if 0 else f'sweep({P([(-.0045,-.040),(.0045,-.040),(.0045,.040),(-.0045,.040)])},{P(corner([(0,.080,.4180),(0,.268,.4180),(0,.262,.600),(0,spine(.42)+.020,BZ+BH*.42)],.050,6))},up=(1,0,0))','steel_black',1)
g('back_barplate',pillow(.150,.110,.0060,.014,.0020,at=(0,spine(.36)+.0150,BZ+BH*.36),o='+y',s=4,n=2),'steel_black',1); g.hexes('back_bolt',[(a*.058,spine(.36)+.0208,BZ+BH*.36+b*.038) for a in(-1,1) for b in(-1,1)],'+y',k=.85); g('back_tilt',f'cyl(.0130,.1000,segs=22,axis="x",at=(0,.0850,.4180))','steel',1)
# ================================================================= arms
for s,n in((-1,'l'),(1,'r')):
    q=[(s*.215,-.085,.4440),(s*.292,-.098,.4480),(s*.306,-.150,.6600),(s*.306,.130,.6750),(s*.292,.085,.4480),(s*.215,.075,.4440)]
    for k,(a,b) in enumerate(((0,3),(2,6))): pass
    pp=corner(q,.045,6); m=len(pp)//2; g(f'arm_loop_{n}_0',tube(pp[:m+1],.0115,bez=False,s=14),'chrome',1); g(f'arm_loop_{n}_1',tube(pp[m:],.0115,bez=False,s=14),'chrome',1)
    X=f' | rot(3,0,0){mv(s*.306,-.010,.6720)}'
    g(f'arm_base_{n}',pillow(.052,.262,.0100,.022,.002,.002,(0,0,0),s=5,n=2)+X,'plastic_black'); g(f'arm_pad_{n}',pillow(.062,.276,.0300,.028,.0125,.0040,(0,0,.0080),s=6,n=6)+X,'leather'); g(f'arm_seam_{n}',f'extrude2d({P(rrp(.0650,.279,.0295,8))},0,.0030,holes=[{P(rrp(.058,.272,.026,8))}]) | move(0,0,.0135)'+X,'leather_pipe')
    g.hexes(f'arm_bolt_{n}',[(s*.232,y,.4325) for y in(-.087,.077)],'-z',k=.8)
    g(f'arm_ferrule_{n}',[f'cyl(.0135,.010,segs=18,axis="x",at=({f(s*.2620)},{f(y)},{f(z)}))' for y,z in((-.0935,.4465),(.0800,.4465))],'steel',1)
g('law_tag',f'sheet([{",".join(P([(.060+u*.012,SY0+SD+.006+.010*math.sin(v*.5)+.002*math.sin(u),SZ-.004-v*.0115) for u in range(7)]) for v in range(7))}],t=.0004)','tag')
g.write()
