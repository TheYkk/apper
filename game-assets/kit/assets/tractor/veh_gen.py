"""tiny helpers that print Sculta source for curved shapes"""
import math
f=lambda v:('%.4f'%v)
P2=lambda l:'['+','.join('('+','.join(f(c) for c in p)+')' for p in l)+']'
def lofty(name,st,mat,post=''):
    """st=[(y,[(x,z)..])] any order -> loft along Y"""
    st=sorted(st,key=lambda s:-s[0]); return f"{name} = loft([" + ','.join(f"({f(-y)},{P2(p)})" for y,p in st)+f"]) | rot(90,0,0){post} | mat(\"{mat}\")\n"
def sheet(name,g,mat,t=.003,post=''): return f"{name} = sheet(["+','.join(P2(r) for r in g)+f"], t={t}){post} | mat(\"{mat}\")\n"
def supere(w,h,n=2.6,k=28,cx=0,cz=0,flat=None,nb=None):
    """superellipse section, optional different exponent for the lower half and flat bottom"""
    o=[]
    for i in range(k):
        a=2*math.pi*i/k; c,s=math.cos(a),math.sin(a); e=n if s>=0 or nb is None else nb
        x=w*math.copysign(abs(c)**(2/e),c); z=h*math.copysign(abs(s)**(2/e),s)
        if flat is not None: z=max(z,-flat)
        o.append((cx+x,cz+z))
    return o
def lerp(tab,x):
    for (a,*u),(b,*v) in zip(tab,tab[1:]):
        if x<=b: t=(x-a)/(b-a); return [p+(q-p)*t for p,q in zip(u,v)]
    return list(tab[-1][1:])
def smooth(tab,n):
    """catmull-rom resample of (key, values...) rows"""
    r=[]; m=len(tab)
    for i in range(n+1):
        u=i/n*(m-1); k=min(int(u),m-2); t=u-k; p0,p1,p2,p3=tab[max(k-1,0)],tab[k],tab[k+1],tab[min(k+2,m-1)]
        r.append([.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3) for a,b,c,d in zip(p0,p1,p2,p3)])
    return r
