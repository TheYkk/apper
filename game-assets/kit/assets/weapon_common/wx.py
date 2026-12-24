"""wx.py: weapon texture extras on top of wtex (strap coordinates, stitches, bead punching, enamel, gems, satin blade steel, twisted wire, anodised and coated metal)"""
from wtex import *
RS=((0,-1,0),(0,0,1)); LS=((0,1,0),(0,0,1)); W='#fff'; GOLD=(.88,.57,.20)
mir=lambda a:a.transpose(Image.FLIP_LEFT_RIGHT)
rgba=lambda a:Image.merge('RGBA',[a]*4)
def both(t,img,c,w,m,flip=True,y=None,**k):
    "same picture on the right (-Y) and left (+Y) side; flip keeps the art running the same way along X"
    y=abs(c[1]); return samp(t,img,(c[0],-y,c[2]),*RS,w,m=m&(t.P[:,1]<0),**k)+samp(t,mir(img) if flip else img,(c[0],y,c[2]),*LS,w,m=m&(t.P[:,1]>=0),**k)
def strip(t,m,paths,plane=(0,1,0)):
    "arc length, signed sideways offset and path index for flat straps swept along polylines (metres)"
    i=np.flatnonzero(m); P=t.P[i]; b=np.full(len(i),9,f32); S=np.zeros(len(i),f32); V=S.copy(); K=S.copy(); n=np.asarray(plane,f32); tot=[]
    for q,pl in enumerate(paths):
        pl=np.asarray(pl,f32); L=0
        for a,c in zip(pl[:-1],pl[1:]):
            d=c-a; l=float(np.linalg.norm(d)); 
            if l<1e-9: continue
            d=d/l; r=P-a; u=np.clip(r@d,0,l); e=r-u[:,None]*d; h=np.einsum('ij,ij->i',e,e); s=np.cross(n,d); s/=np.linalg.norm(s)+1e-9; k=h<b; b[k]=h[k]; S[k]=L+u[k]; V[k]=(e@s)[k]; K[k]=q; L+=l
        tot.append(L)
    f=lambda v:(lambda z:(z.__setitem__(i,v),z)[1])(np.zeros(t.n,f32)); return f(S),f(V),f(K),tot
def stitches(t,m,s,d,pitch=.0034,w=.00045,col=(.42,.33,.19),h=2.2e-4,fill=.62):
    "one row of sewing: s runs along the seam, d is the distance from it"
    a=np.abs(s/pitch%1-.5); on=ss(fill*.5+.03,fill*.5-.03,a); e=ss(w*1.15,w*.75,np.abs(d)); hole=ss(.10,.05,np.abs(a-.5))*ss(w*1.5,w,np.abs(d)); 
    gr=ss(w*2.4,w*1.2,np.abs(d)); t.H-=m*gr*h*.6; t.lay(m*gr*.45,t.C*.5); t.lay(m*on*e,np.asarray(col,f32)*(.65+.6*np.sin((s*3+d)/pitch*9)*.5+.35)[:,None],.8,0,add_h=h*1.5,name='stitches'); t.lay(m*hole*.9,(.006,.004,.003),.9,add_h=-h)
def nanako(t,m,u,v,p=.00105,h=2.4e-4,dark=(.012,.010,.008)):
    "rows of tiny punched beads"
    j=np.floor(v/(p*.866)); fv=v/(p*.866)-j-.5; fu=(u/p+.5*(j%2))%1-.5; d=np.hypot(fu,fv*.866)/.5; t.H+=m*(np.sqrt(np.clip(1-d*d,0,1))-1)*h; t.lay(m*ss(.72,1.0,d)*.75,dark,.6,name='punched_ground')
def gem(t,m,color,rough=.05):
    v=t.noise(26,4,401); c=np.abs(t.noise(16,3,402)-.5); t.lay(m,np.asarray(color,f32)*(.45+1.1*v)[:,None],rough,0); t.lay(m*ss(.02,.004,c)*.5,np.asarray(color,f32)*2.6+.05,rough); t.lay(m*t.crev*.7,(.01,.006,.005),.4)
def enamel(t,m,color,rough=.12):
    v=t.noise(12,4,403); t.lay(m,np.asarray(color,f32)*(.65+.7*v)[:,None],rough+(v-.5)*.06,0); p=ss(.74,.80,t.noise(210,2,404)); t.lay(m*p*.7,np.asarray(color,f32)*.3,.5,add_h=-5e-5,name='enamel_pits'); r=np.abs(t.noise(26,3,405)-.5); k=m*ss(.010,.003,r)*ss(.5,.62,t.noise(8,3,406)); t.lay(k*.75,(.02,.014,.010),.6,add_h=-5e-5,name='enamel_cracks')
def satin(t,m,color=(.40,.405,.415),rough=.26,seed=0,along=0):
    "ground and polished blade steel: long grind lines, cloudy polish, faint cross strokes"
    sq=[1.,1.,1.]; sq[along]=.012; ln=t.noise(900,2,411+seed,sq=sq); l2=t.noise(240,2,412+seed,sq=sq); v=t.noise(6,4,413+seed); t.lay(m,np.asarray(color,f32)*(.80+.22*ln+.10*l2+(v-.5)*.28)[:,None],rough+(ln-.5)*.12+(v-.5)*.14,1,(ln-.5)*9e-6+(l2-.5)*6e-6); w=t.noise(420,2,414+seed); t.lay(m*ss(.62,.8,w*(.6+.8*t.noise(9,3,415+seed)))*.35,np.asarray(color,f32)*1.35,rough*.8,1)
def nicks(t,m,amt=.5,f=70,seed=0,depth=6e-4):
    c,ci=t.cells(f,421+seed); k=ss(.24,.08,c)*(ci>1-amt)*ss(.15,.5,t.edge)*m; t.H-=k*depth; t.lay(k*.75,(.55,.54,.52),.26,1,name='nicks')
def wire(t,m,S,A,color=(.62,.61,.58),lay=.0034,h=1.5e-4):
    "two-strand twisted metal wire"
    x=np.abs(np.sin(S/lay*np.pi+A)); t.lay(m,np.asarray(color,f32)*(.35+.75*x)[:,None],.26+.15*(1-x),1); t.H+=m*(x**.6-1)*h; t.lay(m*ss(.35,.08,x)*.8,(.020,.016,.012),.6,.4,name='wire_grooves')
def gilt(t,m,wear=.5,color=(.84,.55,.20),under=(.42,.40,.37)):
    "fire gilding, rubbed through to the metal below on the high spots"
    v=t.noise(9,4,431); t.lay(m,np.asarray(color,f32)*(.80+.4*v)[:,None],.26+(v-.5)*.16+(t.noise(300,2,432)-.5)*.08,1); t.H+=m*(t.noise(260,2,433)-.5)*2e-5
    t.lay(m*ss(.45,.85,t.crev+(v-.5)*.6)*.65,(.17,.080,.028),.5,name='patina'); k=1-wear*.62; e=t.edge*(.5+.8*t.noise(40,4,434))+(t.noise(150,3,435)-.5)*.4+(t.noise(5,3,436)-.5)*.5; t.lay(ss(k,k+.10,e)*m*.85,np.asarray(under,f32),.3,1,name='gilding_wear'); t.lay(ss(k-.22,k,e)*m*.4,(.98,.72,.34),.18,1,name='edge_polish')
def coat(t,m,color,rough=.48,wear=.5,metal_c=(.50,.50,.49),grain=3.2e-5,var=.07,flat=.10,bias=0.,rim=(.10,.10,.10),seed=0):
    "baked ceramic or anodised coat: fine tooth, handling sheen, thin rubbed edges with a darker rim, pin chips"
    c=np.asarray(color,f32); v=t.noise(5,4,441+seed); g=t.noise(1000,2,442); f=t.noise(60,4,443+seed); t.lay(m,c*(1+(v-.5)*2*var+(g-.5)*.12+(f-.5)*.10)[:,None],rough+(t.noise(16,4,444+seed)-.5)*.16,0,(g-.5)*grain)
    n1=t.noise(38,4,445+seed); n2=t.noise(190,3,446+seed); big=t.noise(4,3,447+seed); e=np.maximum(t.edge*(.42+.85*n1)+(n2-.5)*.34+(big-.5)*.5+bias,flat*4*(n2-.52)+(big-.5)*.9+.34+bias); k=1-wear*.72
    t.lay(ss(k-.13,k-.02,e)*m*.55,c*.45+np.asarray(rim,f32)*.25,rough*.8,name='coat_thinning'); b=ss(k+.01,k+.05,e)*m; t.lay(b*.92,np.asarray(metal_c,f32)*(.75+.45*n2)[:,None],.30+.2*(n1-.5),1,add_h=-1.6e-5,name='edge_polish'); return b
def fleurs(D,x,y,s,k,fill=255):
    "small fleur de lis"
    P=lambda q:[((x+a*s)*k,(y+b*s)*k) for a,b in q]
    D.polygon(P([(0,-1),(.22,-.55),(.16,-.1),(-.16,-.1),(-.22,-.55)]),fill=fill)
    for g in(-1,1): D.polygon(P([(g*.12,-.05),(g*.30,-.45),(g*.62,-.55),(g*.80,-.25),(g*.62,-.02),(g*.55,-.25),(g*.38,-.18),(g*.24,.05)]),fill=fill); D.polygon(P([(g*.08,.14),(g*.40,.50),(g*.12,.62),(0,.9)]),fill=fill)
    D.rectangle([(x-.42*s)*k,(y-.02*s)*k,(x+.42*s)*k,(y+.12*s)*k],fill=fill)
# ---------- modern guns -------------------------------------------------------------
def lens(t,m,axis=0,tint=((.035,.012,.055),(.008,.040,.050))):
    "dark coated glass with a violet to teal sheen, dust specks and a wiped smear"
    v=t.noise(3,3,451); k=ss(.35,.65,v+t.N[:,2]*.2)[:,None]; t.lay(m,np.asarray(tint[0],f32)*(1-k)+np.asarray(tint[1],f32)*k,.045,.35); t.lay(m*ss(.55,.75,t.noise(14,4,452,sq=(1,1,.25)))*.10,(.20,.20,.20),.22,name='lens_smears'); t.lay(m*ss(.80,.86,t.noise(260,2,453))*.35,(.32,.29,.24),.7,name='lens_dust')
def polymer(t,m,color,rough=.56,fine=1.,var=.10,seed=0):
    "moulded nylon: spark-eroded grain, slight sheen where hands polish it"
    c,_=t.cells(620,461+seed); v=t.noise(6,4,462+seed); t.lay(m,np.asarray(color,f32)*(1+(v-.5)*2*var+(.45-c)*.22)[:,None],rough+(t.noise(18,4,463+seed)-.5)*.16,0); t.H+=m*(.5-c)*6.5e-5*fine; e=t.edge*(.4+.9*t.noise(34,4,464+seed)); t.lay(m*ss(.38,.80,e)*.55,np.asarray(color,f32)*1.7+.018,rough*.72,name='polymer_shine')
def stipple(t,m,f=430,h=3.2e-4,dark=.45,seed=0):
    "melted-in grip stippling"
    c,ci=t.cells(f,471+seed); b=np.sqrt(np.clip(1-(c/.58)**2,0,1)); t.H+=m*(b-1)*h*(.6+.4*ci); t.lay(m*ss(.45,.60,c)*dark,t.C*.35,.8,name='stipple_pits'); t.lay(m*b*ss(.5,.8,t.noise(9,4,472+seed))*.35,t.C*1.7+.015,.36,name='hand_polish')
def g10(t,m,dist,cols,step=.00042,seed=0):
    "layered glass laminate: contour bands follow the machined depth"
    q=dist/step+(t.noise(10,3,481+seed)-.5)*1.4; k=np.floor(q).astype(int)%len(cols); c=np.asarray(cols,f32)[k]; w=fb(t.P*t.kz,(700,60,700),2,482+seed); t.lay(m,c*(.82+.36*w)[:,None],.52,0); t.H+=m*(w-.5)*3e-5; t.lay(m*ss(.10,.02,np.abs(q%1-.5)*0+np.minimum(q%1,1-q%1))*.35,c*.5,.6)
def mark(t,a,c,o,w,m,fill=(.62,.60,.55),dp=1.2e-4,wear=.10,rough=.5,**k):
    "laser cut and paint filled lettering; paint partly rubbed out"
    s=samp(t,a if isinstance(a,Image.Image) else a.im,c,*o,w,m=m,**{'depth':.006,'cosmin':.6,**k}); t.H-=s*dp; f=ss(.24,.38,t.noise(70,4,491)+wear); t.lay(s*(1-f)*.8,(.012,.012,.012),.65); 
    if fill is not None: t.lay(s*f*.95,fill,rough,0,name='markings')
    return s
def star(k=30,r=10):
    a=Art(2*r+2,2*r+2,k); c=r+1; a.circ(c,c,r*.95,outline=W,lw=r*.07)
    for i in range(8): an=i*math.pi/4; r_=r*(.84 if i%2==0 else .54); P=lambda q,d:(c+q*math.cos(an+d),c+q*math.sin(an+d)); a.poly([P(r_,0),P(r*.24,.39),(c,c)],W); a.line([P(r_,0),P(r*.24,-.39)],W,r*.04)
    return a.im
def brass(t,m,k=1.):
    bright(t,m,(.74,.49,.19),.24); patina(t,m,.5*k,(.20,.105,.040)); t.lay(m*ss(.62,.80,t.noise(12,4,495))*.35*k,(.45,.20,.13),.3,1,name='tarnish')
def ink_text(lines,w,h,k,size=4,f='BarlowCondensed-Bold',lead=1.25,anchor='lm'):
    a=Art(w,h,k); y=size*.75
    for l in lines: a.text(.6 if anchor[0]=='l' else w/2,y,l,size,W,f,anchor); y+=size*lead
    return a
