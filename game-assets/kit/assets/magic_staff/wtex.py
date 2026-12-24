"""wtex.py: weapon finishes on top of texkit (engraving, bluing, case colours, gun stock wood, checkering, leather, cord)"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from texkit import *
from texkit import _fbm
R3=lambda *a:np.array(a,f32)
def fb(L,f,o=3,seed=0,g=.55): return _fbm(np.ascontiguousarray(L.astype(f32)),f[0],f[1],f[2],o,seed,g)
def ramp(x,stops):
    "piecewise linear colour ramp"
    xs=[s[0] for s in stops]; return np.stack([np.interp(x,xs,[s[1][c] for s in stops]) for c in range(3)],1).astype(f32)
def samp(t,img,center,normal,up,w,m=1.,depth=.012,cosmin=.35):
    "alpha of a projected image as a texel mask"
    h=t.H; t.H=np.zeros(t.n,f32); t.decal(img,center,normal,up,w,emboss=1.,m=m,depth=depth,cosmin=cosmin); r=t.H; t.H=h; return np.clip(r,0,1)
class Art(Art):
    "art board that shrinks a line of text that would run off it"
    def text(s,x,y,t,size,fill='#fff',f='BarlowCondensed-Bold',anchor='mm',mw=0):
        W_=s.im.width/s.k; room=(mw or {'m':2*min(x,W_-x),'l':W_-x,'r':x}[anchor[0]]*.96)*s.k; w=font(f,max(4,int(size*s.k*1.35))).getlength(t)
        s.d.text((x*s.k,y*s.k),t,fill=fill,font=font(f,max(4,int(size*s.k*1.35*min(1,room/max(w,1))))),anchor=anchor)
# ---------- engraving -------------------------------------------------------------
def region(w,h,ppm,polys,holes=(),circles=()):
    im=Image.new('L',(int(w*ppm),int(h*ppm)),0); d=ImageDraw.Draw(im); q=lambda p:[(x*ppm,y*ppm) for x,y in p]
    for p in polys: d.polygon(q(p),fill=255)
    for p in holes: d.polygon(q(p),fill=0)
    for x,y,r in circles: d.ellipse([(x-r)*ppm,(y-r)*ppm,(x+r)*ppm,(y+r)*ppm],fill=0)
    return im
def scroll(reg,ppm,seed=1,rmax=7.,rmin=1.1,lw=.24,border=(1.1,.30),n=90,gap=.35,stipple=True):
    """fills a mask (L image) with leafy scroll engraving, returns RGBA whose alpha is cut depth. Units mm."""
    rng=np.random.default_rng(seed); m=np.asarray(reg)>127; W,H=reg.size; out=Image.new('L',(W,H),0); D=ImageDraw.Draw(out)
    dist=ndi.distance_transform_edt(np.pad(m,1))[1:-1,1:-1]/ppm; b0=border[0]+border[1]+.5 if border else .3; free=dist-b0
    yy,xx=np.mgrid[0:H,0:W]; k=ppm; hand=1
    def stroke(p,w0,w1,v=255):
        for i in range(len(p)-1):
            w=w0+(w1-w0)*i/(len(p)-1); D.line([tuple(p[i]*k),tuple(p[i+1]*k)],fill=v,width=max(1,int(round(w*k)))); r=w*k/2; x,y=p[i]*k; D.ellipse([x-r,y-r,x+r,y+r],fill=v)
    def leaf(p,a,L,sgn):
        "curled acanthus leaf: two edges and a vein"
        u=np.linspace(0,1,12); c=a+sgn*u*1.5; mid=p+np.cumsum(np.stack([np.cos(c),np.sin(c)],1)*L/12,0); nn=np.stack([-np.sin(c),np.cos(c)],1); wd=(np.sin(np.pi*u**.75)*L*.24)[:,None]
        D.polygon([tuple(v*k) for v in np.vstack([mid+nn*wd,(mid-nn*wd)[::-1]])],fill=0); stroke(mid+nn*wd,lw*.8,lw*.5); stroke(mid-nn*wd,lw*.8,lw*.5); stroke(mid[:9],lw*.7,lw*.3)
    ff=free.copy(); cs=[]
    for _ in range(n):
        cand=np.where(ff>rmin,1,0); 
        if not cand.any(): break
        j=int(np.argmax(np.minimum(ff,rmax)+rng.random(ff.shape)*.02)) if ff.size<4e6 else int(np.argmax(np.minimum(ff,rmax)))
        cy,cx=divmod(j,W); r=min(ff[cy,cx],rmax*(.75+.25*rng.random())); c=np.array([cx/k,cy/k]); cs.append((c,r)); ff=np.minimum(ff,np.hypot(xx/k-c[0],yy/k-c[1])-r-gap)
    if stipple:
        cell=max(2,int(.42*k)); gy,gx=np.mgrid[cell//2:H:cell,cell//2:W:cell]; gy=(gy+rng.integers(-1,2,gy.shape)).clip(0,H-1); gx=(gx+rng.integers(-1,2,gx.shape)).clip(0,W-1); r=.13*k
        for x,y in zip(gx[free[gy,gx]>0],gy[free[gy,gx]>0]): D.ellipse([x-r,y-r,x+r,y+r],fill=170)
    for c,r in cs:
        hand=-hand; t0=rng.random()*6.28; turns=2.0 if r>2.2 else 1.4; th=np.linspace(0,turns*2*np.pi,int(36*turns)); rr=r*(1-.88*(th/th[-1])**.8)*.80; an=t0+hand*th; p=c+np.stack([np.cos(an),np.sin(an)],1)*rr[:,None]
        D.ellipse([*( (c-r*.98)*k),*((c+r*.98)*k)],fill=0)
        nl=int(5+r*1.7) if r>1.8 else 4
        for i in np.linspace(0,int(len(p)*.52),nl).astype(int): leaf(p[i],an[i]+hand*(.55+.25*rng.random()),min(r*.42,2.6),-hand if i%2 else hand*.5)
        stroke(p,lw*1.5,lw*.8); q=c+(p-c)*.86; stroke(q[:int(len(q)*.75)],lw*.6,lw*.4)
        rc=max(r*.09,lw*.9); D.ellipse([*((c-rc)*k),*((c+rc)*k)],fill=255)
        if r>2.4:                      # shading cuts between the arms
            for a in np.linspace(0,2*np.pi,int(r*8),endpoint=False): u=np.array([np.cos(a),np.sin(a)]); stroke(np.array([c+u*r*.90,c+u*r*.98]),lw*.7,lw*.3,220)
    if border: 
        a=np.asarray(out).copy(); a[(dist>border[0])&(dist<border[0]+border[1])]=255; a[(dist>border[0]-.55)&(dist<border[0]-.40)]=200; out=Image.fromarray(a)
    z=Image.new('RGBA',(W,H),(255,255,255,0)); z.putalpha(out.filter(ImageFilter.GaussianBlur(.35))); return z
def engrave(t,mask,depth=1.6e-4,fill=(.012,.011,.010),amt=.85,rough=.6):
    t.H-=mask*depth*getattr(t,'kz',1)**.5; t.lay(mask*amt,fill,rough,.35,name='engraving')
def inlay(t,mask,color=(.86,.56,.20),h=3e-5):
    t.lay(mask,color,.24,1,name='gold_inlay'); t.H+=mask*h
# ---------- finishes ----------------------------------------------------------------
def blued(t,m,color=(.040,.052,.088),rough=.24,wear=.5,bias=0.,steel=(.50,.49,.47),polish=None):
    "hot blued steel: polishing lines, plum tint, thin edges rubbed to steel"
    v=t.noise(5,4,201); col=ramp(v,[(.25,(color[0]*.8,color[1]*.85,color[2]*.8)),(.5,color),(.75,(color[0]*1.55,color[1]*1.2,color[2]*1.05))])
    ln=t.noise(500,2,202,sq=polish or (.05,1,1)); t.lay(m,col*(.9+.2*ln)[:,None],rough+(t.noise(14,4,203)-.5)*.14+(ln-.5)*.06,1,(ln-.5)*7e-6)
    n1=t.noise(34,4,204); n2=t.noise(150,3,205); big=t.noise(4,3,206); e=t.edge*(.45+.8*n1)+(n2-.5)*.30+(big-.5)*.5+bias
    k=1-wear*.75; br=ss(k-.22,k+.02,e)*m; t.lay(br*.75,(.115,.085,.070),.34,1,name='plum_wear'); st=ss(k,k+.12,e)*m; t.lay(st*.92,np.asarray(steel,f32)*(.85+.3*n2)[:,None],.26,1,add_h=-1e-5,name='edge_polish'); return st
def casehard(t,m,rough=.30,wear=.4,k=1.):
    "colour case hardening: soft cloudy bands of straw, brown, violet, blue and grey"
    w=t.warp(5*k,.12/k,3,211); a=w.noise(6.5*k,4,212,gain=.45); b=w.noise(15*k,3,213); x=np.clip((a-.5)*2.6+.5+(b-.5)*.55,0,1)
    col=ramp(x,[(0,(.36,.34,.31)),(.18,(.42,.33,.20)),(.30,(.30,.18,.10)),(.40,(.19,.105,.115)),(.50,(.095,.085,.165)),(.60,(.065,.105,.205)),(.70,(.15,.21,.275)),(.80,(.33,.34,.33)),(.90,(.42,.35,.23)),(1,(.30,.18,.11))])
    t.lay(m,col*(.85+.3*t.noise(60,3,214))[:,None],rough+(t.noise(18,4,215)-.5)*.16,1,(t.noise(420,2,216)-.5)*1.2e-5)
    n1=t.noise(34,4,217); st=ss(.75-.35*wear,1.0-.35*wear,t.edge*(.5+.8*n1)+(t.noise(6,3,218)-.5)*.5)*m; t.lay(st*.85,(.52,.50,.47),.25,1,name='edge_polish')
def bright(t,m,color=(.50,.49,.47),rough=.28,sq=(1,.05,1),grain=2e-5,var=.10):
    ln=t.noise(520,2,221,sq=sq); v=t.noise(7,4,222); t.lay(m,np.asarray(color,f32)*(1+(v-.5)*2*var+(ln-.5)*.22)[:,None],rough+(ln-.5)*.14+(v-.5)*.12,1,(ln-.5)*grain)
def specks(t,m,amt=.5,f=150,seed=0,color=(.050,.021,.010)):
    "small rust freckles that gather in recesses, each with a stained halo and an etched pit"
    a=t.noise(f,4,231+seed); c=t.noise(6,3,232+seed); q=a+(c-.5)*.42+t.crev*.20; h=ss(.76-.14*amt,.88-.14*amt,q)*m; p=ss(.84-.14*amt,.90-.14*amt,q)*m
    t.lay(h*.55,(.040,.025,.016),.5,.6,name='rust_stain'); t.lay(p*.9,np.asarray(color,f32)*(.6+.9*t.noise(260,2,233))[:,None],.82,.1,add_h=-3e-5,name='rust')
def scratch(t,m,amt=.5,color=None,f=380,seed=0,dirs=5,thr=.80,metal=None,rough=.32,depth=2e-5):
    s=np.maximum(t.scratches(f,seed,dirs,thr),.7*t.scratches(f*1.9,seed+3,dirs,thr+.02,mask_f=15)); t.lay(s*m*amt,t.C*1.5+.05 if color is None else color,rough,metal,add_h=-depth,name='scratches'); return s
def wood(t,m,axis,wide,center,stops,ring=.0042,rough=.38,relief=4e-5,seed=0,fig=.5,pore=1.,bend=1.):
    "figured hardwood from growth rings in a local frame; coordinates in real metres"
    i=np.flatnonzero(m)
    if not len(i): return
    a=np.asarray(axis,f32); a/=np.linalg.norm(a); w=np.asarray(wide,f32); w=w-a*(w@a); w/=np.linalg.norm(w); q=(t.P[i]-np.asarray(center,f32))@np.stack([a,w,np.cross(a,w)],1); s=seed*7
    wx=(fb(q,(14,40,40),3,301+s)-.5)*.020*bend; wy=(fb(q,(9,26,26),3,302+s)-.5)*.024*bend
    r=np.hypot(q[:,1]+wx+.018,(q[:,2]+wy)*1.15+.030)+(fb(q,(30,130,130),3,303+s)-.5)*.0032; g=(r/ring)%1; late=ss(.35,.92,g)*(1-ss(.94,1,g))
    st=fb(q,(30,900,900),3,304+s); dr=fb(q,(7,34,34),4,305+s); curl=fb(q,(170,22,22),2,306+s); x=np.clip(.42+(dr-.5)*1.15+(late-.42)*.42+(st-.5)*.55+(curl-.5)*.55*fig,0,1)
    c=ramp(x,stops); po=ss(.70,.80,fb(q,(75,2300,2300),1,307+s))*(.4+.6*late)*pore; c=c*(1-.62*po)[:,None]
    t.C[i]=c; t.R[i]=rough+(st-.5)*.12-(late-.5)*.05+(curl-.5)*.06; t.M[i]=0; t.H[i]=((st-.5)*.6-po*1.3+(late-.4)*.25)*relief
WALNUT=[(0,(.165,.078,.033)),(.25,(.108,.047,.019)),(.5,(.064,.026,.0110)),(.75,(.031,.0130,.0060)),(1,(.012,.0055,.003))]
def checker(t,m,u,v,pitch=.0013,ang=30,h=2.6e-4,worn=None,dark=(.022,.010,.005)):
    "cut diamond checkering in surface coordinates u (along) v (around), metres"
    a=math.radians(ang); p=(u*math.sin(a)+v*math.cos(a))/pitch; q=(u*math.sin(a)-v*math.cos(a))/pitch; tri=lambda x:np.abs((x%1)-.5)*2
    g=np.minimum(1-tri(p),1-tri(q)); w=0 if worn is None else worn; top=np.minimum(g,1-.5*w); t.H+=m*(top-1)*h*(1-.45*w); cut=1-ss(.05,.42,g); t.lay(m*cut*.8,dark,.75,name='checker_cuts'); t.lay(m*ss(.6,.95,g)*(.25+.4*w),t.C*1.35+.012,.34,name='checker_polish')
def leather(t,m,color,rough=.55,grain=1.,seed=0,crease=1.):
    c,ci=t.cells(330,241+seed); c2,_=t.cells(760,243+seed); v=t.noise(7,4,244+seed); v2=t.noise(45,4,245+seed)
    t.lay(m,np.asarray(color,f32)*(.70+.75*v*(.6+.8*v2))[:,None],rough+(v2-.5)*.25,0); t.H+=m*((.5-c)*7e-5+(.5-c2)*3e-5)*grain; t.lay(m*ss(.55,.85,c)*.45,np.asarray(color,f32)*.35,.7)
    w=t.warp(14,.03,2,246+seed); r=np.abs(w.noise(26,3,247+seed)-.5); cr=(1-ss(.0,.016,r))*ss(.45,.65,t.noise(9,3,248+seed))*crease; t.lay(m*cr*.7,np.asarray(color,f32)*.28,.75,add_h=-9e-5,name='leather_creases')
def patina(t,m,amt=.4,color=(.045,.036,.028)):
    t.lay(m*ss(.35,.75,t.noise(11,5,251)+t.crev*.35)*amt,color,.45,name='patina')
def park(t,m,color=(.050,.053,.050),rough=.58,wear=.5,bias=0.,steel=(.46,.45,.43)):
    "phosphate finish: fine crystalline grain, oil darkened, worn to steel with a brown fringe"
    v=t.noise(6,4,261); g=t.noise(900,2,262); t.lay(m,np.asarray(color,f32)*(.72+.56*v+(g-.5)*.35)[:,None],rough+(t.noise(20,4,263)-.5)*.2,.75,(g-.5)*2.2e-5)
    n1=t.noise(36,4,264); n2=t.noise(170,3,265); e=t.edge*(.45+.8*n1)+(n2-.5)*.32+(t.noise(4,3,266)-.5)*.5+bias; k=1-wear*.75; t.lay(ss(k-.18,k,e)*m*.7,(.095,.075,.060),.45,.9,name='plum_wear'); s=ss(k+.02,k+.10,e)*m; t.lay(s*.9,np.asarray(steel,f32)*(.8+.4*n2)[:,None],.30,1,add_h=-1.5e-5,name='edge_polish')
def woodwear(t,m,color=(.21,.105,.045),dents=.6,seed=0,scr=.4):
    c,ci=t.cells(20,63+seed); d=ss(.17,.06,c)*(ci>dents)*m; t.H-=d*3.2e-4; t.lay(d*.45,(.030,.014,.006),.5,name='dents'); e=m*t.edge*(.4+.9*t.noise(40,4,64+seed)); t.lay(ss(.45,.8,e)*.6,color,.5,name='edge_polish'); scratch(t,m,scr,(color[0]*.95,color[1]*.95,color[2]*.95),330,7+seed,rough=.5)
    g=ss(.45,.75,t.noise(9,5,267+seed)+t.crev*.3); t.lay(m*g*.45,(.022,.012,.006),.42,name='hand_grime')
def iron(t,m,color=(.085,.082,.080),rough=.50,hammer=1.,rust=.5,wear=.5,seed=0,f=30):
    "blacksmith iron: overlapping hammer facets, fire scale, rust in the low spots, rubbed edges"
    w=t.warp(20,.02,2,271+seed); c,ci=w.cells(f,272+seed); c2,_=w.cells(f*2.1,275+seed); v=t.noise(6,4,276+seed); g=t.noise(420,3,277+seed)
    t.lay(m,np.asarray(color,f32)*(.65+.7*v+(ci-.5)*.18+(g-.5)*.3)[:,None],rough+(t.noise(22,4,278+seed)-.5)*.25,1); t.H+=m*hammer*(np.minimum(c,.75)**2*4.2e-4+np.minimum(c2,.7)**2*1.0e-4)+m*(g-.5)*3e-5
    sc=ss(.56,.64,t.noise(26,5,279+seed)+.05*ci); t.lay(m*sc*.6,(.040,.040,.043),.62,.8,add_h=4e-5,name='fire_scale')
    q=t.noise(30,5,280+seed)+t.crev*.22+c*.10; t.rust(ss(.74-.16*rust,.90-.16*rust,q)*m*.85,.05,h=7e-5)
    n1=t.noise(36,4,281+seed); e=t.edge*(.45+.9*n1)+(t.noise(170,3,282+seed)-.5)*.3+(t.noise(4,3,283+seed)-.5)*.4; k=1-wear*.75; t.lay(ss(k-.10,k+.06,e)*m*.85,(.42,.41,.39),.30,1,name='edge_polish'); t.lay(m*ss(.55,.8,n1)*(1-sc)*ss(.25,.05,c)*.35,(.30,.29,.28),.32,1,name='edge_polish')
def damascus(t,m,co,pitch,dark=(.10,.10,.105),light=(.42,.41,.40),amt=1.,etch=2.5e-5,seed=0,rough=.30):
    "pattern welded bands: contour lines of a warped field in local metres"
    d=co+(fb(t.P*t.kz,(9,9,9),3,291+seed)-.5)*pitch*9+(fb(t.P*t.kz,(34,34,34),3,292+seed)-.5)*pitch*3.2; x=.5+.5*np.sin(d/pitch*2*np.pi); x=ss(.18,.82,x*.86+.14*t.noise(300,2,293)); col=np.asarray(dark,f32)*(1-x)[:,None]+np.asarray(light,f32)*x[:,None]; t.lay(m*amt,col,rough+.16*(1-x),1,name='pattern_weld'); t.H+=m*amt*(x-.5)*etch
def bone(t,m,color=(.62,.52,.36),axis=(1,0,0)):
    a=np.abs(np.asarray(axis,f32)); sq=(8+190*(1-a[0]),8+190*(1-a[1]),8+190*(1-a[2])); st=fb(t.P*t.kz,sq,3,295); v=t.noise(9,4,296); t.lay(m,np.asarray(color,f32)*(.72+.45*st+(v-.5)*.4)[:,None],.34+(v-.5)*.15,0); t.lay(m*ss(.6,.75,st)*.35,(.36,.24,.12),.4); t.lay(m*ss(.45,.8,v+t.crev*.4)*.45,(.33,.20,.09),.42,name='yellowing'); c=np.abs(fb(t.P*t.kz,(sq[0]*.5,sq[1]*.4,sq[2]*.4),2,297)-.5); k=ss(.010,.003,c)*ss(.5,.65,t.noise(12,2,298)); t.lay(m*k*.8,(.07,.04,.02),.7,add_h=-8e-5,name='bone_cracks')
def polycoord(t,m,pts):
    "arc length and angle around polyline tubes for the texels in m (points in metres); nearest of several polylines"
    i=np.flatnonzero(m); P=t.P[i]; best=np.full(len(i),9,f32); S=np.zeros(len(i),f32); A=S.copy()
    for pl in pts:
        pl=np.asarray(pl,f32); L=0
        for a,b in zip(pl[:-1],pl[1:]):
            d=b-a; l=float(np.linalg.norm(d)); d=d/l; q=P-a; u=np.clip(q@d,0,l); r=q-u[:,None]*d; h=np.einsum('ij,ij->i',r,r); c=h<best; e=np.array([.31,.2,.93],f32); e=e-d*(e@d); e/=np.linalg.norm(e); g=np.cross(d,e); best[c]=h[c]; S[c]=L+u[c]; A[c]=np.arctan2(r[c]@g,r[c]@e); L+=l
    s=np.zeros(t.n,f32); s[i]=S; a=np.zeros(t.n,f32); a[i]=A; return s,a
def rope(t,m,S,A,color,lay=.006,strands=3,h=2.6e-4,dark=.35,fuzz=1.):
    "twisted cord: strand spiral plus fine fibres"
    x=np.abs(np.sin((S/lay*2*np.pi+A*1.0)*strands/2)); f=np.sin(S/lay*2*np.pi*9+A*7+t.noise(60,2,299)*5); t.lay(m,np.asarray(color,f32)*(.45+.55*x+f*.10+(t.noise(12,4,300)-.5)*.6)[:,None],.80,0); t.H+=m*((x**.6-1)*h+f*1.6e-5*fuzz); t.lay(m*ss(dark,.08,x)*.75,np.asarray(color,f32)*.18,.92,name='cord_grooves')
RUNE={'f':[[(0,0),(0,1)],[(0,.1),(.6,-.15+.1)],[(0,.45),(.6,.2)]],'u':[[(0,1),(0,0),(.6,.3),(.6,1)]],'th':[[(0,0),(0,1)],[(0,.25),(.5,.5),(0,.75)]],'a':[[(0,0),(0,1)],[(0,.05),(.55,.3)],[(0,.4),(.55,.65)]],'r':[[(0,1),(0,0),(.55,.25),(0,.5),(.6,1)]],'k':[[(.5,.15),(0,.5),(.5,.85)]],'g':[[(0,0),(.65,1)],[(.65,0),(0,1)]],'h':[[(0,0),(0,1)],[(.6,0),(.6,1)],[(0,.35),(.6,.65)]],'n':[[(.3,0),(.3,1)],[(0,.35),(.6,.65)]],'i':[[(.1,0),(.1,1)]],'s':[[(.55,0),(0,.35),(.55,.6),(0,1)]],'t':[[(.3,0),(.3,1)],[(0,.3),(.3,0),(.6,.3)]],'b':[[(0,0),(0,1),(.5,.75),(0,.5),(.5,.25),(0,0)]],'m':[[(0,1),(0,0),(.7,.45)],[(.7,1),(.7,0),(0,.45)]],'o':[[(0,1),(.6,.4),(.3,0),(0,.4),(.6,1)]],'d':[[(0,0),(0,1),(.65,0),(.65,1),(0,0)]],'l':[[(0,1),(0,0),(.5,.35)]]}
def runes(w,h,seq,ppm,lw=.7,size=None,gap=None):
    a=Art(w,h,ppm); size=size or h*.72; gap=gap or w/len(seq); y0=(h-size)/2
    for i,c in enumerate(seq):
        x0=gap*(i+.5)-size*.22
        for p in RUNE.get(c,[]): 
            q=[(x0+x*size*.72,y0+y*size) for x,y in p]; a.line(q,'#fff',lw); [a.circ(x,y,lw*.5,'#fff') for x,y in q]
        if c=='.': a.circ(gap*(i+.5),h/2-size*.18,lw*.8,'#fff'); a.circ(gap*(i+.5),h/2+size*.18,lw*.8,'#fff')
    return a.im
def braid(u,v,period,amp,w,n=3):
    "interlaced strands: returns relief 0..1 and strand mask. u along, v across, metres"
    H=np.zeros(len(u),f32); 
    for k in range(n):
        ph=2*np.pi*(u/period+k/n); y=amp*np.sin(ph); s=amp*2*np.pi/period*np.cos(ph); d=np.abs(v-y)/np.sqrt(1+s*s)/w; z=np.sqrt(np.clip(1-d*d,0,1))*(.72+.28*np.sin(2*ph+.9)); H=np.maximum(H,z)
    return H.astype(f32),ss(.0,.25,H)
