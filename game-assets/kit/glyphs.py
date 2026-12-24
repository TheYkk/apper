"""glyphs.py : raised or engraved lettering from a real font, as Sculta source (text3d looks pixelated).
from glyphs import glyph, word
src,adv = glyph('R',.02,.0015)                 one letter, flat on XY, centred, rising to z=depth; and its advance width
for i,l in enumerate(word('PULL',.02,.0015)):  one source string per letter, the whole word centred on X
    out.append(f'pull{i} = {l} | rot(90,0,0) | move(x,y,z) | mat("body_paint")')      # rot(90,0,0) stands it up facing -Y
h is the capital height in metres. Needs `pip install fonttools`. Fonts are read from ~/lib/fonts/<font>.ttf"""
import os,math
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
_F={}
def _ft(font):
    if font not in _F: _F[font]=TTFont(os.path.expanduser(f'~/lib/fonts/{font}.ttf'))
    return _F[font]
def _k(ft,h): return h/(getattr(ft['OS/2'],'sCapHeight',0) or .7*ft['head'].unitsPerEm)
def _area(Q): return sum(Q[i][0]*Q[(i+1)%len(Q)][1]-Q[(i+1)%len(Q)][0]*Q[i][1] for i in range(len(Q)))/2
def _in(p,Q):
    r=False
    for i in range(len(Q)):
        (a,b),(c,d)=Q[i],Q[i-1]
        if (b>p[1])!=(d>p[1]) and p[0]<(c-a)*(p[1]-b)/(d-b)+a: r=not r
    return r
def outline(c,h,font='BarlowCondensed-Bold',st=3):
    "[(outer loop,[hole loops])...], advance width"
    ft=_ft(font); gs=ft.getGlyphSet(); cm=ft.getBestCmap()
    if ord(c) not in cm: raise ValueError(f'{font} has no glyph for {c!r}')
    g=gs[cm[ord(c)]]; k=_k(ft,h); pen=DecomposingRecordingPen(gs); g.draw(pen); C=[]; cur=[]
    for op,a in pen.value:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': cur.append(a[0])
        elif op=='qCurveTo':
            a=list(a)
            if a[-1] is None:                       # contour with only off-curve points
                a.pop(); s0=((a[-1][0]+a[0][0])/2,(a[-1][1]+a[0][1])/2); cur=[s0]; a.append(s0)
            p0=cur[-1]
            for i in range(len(a)-1):
                q=a[i]; e=a[-1] if i==len(a)-2 else ((q[0]+a[i+1][0])/2,(q[1]+a[i+1][1])/2)
                for s in range(1,st+1): t=s/st; cur.append(tuple((1-t)**2*p0[j]+2*t*(1-t)*q[j]+t*t*e[j] for j in(0,1)))
                p0=e
        elif op=='curveTo':
            p0=cur[-1]; p1,p2,p3=a
            for s in range(1,st*2+1): t=s/st/2; cur.append(tuple((1-t)**3*p0[j]+3*t*(1-t)**2*p1[j]+3*t*t*(1-t)*p2[j]+t**3*p3[j] for j in(0,1)))
        elif op in('closePath','endPath'): C.append(cur)
    adv=g.width*k; L=[]
    for P in C:
        Q=[]
        for x,y in P:
            v=(x*k-adv/2,y*k-h/2)
            if not Q or math.dist(v,Q[-1])>h*.012: Q.append(v)
        if len(Q)>1 and math.dist(Q[0],Q[-1])<h*.012: Q.pop()
        if len(Q)>2: L.append(Q)
    if not L: return [],adv
    L.sort(key=lambda Q:-abs(_area(Q))); sg=_area(L[0])>0; ccw=lambda Q:Q if _area(Q)>0 else Q[::-1]
    out=[(ccw(Q),[]) for Q in L if (_area(Q)>0)==sg]
    for H in (Q for Q in L if (_area(Q)>0)!=sg):
        for o,hs in reversed(out):                  # smallest outline that holds it
            if _in(H[0],o): hs.append(ccw(H)); break
    return out,adv
def glyph(c,h,depth,font='BarlowCondensed-Bold',st=3,dx=0.,dy=0.):
    P=lambda Q:'['+','.join('(%.6f,%.6f)'%(x+dx,y+dy) for x,y in Q)+']'; o,adv=outline(c,h,font,st)
    e=[f'extrude2d({P(a)},0,{depth:.6f}'+(', holes=['+','.join(map(P,b))+']' if b else '')+')' for a,b in o]
    return (e[0]+''.join(f' | add({x})' for x in e[1:]) if e else ''),adv
def word(t,h,depth,font='BarlowCondensed-Bold',st=3,track=0.):
    "track = extra letter spacing in metres"
    A=[outline(c,h,font,st)[1]+track for c in t]; x=-(sum(A)-track)/2; r=[]
    for c,a in zip(t,A):
        s,_=glyph(c,h,depth,font,st,dx=x+(a-track)/2); x+=a
        if s: r.append(s)
    return r
