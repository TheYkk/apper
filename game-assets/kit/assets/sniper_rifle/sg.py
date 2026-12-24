"""sg.py: tiny writer for Sculta source from Python (splines and lofts are computed here, booleans in Sculta). mm, Z up, front = -Y"""
import math,sys,os
import numpy as np
L=['units("mm")',
'def exz(p, y0, y1) = extrude2d(p, -y1, -y0) | rot(90,0,0)',
'def exzb(p, y0, y1, w, s=2) = extrude2d(p, -y1, -y0) | bevel(top_rim, w, segs=s) | bevel(bottom_rim, w, segs=s) | rot(90,0,0)',
'def exzf(p, y0, y1, w, s=2) = extrude2d(p, -y1, -y0) | bevel(top_rim, w, segs=s) | rot(90,0,0)',
'def exzk(p, y0, y1, w, s=2) = extrude2d(p, -y1, -y0) | bevel(bottom_rim, w, segs=s) | rot(90,0,0)',
'def exx(p, x0, x1) = extrude2d(p, x0, x1) | rot(90,0,0) | rot(0,0,90)',
'def exxb(p, x0, x1, w, s=2) = extrude2d(p, x0, x1) | bevel(top_rim, w, segs=s) | bevel(bottom_rim, w, segs=s) | rot(90,0,0) | rot(0,0,90)',
'def rbox(w, d, h, r, x, y, z, s=2) = box(w, d, h) | bevel(all, r, segs=s) | move(x, y, z)',
'def cx(r, x0, x1, y, z, s=32) = cyl(r, x1-x0, segs=s, axis="x", at=((x0+x1)/2, y, z))',
'def cy(r, y0, y1, x, z, s=24) = cyl(r, y1-y0, segs=s, axis="y", at=(x, (y0+y1)/2, z))']
def f(v): return ('%.4f'%v).rstrip('0').rstrip('.') if not isinstance(v,str) else v
def pts(p): return '['+','.join('('+','.join(f(float(c)) for c in q)+')' for q in p)+']'
METAL=set()
def part(name,expr,mat=None): L.append(f'{name} = {expr}'+(f' | mat("{mat}"'+(', metallic=1' if mat in METAL else '')+')' if mat else ''))
def raw(s): L.append(s)
def inst(proto,name,at,rot=None): L.append(f'inst({proto}, at={pts(at)}'+(f', rot={pts(rot)}' if rot else '')+f', name="{name}")')
def spl(p,n=24,closed=False):
    "Catmull-Rom (centripetal) through points, any dimension"
    p=np.asarray(p,float); P=np.vstack([p[-1],p,p[:2]]) if closed else np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); out=[]; m=len(P)-3; k=max(1,round(n/m))
    for i in range(m):
        a,b,c,d=P[i:i+4]; t0=0;t1=t0+max(np.linalg.norm(b-a),1e-9)**.5;t2=t1+max(np.linalg.norm(c-b),1e-9)**.5;t3=t2+max(np.linalg.norm(d-c),1e-9)**.5
        for t in np.linspace(t1,t2,k,endpoint=False):
            A=(t1-t)/(t1-t0)*a+(t-t0)/(t1-t0)*b;B=(t2-t)/(t2-t1)*b+(t-t1)/(t2-t1)*c;C=(t3-t)/(t3-t2)*c+(t-t2)/(t3-t2)*d
            D=(t2-t)/(t2-t0)*A+(t-t0)/(t2-t0)*B;E=(t3-t)/(t3-t1)*B+(t-t1)/(t3-t1)*C; out.append((t2-t)/(t2-t1)*D+(t-t1)/(t2-t1)*E)
    if not closed: out.append(p[-1])
    return np.array(out)
def itp(z,tab): t=np.array(tab,float); return [float(np.interp(z,t[:,0],t[:,i])) for i in range(1,t.shape[1])]
def sitp(z,tab,n=200):
    "smooth interpolation of a table over its first column"
    from scipy.interpolate import PchipInterpolator as Q
    t=np.array(tab,float); return [float(Q(t[:,0],t[:,i])(z)) for i in range(1,t.shape[1])]
def sel(cx,cy,a,b,n=24,e=2.4): return [(cx+a*math.copysign(abs(math.cos(t))**(2/e),math.cos(t)),cy+b*math.copysign(abs(math.sin(t))**(2/e),math.sin(t))) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
def ring(n,r,ph=0): return [(r*math.cos(2*math.pi*i/n+ph),r*math.sin(2*math.pi*i/n+ph)) for i in range(n)]
def out(path): open(path,'w').write('\n'.join(L)+'\n')
