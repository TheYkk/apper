import os,sys,math; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from veh_gen import *
o=''
# fuel tank: y, half width, height above spine, z centre, lower depth
T=smooth([(-.385,.050,.030,.900,.030),(-.350,.098,.062,.895,.055),(-.27,.134,.088,.885,.075),(-.17,.145,.095,.872,.080),(-.06,.136,.088,.856,.075),(.04,.108,.068,.838,.060),(.11,.072,.044,.826,.042),(.145,.040,.022,.822,.022)],18)
sec=lambda w,h,z,b,g=0:[(x,z+(q if q>0 else q/h*b)) for x,q in supere(w+g,h+g,2.35,32,nb=3.2)]
o+=lofty('tank',[(y,sec(w,h,z,b)) for y,w,h,z,b in T],'body_paint',' | cut(box(0.060,0.60,0.12,at=(0,-0.12,0.775)))')
# seam flange around the tank at its widest line
n=len(T); ring=[(w+.0015,y,z-.012) for y,w,h,z,b in T]+[(-w-.0015,y,z-.012) for y,w,h,z,b in T[::-1]]
o+=f"tank_seam = sweep(rect2d(0.007,0.004), {P2(ring+[ring[0]])}, up=(0,0,1)) | mat(\"body_paint\")\n"
# rubber knee pads
for s,nm in((1,'r'),(-1,'l')):
    g=[]
    for i in range(9):
        y=-.145+.19*i/8; q=min(T,key=lambda r:abs(r[0]-y)); w,h,z,b=lerp([tuple(r) for r in T],y); row=[]
        e=math.sqrt(max(0,1-((i-4)/4.6)**2))
        for j in range(6): 
            a=(-.62+.95*j/5)*e; c=math.cos(a)**(2/2.35); sn=math.sin(a); zz=math.copysign(abs(sn)**(2/2.35),sn); row.append((s*(w*c+.004),y,z+(zz*h if zz>0 else zz*b)))
        g.append(row if s>0 else row[::-1])
    o+=sheet('knee_'+nm,g,'rubber',.007)
# seat: y, half w, h, z, b
S=smooth([(.085,.060,.018,.838,.022),(.12,.092,.030,.842,.034),(.20,.122,.038,.838,.040),(.30,.135,.040,.832,.042),(.40,.132,.043,.838,.042),(.50,.124,.050,.850,.042),(.60,.110,.050,.858,.040),(.67,.085,.038,.862,.032),(.695,.050,.018,.862,.018)],20)
ss_=lambda w,h,z,b,g=0:[(x,z+(q if q>0 else q/h*b)) for x,q in supere(w+g,h+g,3.0,32,nb=5)]
o+=lofty('seat',[(y,ss_(w,h,z,b)) for y,w,h,z,b in S],'leather_brown')
o+=lofty('seat_pan',[(y,[(x*1.02,zz) for x,zz in supere(w,.012,6,24,cz=z-b*.95)]) for y,w,h,z,b in S[1:-1]],'black_plastic')
rg=[(w*.985,y,z-.006) for y,w,h,z,b in S]+[(-w*.985,y,z-.006) for y,w,h,z,b in S[::-1]]
o+=f"seat_piping = sweep(circle2d(0.0042,segs=6), {P2(rg+[rg[0]])}) | mat(\"vinyl_trim\")\n"
# fenders: arc around a wheel with rolled edge
def fender(nm,cy,cz,R,w,a0,a1,n,mat,drop=.030,flare=0):
    g=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n); e=1-.25*max(0,abs(2*i/n-1)-.86)/.14; row=[]
        for j in range(13):
            u=-1+2*j/12; x=w*e*math.sin(u*1.45)/math.sin(1.45); r=R-(1-math.cos(u*1.45))*drop*1.1; row.append((x,cy+r*math.cos(a),cz+r*math.sin(a)))
        g.append(row)
    s=sheet(nm,g,mat,.0028)
    for j,q in((0,'a'),(12,'b')): s+=f"{nm}_lip{q} = rod({P2([r[j] for r in g])}, 0.0034, 6) | mat(\"{mat}\")\n"
    return s
o+=fender('fender_f',-.750,.325,.362,.066,40,150,18,'body_paint')
o+=fender('fender_r',.720,.320,.372,.088,2,128,20,'body_paint')
# soft leather side bag, bulged slab
def bag(nm,cx,cy,cz,w,d,h):
    g=[(-.5,.90,.92),(-.36,1.0,1.0),(0,1.03,1.02),(.34,1.0,1.0),(.5,.86,.93)]; st=[]
    return f"{nm} = loft(["+','.join(f"({f(h*t)},{P2(supere(w*a,d*b,4.2,28))})" for t,a,b in smooth(g,10))+f"]) | move({cx},{cy},{cz}) | mat(\"leather_brown\")\n"
o+=bag('bag',-.205,.560,.590,.062,.150,.230)
# drive chain path on the left side, two arcs + straights
y1,z1,r1,y2,z2,r2=.215,.360,.040,.720,.320,.098; p=.0159; d=math.hypot(y2-y1,z2-z1); b=math.atan2(z2-z1,y2-y1); q=math.asin((r2-r1)/d); pts=[]
up=b+math.pi/2+q; lo=b-math.pi/2-q
A=lambda c,r,a:(c[0]+r*math.cos(a),c[1]+r*math.sin(a)); N=2000
path=[A((y1,z1),r1,up+(lo+2*math.pi-up)*i/N) for i in range(N+1)]; e=path[-1]; g=A((y2,z2),r2,lo); path+=[(e[0]+(g[0]-e[0])*i/N,e[1]+(g[1]-e[1])*i/N-.010*math.sin(math.pi*i/N)) for i in range(1,N)]
path+=[A((y2,z2),r2,lo+(up-lo)*i/N) for i in range(N+1)]; e=path[-1]; g=path[0]; path+=[(e[0]+(g[0]-e[0])*i/N,e[1]+(g[1]-e[1])*i/N) for i in range(1,N)]
L=[0]; [L.append(L[-1]+math.dist(a,b_)) for a,b_ in zip(path,path[1:]+path[:1])]; n=int(round(L[-1]/p/2))*2; ii=0; J=[]
for k in range(n):
    s=L[-1]*k/n
    while L[ii+1]<s: ii+=1
    J.append(path[ii])
seg=[((J[i][0]+J[(i+1)%n][0])/2,(J[i][1]+J[(i+1)%n][1])/2,math.degrees(math.atan2(J[(i+1)%n][1]-J[i][1],J[(i+1)%n][0]-J[i][0]))) for i in range(n)]
for nm,s in(('chain_a',seg[0::2]),('chain_b',seg[1::2])):
    o+=f"{nm} = inst(_{nm}, at={P2([(-.118,y,z) for y,z,a in s])}, rot={P2([(a,0,0) for y,z,a in s])}, name=\"{nm}\")\n"
open(os.path.join(D,'gen.part'),'w').write(o)
