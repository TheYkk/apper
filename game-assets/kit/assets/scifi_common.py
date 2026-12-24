"""Shared layered-texturing helpers for the sci-fi set (console, cryo pod, laser rifle, turret, airlock). Built on texkit, changes nothing in it."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from texkit import *
from texkit import _fbm
MED='BarlowCondensed-Medium'; BOLD='BarlowCondensed-Bold'; MONO='ShareTechMono'; STEN='SairaStencilOne'; PEN='PermanentMarker'
FRONT,BACK,LEFT,RIGHT,TOP,BOT=(0,-1,0),(0,1,0),(-1,0,0),(1,0,0),(0,0,1),(0,0,-1); UP=(0,0,1)
BRAND='HALVORN'; CY='#46d9e8'; OR='#ff8a2b'; GR='#58f08c'; RE='#ff4133'; DIM='#1b5560'
PAL=dict(paint_light=('#c6c5bd',.42),paint_grey=('#737b7f',.44),paint_dark=('#2a2f33',.46),accent=('#cf4d0c',.40),panel_dark=('#1c1f22',.50))
def bases(t,pal={},K=1.):
    M=t.mat; P={**PAL,**pal}
    for n,(h,r) in P.items():
        if M(n).any(): t.paint(M(n),hexc(h),r,peel=5e-5,var=.05,part_var=.03)
    for n,c,r,h in(('steel',(.58,.58,.57),.32,(.45,.43,.40)),('steel_dark',(.20,.205,.215),.42,(.24,.20,.17)),('alu',(.66,.67,.68),.36,(.55,.55,.54)),('gunmetal',(.085,.09,.098),.36,(.13,.115,.10)),
        ('brass',(.66,.45,.18),.32,(.36,.22,.09)),('copper',(.78,.35,.20),.30,(.42,.17,.09)),('chrome',(.75,.76,.78),.14,(.6,.6,.6)),('titanium',(.42,.40,.38),.34,(.36,.30,.26))):
        t.base(M(n),c,r,1,var=.09,hue=h,part_var=.08,grain=2e-5)
    for n,h,r in(('black_plastic','#17191b',.48),('grey_plastic','#6d7273',.5),('white_plastic','#d3d3cb',.44),('key','#2b2f33',.55),('slider_cap','#c9c8bf',.42),('guard_red','#b3170f',.36),('rubber','#151616',.80),('cable_black','#161617',.56),('accent_cable','#c25a10',.5),
        ('leather','#23211f',.55),('cable_red','#a51d14',.45),('cable_blue','#1f4f8e',.45),('cable_yellow','#d3a012',.45),('cable_white','#cfccc0',.5),('hazard','#e0a80c',.42),('fabric','#4c5557',.92),('teal_plastic','#156b73',.42)):
        t.base(M(n),hexc(h),r,0,var=.07,grain=5e-5 if r>.45 else 1.5e-5,grain_f=800,part_var=.06)
def glow(t,m,color,em=1.,rough=.2,core=None):
    """lit lens / strip: coloured body plus emission, brighter where core mask is 1"""
    c=np.asarray(color,f32); t.lay(m,c*.55+.02,rough,0); k=np.asarray(m,f32)*em
    if core is not None: k=k*(.35+.65*core)
    t.Em+=(c*k[:,None])
def amask(t,img,p,n,u,w,h=None,m=1.,depth=.012,**k):
    "alpha of a projected drawing as a mask over the texels"
    H=t.H; t.H=np.zeros(t.n,f32); t.decal(img,p,n,u,w,h,m=m,depth=depth,emboss=1.,**k); r=t.H; t.H=H; return r
def engrave(t,img,p,n,u,w,h=None,m=1.,depth=.012,cut=5e-4,dark=.75,**k):
    "panel lines, slots and vents cut into the surface, with dirt in the groove"
    a=amask(t,img,p,n,u,w,h,m,depth,**k); t.H-=a*cut; t.lay(a*dark,(.018,.017,.016),.8,0,name='panel_lines'); return a
def rim(a,x,y,w,h,r=3,lw=1.2,c=6):
    "chamfered panel outline"
    a.line([(x+c,y),(x+w-c,y),(x+w,y+c),(x+w,y+h-c),(x+w-c,y+h),(x+c,y+h),(x,y+h-c),(x,y+c),(x+c,y),(x+w-c,y)],'#fff',lw)
def hazard(w,h,step=14,c1='#e0a80c',c2='#16181a',ppm=8,al=255):
    a=Art(w,h,ppm,c1)
    for i in range(-int(h/step)-2,int(w/step)+2,2): a.poly([(i*step,h),(i*step+step,h),(i*step+step+h,0),(i*step+h,0)],c2)
    return a.im
def warnlabel(w,h,head,lines,kind='bolt',bar='#d8690a',ppm=14):
    a=Art(w,h,ppm,'#eeebdf'); a.rect(0,0,w,h,outline='#111',lw=w*.008); hh=h*.24; a.rect(0,0,w,hh,bar); a.text(w/2,hh*.52,head,hh*.62,'#111' if bar!='#b3170f' else '#fff'); a.warn(h*.40,h*.64,h*.27,kind=kind); n=len(lines); s=(h-hh)/(n+.8)
    for i,q in enumerate(lines): a.text(h*.76,hh+s*(i+.9),q,min(s*.66,h*.12),'#111',BOLD if i==0 else MED,'lm')
    return a.im
def plate(w,h,title,rows,ppm=20,bg='#b9bbb8'):
    a=Art(w,h,ppm,bg); a.rect(w*.012,w*.012,w*.976,h-w*.024,outline='#1a1a1a',lw=w*.006); a.rect(w*.012,w*.012,w*.976,h*.2,'#1a1a1a'); a.text(w/2,h*.115,title,h*.115,'#dcdcd6'); n=len(rows); s=h*.74/n
    for i,(k,v) in enumerate(rows): y=h*.24+s*(i+.5); a.text(w*.06,y,k,s*.55,'#1a1a1a',MED,'lm'); a.text(w*.40,y,v,s*.58,'#1a1a1a',MONO,'lm')
    return a.im
def barcode(a,x,y,w,h,seed=1,fg='#111'):
    r=np.random.default_rng(seed); q=x
    while q<x+w: b=r.choice([.25,.5,.9])*w/40; a.rect(q,y,b,h,fg); q+=b+r.choice([.3,.6])*w/40
# ---- screen art ---------------------------------------------------------
def scr(w,h,ppm=6,bg='#03090c'):
    a=Art(w,h,ppm,bg); a.w=w; a.h=h
    for i in range(0,int(w),10): a.line([(i,0),(i,h)],'#061318',.12)
    for i in range(0,int(h),10): a.line([(0,i),(w,i)],'#061318',.12)
    return a
def box(a,x,y,w,h,title='',c=CY,s=4.2):
    a.rect(x,y,w,h,outline=DIM,lw=.35); 
    for X,Y,dx,dy in((x,y,1,1),(x+w,y,-1,1),(x,y+h,1,-1),(x+w,y+h,-1,-1)): a.line([(X+dx*5,Y),(X,Y),(X,Y+dy*5)],c,.8)
    if title: a.rect(x,y,w,s*1.7,'#0a2a31'); a.text(x+2.5,y+s*.88,title,s,c,BOLD,'lm')
def wave(a,x,y,w,h,seed,c=CY,lw=.6,f=(2,5,11),fill=False):
    r=np.random.default_rng(seed); ph=r.random(len(f))*6.28; n=240; u=np.linspace(0,1,n); v=sum(np.sin(u*6.28*q+p)/(i+1.3) for i,(q,p) in enumerate(zip(f,ph)))+r.normal(size=n)*.10; v=(v-v.min())/(v.max()-v.min()); p=[(x+w*i,y+h-h*j) for i,j in zip(u,v)]
    if fill: a.poly([(x,y+h)]+p+[(x+w,y+h)],'#0b3036')
    a.line(p,c,lw)
def bars(a,x,y,w,h,n,seed,c=CY,hot=.82):
    r=np.random.default_rng(seed).random(n)*.8+.15; b=w/n
    for i,v in enumerate(r):
        k=int(v*14)
        for j in range(14): a.rect(x+i*b+b*.15,y+h-(j+1)*h/14+h/60,b*.7,h/14*.72,(c if j/14<hot*.75 else OR if j/14<hot else RE) if j<k else '#0a2026')
def table(a,x,y,w,rows,s=4,c=CY,gap=1.55):
    for i,rw in enumerate(rows):
        yy=y+i*s*gap; col=rw[2] if len(rw)>2 else c; a.text(x,yy,rw[0],s,'#7fb6bd',MED,'lm'); a.text(x+w,yy,rw[1],s,col,MONO,'rm'); a.line([(x,yy+s*.72),(x+w,yy+s*.72)],'#0c2a30',.2)
def radar(a,x,y,r,seed=2,c=CY):
    q=np.random.default_rng(seed); a.circ(x,y,r,'#04161b',c,.6)
    for k in(.25,.5,.75): a.circ(x,y,r*k,None,DIM,.35)
    for k in range(12): an=k*math.pi/6; a.line([(x+r*.1*math.cos(an),y+r*.1*math.sin(an)),(x+r*math.cos(an),y+r*math.sin(an))],DIM,.2)
    for k in range(72): an=k*math.pi/36; g=.93 if k%6 else .87; a.line([(x+r*g*math.cos(an),y+r*g*math.sin(an)),(x+r*math.cos(an),y+r*math.sin(an))],c,.35)
    k=a.k; L=Image.new('RGBA',a.im.size,(0,0,0,0)); D=ImageDraw.Draw(L)
    for i in range(30): D.pieslice([(x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k],-60-i*2,-58-i*2,fill=(70,217,232,int(90*(1-i/30))))
    a.im.alpha_composite(L); a.line([(x,y),(x+r*math.cos(math.radians(-58)),y+r*math.sin(math.radians(-58)))],c,.7)
    for i in range(9): an=q.random()*6.28; g=(.2+.7*q.random())*r; X,Y=x+g*math.cos(an),y+g*math.sin(an); cc=[RE,OR,GR,GR][i%4]; a.poly([(X,Y-r*.035),(X+r*.03,Y+r*.025),(X-r*.03,Y+r*.025)],cc); a.text(X+r*.05,Y,f'T{i+11}',r*.055,cc,MONO,'lm')
def ship(a,x,y,L,c=CY,lw=.55):
    "top view schematic of a freighter, nose to the right"
    P=[(0,.10),(.06,.16),(.16,.17),(.20,.30),(.42,.34),(.46,.20),(.62,.17),(.70,.11),(.86,.09),(.97,.03),(1,0)]
    up=[(x+p*L,y-q*L) for p,q in P]; dn=[(x+p*L,y+q*L) for p,q in P]; a.poly(up+dn[::-1],'#071f25'); a.line(up,c,lw); a.line(dn,c,lw); a.line([up[0],dn[0]],c,lw)
    for s in(-1,1):
        for k in(.05,.115): a.rect(x-.05*L,y+s*k*L-.022*L,.05*L,.044*L,'#0a2a31',c,lw*.7)
        a.poly([(x+.22*L,y+s*.33*L),(x+.40*L,y+s*.365*L),(x+.38*L,y+s*.42*L),(x+.25*L,y+s*.40*L)],'#0a2a31'); a.rect(x+.24*L,y+s*.24*L-.03*L,.15*L,.06*L,None,OR if s>0 else c,lw*.8)
    for i in range(5): a.rect(x+(.10+i*.105)*L,y-.075*L,.092*L,.15*L,'#0b3b33' if i!=3 else '#4a1a10',GR if i!=3 else RE,lw*.7)
    a.rect(x+.64*L,y-.05*L,.17*L,.10*L,'#0a2a31',c,lw*.7); a.circ(x+.88*L,y,.03*L,None,c,lw*.7); a.line([(x-.08*L,y),(x+1.05*L,y)],DIM,.25)
def log(a,x,y,lines,s=3.6,gap=1.5):
    for i,(q,c) in enumerate(lines): a.text(x,y+i*s*gap,q,s,c,MONO,'lm')
def screen(t,m,rough=.10,k=1.,seed=5):
    "turn whatever was drawn on mask m into a lit display behind glass, with finger marks"
    c=t.C.copy(); t.Em[m]=c[m]*k; t.C[m]=c[m]*.10+.006; t.R[m]=rough; t.M[m]=0
    w=t.warp(14,.03,2,seed); f=ss(.56,.74,w.noise(34,4,seed+1)); sm=ss(.5,.8,t.noise(9,3,seed+2)); t.R+=m*(f*.045+sm*.03)
# ---- wear and dirt ------------------------------------------------------
PAINTS=('paint_.*','accent','panel_dark','hazard')
PLAST=('.*plastic','key','slider_cap','guard_red','rubber','cable.*','accent_cable','leather','btn.*')
METAL=('steel','steel_dark','alu','gunmetal','brass','copper','titanium')
def wear(t,amount=.50,rust=.35,primer=(.33,.30,.26),bias=0.,sc=.45,flat=.12,streak=.35,paints=PAINTS):
    M=t.mat; p=M(*paints); t.chips(p,amount,primer=primer,metal_c=(.50,.50,.50),rust=rust,flat=flat,bias=bias)
    t.lay(p*t.edge*ss(.35,.8,t.noise(45,4,19))*.35,t.C*1.35+.05,.36,name='edge_polish')
    s=t.scratches(300,1,5,.84); t.lay(s*p*sc,t.C*1.30+.05,.58,add_h=-2.5e-5,name='scratches')
    s=t.scratches(520,8,4,.86,mask_f=4); t.lay(s*p*sc*.7,t.C*.55,.62,add_h=-2e-5,name='scratches')
    q=M(*PLAST); t.lay(q*t.edge*(.18+.5*t.noise(60,4,20)),t.C*1.45+.04,.36,name='edge_polish'); t.lay(q*t.scratches(380,4,5,.81)*.42,t.C*1.35+.035,.6,add_h=-1.6e-5,name='scratches')
    e=M(*METAL); t.lay(e*t.edge*(.3+.6*t.noise(50,3,21)),t.C*1.55+.07,.24,1,name='edge_polish'); t.lay(e*t.scratches(340,5,5,.79)*.5,t.C*1.35+.04,.30,add_h=-1.6e-5,name='scratches')
    r=ss(.62,.76,t.noise(30,5,22)+t.crev*.16+(t.rnd-.5)*.18); t.rust(r*M('steel','steel_dark')*rust*1.3,.08)
    if streak: t.runs(p,(.10,.085,.06),streak,60,.05,.65,seed=9,name='water_runs'); t.runs(p,(.13,.055,.022),streak*rust*1.6,85,.045,name='rust_runs')
def dirt(t,keep=0.,grime=.72,dust=.45,low=.10,sm=.10,color=(.030,.026,.020),dcol=(.30,.27,.22)):
    k=1-np.asarray(keep,f32); t.smudges(k,sm); t.grime(k,grime,color); t.dust(k,dust,dcol,low=low)
def handgrease(t,pts,m=1.,amt=.4):
    g=np.zeros(t.n,f32)
    for p,r in pts: g=np.maximum(g,t.near(p,r))
    n=t.noise(28,4,64); t.lay(g*ss(.38,.66,n)*amt*m,(.055,.042,.03),.36,name='hand_grease'); t.R-=g*.08*m
def finish(t,out,name): 
    t.R=np.clip(t.R,.06,1); t.M=np.clip(t.M,0,1); t.Em=np.clip(t.Em,0,1); t.save(out,name,masks='--masks' in sys.argv)
def save_opacity(t,a,out,name):
    S=t.S; ij=ndi.distance_transform_edt(~t.mask[::1],return_distances=False,return_indices=True).astype(np.int32); lut=np.zeros(S*S,np.int32); lut[t.idx]=np.arange(t.n,dtype=np.int32)
    Image.fromarray((np.clip(np.asarray(a,f32),0,1)*255+.5).astype(np.uint8)[lut[(ij[0]*S+ij[1]).ravel()]].reshape(S,S)).save(f'{out}/T_{name}_Opacity.png',compress_level=3)
