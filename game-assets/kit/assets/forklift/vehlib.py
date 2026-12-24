"""Shared vehicle material library on top of texkit: base coats, relief, wear, dirt. Import from an asset's texture.py"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
import texkit
def bases(t):
    """all non-body materials used by the vehicles"""
    M=t.mat; P=t.paint; B=t.base
    P(M('black_paint'),(.020,.020,.021),.40,peel=4e-5); P(M('red_paint'),hexc('#a3120c'),.30)
    t.cast(M('cast_alu')); B(M('cast_iron'),(.075,.072,.070),.62,.75,var=.2,grain=2.6e-4,grain_f=520,hue=(.10,.05,.03))
    B(M('zinc'),(.60,.58,.53),.36,1,var=.12,hue=(.64,.55,.36),part_var=.12); B(M('aluminium'),(.72,.72,.72),.36,1,var=.05); B(M('alu_brushed'),(.66,.66,.67),.30,1,var=.06)
    B(M('chrome'),(.80,.80,.81),.09,1,var=.03,rvar=.03); B(M('mirror'),(.86,.88,.88),.04,1,var=.01,rvar=.01)
    B(M('steel_dark'),(.20,.20,.21),.44,1,var=.18,grain=5e-5,hue=(.18,.13,.10)); B(M('rail_steel'),(.30,.30,.31),.34,1,var=.14,grain=4e-5,hue=(.20,.16,.12))
    B(M('chain'),(.11,.10,.095),.42,1,var=.2,hue=(.14,.09,.06),part_var=.1); B(M('brass'),(.60,.41,.17),.36,1,var=.15,hue=(.30,.18,.07),part_var=.1)
    B(M('copper'),(.62,.28,.16),.34,1,var=.15,hue=(.28,.13,.07))
    B(M('black_plastic'),(.022,.022,.023),.54,0,grain=1.1e-4,grain_f=800,part_var=.15); B(M('grey_plastic'),(.20,.20,.195),.50,grain=8e-5,grain_f=800)
    B(M('red_plastic'),hexc('#a81410'),.38); B(M('yellow_plastic'),hexc('#d99a08'),.44,grain=3e-5); B(M('panel_dark'),(.028,.030,.034),.46,0,grain=4e-5)
    B(M('rubber'),(.021,.0205,.020),.80,0,var=.22,grain=1.2e-4,grain_f=600,hue=(.034,.031,.028)); B(M('gauge_face'),(.74,.73,.68),.16)
    B(M('webbing'),(.050,.050,.053),.88); w=M('webbing'); t.H+=w*np.sin(t.P[:,0]*2600)*np.sin((t.P[:,1]+t.P[:,2])*2600)*1.5e-4
    # clear and coloured lenses: dark reflector behind glossy skin, cell pattern
    for n,c,e in(('lens_clear',(.62,.64,.66),0),('lens_amber',(.62,.17,.010),.10),('lens_red',(.36,.010,.008),.10),('lens_blue',(.02,.07,.60),.5)):
        m=M(n)
        if not m.any(): continue
        t.lay(m,c,.07,.0); q=t.P; g=np.abs(np.sin(q[:,0]*330)*np.sin(q[:,2]*330)*np.cos(q[:,1]*330*.6)); t.lay(m*ss(.0,.5,g)*.45,np.asarray(c,f32)*1.35,.05); t.lay(m*(1-ss(.0,.12,g))*.5,np.asarray(c,f32)*.45,.10)
        if e: t.Em[m]=np.asarray(c,f32)*e*(.4+.6*g[m])[:,None]
    m=M('exhaust','heat_shield')
    if m.any(): B(m,(.40,.38,.36),.42,1,var=.15,grain=5e-5)
    vinyl(t,M('vinyl'),(.024,.024,.025)); vinyl(t,M('leather_brown'),(.085,.035,.016)); B(M('vinyl_trim'),(.30,.055,.02),.5)
def vinyl(t,m,c):
    if not m.any(): return
    t.base(m,c,.50,0,var=.10,rvar=.06); d,_=t.cells(620,7); d2,_=t.cells(300,8); t.H+=m*(-(1-ss(.0,.55,d))*0+ss(.30,.75,d)*-1.4e-4+ss(.4,.8,d2)*-.8e-4)
    f=ss(.60,.72,t.warp(18,.03,2,8).noise(34,3,9,sq=(1,1,.25))); t.H-=m*f*1.6e-4; t.lay(m*f*.35,np.asarray(c,f32)*1.7,.62)
def tread_plate(t,m,p=.030,h=1.1e-3):
    """five bar / diamond checker plate relief on up faces"""
    x=t.P[:,0]/p;y=t.P[:,1]/p; i=np.floor(x)+np.floor(y); u=x-np.floor(x)-.5;v=y-np.floor(y)-.5; s=np.where(i%2==0,1,-1); a=(u+s*v)*.707;b=(u-s*v)*.707
    d=np.sqrt((a/.40)**2+(b/.115)**2); k=(1-ss(.70,1.08,d))*(t.N[:,2]>.7)*m; t.H+=k*h; return k
def welds(t,m,f=420,h=3e-4):
    q=t.P; t.H+=m*np.sin((q[:,0]+q[:,1]*.9+q[:,2]*.8)*f)*h; t.lay(m*.4,t.C*.75,.5)
def tyre_text(t,m,c,r,items,side=1,size=.020,color=None,h=1.2e-3):
    """raised lettering around a sidewall. items=[(text,centre angle deg)] c=(x,y,z) wheel centre"""
    for s,a0 in items:
        W=len(s)*size*.62; k=max(int(np.ceil(W/(r*.5))),1); n=len(s)
        for i,ch in enumerate(s):
            if ch==' ': continue
            a=math.radians(a0)-side*(i-(n-1)/2)*size*.62/r; up=(0,math.cos(a),math.sin(a)); A=Art(20,24,8); A.text(10,12,ch,20)
            t.decal(A.im,(c[0],c[1]+r*up[1],c[2]+r*up[2]),(side,0,0),up,size*.86,size,m=m&(t.N[:,0]*side>.5),depth=.05,emboss=h,color=False) if color is None else t.decal(A.im,(c[0],c[1]+r*up[1],c[2]+r*up[2]),(side,0,0),up,size*.86,size,m=m&(t.N[:,0]*side>.5),depth=.05,rough=.6,wear=.25)
def tint_heat(t,m,p,s=1.):
    d=np.linalg.norm(t.P-np.array(p,f32),axis=1)/s+(t.noise(18,3,6)-.5)*.06
    for a,b,c in((.0,.07,(.30,.27,.26)),(.05,.11,(.16,.20,.34)),(.09,.15,(.30,.17,.30)),(.13,.24,(.50,.33,.14))): t.lay(ss(a-.02,a+.01,d)*(1-ss(b-.02,b+.02,d))*m*.7,c,.30)
def metal_wear(t,rust=.5,low=None):
    M=t.mat; low=0 if low is None else low
    pl=M('black_plastic','grey_plastic','red_plastic','yellow_plastic'); t.lay(pl*t.edge*(.25+.6*t.noise(60,4,20)),t.C*1.5+.040,.38,name='edge_polish'); t.lay(pl*t.scratches(380,4,5,.80)*.5,t.C*1.4+.05,.6,add_h=-2e-5,name='scratches')
    t.lay(pl*ss(.3,1,t.up)*ss(.35,.7,t.noise(6,4,19))*.30,(.085,.083,.080),.72,name='uv_fade')
    mt=M('cast_alu','zinc','steel_dark','aluminium','alu_brushed','brass','rail_steel','chain','copper'); t.lay(mt*t.edge*(.3+.6*t.noise(50,3,21)),t.C*1.45+.05,.27,1,name='edge_polish'); t.lay(mt*t.scratches(340,5,5,.79)*.55,t.C*1.35+.04,.30,add_h=-2e-5,name='scratches')
    r=ss(.60,.74,t.noise(30,5,22)+t.crev*.16+low*.12+(t.rnd-.5)*.18-.06+.12*rust); t.rust(r*M('zinc')*.8,.08); t.rust(ss(.50,.68,t.noise(26,5,23)+t.crev*.15-.09+.18*rust)*M('steel_dark','chain','rail_steel')*.7,.09)
    t.rust(ss(.44,.66,t.noise(22,5,25)+t.crev*.12+low*.1-.06+.12*rust)*M('cast_iron')*.8,.10)
    t.lay(M('cast_alu')*ss(.60,.72,t.noise(34,5,24)+t.crev*.12)*.55,(.60,.59,.56),.8,.25,add_h=3e-5,name='oxide')
    ch=M('chrome'); t.lay(ch*ss(.62,.72,t.noise(150,3,27))*ss(.45,.65,t.noise(18,3,28))*.8,(.13,.055,.025),.8,.2,add_h=2e-5,name='pitting'); t.lay(ch*t.scratches(420,6,4,.84)*.4,(.62,.62,.62),.25)
    x=M('exhaust'); 
    if x.any(): t.rust(ss(.34,.62,t.noise(14,5,25)+t.crev*.2+t.edge*.10)*x*(.45+.5*rust),.10)
def rubber_wear(t,tread,low=.0):
    r=t.mat('rubber'); t.lay(r*t.edge*(.2+.6*t.noise(50,4,30))*.6,(.060,.058,.055),.85,name='edge_polish')
    cr=t.warp(40,.01,2,31); f=1-ss(.0,.10,np.abs(cr.noise(34,3,32,sq=(1,1,1))-.5)); t.H-=r*f*ss(.5,.7,t.noise(12,3,33))*1.8e-4; t.lay(r*f*ss(.5,.7,t.noise(12,3,33))*.4,(.010,.010,.010),.9,name='rubber_cracks')
    t.lay(tread*ss(.35,.65,t.noise(20,5,34))*.55,(.095,.082,.064),.93,name='tread_dust'); t.lay(tread*ss(.55,.72,t.noise(60,3,35)+t.crev*.2)*.8,(.12,.095,.066),.95,add_h=4e-4,name='mud')
def mud(t,m,zt,amount=.8,color=(.105,.072,.042),thick=8e-4,seed=0,fine=140):
    """splashed mud: solid low, breaking into flecks higher up"""
    z=t.P[:,2]; n=t.noise(10,5,111+seed); q=t.noise(fine,3,112+seed); h=1-z/zt+(n-.5)*1.1; a=ss(.30,.62,h*.75+(q-.5)*.55+t.crev*.18)*m*amount
    d,_=t.cells(75,113+seed); s=(1-ss(.10,.26,d))*ss(.02,.6,h+.35)*ss(.42,.6,n)*m*amount
    k=np.clip(np.maximum(a,s),0,1); c=np.asarray(color,f32)*(.72+.62*t.noise(30,4,114+seed))[:,None]; t.lay(k*.94,c,.92,name='mud'); t.M*=1-.9*k; cr=t.cells(120,115+seed)[0]; t.H+=k*(thick*(.35+n)-ss(.45,.7,cr)*thick*.35)
def tex(t,A,p,n,up,w,m,**k): t.decal(A.im,p,n,up,w,m=m,**k)
def stencil(t,s,p,n,up,w,m,color='#e9e6da',f='SairaStencilOne',wear=.34,size=26,W=None):
    a=Art(W or len(s)*size*.66+8,size*1.25); a.text((W or len(s)*size*.66+8)/2,size*.62,s,size,color,f); t.decal(a.im,p,n,up,w,m=m,rough=.55,wear=wear)
def warning(title,lines,w=92,h=46,bg='#f0ede2',band='#d8690a',kind='bolt'):
    a=Art(w,h,bg=bg); a.rect(0,0,w,h,outline='#111',lw=.8); a.rect(0,0,w,h*.24,band); a.text(w/2,h*.125,title,h*.17,'#111'); a.warn(h*.27,h*.64,h*.24,kind=kind)
    for i,s in enumerate(lines): a.text(h*.56,h*(.33+.105*i),s,h*.092,'#111','BarlowCondensed-Medium','lm')
    return a
def dataplate(brand,rows,w=62,h=36,bg=None):
    a=Art(w,h,20); a.rect(1,1,w-2,h-2,outline='#1a1a1a',lw=.5,r=1.5); a.rect(1,1,w-2,7,'#1a1a1a',r=1.5); a.text(w/2,4.6,brand,4.4,'#d8d8d4'); n=len(rows); s=min((h-11)/n*.72,4)
    for i,(k,v) in enumerate(rows): y=10.5+(h-12)/n*(i+.4); a.text(4,y,k,s*.95,'#1a1a1a','BarlowCondensed-Medium','lm'); a.text(w*.42,y,v,s,'#1a1a1a','ShareTechMono','lm'); a.line([(3,y+(h-12)/n*.5),(w-3,y+(h-12)/n*.5)],'#555',.12)
    return a
def hazard(w,h,step,c1='#e8b008',c2='#111'):
    a=Art(w,h,6,bg=c1); [a.poly([(x,h),(x+step,h),(x+step+h,0),(x+h,0)],c2) for x in np.arange(-h-step*2,w+step,step*2)]; return a
def dial(vmax,step,label,red=None,sweep=270,bg='#e6e2d3',fg='#151515'):
    a=Art(54,54,20,bg); n=int(vmax/step); q=math.radians
    for i in range(n*5+1):
        an=q(90+sweep/2-i*sweep/(n*5)); r=24; k=18.5 if i%5==0 else 21.5; hot=red is not None and i/5*step>=red; a.line([(27+k*math.cos(an),27-k*math.sin(an)),(27+r*math.cos(an),27-r*math.sin(an))],'#c01810' if hot else fg,.8 if i%5==0 else .35)
        if i%5==0: a.text(27+14*math.cos(an),27-14*math.sin(an),f'{i//5*step:g}',4.6,fg)
    a.text(27,43,label,3.7,fg); return a
def finish(t,out,name): t.save(out,name,masks='--masks' in sys.argv)
