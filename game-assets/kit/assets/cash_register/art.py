"""engraved and embossed ornament for the brass register: rinceau scrolls, candelabra panels, borders (returned as RGBA with height in alpha)"""
import sys,os; sys.path.insert(0,os.path.expanduser("~/kit"))
from propkit import *
from propkit import _fbm
C_=math.cos; S_=math.sin
class Orn:
    """draws white strokes in mm, then turns them into rounded relief"""
    def __init__(s,w,h,ppm=14): s.k=ppm; s.w=w; s.h=h; s.im=Image.new('L',(int(w*ppm),int(h*ppm)),0); s.d=ImageDraw.Draw(s.im); s.lv=[]
    def dot(s,x,y,r): k=s.k; s.d.ellipse([(x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k],fill=255)
    def cut(s,x,y,r): k=s.k; s.d.ellipse([(x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k],fill=0)
    def stroke(s,P,w0,w1):
        n=len(P)
        for i,(x,y) in enumerate(P): s.dot(x,y,(w0+(w1-w0)*i/max(n-1,1))/2)
    def leaf(s,x,y,a,L,W,bend=.4):
        a_=[];b_=[]
        for i in range(17): t=i/16; q=a+bend*t; px=x+L*t*C_(a+bend*t*.6); py=y+L*t*S_(a+bend*t*.6); w=W*.5*S_(math.pi*t**.75)*(1+.18*S_(t*18)); a_.append(((px-w*S_(q))*s.k,(py+w*C_(q))*s.k)); b_.append(((px+w*S_(q))*s.k,(py-w*C_(q))*s.k))
        s.d.polygon(a_+b_[::-1],fill=255); s.lv.append((x,y,a,L,bend))
    def veins(s):
        for x,y,a,L,b in s.lv: s.d.line([((x+L*t*C_(a+b*t*.6))*s.k,(y+L*t*S_(a+b*t*.6))*s.k) for t in np.linspace(.12,.85,9)],fill=0,width=max(2,int(L*.045*s.k)))
    def spiral(s,cx,cy,r,a0,dr,turns=1.55,w=None,leaves=6,ros=True):
        w=w or r*.17; P=[]; n=int(120*turns)
        for i in range(n): t=i/(n-1); q=a0+dr*2*math.pi*turns*t; R=r*(1-.80*t**.85); P.append((cx+R*C_(q),cy+R*S_(q)))
        s.stroke(P,w,w*.55)
        for j in range(leaves): t=.03+.60*j/leaves; q=a0+dr*2*math.pi*turns*t; R=r*(1-.80*t**.85); s.leaf(cx+R*C_(q),cy+R*S_(q),q+dr*(1.0),r*(.52-.35*t),r*(.27-.12*t),dr*1.1); s.leaf(cx+R*C_(q+.2*dr),cy+R*S_(q+.2*dr),q+dr*2.35,r*(.34-.2*t),r*(.17-.08*t),dr*.9)
        if ros:
            for j in range(6): s.leaf(cx,cy,j*1.0472+a0,r*.25,r*.15,.2)
            s.cut(cx,cy,r*.075); s.dot(cx,cy,r*.055)
    def out(s,rnd=.9,veins=True,soft=.05):
        if veins: s.veins()
        a=np.asarray(s.im)>127; d=ndi.distance_transform_edt(a)/s.k; h=np.sqrt(np.clip(1-(1-np.clip(d/rnd,0,1))**2,0,1)); h=ndi.gaussian_filter(h,soft*s.k); g=np.zeros(a.shape+(4,),np.uint8); g[...,:3]=255; g[...,3]=(np.clip(h,0,1)*255).astype(np.uint8); return Image.fromarray(g)
def rinceau(w,h,mirror=True,rnd=.9,ppm=14,pad=.1,gap=0.):
    """running scroll band, mirrored about the middle, optional empty gap in the centre"""
    o=Orn(w,h,ppm); W=w/2-gap/2 if mirror else w; r=h*(.5-pad); n=max(1,int(round(W/(r*2.05)))); st=W/n; x0=w/2+gap/2 if mirror else 0; pts=[]
    for i in range(n):
        cx=x0+(i+.5)*st; up=1 if i%2==0 else -1; o.spiral(cx,h/2,min(r*.86,st*.47),math.pi if up>0 else math.pi,up,1.55); 
        o.leaf(x0+(i+1)*st,h/2+up*r*.55,-up*.9,r*.62,r*.26,up*.8); o.leaf(x0+(i+1)*st,h/2-up*r*.72,up*2.2,r*.5,r*.22,-up*.7)
    for i in range(int(W*3)): t=i/(W*3); x=x0+t*W; o.dot(x,h/2+S_(t*n*math.pi)*r*.93,h*.022)
    if mirror: a=np.asarray(o.im).copy(); m=a.shape[1]//2; a[:,:m]=a[:,::-1][:,:m]; o.im=Image.fromarray(a); o.d=ImageDraw.Draw(o.im); o.lv+=[(w-x,y,math.pi-q,L,-b) for x,y,q,L,b in o.lv]
    return o.out(rnd)
def candelabra(w,h,rnd=1.1,ppm=12,rows=((.80,.21),(.52,.16),(.27,.12))):
    """symmetrical tree of paired scrolls for tall panels"""
    o=Orn(w,h,ppm); c=w/2
    for i in range(int(h*3)): t=i/(h*3); o.dot(c,h*(.06+.88*t),h*(.014+.008*S_(t*22)))
    for fy,fr in rows:
        r=min(w*.235,h*fr); y=h*fy
        o.spiral(c+r*1.08,y,r*.94,math.pi*.98,-1,1.6); o.spiral(c+r*2.02 if c+r*2.9<w else c+r*1.9,y-r*1.18,r*.42,math.pi*.5,-1,1.3,leaves=4); o.leaf(c+r*.05,y-r*.5,-.9,r*1.0,r*.34,.5); o.leaf(c+r*1.9,y+r*.45,.25,r*.8,r*.3,-.9)
    a=np.asarray(o.im).copy(); m=a.shape[1]//2; a[:,:m]=a[:,::-1][:,:m]; o.im=Image.fromarray(a); o.d=ImageDraw.Draw(o.im); o.lv+=[(w-x,y,math.pi-q,L,-b) for x,y,q,L,b in o.lv]
    for j in range(7): q=-math.pi/2+(j-3)*.42; o.leaf(c,h*.115,q,h*.105*(1-.09*abs(j-3)),h*.034,0)
    o.dot(c,h*.125,h*.022); [o.dot(c,h*(.90+.028*k),h*(.017-.003*k)) for k in range(3)]; return o.out(rnd)
def eggdart(w,h,rnd=.7,ppm=16):
    o=Orn(w,h,ppm); n=int(w/(h*.95)); s=w/n
    for i in range(n): x=(i+.5)*s; o.d.ellipse([(x-s*.30)*ppm,h*.12*ppm,(x+s*.30)*ppm,h*.80*ppm],fill=255); o.leaf(i*s,h*.10,math.pi/2,h*.74,s*.22,0)
    o.d.rectangle([0,h*.88*ppm,w*ppm,h*.98*ppm],fill=255); return o.out(rnd,False)
if __name__=='__main__':
    W=Image.new('L',(1800,900),40); y=0
    for im in(rinceau(360,50,gap=184),rinceau(332,40),eggdart(360,14)): m=im.getchannel('A'); m.thumbnail((1200,400)); W.paste(m,(0,y)); y+=m.height+10
    m=candelabra(215,215).getchannel('A'); m.thumbnail((560,560)); W.paste(m,(1220,0)); W.save('/tmp/orn.png')
