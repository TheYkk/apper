"""homewear.py: shared ageing passes for the home and office set, on top of propkit."""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit'))
from propkit import *
from propkit import _fbm
RU=(.17,.062,.02); GR=(.075,.065,.048); BK=(0,1,0); C_,S_=math.cos,math.sin; LOB=f2('Lobster'); LIM=f2('Limelight'); RIG=f2('Righteous'); AUD=f2('Audiowide'); INK='#2a2622'
def start(asset_prefix,seed,scales):
    bk,out,setn=sys.argv[1:4]; t=Tex(bk,setn,seed=seed); t.rescale(scales[setn]); t.setn=setn; t.out=out; t.pre=asset_prefix; t.MK='--masks' in sys.argv; return t
def D(t,rx,im,p,w,h=None,n=FR,up=UP,**k): dec(t,rx,im.im if isinstance(im,Art) else im,p,n,up,w,h,**k)
def bleed(t,fast,host,ln=.06,hw=.006,amt=.8,col=RU,seed=0,prob=1.):
    """rust or dirt runs below every fastener on upright faces"""
    for i,p in enumerate(pids(t,fast)):
        n=t.pn[p]; n=n/(np.linalg.norm(n)+1e-9); c=t.pc[p]
        if t.cnt[p]<3 or abs(n[2])>.5 or (i*.618+.13)%1>prob: continue
        ax=0 if abs(n[1])>abs(n[0]) else 1; drip(t,host,ax,float(c[ax]),hw,float(c[2])-.002,ln*(.6+.8*((i*.37)%1)),col,amt,seed+i,480,.7,'rust_runs',tuple(np.round(n)))
def enamel_wear(t,m,amt=.45,bias=0.,primer=(.016,.017,.024),metal_c=(.17,.12,.09),craze=.5):
    m=np.asarray(m); t.chips(m,amt,primer=primer,metal_c=metal_c,rust=.85,flat=-.10,thick=2.4e-4,bias=bias)
    if craze: ed=np.abs(t.warp(20,.012,2,52).noise(26,3,53)-.5); t.lay(m*(1-ss(.0015,.0045,ed))*ss(.52,.66,t.noise(5,3,54))*craze,(.15,.10,.06),.35,add_h=-1e-5,name='crazing')
    t.lay(t.scratches(310,1,5,.84)*m*.30,t.C*.62,.45,add_h=-1.5e-5,name='scratches')
def chrome_wear(t,m,pit=.75,sc=.35):
    m=np.asarray(m,f32); t.lay(m*t.scratches(420,5,5,.82)*sc,t.C*.88,.32,add_h=-1.2e-5,name='scratches'); t.R+=m*(t.noise(26,4,55)-.42)*.16
    t.lay(m*ss(pit,pit+.07,t.noise(150,3,56)+t.crev*.16)*.7,(.13,.055,.022),.8,.1,add_h=4e-5,name='chrome_pitting')
def rusty(t,m,lo=.58,amt=.8):
    t.rust(ss(lo,lo+.16,t.noise(30,5,57)+t.crev*.18+(t.rnd-.5)*.2)*m*amt,.05)
def yellowing(t,m,amt=.4,col=(.52,.40,.20),seed=0):
    """uneven sun yellowing of old ABS: stronger on top and in broad cloudy zones, paler in crevices and under labels"""
    n=t.noise(3.2,4,130+seed); n2=t.noise(22,4,131+seed); m=np.asarray(m,f32); t.lay(m*np.clip(ss(.30,.72,n+.18*t.up)*(.75+.5*n2)*(1-.5*t.crev),0,1)*amt,t.C*np.asarray(col,f32)/.5,None,name='yellowing')
def abs_grain(t,m,h=5e-5,f=520): t.H+=np.asarray(m,f32)*(t.noise(f,2,140)-.5)*h*2; t.R+=np.asarray(m,f32)*(t.noise(f*.6,2,141)-.5)*.10
def scuffs(t,m,amt=.5,col=(.05,.045,.045),seed=9,thr=.80): t.lay(np.asarray(m,f32)*t.scratches(200,seed,4,thr)*amt,col,.5,name='scuffs')
def prints(t,rx,pts,seed=1,amt=.6,size=.0095): fingerprints(t,pts,rx,seed,amt,size)
def spots(t,m,f=120,thr=.55,col=(.085,.036,.010),r=.28,amt=.85,h=6e-5,seed=63,name='splatter',big=.24):
    q,i=t.cells(f,seed); t.lay(np.asarray(m,f32)*(1-ss(.08,.12+big*i,q))*(i>thr)*amt,col,r,0,add_h=h,name=name)
def cable(t,m,pitch=.0045):
    m=np.asarray(m,f32); t.H+=m*(t.noise(700,2,150)-.5)*4e-5
def finish(t,keep=None,grime=.6,dust=.3,low=0.,gcol=(.040,.026,.015),dcol=(.34,.30,.25),smudge=.09):
    k=np.zeros(t.n,f32) if keep is None else np.asarray(keep,f32); t.smudges(1-.6*k,smudge); t.grime(1-.92*k,grime,color=gcol,rough=.62); t.dust(1-.9*k,dust,color=dcol,low=low)
    t.save(t.out,t.pre+'_'+t.setn.capitalize(),masks=t.MK); print('done')
def paperfibre(t,m): m=np.asarray(m,f32); t.C*=(1+m*(t.noise(420,3,160)-.5)*.10)[:,None]; t.H+=m*(t.noise(300,3,161)-.5)*3e-5
def plate_art(w,h,maker,rows,extra=None,bg='#c5c6c2',ppm=16):
    """aluminium rating plate"""
    a=img(w,h,bg,ppm); a.rect(1.2,1.2,w-2.4,h-2.4,outline='#1a1a1a',lw=.6,r=1.5); a.rect(1.2,1.2,w-2.4,h*.17,'#1a1a1a',r=1.2); fit(a,w/2,1.2+h*.085,maker,h*.11,'#dcdcd6',w=w*.9,anchor='mm'); n=len(rows); st=(h*.78)/n
    for i,(k,v) in enumerate(rows): y=h*.20+st*(i+.5); fit(a,w*.05,y,k,st*.62,'#1a1a1a',MED,w*.32); fit(a,w*.38,y,v,st*.66,'#1a1a1a',MONO,w*.58)
    return a
def warnlabel(title,lines,w=130,h=56,bg='#f0c419',kind='!',ppm=14,tc='#111'):
    a=img(w,h,bg,ppm); a.rect(1.5,1.5,w-3,h-3,None,'#111',1); a.warn(h*.36,h*.53,h*.27,kind=kind); fit(a,h*.72,h*.22,title,h*.19,tc,w=w-h*.78); st=h*.6/max(len(lines),1)
    for i,q in enumerate(lines): fit(a,h*.72,h*.42+st*(i+.35),q,min(st*.72,h*.14),'#111',MED,w-h*.78)
    return a
