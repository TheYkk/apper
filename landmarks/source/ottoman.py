from kit import *
def turret(b,x,y,z,r,h,mat='limestone',n=8,dome='lead',fin=1.8,win=True):
    P=ngon(n,r,pi/n,x,y); w=math.dist(P[0],P[1])
    b.bayring(P,z,h,99,[(0,h-min(h*.45,r*3.4)-r*.7,w*.45,min(h*.45,r*3.4),'round')] if win else [],mat,arc=6,th=.3)
    b.cornice(P,z+h-.35,.35,.35,mat); b.dome(x,y,z+h,r*1.02,r*.95,dome,24,fin=fin)
def semidome(b,x,y,z,r,rz,h,mat='limestone',dome='lead',nw=9,dh=3.2,ow=1.3,oh=2.1,butt=.7,ribs=24):
    with b.at(x,y,0,rz):
        b.drum(0,0,z-dh,r,dh,nw,ow,oh,mat,a0=-pi/2,a1=pi/2,butt=butt,oz=dh-oh-.75)
        b.dome(0,0,z,r,h,dome,48,ribs,0,-pi/2,pi/2)
def portico(b,p,q,z,H,n,d,mat='limestone',col='marble_grey',kind='pointed',dome='lead',depth=None,wall=None,big=None,cd=None):
    """domed arcade from p to q; open face is local -y; bays go inward (+y)"""
    m,L=edge(p,q,z); w=L/n; D=depth or w; cd=cd or w*.14
    with b.at(m=m):
        def bay():
            b.wall(w,H*.46,cd*1.05,[(w/2,0.001,w-cd*1.1,H*.40,kind,None)],mat,back=True,arc=12)
        b.inst(bay,[T(i*w,0,H*.54) for i in range(n)])
        b.inst(lambda:b.column(H*.545,cd,'turkish',col,0,16),[T(i*w,cd*.5) for i in range(n+1)])
        b.cornice([(0,0),(L,0)],H-.45,.45,.45,mat,closed=False)
        b.box(0,0,H-.02,L,D,H+.15,'lead'); b.box(0,.1,H-.6,L,D,H-.02,mat,True)
        b.inst(lambda:(b.lathe([(w*.42,0),(w*.42,w*.1)],mat,8,smooth=0),b.dome(0,0,w*.1,w*.41,w*.3,dome,24,fin=w*.2)),[T((i+.5)*w,D/2,H+.1) for i in range(n)])
def windows3(H,rows,w=1.5,kind='pointed'):
    """tiered window ops for a bay: list of (z,w,h,kind)"""
    return [(0,)+tuple(r) for r in rows]
def hall(b,poly,z,H,pitch,rows,mat='limestone',merl=False,corn=.7,frame='marble_grey',th=.9):
    b.bayring(poly,z,H,pitch,windows3(H,rows),mat,frame=frame if b.lod==0 else None,th=th,mull=(3,5),arc=10)
    b.cornice(poly,z+H-corn,corn,corn,mat,dent=0); b.prism(poly,z+H-.05,z+H+.1,'lead')
    for zz in sorted({r[0]+r[2]+.9 for r in rows if r[0]+r[2]+1.4<H})[:3]: b.mould(poly,z+zz,[(0,0),(.2,.08),(.2,.25),(0,.33)],mat)
def bigarch(b,R,z0,z1,y,mat='limestone',rows=((7,2.0,1.4),(5,1.6,1.3)),t=2.2,rz=0):
    """tympanum wall filled with windows under a great arch, faces local -y"""
    with b.at(0,0,0,rz):
        with b.at(0,-y,0):
            H=z1-z0; out=[(R*1.05*math.cos(a),z0+H*.12+ (H*.88)*math.sin(a)) for a in np.linspace(0,pi,25)]; inn=[(R*.93*math.cos(a),z0+H*.12+(H*.80)*math.sin(a)) for a in np.linspace(0,pi,25)]
            pr=[(R*1.05,z0)]+out+[(-R*1.05,z0),(-R*.93,z0)]+inn[::-1]+[(R*.93,z0)]
            v,tt,rg=tri2d(pr)
            b.mesh(np.c_[v[:,0],np.full(len(v),-t*.4),v[:,1]],tt,mat); r=rg[0]
            b.strip([np.c_[r[:,0],np.full(len(r),yy),r[:,1]] for yy in(t,-t*.4)],mat,smooth=30,flat_uv=True)
            ops=[]; hh=(H*.84)/(len(rows)+.6); zz=.8
            for n,w,h in rows:
                lim=R*.86*math.sqrt(max(.05,1-min(.98,((zz+h)/(H*.92)))**2)); 
                k=[i for i in range(n) if abs((i-(n-1)/2)*(1.75*R*.86/n))+w/2<lim]
                ops+=[(R+(i-(n-1)/2)*(1.75*R*.86/n),zz,w,h,'round') for i in k]; zz+=h+1.0
            with b.at(-R,0,z0): 
                # clipped tympanum
                hs=[]; 
                for x,z,w,h,k in ops: 
                    a=[(x+u,z+v2) for u,v2 in arch(w,h,k,8)]; hs.append(a); q=np.array(a)
                    b.strip([np.c_[q[:,0],np.full(len(a),yy),q[:,1]] for yy in(.5,0)],mat,smooth=40,flat_uv=True); vv,t2,_=tri2d(a); b.mesh(np.c_[vv[:,0],np.full(len(vv),.4),vv[:,1]],t2,'glass')
                face=[(R*.06,0),(R*1.94,0)]+[(R+R*.94*math.cos(a),H*.12+H*.81*math.sin(a)) for a in np.linspace(0,pi,25)]
                vv,t2,_=tri2d(face,hs); b.mesh(np.c_[vv[:,0],np.zeros(len(vv)),vv[:,1]],t2,mat)
def maindome(b,z,R,h,nw,dh,mat='limestone',ribs=48,fin=4,ow=1.3,oh=None,butt=1.0,dome='lead',point=0):
    b.drum(0,0,z,R*1.0,dh,nw,ow,oh or dh*.62,mat,butt=butt); b.dome(0,0,z+dh,R*.99,h,dome,64,ribs,fin,point=point)
def gatehouse(b,x,y,w,h,d,rz,mat='limestone',ow=3,oh=6,muq=True):
    with b.at(x,y,0,rz):
        b.box(-w/2,.02,-2,w/2,d,.02,mat)
        with b.at(-w/2,0,0): b.wall(w,h,d,[(w/2,.02,ow,oh,'pointed','wood')],mat,back=True,reveal=d*.45,frame='marble',mull=None)
        P=[(-w/2,0),(w/2,0),(w/2,d),(-w/2,d)]; b.cornice(P,h-.6,.6,.6,mat); b.prism(P,h-.1,h+.08,'lead')
        b.box(-w*.36,-.18,oh+1.0,w*.36,0,oh+1.9,'marble_grey',True)
def ground(b,poly,z,mat='paving_grey',depth=3,edge_=.25):
    b.prism(poly,-depth,z,mat if False else 'limestone_grey',topmat=mat); 
def turkish_flag(b,x,y,z,H,amp=.05,L=None,n=16,fold=None):
    """Turkish flag flying to +X from its hoist (x,y,z = lower hoist corner), official proportions, wave in Y"""
    L=L or 1.5*H; f=lambda u:amp*H*np.sin(np.asarray(u)/L*2*tau*.9)*np.minimum(1,np.asarray(u)/L*3)
    U=np.linspace(0,L,n); b.strip([[(x+u,y+float(f(u)),z+h) for u in U] for h in(0,H)],'flag_red',False,60)
    A=math.acos(max(-1,min(1,((.0625**2)+.25**2-.2**2)/(2*.0625*.25)))); B=math.atan2(.25*math.sin(A),.25*math.cos(A)-.0625); k=20
    cres=[(.5+.25*math.cos(t),.5+.25*math.sin(t)) for t in np.linspace(A,tau-A,k)]+[(.5625+.2*math.cos(t),.5+.2*math.sin(t)) for t in np.linspace(tau-B,B,k)[1:-1]]
    star=[(.8208+r*math.cos(pi+i*pi/5),.5+r*math.sin(pi+i*pi/5)) for i in range(10) for r in((.125,.0478)[i%2],)]
    for P in(cres,star):
        v,t,_=tri2d([(a*H,c*H) for a,c in P]); Y=y+f(v[:,0])
        for s in(-1,1): b.mesh(np.c_[x+v[:,0],Y+s*max(.012,.006*H),z+v[:,1]],t if s<0 else t[:,::-1],'paint_white')
