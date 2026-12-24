"""Procedural, tileable PBR texture set. Files: <name>_c.(jpg|png) base colour, _n.jpg normal (OpenGL), _r.jpg ORM."""
import numpy as np, os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd
OUT=os.path.expanduser('~/halisaha/tex/')
R=np.random.default_rng(7); random.seed(7)
def noise(n,beta=2.0,lo=1,hi=None,ax=1.0,ay=1.0,seed=None):
    r=np.random.default_rng(seed) if seed is not None else R
    fx=np.fft.rfftfreq(n)*n; fy=np.fft.fftfreq(n)*n
    f=np.sqrt((fx[None]*ax)**2+(fy[:,None]*ay)**2); f[0,0]=1
    a=f**(-beta/2); a[f<lo]=0
    if hi: a*=np.exp(-(f/hi)**2)
    s=np.fft.irfft2(np.fft.rfft2(r.standard_normal((n,n)))*a,s=(n,n))
    s-=s.mean(); return (s/s.std()).astype(np.float32)
def n01(x): return np.clip(x*.18+.5,0,1)
def nrm(h,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k
    v=np.stack([-dx,dy,np.ones_like(h)],-1); v/=np.linalg.norm(v,axis=-1,keepdims=True)
    return v*.5+.5
def sv(a,p,q=90): 
    a=(np.clip(a,0,1)*255).astype(np.uint8); Image.fromarray(a).save(OUT+p,**({'quality':q,'subsampling':0} if p.endswith('jpg') else {}))
def save(name,c,h,k,rough,metal=0,ao=None,alpha=None):
    n=h.shape[0]
    if c.ndim==2: c=np.repeat(c[...,None],3,2)
    if alpha is not None: sv(np.dstack([c,alpha]),name+'_c.png')
    else: sv(c,name+'_c.jpg')
    sv(nrm(h,k),name+'_n.jpg')
    f=lambda x:np.broadcast_to(np.asarray(x,np.float32),h.shape)
    sv(np.dstack([f(1 if ao is None else ao),f(rough),f(metal)]),name+'_r.jpg',88)
def mix(a,b,t): t=t[...,None]; return np.asarray(a,np.float32)*(1-t)+np.asarray(b,np.float32)*t
def sm(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def wrapdraw(n,items,fn,bg=0,mode='L'):
    im=Image.new(mode,(n,n),bg); d=ImageDraw.Draw(im)
    for it in items: fn(d,it,n)
    return im
def strokes(n,cnt,lmin,lmax,w,ang=None,vals=(60,255),spread=6.3):
    im=Image.new('L',(n,n),40); d=ImageDraw.Draw(im)
    for i in range(cnt):
        x,y=random.random()*n,random.random()*n; a=(ang or 0)+random.uniform(-spread/2,spread/2); l=random.uniform(lmin,lmax)
        v=int(vals[0]+(vals[1]-vals[0])*(i/cnt)**.7*random.uniform(.75,1)); dx,dy=math.cos(a)*l,math.sin(a)*l
        for ox in ((0,) if lmax<x<n-lmax else (-n,0,n)):
            for oy in ((0,) if lmax<y<n-lmax else (-n,0,n)):
                d.line((x+ox,y+oy,x+ox+dx,y+oy+dy),fill=v,width=w)
    return np.asarray(im,np.float32)/255
def voronoi(n,cells,jit=.8,seed=1,aspect=1):
    r=np.random.default_rng(seed); cy=int(cells*aspect)
    gx,gy=np.meshgrid(np.arange(cells),np.arange(cy)); off=(gy%2)*.5
    p=np.stack([((gx+off+.5+(r.random(gx.shape)-.5)*jit)/cells)%1,((gy+.5+(r.random(gx.shape)-.5)*jit)/cy)%1],-1).reshape(-1,2)
    from scipy.spatial import cKDTree
    t=cKDTree(p,boxsize=1.0000001); y,x=np.mgrid[0:n,0:n]/n
    d,i=t.query(np.stack([x,y],-1).reshape(-1,2).astype(np.float64),k=2)
    return d.reshape(n,n,2).astype(np.float32),i[:,0].reshape(n,n),len(p)
def main():
    N=2048
    # turf: neutral blades, tinted by vertex colour
    b=strokes(N,150000,14,34,3); g=noise(N,.6,20)
    c=.60+.36*nd.gaussian_filter(b,.6,mode='wrap')+.02*g
    dots=(noise(N,0,1)>3.1); dots=nd.maximum_filter(dots,3); c=np.where(dots,c*.55,c)
    save('turf',np.dstack([c,c*1.0,c*.96]),b,1.6,.92,ao=.6+.4*b)
    # natural grass
    b=strokes(N,170000,10,40,3); p=n01(noise(N,2.2,2,30))
    c=mix((.15,.20,.08),(.38,.45,.20),b)*(.85+.3*p[...,None]); c=mix(c,c*np.array([1.10,1.02,.9]),sm(p,.5,.9)); save('grass',c,b,1.8,.95,ao=.5+.5*b)
    # concrete floor
    a,f=noise(N,2.2,1),noise(N,.8,30); pits=sm(noise(N,1,60,300),2.6,3.2); cr=np.abs(noise(N,2.4,2,60)); crack=1-sm(cr,.0,.012)
    crack*=sm(noise(N,2.5,1,6),.7,1.1)
    c=.60+.035*a+.018*f-.12*pits-.2*crack; save('concrete',np.dstack([c*1.01,c,c*.965]),.4*f*.1-pits*.6-crack*.8+a*.05,2.2,.82+.04*a)
    # cast wall 3 m: panel joints + tie holes + streaks
    y,x=np.mgrid[0:N,0:N]/N
    j=np.minimum(np.abs((x*2+.5)%1-.5)/2,np.abs(y+0-.5)*1+.0); jl=1-sm(np.minimum(np.abs(((x*2+.5)%1)-.5)/2,np.abs(((y+.5)%1)-.5)),.0012,.0028)
    hx,hy=((x*4)%1-.5)/4,((y*4)%1-.5)/4; rr=np.hypot(hx,hy); hole=1-sm(rr,.0045,.006)
    st=noise(N,1.8,1,None,ax=1,ay=9)
    c=.63+.04*a+.03*st+.012*f-.16*jl-.3*hole-.1*pits; save('concwall',np.dstack([c*1.01,c,c*.97]),-jl-hole*3-pits*.5+f*.03,2.5,.8+.03*a)
    # asphalt
    d,i,m=voronoi(N,150,1,3); v=R.random(m)[i]; s=sm(d[...,1]-d[...,0],0,.003)
    c=.26+.10*v*s+.02*a+.01*f; save('asphalt',np.dstack([c,c,c*1.02]),s*(.5+.5*v),2.2,.88,ao=.7+.3*s)
    # paving, interlocking 20x10 herringbone-like running bond, tile 1.6 m
    def bricks(n,cx,cy,gap,seed,stag=.5):
        y,x=np.mgrid[0:n,0:n]/n; ry=y*cy; row=np.floor(ry).astype(int); rx=x*cx+(row%2)*stag; col=np.floor(rx).astype(int)%cx
        ex=np.minimum(rx%1,1-rx%1)/cx; ey=np.minimum(ry%1,1-ry%1)/cy; e=np.minimum(ex,ey)
        v=np.random.default_rng(seed).random((cy,cx))[row,col]; return sm(e,gap*.35,gap),v
    warp=noise(N,2,8,80)*.0
    s,v=bricks(N,8,16,.0045,5); c=mix((.30,.285,.26),mix((.52,.49,.46),(.63,.58,.53),v),s)*(1+.035*a+.05*f*.6)[...,None]
    save('paving',c,s*1.5+f*.06+v*.1,3,.85,ao=.6+.4*s)
    s,v=bricks(N,6,20,.005,6); c=mix((.62,.59,.54),mix((.46,.20,.13),(.66,.34,.22),v),s)*(1+.04*a+.07*f*.7)[...,None]
    save('brick',c,s*1.5+f*.08,3,.88,ao=.65+.35*s)
    # stone rubble wall, tile 2.4 m
    d,i,m=voronoi(N,7,.75,11,1.6); w=noise(N,2.0,6,60)*.0035; e=d[...,1]-d[...,0]+w; s=sm(e,.004,.022); v=R.random(m)[i]
    base=mix((.40,.385,.36),(.63,.60,.54),v); c=mix((.23,.22,.19),base,s)*(1+.07*a+.06*f)[...,None]
    moss=sm(noise(N,2,2,40),.7,1.8)*.55; c=mix(c,(.24,.29,.12),moss); dome=np.sqrt(np.clip(e/.07,0,1))
    save('stone',c,dome*6+f*.18+a*.3,3,.92,ao=.45+.55*s)
    # wood planks along u, 8 per tile (1.2 m)
    g1=noise(N,1.7,1,None,ax=14,ay=1); y8=y*8; pl=np.floor(y8).astype(int); v=R.random(8)[pl]
    for k in range(8): m0=pl==k; g1[m0]=np.roll(g1,k*337,1)[m0]
    e=np.minimum(y8%1,1-y8%1); s=sm(e,.015,.045); c=mix((.34,.21,.12),(.64,.45,.28),np.clip(n01(g1)*.75+v*.3,0,1)); c=mix((.07,.05,.03),c,s)
    save('wood',c,s*2+g1*.16,2.5,.68+.05*g1,ao=.5+.5*s)
    # clay roof tiles, tile 1.5 m: 6 columns, 4 courses
    cx=(x*6)%1; cy=(y*4)%1; prof=np.abs(np.sin(cx*np.pi))**.7; lap=cy; v=R.random((4,6))[np.floor(y*4).astype(int),np.floor(x*6).astype(int)]
    c=mix((.52,.22,.13),(.74,.38,.24),v)*(.55+.45*prof)[...,None]*(.72+.28*sm(cy,0,.12))[...,None]*(1+.05*a+.05*f)[...,None]
    save('rooftile',c,prof*22+lap*10,1.2,.85,ao=.5+.5*prof)
    # sand
    r1=np.sin((y*22+noise(N,3,1,8)*.5)*2*np.pi)*.5; f2=noise(N,.2,40); c=mix((.70,.60,.44),(.85,.76,.60),np.clip(.5+.1*r1+.13*f2+.12*a,0,1)); save('sand',c,r1*3+f2*.25,1.2,.95)
    n=1024
    a,f=noise(n,2.2,1),noise(n,.7,25); y,x=np.mgrid[0:n,0:n]/n
    c=.86+.018*a+.012*f; save('plaster',c,f*.25,1.6,.9)
    # trapezoidal sheet: 5 ribs / tile (1 m), ribs vertical (along v)
    t=(x*5)%1; h=sm(t,.08,.2)*(1-sm(t,.5,.62)); dirt=n01(noise(n,1.8,1,None,ax=1,ay=8)); c=.84-.08*(1-h)-.1*sm(dirt,.55,1)
    save('corrugated',c,h*9,1.5,.48+.1*dirt,ao=.75+.25*h)
    sp=n01(noise(n,1.2,8,120)); c=.66+.12*sp+.02*f; save('galv',np.dstack([c,c*1.005,c*1.02]),f*.05,1,.42+.15*sp,1)
    gr=noise(n,.1,60); c=.82+.05*gr; save('rubber',c,gr,1.0,.9)
    wv=np.sin(x*2*np.pi*128)*np.sin(y*2*np.pi*128); c=.90+.012*a+.01*wv; save('membrane',c,wv*.3+a*.4,1,.5)
    bk=noise(n,1.5,2,None,ax=1,ay=5); c=mix((.20,.15,.11),(.45,.37,.29),n01(bk)); save('bark',c,bk,2.2,.95)
    # chain link, 0.5 m tile, 10 diamonds, alpha
    n2=1024; u=np.mgrid[0:n2,0:n2]/n2; A=(u[1]+u[0])*10; B=(u[1]-u[0])*10
    da=np.abs((A+.5)%1-.5); db=np.abs((B+.5)%1-.5); w=.042; al=np.maximum(1-sm(da,w,w+.03),1-sm(db,w,w+.03)); h=np.maximum(np.sqrt(np.clip(1-(da/w/1.4)**2,0,1)),np.sqrt(np.clip(1-(db/w/1.4)**2,0,1)))
    save('chainlink',np.full((n2,n2),.85),h,5,.45,0,alpha=al)
    da=np.abs((u[1]*8+.5)%1-.5); db=np.abs((u[0]*8+.5)%1-.5); w=.018; al=np.maximum(1-sm(da,w,w+.02),1-sm(db,w,w+.02)); kn=1-sm(np.hypot(da,db),.03,.05)
    save('net',np.full((n2,n2),.9),al,2,.8,0,alpha=np.maximum(al,kn))
    foliage(); signs(); misc()
def leafcard(name,n,cnt,cols,size,shape,k=3):
    im=Image.new('RGBA',(n*2,n*2),(*[int(x*200) for x in cols[0]],0)); d=ImageDraw.Draw(im)
    for i in range(cnt):
        t=i/cnt; r=(1-t*.6)*n*.86*math.sqrt(random.random()); a=random.random()*6.283; cx,cy=n+r*math.cos(a),n+r*math.sin(a)
        dr=math.atan2(cy-n,cx-n)+random.uniform(-1,1); L=size*random.uniform(.7,1.2)*n; W=L*shape
        L=min(L,(n*.99-max(abs(cx-n),abs(cy-n)))) if max(abs(cx-n),abs(cy-n))+L>n*.99 else L
        if L<4: continue
        f=random.random(); q=.55+.6*t+random.uniform(-.1,.1); c=[int(255*min(1,(cols[0][j]*(1-f)+cols[1][j]*f)*q)) for j in range(3)]
        ca,sa=math.cos(dr),math.sin(dr); P=[]
        for s in np.linspace(0,1,9): P.append((s*L,W*.5*math.sin(math.pi*s**.8)))
        P=P+[(p[0],-p[1]) for p in P[::-1]]
        d.polygon([(cx+p[0]*ca-p[1]*sa,cy+p[0]*sa+p[1]*ca) for p in P],fill=(*c,255))
        d.line((cx,cy,cx+L*.9*ca,cy+L*.9*sa),fill=(*[min(255,int(v*1.25)) for v in c],255),width=2)
    im=im.resize((n,n),Image.LANCZOS); finish(name,im)
def finish(name,im,rough=.7):
    a=np.asarray(im,np.float32)/255; al=a[...,3]; c=a[...,:3]
    idx=nd.distance_transform_edt(al<.5,return_distances=False,return_indices=True); c=c[idx[0],idx[1]]  # bleed colour
    save(name,c,c.mean(-1)*4,1.2,rough,alpha=al)
def foliage():
    leafcard('leaf',1024,520,[(.40,.52,.20),(.62,.72,.32)],.17,.5)
    n=1024; im=Image.new('RGBA',(n*2,n*2),(40,70,30,0)); d=ImageDraw.Draw(im)   # spruce bough, stem at bottom (v=1)
    d.line((n,2*n,n,20),fill=(90,65,45,255),width=16)
    for i in range(19):
        t=i/19; y0=2*n-20-t*(2*n-80); L=(1-t)**.8*n*.92+30
        for sd in (-1,1):
            ex,ey=n+sd*L,y0-L*.55; d.line((n,y0,ex,ey),fill=(80,62,42,255),width=7)
            m=int(L/26)
            for k in range(m):
                s=k/m; px,py=n+(ex-n)*s,y0+(ey-y0)*s; nl=62*(1-s*.4)
                for q in (-1,1):
                    an=math.atan2(ey-y0,ex-n)+q*random.uniform(.55,1.0); f=random.uniform(.6,1.15)
                    d.line((px,py,px+nl*math.cos(an),py+nl*math.sin(an)),fill=(int(84*f),int(124*f),int(74*f),255),width=9)
    finish('spruce',im.resize((n,n),Image.LANCZOS))
    im=Image.new('RGBA',(512*2,n*2),(80,110,40,0)); d=ImageDraw.Draw(im)  # palm frond, base v=1
    for i in range(70):
        t=i/70; y0=2*n-60-t*(2*n-140); L=500*math.sin(math.pi*min(1,.12+t*.9))**.6
        for sd in (-1,1):
            f=random.uniform(.7,1.15); c=(int(92*f),int(122*f),int(48*f),255); ex,ey=512+sd*L*.97,y0-L*.75
            d.polygon([(512,y0-9),(512,y0+11),((512+ex)/2+0,(y0+ey)/2+13),(ex,max(ey,4))],fill=c)
    d.line((512,2*n,512,30),fill=(150,140,75,255),width=14); finish('palm',im.resize((512,n),Image.LANCZOS))
    N=1024; b=strokes(N,30000,14,30,7); p=n01(noise(N,2,3,40)); save('tea',mix((.08,.15,.03),(.36,.52,.13),b*(.7+.5*p)),b*5,1.5,.6,ao=.4+.6*b)
FD=os.path.expanduser('~/fonts/')
def font(k,s):
    p={'anton':'fontsource-anton-5.3.1/package/files/anton-latin-ext-400-normal.woff','barlow':'fontsource-barlow-condensed-5.3.1/package/files/barlow-condensed-latin-ext-700-normal.woff'}
    if k=='inter': return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',s)
    return ImageFont.truetype(FD+'fontsource-bangers-5.3.1/package/files/bangers-latin-400-normal.woff',s)
SIGNS=[('YILDIZ HALI SAHA','#0d5c2f','#ffffff'),('ANADOLU SPOR TESİSLERİ','#b3131b','#ffffff'),('SAHA KİRALAMA 7/24 AÇIK','#ffd400','#1a1a1a'),('BÜFE   ÇAY   TOST','#e85d04','#ffffff'),
('MARKET','#c1121f','#ffffff'),('ECZANE','#ffffff','#c1121f'),('SPOR SALONU','#14213d','#fca311'),('OTOPARK GİRİŞİ','#0353a4','#ffffff'),
('KUAFÖR','#2b2d42','#edf2f4'),('FIRIN & PASTANE','#6f4518','#ffe6a7'),('SOYUNMA ODALARI','#264653','#ffffff'),('KAFETERYA','#3d2b1f','#f4d58d'),
('GOL ENERJİ','#111111','#7CFC00'),('TARAFTAR ÇAY EVİ','#7f1d1d','#fde68a'),('KRAMPON DÜNYASI','#1d4ed8','#ffffff'),('USTA DÖNER','#facc15','#991b1b'),
('SERİN AYRAN','#e0f2fe','#075985'),('KARTAL LASTİK','#171717','#f97316'),('MAVİ DENİZ OTEL','#0891b2','#ffffff'),('YAYLA ÇAYI','#14532d','#fef9c3'),
('SAHİL ARENA','#0e7490','#fef3c7'),('YAYLA SPOR KULÜBÜ','#7c2d12','#ffffff'),('KAFES 5v5','#0a0a0a','#f472b6'),('BALON ARENA','#f8fafc','#1e40af'),
('ÇATI ARENA','#0f172a','#38bdf8'),('ÖRNEK ORTAOKULU','#f8fafc','#b91c1c'),('KAPALI SAHA','#1e293b','#fbbf24'),('İKİZ SAHALAR','#166534','#fde047'),
('ŞEHİR STADYUMU','#991b1b','#ffffff'),('LÜTFEN KRAMPONLA GİRİNİZ','#fde047','#111111'),('ÇIKIŞ','#15803d','#ffffff'),('SAĞLIK KABİNİ','#ffffff','#dc2626')]
def signs():
    im=Image.new('RGB',(2048,2048))
    for i,(t,bg,fg) in enumerate(SIGNS):
        c=Image.new('RGB',(1024,128),bg); d=ImageDraw.Draw(c); s=92
        while True:
            fo=font('inter',s); b=d.textbbox((0,0),t,font=fo)
            if b[2]-b[0]<880: break
            s-=4
        if i%3==0: d.polygon([(0,0),(50,0),(20,128),(0,128)],fill=fg); d.polygon([(1024,0),(974,0),(1004,128),(1024,128)],fill=fg)
        if i%3==1: d.rectangle((0,116,1024,128),fill=fg)
        d.text((512-(b[2]+b[0])/2,62-(b[3]+b[1])/2),t,font=fo,fill=fg); im.paste(c,((i%2)*1024,(i//2)*128))
    im.save(OUT+'signs_c.jpg',quality=94,subsampling=0)
def misc():
    # Turkish flag (3:2, statutory geometry with G = height)
    G=1024; W=int(G*1.5); im=Image.new('RGB',(W*2,G*2),(227,10,23)); d=ImageDraw.Draw(im); g=G*2
    def ci(cx,r,c): d.ellipse((cx-r,g/2-r,cx+r,g/2+r),fill=c)
    ci(.5*g,.25*g,'white'); ci(.5625*g,.2*g,(227,10,23)); sx=.5625*g-.2*g+g/3+.125*g
    P=[]
    for k in range(10):
        r=.125*g*(1 if k%2==0 else .381966); an=math.pi+k*math.pi/5; P.append((sx+r*math.cos(an),g/2+r*math.sin(an)))
    d.polygon(P,fill='white'); im.resize((W//2,G//2),Image.LANCZOS).save(OUT+'flag_c.jpg',quality=94)
    im=Image.new('RGB',(1024,512),(6,8,10)); d=ImageDraw.Draw(im)
    def cen(t,x,y,s,c): f=font('inter',s); d.text((x,y),t,font=f,fill=c,anchor='mm')
    cen('EV SAHİBİ',230,70,54,(255,190,40)); cen('MİSAFİR',800,70,54,(255,190,40)); cen('3',230,270,280,(255,60,40)); cen('2',800,270,280,(255,60,40)); cen('67:42',512,440,100,(90,255,120)); cen(':',512,250,200,(255,60,40))
    a=np.asarray(im,np.float32)/255; y,x=np.mgrid[0:512,0:1024]; m=((x%4<3)&(y%4<3))*.75+.25; sv(a*m[...,None],'score_c.jpg',94)
    # murals 4096x512: four 1024 strips
    pal=['#ff2e63','#08d9d6','#f9ed69','#7b2cbf','#ff7b00','#38b000','#00b4d8','#ffffff']
    im=Image.new('RGB',(4096,512),'#2a2d34'); 
    for w,(t,c1,c2) in enumerate([('GOOOL!',0,2),('MAHALLE',1,3),('SOKAK',4,6),('KAFES',5,0)]):
        c=Image.new('RGB',(1024,512),['#22223b','#f2e9e4','#1b4332','#ffb703'][w]); d=ImageDraw.Draw(c)
        for i in range(60):
            x,y,r=random.random()*1024,random.random()*512,random.uniform(10,130); d.ellipse((x-r,y-r,x+r,y+r),fill=pal[random.randrange(7)]) if i%3 else d.line((x,y,x+r*3,y-r*2),fill=pal[random.randrange(8)],width=int(r/4)+4)
        c=c.filter(ImageFilter.GaussianBlur(3)); d=ImageDraw.Draw(c); s=300
        while True:
            fo=font('bangers',s); b=d.textbbox((0,0),t,font=fo,stroke_width=16)
            if b[2]-b[0]<930: break
            s-=8
        x,y=512-(b[2]+b[0])/2,256-(b[3]+b[1])/2
        for k in range(26,0,-2): d.text((x+k,y+k),t,font=fo,fill='#111111',stroke_width=16,stroke_fill='#111111')
        d.text((x,y),t,font=fo,fill=pal[c1],stroke_width=16,stroke_fill='#0a0a0a')
        ov=Image.new('L',(1024,512),0); do=ImageDraw.Draw(ov); do.text((x,y),t,font=fo,fill=255); gr=np.linspace(0,1,512)[:,None]*np.asarray(ov)/255
        ca=np.asarray(c,np.float32); from PIL import ImageColor; ca=ca*(1-gr[...,None])+np.array(ImageColor.getrgb(pal[c2]))*gr[...,None]; c=Image.fromarray(ca.astype(np.uint8)); d=ImageDraw.Draw(c)
        for i in range(24):
            x0=random.randrange(60,960); y0=random.randrange(330,430); d.line((x0,y0,x0,y0+random.randrange(20,80)),fill=pal[random.choice([c1,c2])],width=5)
        im.paste(c,(w*1024,0))
    gr=noise(1024,1,4); a=np.asarray(im,np.float32)/255; a*=(1+.035*np.tile(gr[:512],(1,4)))[...,None]; sv(a,'mural_c.jpg',93)
if __name__=='__main__': main()
