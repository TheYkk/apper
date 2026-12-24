"""COSMO KRAIT: invented arcade game. Serpent artwork, logo, pixel art screen."""
import sys,os; sys.path.insert(0,os.path.expanduser("~/kit"))
from propkit import *
from propkit import _fbm
C_=math.cos; S_=math.sin
def catmull(p,n=60):
    p=[p[0]]+list(p)+[p[-1]]; o=[]
    for i in range(1,len(p)-2):
        a,b,c,d=[np.array(q,float) for q in p[i-1:i+3]]
        for k in range(n): t=k/n; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[p[-2]])
def krait(a,pts,r0,r1,cols=('#16c7b0','#0a4a5e','#ffd23b'),ol='#090414',seed=1,head=True,hs=1.):
    """painted serpent: many shaded discs along a spline, banded scales, belly plates, then the head"""
    P=catmull(pts); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; L=d[-1]; step=r1*.11; s=np.arange(0,L,step); X=np.interp(s,d,P[:,0]);Y=np.interp(s,d,P[:,1]); R=r0+(r1-r0)*np.minimum(1,(s/L)*1.6)**.8
    T=np.arctan2(np.gradient(Y),np.gradient(X)); k=a.k; hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float); A,B,G=map(hx,cols); D=a.d; cc=lambda c:tuple(int(np.clip(v,0,255)) for v in c)+(255,)
    seg=int(r1*6.2/step)                       # draw in chunks so a coil outlines the coil below it
    for c0 in range(0,len(s),seg//2):
        I=range(c0,min(c0+seg//2+2,len(s)))
        for i in I: q=R[i]*1.13; D.ellipse([(X[i]-q)*k,(Y[i]-q)*k,(X[i]+q)*k,(Y[i]+q)*k],fill=ol)
        for i in range(max(0,c0-2),min(c0+seg//2+2,len(s))):
            r=R[i]; band=(s[i]/(r1*1.5))%1; base=A if band>.42 else B; nx,ny=-S_(T[i]),C_(T[i]); 
            if ny<0: nx,ny=-nx,-ny               # n points down = belly side
            for f,q,sh in((.0,1.,.62),(-.10,.88,.95),(-.20,.72,1.12),(-.34,.50,1.22),(-.46,.26,1.55)): D.ellipse([(X[i]+nx*r*f-r*q)*k,(Y[i]+ny*r*f-r*q)*k,(X[i]+nx*r*f+r*q)*k,(Y[i]+ny*r*f+r*q)*k],fill=cc(base*sh+(30 if sh>1.4 else 0)))
        for i in range(c0,min(c0+seg//2,len(s)),max(1,int(.33*r1/step))):
            r=R[i]; nx,ny=-S_(T[i]),C_(T[i]); tx,ty=C_(T[i]),S_(T[i])
            if ny<0: nx,ny=-nx,-ny
            w=r*.13; q=[(X[i]+nx*r*u+tx*v,Y[i]+ny*r*u+ty*v) for u,v in((.50,-w),(.50,w),(.97,w*.8),(.97,-w*.8))]; a.poly(q,cc(G*.92)); a.line([q[1],q[2]],'#7a4a10',r*.03)
            for j,u in enumerate((-.55,-.25,.05,.32)):
                o=(j%2)*.5*.33*r1; cx,cy=X[i]+nx*r*u+tx*o,Y[i]+ny*r*u+ty*o; e=r*.13; a.poly([(cx-tx*e,cy-ty*e),(cx-nx*e*.7,cy-ny*e*.7),(cx+tx*e,cy+ty*e),(cx+nx*e*.7,cy+ny*e*.7)],(255,255,255,255) if (i//3+j)%13==0 else cc((A if ((s[i]/(r1*1.5))%1)>.42 else B)*(1.45-.35*u)))
    if not head: return
    x,y=X[-1],Y[-1]; z=r1*1.35*hs; f=1 if C_(T[-1])>=0 else -1; H=lambda q:[(x+f*u*z,y+v*z) for u,v in q]
    a.poly(H([(-1.1,-.85),(-.2,-1.35),(.9,-1.18),(1.9,-.62),(2.12,-.25),(1.95,.02),(.7,.10),(1.65,.98),(1.35,1.30),(.3,1.22),(-.75,1.0),(-1.2,.3)]),ol)
    a.poly(H([(-.9,-.75),(-.15,-1.20),(.85,-1.05),(1.78,-.55),(1.95,-.26),(1.82,-.10),(.55,-.05),(.2,.22),(-.5,.85),(-1.0,.25)]),cc(A)); a.poly(H([(-.6,-.72),(-.05,-1.08),(.8,-.95),(1.6,-.52),(.6,-.60),(-.3,-.35)]),cc(A*1.45+20)); a.poly(H([(-.75,.55),(.2,.22),(.52,.12),(1.42,.98),(1.25,1.15),(.35,1.06),(-.5,.90)]),cc(B*1.25)); a.poly(H([(.0,.72),(.6,.55),(1.42,1.0),(1.25,1.15),(.35,1.06)]),cc(G))
    a.poly(H([(.25,.16),(.6,-.02),(1.80,-.06),(1.05,.38),(1.35,.90),(.55,.22)]),'#8a0f2e'); a.poly(H([(.55,.12),(1.2,.02),(.95,.25),(1.10,.6),(.65,.24)]),'#ff3b5c')
    for u in(1.62,1.18): a.poly(H([(u-.11,-.10),(u+.10,-.12),(u-.13,.50)]),ol); a.poly(H([(u-.08,-.08),(u+.07,-.10),(u-.11,.43)]),'#fffbe8')
    a.poly(H([(1.18,.88),(1.36,1.02),(1.30,.62)]),'#fffbe8')
    tg=[(x+f*z*(1.1+t*1.9),y+z*(.35+.22*S_(t*5)+t*.25)) for t in np.linspace(0,1,14)]; a.line(tg,ol,z*.16); a.line(tg,'#ff3b5c',z*.09); e=tg[-1]; [a.line([e,(e[0]+f*z*.4,e[1]+q*z)],'#ff3b5c',z*.07) for q in(-.22,.26)]
    a.poly(H([(.15,-.75),(.72,-.72),(.98,-.42),(.45,-.36)]),ol); a.poly(H([(.24,-.69),(.70,-.66),(.88,-.45),(.46,-.42)]),'#ffe23a'); a.poly(H([(.56,-.67),(.64,-.66),(.66,-.43),(.58,-.43)]),'#c01020'); a.poly(H([(.05,-.92),(.8,-.86),(1.1,-.52),(.75,-.72)]),ol)
def space(w,h,ppm,seed=1,hor=None):
    a=grad(w,h,[(0,'#0a0424'),(.35,'#3a0a5c'),(.62,'#b01a6e'),(.80,'#ff5a3c'),(1,'#ffb347')],ppm) if hor is None else grad(w,h,[(0,'#07031c'),(.30*hor*1.6,'#2c0850'),(.62*hor*1.6 if .62*hor*1.6<hor else hor*.8,'#8c1468'),(hor,'#ff5a3c'),(min(hor+.001,1),'#120428'),(1,'#050210')],ppm)
    r=np.random.default_rng(seed); q=min(w,h)
    for i in range(int(150)): x,y=r.uniform(0,w),r.uniform(0,h*(hor or .7)); s=q*r.choice([.0012,.002,.0032],p=[.6,.3,.1]); a.circ(x,y,s,r.choice(['#ffffff','#bfe8ff','#ffd8f4']))
    for i in range(7): x,y=r.uniform(0,w),r.uniform(0,h*(hor or .6)); s=q*r.uniform(.012,.028); a.poly([(x,y-s),(x+s*.09,y-s*.09),(x+s,y),(x+s*.09,y+s*.09),(x,y+s),(x-s*.09,y+s*.09),(x-s,y),(x-s*.09,y-s*.09)],'#ffffff')
    return a
def planet(a,cx,cy,r,c0,c1,ring=True):
    k=a.k; n=int(2*r*k); yy,xx=np.mgrid[0:n,0:n]/n*2-1; rr=np.hypot(xx,yy); l=np.clip(.25+.95*(-.55*xx-.6*yy+.35*np.sqrt(np.clip(1-rr**2,0,1))),0,1.2); b=.5+.5*np.sin((yy+.18*xx+.05*np.sin(xx*7))*15); h=lambda q:np.array([int(q[i:i+2],16) for i in(1,3,5)],float)
    c=(h(c0)*b[...,None]+h(c1)*(1-b[...,None]))*l[...,None]+np.array([60,0,90])*.35; g=np.dstack([np.clip(c,0,255),np.clip((1-rr)*n/2,0,1)*255]).astype(np.uint8); G=Image.fromarray(g)
    def rg(a0,a1):
        for q,w,cl in((1.75,.16,'#ffd8a0'),(1.5,.12,'#ff9ad0'),(1.98,.05,'#ffffff')):
            p=[(cx+r*q*C_(t)*C_(-.35)-r*q*.28*S_(t)*S_(-.35),cy+r*q*C_(t)*S_(-.35)+r*q*.28*S_(t)*C_(-.35)) for t in np.linspace(a0,a1,60)]; a.line(p,cl,r*w)
    if ring: rg(math.pi,2*math.pi)
    a.im.alpha_composite(G,(max(int((cx-r)*k),0),max(int((cy-r)*k),0)))
    if ring: rg(0,math.pi)
def gridfloor(a,w,y0,h,cx,c='#ff4fd8',n=15):
    for i in range(-n*2,n*2+1): a.line([(cx+i*w*.02,y0),(cx+i*w*.16,h)],c,w*.0032)
    y=y0; s=(h-y0)*.018
    while y<h: a.line([(0,y),(w,y)],c,w*.0032*min(3,.6+(y-y0)/(h-y0)*2)); y+=s; s*=1.38
def ship(a,x,y,z,rot=0):
    R=lambda q:[(x+z*(u*C_(rot)-v*S_(rot)),y+z*(u*S_(rot)+v*C_(rot))) for u,v in q]
    a.poly(R([(-1.25,0),(-2.6,-.16),(-3.4,0),(-2.6,.16)]),'#ffd23b'); a.poly(R([(-1.25,0),(-2.0,-.09),(-2.5,0),(-2.0,.09)]),'#ffffff')
    a.poly(R([(2.1,0),(.5,-.42),(-.6,-1.35),(-1.25,-1.4),(-.95,-.45),(-1.35,-.3),(-1.35,.3),(-.95,.45),(-1.25,1.4),(-.6,1.35),(.5,.42)]),'#0a0418'); a.poly(R([(1.9,0),(.5,-.33),(-.55,-1.2),(-1.05,-1.25),(-.8,-.38),(-1.2,-.22),(-1.2,0)]),'#f4f6ff'); a.poly(R([(1.9,0),(.5,.33),(-.55,1.2),(-1.05,1.25),(-.8,.38),(-1.2,.22),(-1.2,0)]),'#9aa6d8'); a.poly(R([(.95,0),(.35,-.18),(-.25,0),(.35,.18)]),'#16c7ff'); a.poly(R([(-.5,-1.1),(-.9,-1.18),(-.75,-.6),(-.35,-.6)]),'#ff2f6e'); a.poly(R([(-.5,1.1),(-.9,1.18),(-.75,.6),(-.35,.6)]),'#c01858')
def logo(w,h,ppm,two=True):
    a=Art(w,h,ppm); fo=f2('RacingSansOne'); lines=(('COSMO',.30,.40),('KRAIT',.70,.60)) if two else (('COSMO KRAIT',.5,.70),)
    for tx,cy,sz in lines:
        size=h*sz*.74; W=font(fo,200).getlength(tx)/200*size*1.35; size*=min(1,w*.92/W); f=font(fo,int(size*ppm*1.35)); cx=w/2*ppm; y=cy*h*ppm; q=size*ppm
        for i in range(int(q*.16),0,-max(1,int(q*.01))): a.d.text((cx+i*.55,y+i),tx,fill='#4a0a60',font=f,anchor='mm',stroke_width=int(q*.055),stroke_fill='#4a0a60')
        a.d.text((cx,y),tx,fill='#0a0418',font=f,anchor='mm',stroke_width=int(q*.075),stroke_fill='#0a0418'); a.d.text((cx,y),tx,fill='#ffffff',font=f,anchor='mm',stroke_width=int(q*.035),stroke_fill='#ffffff')
        m=Image.new('L',a.im.size,0); ImageDraw.Draw(m).text((cx,y),tx,fill=255,font=f,anchor='mm'); H=a.im.height; p=(np.arange(H)-(y-q*.5))/q; st=[(0,'#fff7a8'),(.38,'#ffd23b'),(.52,'#ff7a1e'),(.54,'#5a0a4a'),(.62,'#d0186a'),(1,'#ff9ad8')]
        c=np.stack([np.interp(p,[s[0] for s in st],[int(s[1][i:i+2],16) for s in st]) for i in(1,3,5)],-1); g=Image.fromarray(np.broadcast_to(c[:,None],(H,a.im.width,3)).astype(np.uint8)); a.im.paste(g,(0,0),m); a.d=ImageDraw.Draw(a.im)
    return a.im
def paste(a,im,x,y,w,rot=0):
    g=im.resize((int(w*a.k),int(w*a.k*im.height/im.width)),Image.LANCZOS); g=g.rotate(rot,expand=True,resample=Image.BICUBIC) if rot else g; X=int(x*a.k-g.width/2);Y=int(y*a.k-g.height/2); L=Image.new('RGBA',a.im.size,(0,0,0,0)); L.paste(g,(X,Y)); a.im.alpha_composite(L)
def sideart(flip=False):
    """870 x 1745 mm, front of the cabinet at the left"""
    a=space(870,1745,2.6,4,.66); planet(a,655,235,112,'#ff9a5c','#a02a8c'); gridfloor(a,870,1152,1745,430)
    a.circ(430,1150,0,'#fff')
    for i,c in enumerate(('#ff3c78','#ff6a4a','#ff9a3c','#ffd23b')): a.d.pieslice([(430-250+i*34)*2.6,(1152-250+i*34)*2.6,(430+250-i*34)*2.6,(1152+250-i*34)*2.6],180,360,fill=c)
    for i in range(6): a.rect(150,1150-14-i*27,560,3+(5-i)*2.4,'#8c1468' if i>2 else '#ff5a3c')
    krait(a,[(900,1420),(690,1500),(420,1440),(190,1330),(230,1130),(480,1090),(700,1010),(690,830),(470,790),(345,715),(330,570),(425,500)],26,72,seed=2,hs=1.0)
    ship(a,600,668,34,-2.8)
    if flip: a.im=a.im.transpose(Image.FLIP_LEFT_RIGHT); a.d=ImageDraw.Draw(a.im)
    paste(a,logo(700,330,2.6),470 if not flip else 400,1590,620,4); return a.im
def marquee():
    a=space(634,186,8,9,None); planet(a,560,45,34,'#ff9a5c','#a02a8c'); gridfloor(a,634,150,186,317)
    krait(a,[(-20,150),(40,165),(95,130),(60,90),(25,60),(60,34),(104,52)],9,19,hs=.95); ship(a,555,120,13,-2.75); [a.line([(520-i*24,108-i*9),(508-i*24,103.5-i*9)],'#9dfcff',3) for i in range(3)]
    paste(a,logo(400,120,8,False),322,88,372); a.text(322,160,'ONE SERPENT  -  NINE GALAXIES  -  NO MERCY',9.5,'#ffffff',f2('Audiowide')); return a.im
def pixscreen():
    """320 x 240 game screen, nearest upscaled with scanlines and a phosphor mask"""
    im=Image.new('RGB',(320,240),(6,3,22)); d=ImageDraw.Draw(im); r=np.random.default_rng(5); f8=ImageFont.truetype(F2+'/PressStart2P.ttf',8); T=lambda x,y,s,c,an='la':d.text((x,y),s,fill=c,font=f8,anchor=an)
    d.fontmode='1'
    for i in range(110): x,y=r.integers(0,320),r.integers(16,226); d.point((x,y),fill=[(255,255,255),(110,130,220),(200,110,220)][i%3])
    for i in range(26,0,-1): d.ellipse([236-i,150-i,236+i,150+i],fill=(60+i*3,20+i,90+i*2))
    for y in range(126,176,5): d.line([(214,y),(258,y+3)],fill=(150,60,150))
    d.ellipse([196,143,276,157],outline=(255,190,120)); 
    # enemies: 11x8 bitmaps
    sp={0:['01000000010','00100100100','00011111000','11111111111','00110101100','11111111111','00101110100','01000100010','10000000001'],1:['0011111100','0111111110','1100110011','1100110011','1111001111','0110110110','0101010100','0001010000'],2:['1000000001','1100110011','0110110110','0011111100','0111001110','1100000011','0100000010']}
    for ry,(k,c) in enumerate(((2,(255,80,200)),(0,(80,255,190)),(0,(80,255,190)),(1,(255,200,60)))):
        for i in range(9):
            if (ry,i) in((3,2),(3,3),(2,3),(3,7),(1,8)): continue
            for v,row in enumerate(sp[k]): [d.point((22+i*22+u,30+ry*15+v),fill=c) for u,b in enumerate(row) if b=='1']
    # krait boss sweeping down
    p=catmull([(318,40),(270,60),(290,96),(250,112),(200,104),(170,130),(130,128),(118,150)],14)
    for i in range(0,len(p),3): x,y=p[i]; q=8 if i>12 else 5; c=[(20,200,176),(10,80,96)][(i//3)%2]; d.rectangle([x-q,y-q,x+q,y+q],fill=(6,3,22)); d.rectangle([x-q+1,y-q+1,x+q-1,y+q-1],fill=c); d.rectangle([x-q+2,y-q+2,x-1,y-1],fill=tuple(min(255,int(v*1.4)+25) for v in c)); d.rectangle([x-2,y+q-3,x+2,y+q-1],fill=(255,210,60))
    x,y=p[-1]; d.polygon([(x-12,y-9),(x+10,y-9),(x+13,y+2),(x+5,y+13),(x-7,y+13),(x-15,y+2)],fill=(20,220,180)); d.rectangle([x-9,y-3,x-4,y+1],fill=(255,240,80)); d.rectangle([x+3,y-3,x+8,y+1],fill=(255,240,80)); d.rectangle([x-7,y-2,x-6,y+1],fill=(200,0,30)); d.rectangle([x+5,y-2,x+6,y+1],fill=(200,0,30)); d.polygon([(x-5,y+12),(x-2,y+12),(x-4,y+19)],fill=(255,255,255)); d.polygon([(x+3,y+12),(x+6,y+12),(x+4,y+19)],fill=(255,255,255))
    for (ex,ey) in((71,82),(180,84)): 
        for k in range(14): an=k*.449; q=9 if k%2 else 5; d.line([(ex,ey),(ex+q*C_(an),ey+q*S_(an))],fill=[(255,240,120),(255,120,40),(255,255,255)][k%3])
    # player
    sx,sy=104,204
    for v,row in enumerate(('000001100000','000001100000','000011110000','000011110000','100111111001','101111111101','111122221111','111122221111','110111111011','100011110001')): [d.point((sx+u,sy+v),fill={'1':(230,240,255),'2':(40,190,255)}[b]) for u,b in enumerate(row) if b!='0']
    d.rectangle([sx+4,sy+10,sx+7,sy+13],fill=(255,160,40)); [d.rectangle([sx+5,sy-14-i*22,sx+6,sy-6-i*22],fill=(120,255,255)) for i in range(2)]; [d.rectangle([x_,y_,x_+1,y_+5],fill=(255,80,120)) for x_,y_ in((60,120),(150,176),(205,140))]
    d.rectangle([0,0,319,15],fill=(20,6,50)); T(6,4,'1UP 048350','#ffffff'); T(160,4,'HI 991200','#ffd23b','ma'); T(314,4,'2UP 000000','#8088c0','ra'); d.rectangle([0,226,319,239],fill=(20,6,50)); T(6,229,'STAGE 07','#50ffc0'); [d.polygon([(100+i*13,236),(104+i*13,228),(108+i*13,236)],fill=(230,240,255)) for i in range(3)]; T(314,229,'TOKENS 02','#ff50c8','ra'); T(160,190,'WARNING! BOSS NEAR','#ff4040','ma')
    a=np.asarray(im.resize((1920,1440),Image.NEAREST)).astype(f32); y=np.arange(1440)%6/6; a*=(.42+.58*np.sin(np.pi*(y+.08))**1.3)[:,None,None]*1.25; x=np.arange(1920)%6; m=np.ones((1920,3),f32)*.80; m[x<2,0]=1.12; m[(x>=2)&(x<4),1]=1.12; m[x>=4,2]=1.12; a*=m[None]; b=np.asarray(im.resize((240,180)).filter(ImageFilter.GaussianBlur(3)).resize((1920,1440),Image.BICUBIC)).astype(f32); a=a+b*.45
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
if __name__=='__main__':
    W=Image.new('RGB',(1900,1300),'#777'); s=sideart(); s.thumbnail((640,1290)); W.paste(s,(0,0),s); m=marquee(); m.thumbnail((1230,400)); W.paste(m,(660,0),m); p=pixscreen(); p.thumbnail((1200,900)); W.paste(p,(660,380),p); W.save('/tmp/art2.png')
