"""small additions to street_common/gencommon.py"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/kit/assets/street_common'))
from gencommon import *
def P2(P): return '['+','.join('(%.5f,%.5f)'%tuple(p) for p in P)+']'
def loops(name,L,mat,post='',metal=0): W(f'{name} = loft(['+','.join(f'({z:.5f},{P2(p)})' for z,p in L)+f']){post} | mat("{mat}"{", metallic=1" if metal else ""})')
def sheet(name,G,mat,t=.001,post=''): W(f'{name} = sheet(['+','.join(L3(r) for r in G)+f'],t={t}){post} | mat("{mat}")')
def rrect(hx,hy,r,k=4):
    "rounded rectangle loop, ccw"
    o=[]
    for cx,cy,a0 in((hx-r,hy-r,0),(-hx+r,hy-r,90),(-hx+r,-hy+r,180),(hx-r,-hy+r,270)):
        for i in range(k+1): a=math.radians(a0+90*i/k); o.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return o
def box(name,s,at,mat,bev=.002,segs=1,rot=None,metal=0,post=''):
    W(f'{name} = box({s[0]:.5f},{s[1]:.5f},{s[2]:.5f})'+(f' | bevel(all,{bev},segs={segs})' if bev else '')+(f' | rot({rot[0]},{rot[1]},{rot[2]})' if rot else '')+f' | move({at[0]:.5f},{at[1]:.5f},{at[2]:.5f}){post} | mat("{mat}"{", metallic=1" if metal else ""})')
def flush(a): save(os.path.expanduser(f'~/kit/assets/{a}/{a}.sculta'))

from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
_F={}
def glyph(c,h,depth,font='BarlowCondensed-Bold',st=3):
    "sculta source of one raised letter from a real font, centred, cap height h; and its advance width"
    if font not in _F: _F[font]=TTFont(os.path.expanduser(f'~/lib/fonts/{font}.ttf'))
    ft=_F[font]; gs=ft.getGlyphSet(); g=ft.getBestCmap()[ord(c)]; k=h/ft['OS/2'].sCapHeight; pen=DecomposingRecordingPen(gs); gs[g].draw(pen); C=[]; cur=[]
    for op,a in pen.value:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': cur.append(a[0])
        elif op=='qCurveTo':
            a=list(a); p0=cur[-1]
            for i in range(len(a)-1):
                q=a[i]; e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2)
                for s in range(1,st+1): t=s/st; cur.append(tuple((1-t)**2*p0[j]+2*t*(1-t)*q[j]+t*t*e[j] for j in(0,1)))
                p0=e
        elif op in('closePath','endPath'): C.append(cur)
    adv=gs[g].width*k; o=[]
    for P in C:
        Q=[]
        for x,y in P:
            v=(x*k-adv/2,y*k-h/2)
            if not Q or math.dist(v,Q[-1])>h*.012: Q.append(v)
        if math.dist(Q[0],Q[-1])<h*.012: Q.pop()
        o.append(Q)
    ar=lambda Q:sum(Q[i][0]*Q[(i+1)%len(Q)][1]-Q[(i+1)%len(Q)][0]*Q[i][1] for i in range(len(Q)))/2
    o.sort(key=lambda Q:-abs(ar(Q))); sg=ar(o[0])>0; outer=[Q for Q in o if (ar(Q)>0)==sg]; hol=[Q for Q in o if (ar(Q)>0)!=sg]; ccw=lambda Q:Q if ar(Q)>0 else Q[::-1]
    s=f'extrude2d({P2(ccw(outer[0]))},0,{depth}'+(', holes=['+','.join(P2(ccw(Q)) for Q in hol)+']' if hol else '')+')'
    for Q in outer[1:]: s+=f' | add(extrude2d({P2(ccw(Q))},0,{depth}))'
    return s,adv
