"""invented product and brand artwork for the vending machine"""
import sys,os; sys.path.insert(0,os.path.expanduser("~/kit"))
from propkit import *
from propkit import _fbm
C_=math.cos; S_=math.sin
def burst(a,cx,cy,r0,r1,n,c0):
    for i in range(n):
        q=2*math.pi*i/n; w=math.pi/n; a.poly([(cx+r0*C_(q-w*.5),cy+r0*S_(q-w*.5)),(cx+r1*C_(q-w*.5),cy+r1*S_(q-w*.5)),(cx+r1*C_(q+w*.5),cy+r1*S_(q+w*.5)),(cx+r0*C_(q+w*.5),cy+r0*S_(q+w*.5))],c0)
def star(a,cx,cy,r,c,n=5,k=.45,rot=0):
    a.poly([(cx+(r if i%2==0 else r*k)*S_(math.pi*i/n+rot),cy-(r if i%2==0 else r*k)*C_(math.pi*i/n+rot)) for i in range(2*n)],c)
def tw(f,txt,size): return font(f,200).getlength(txt)/200*size*1.35
def tilt(a,txt,cx,cy,size,fill,f,ol,lw,ang,shadow=None,mw=None):
    if mw: size=min(size,size*(mw-lw*2)/tw(f,txt,size))
    fo=font(f,int(size*a.k*1.35)); W=int(fo.getlength(txt)+lw*a.k*4); H=int(size*a.k*2.6); g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g)
    if shadow: d.text((W/2+.9*a.k,H/2+.9*a.k),txt,fill=shadow,font=fo,anchor='mm',stroke_width=int(lw*a.k),stroke_fill=shadow)
    d.text((W/2,H/2),txt,fill=fill,font=fo,anchor='mm',stroke_width=int(lw*a.k),stroke_fill=ol); g=g.rotate(ang,expand=True,resample=Image.BICUBIC); a.im.alpha_composite(g,(max(int(cx*a.k-g.width/2),0),max(int(cy*a.k-g.height/2),0)))
def chips(a,cx,cy,s,seed,cols=('#f2c14a','#e0a02c','#f7d778')):
    r=np.random.default_rng(seed)
    for i in range(9):
        x=cx+r.normal()*s*.9; y=cy+r.normal()*s*.42; q=r.uniform(0,3.1); L=Image.new('RGBA',(int(s*1.9*a.k),int(s*1.5*a.k)),(0,0,0,0)); d=ImageDraw.Draw(L); w,h=L.size
        d.ellipse([w*.08,h*.12,w*.96,h*.92],fill='#00000050'); d.ellipse([w*.05,h*.06,w*.92,h*.85],fill='#a86a14'); d.ellipse([w*.07,h*.07,w*.90,h*.80],fill=cols[i%3]); d.arc([w*.2,h*.2,w*.8,h*.7],200,330,fill='#fff0b0',width=max(2,int(w*.03)))
        for k in range(14): u=r.uniform(.2,.8);v=r.uniform(.2,.7); e=w*.012; d.ellipse([w*u-e,h*v-e,w*u+e,h*v+e],fill='#7e3d0c')
        L=L.rotate(math.degrees(q),expand=True,resample=Image.BICUBIC); a.im.alpha_composite(L,(max(int(x*a.k-L.width/2),0),max(int(y*a.k-L.height/2),0)))
def bagart(name,sub,c0,c1,acc,seed,f=f2('Bangers'),kind='chips',tag='CRUNCH!'):
    a=grad(114,152,[(0,c1),(.18,c0),(.62,c0),(1,c1)],10); burst(a,57,62,8,130,18,acc+'38' if len(acc)==7 else acc)
    a.im=Image.alpha_composite(grad(114,152,[(0,c1),(.18,c0),(.62,c0),(1,c1)],10).im,a.im); a.d=ImageDraw.Draw(a.im)
    a.d.ellipse([60,820,1080,1330],fill=c1)
    if kind=='chips': chips(a,57,106,20,seed)
    elif kind=='pop':
        r=np.random.default_rng(seed)
        for i in range(26): 
            x=57+r.normal()*20; y=107+r.normal()*9
            for k in range(5): q=r.uniform(4,6.5); X=x+r.normal()*3.4; Y=y+r.normal()*3.4; a.circ(X+.5,Y+.6,q,'#c79a4a'); a.circ(X,Y,q,('#fff3cf','#ffe9a8','#fffaf0')[k%3])
    elif kind=='cookie':
        for x,y,r_ in((38,108,17),(74,112,19),(56,98,17)):
            a.circ(x+1,y+1.5,r_,'#00000060'); a.circ(x,y,r_,'#8a4d1c'); a.circ(x-.6,y-.8,r_*.94,'#c07c36'); q=np.random.default_rng(int(x))
            for k in range(11): an=q.uniform(0,6.28); z=q.uniform(0,.75)*r_; a.circ(x+z*C_(an),y+z*S_(an),q.uniform(1.2,2.6),'#3b1a0a')
    elif kind=='nut':
        q=np.random.default_rng(seed)
        for k in range(17):
            x=57+q.normal()*22; y=107+q.normal()*9; g=Image.new('RGBA',(170,100),(0,0,0,0)); d=ImageDraw.Draw(g); d.ellipse([4,14,96,92],fill='#8f5a22'); d.ellipse([72,14,164,92],fill='#8f5a22'); d.ellipse([8,12,92,84],fill='#d79a50'); d.ellipse([76,12,158,84],fill='#d08f44'); g=g.rotate(q.uniform(0,180),expand=True); a.im.alpha_composite(g,(int(x*10-g.width/2),int(y*10-g.height/2)))
    elif kind=='gum':
        q=np.random.default_rng(seed)
        for k in range(40): x=57+q.normal()*22; y=107+q.normal()*9; c=('#ff3b5c','#ffd23b','#3bd36b','#38a7ff','#ff8a2b')[k%5]; a.circ(x+.6,y+.8,5,'#00000050'); a.circ(x,y,5,c); a.circ(x-1.6,y-1.8,1.4,'#ffffffb0')
    tilt(a,name,57,48,min(27,150/len(name)),'#ffffff',f,'#1a1020',2.4,6,acc,mw=100)
    a.rect(26,66,62,10,acc,r=2); a.text(57,71.2,sub,6.2,'#1a1020')
    star(a,95,24,13,'#ffe23a',12,.78); a.text(95,24,tag,4.6,'#c01020')
    a.text(20,136,'150 g',5.5,'#ffffff'); a.text(88,136,'NET WT 5.3 OZ',4,'#ffffff',MED); a.rect(0,0,114,7,c1); a.rect(0,145,114,7,c1); return a.im
def bagback(c0,c1,name,seed):
    a=grad(114,152,[(0,c1),(.5,c0),(1,c1)],8); a.text(57,20,name,11,'#fff'); a.rect(12,32,56,70,'#f4f2ea'); a.text(40,38,'NUTRITION',6,'#111')
    for i in range(9): a.text(15,46+i*6,('Energy','Fat','Saturates','Carbs','Sugars','Fibre','Protein','Salt','Iron')[i],4,'#111',MED,'lm'); a.text(65,46+i*6,str((seed*(i+3)*7)%60)+' g',4,'#111',MED,'rm'); a.line([(14,49+i*6),(66,49+i*6)],'#111',.2)
    barcode(a,74,60,30,24,seed); a.text(57,116,'Best before: see seal. Store cool and dry.',4,'#fff',MED); return a.im
def barart(name,c0,c1,txt,seed):
    a=grad(54,128,[(0,c1),(.5,c0),(1,c1)],12); a.poly([(0,30),(54,10),(54,98),(0,118)],c1); a.poly([(0,34),(54,14),(54,94),(0,114)],c0)
    g=Image.new('RGBA',(int(100*12),int(30*12)),(0,0,0,0)); b=Art.__new__(Art); b.k=12; b.im=g; b.d=ImageDraw.Draw(g); outline(b,50,15,name,min(15,72/tw(f2('Bungee'),name,1)),txt,f2('Bungee'),c1,1.3,shadow='#00000090'); g=g.rotate(90,expand=True,resample=Image.BICUBIC); g=g.rotate(-0,expand=True); a.im.alpha_composite(g,(int(27*12-g.width/2),int(64*12-g.height/2)))
    a.text(27,14,'CHOCO BAR',5,'#fff',MED); a.text(27,117,'45 g',5,'#fff'); [a.rect(0,y+k*1.6,54,.7,'#ffffff50') for y in(1,119) for k in range(5)]; return a.im
def canart(kind):
    a={'cola':lambda:grad(200,120,[(0,'#7d0a14'),(.5,'#c5101f'),(1,'#7d0a14')],8),'lime':lambda:grad(200,120,[(0,'#0a6a34'),(.55,'#39b54a'),(1,'#c8e23a')],8),'oran':lambda:grad(200,120,[(0,'#d64a00'),(.5,'#ff8a14'),(1,'#ffc22e')],8),'ener':lambda:grad(200,120,[(0,'#0a0b12'),(.6,'#1a1d2c'),(1,'#0a0b12')],8)}[kind]()
    nm={'cola':'KOLVO','lime':'ZIPPLE','oran':'SUNZO','ener':'VOLTRA'}[kind]; fo={'cola':f2('Lobster'),'lime':f2('Bangers'),'oran':f2('Shrikhand'),'ener':f2('RacingSansOne')}[kind]
    for cx in(50,150):
        if kind=='cola':
            pts=[(cx-50+i,78+10*S_(i/100*6.283)) for i in range(0,101,2)]; a.line(pts,'#fff3e0',5); a.line([(x,y+7) for x,y in pts],'#fff3e0',1.4)
        if kind in('lime','oran'):
            c=('#e9ff8a','#8fd13a') if kind=='lime' else('#ffe2a0','#ff9d1c'); a.circ(cx,88,21,'#ffffff'); a.circ(cx,88,19,c[1]); 
            for i in range(9): q=i*.698; a.poly([(cx+3*C_(q+.35),88+3*S_(q+.35)),(cx+16.5*C_(q+.08),88+16.5*S_(q+.08)),(cx+17.4*C_(q+.35),88+17.4*S_(q+.35)),(cx+16.5*C_(q+.62),88+16.5*S_(q+.62))],c[0])
            r=np.random.default_rng(3); [a.circ(cx+r.uniform(-45,45),r.uniform(8,112),r.uniform(.6,2.2),'#ffffff70') for i in range(50)]
        if kind=='ener':
            a.poly([(cx+8,8),(cx-20,66),(cx-3,66),(cx-10,112),(cx+22,48),(cx+4,48),(cx+18,8)],'#c6ff1a'); 
            for i in range(12): a.line([(cx-50+i*9,0),(cx-60+i*9,120)],'#c6ff1a22',.8)
        tilt(a,nm,cx,42 if kind!='ener' else 58,26 if kind!='oran' else 22,'#ffffff',fo,{'cola':'#5a0610','lime':'#064a22','oran':'#a83200','ener':'#0a0b12'}[kind],2,8,'#00000080',mw=84)
        a.text(cx,{'cola':64,'lime':62,'oran':62,'ener':84}[kind],{'cola':'ORIGINAL COLA','lime':'LEMON LIME SODA','oran':'ORANGE FIZZ','ener':'ENERGY DRINK'}[kind],6,'#ffffff'); a.text(cx,113,'330 ml  sparkling soft drink',4,'#ffffff',MED)
    barcode(a,91,66,18,26,5); a.text(100,98,'RECYCLE',4,'#fff',MED); a.rect(0,0,200,1.6,'#d8d8d4'); a.rect(0,118.4,200,1.6,'#d8d8d4'); return a.im
def botart(kind):
    c={'water':('#1257a8','#6fc4ef'),'tea':('#7a3a08','#e8a13a'),'cola':('#7d0a14','#c5101f')}[kind]; a=grad(200,52,[(0,c[0]),(.5,c[1]),(1,c[0])],10); nm={'water':'FJELLA','tea':'TEAVO','cola':'KOLVO'}[kind]
    for cx in(50,150):
        if kind=='water': a.poly([(cx-48,44),(cx-26,16),(cx-14,30),(cx+4,8),(cx+20,28),(cx+30,18),(cx+48,44)],'#ffffffc0'); a.poly([(cx-48,46),(cx-20,30),(cx,40),(cx+22,28),(cx+48,46)],'#1257a8')
        elif kind=='tea': [a.d.ellipse([(cx-46+i*18)*10,300,(cx-34+i*18)*10,480],fill='#3f7a1c') for i in range(6)]
        else: a.line([(cx-50+i,38+4*S_(i/100*6.283)) for i in range(0,101,2)],'#fff3e0',3)
        outline(a,cx,20,nm,15,'#ffffff',f2('Lobster') if kind!='water' else f2('Righteous'),c[0],1.3); a.text(cx,45,{'water':'natural mountain water 0.5 l','tea':'peach iced tea 0.5 l','cola':'original cola 0.5 l'}[kind],4.4,'#fff')
    a.rect(0,0,200,1.4,'#fff'); a.rect(0,50.6,200,1.4,'#fff'); return a.im
def header():
    a=grad(840,158,[(0,'#ff5a1e'),(.5,'#ff9a2a'),(1,'#ffd04a')],6); b=Art(840,158,6)
    burst(b,420,190,30,620,44,'#fff3c02e'); a.im=Image.alpha_composite(a.im,b.im); a.d=ImageDraw.Draw(a.im)
    r=np.random.default_rng(8)
    for i in range(26): x,y=r.uniform(10,830),r.uniform(8,150); star(a,x,y,r.uniform(3,7),'#fff6d8',4,.3)
    outline(a,420,72,'MUNCHWELL',62,'#fff8e6',f2('Bungee'),'#8a1030',5,shadow='#3c0720',sh=(5,5)); a.rect(230,122,380,24,'#8a1030',r=12); a.text(420,134.5,'SNACKS   *   DRINKS   *   OPEN 24 H',15,'#ffe9a8'); 
    a.im.alpha_composite(Image.fromarray(np.asarray(bagart('KRONK','SEA SALT CHIPS','#e01f26','#8a0c14','#ffd23b',2)))  .resize((560,747)).rotate(14,expand=True,resample=Image.BICUBIC).crop((0,60,700,890)),(60,60))
    c=Image.fromarray(np.asarray(canart('lime'))).crop((0,0,800,960)).resize((470,840)); g=np.asarray(c).astype(f32); sh=.45+.75*np.sin(np.linspace(.25,2.9,470))**.8; g[...,:3]=np.clip(g[...,:3]*sh[None,:,None],0,255); c=Image.fromarray(g.astype(np.uint8)).rotate(-11,expand=True,resample=Image.BICUBIC); a.im.alpha_composite(c.crop((0,40,c.width,930)),(4330,30)); return a.im
def sideart(flip=False):
    """big retro side graphic, 640 x 1450 mm"""
    a=grad(640,1450,[(0,'#12344a'),(1,'#0c2233')],2.2); cy=520
    for i,c in enumerate(('#ff5a1e','#ff8a24','#ffb52e','#ffd95c','#fff0c0')): r=300-i*44; a.circ(320,cy,r,c)
    a.rect(0,cy+20,640,1000,'#12344a')
    for i,c in enumerate(('#fff0c0','#ffd95c','#ffb52e','#ff8a24','#ff5a1e','#c5203a')): a.rect(0,cy+20+i*36,640,20-i*1.5,c)
    outline(a,320,cy-40,'MUNCH',118,'#fff8e6',f2('Bungee'),'#8a1030',9,shadow='#3c0720',sh=(8,8)); outline(a,320,cy+110,'WELL',118,'#fff8e6',f2('Bungee'),'#8a1030',9,shadow='#3c0720',sh=(8,8))
    a.im.alpha_composite(Image.fromarray(np.asarray(bagart('KRONK','SEA SALT CHIPS','#e01f26','#8a0c14','#ffd23b',2))).resize((620,826)).rotate(12,expand=True,resample=Image.BICUBIC),(60,1980)); c=Image.fromarray(np.asarray(canart('oran'))).crop((0,0,800,960)).resize((440,790)); g=np.asarray(c).astype(f32); sh=.45+.75*np.sin(np.linspace(.25,2.9,440))**.8; g[...,:3]=np.clip(g[...,:3]*sh[None,:,None],0,255); a.im.alpha_composite(Image.fromarray(g.astype(np.uint8)).rotate(-10,expand=True,resample=Image.BICUBIC),(770,2010))
    outline(a,320,1390,'GRAB A BITE!',44,'#ffd95c',f2('Bangers'),'#0c2233',2); return a.im
