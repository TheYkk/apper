import sys,numpy as np,collections
from build import registry; from kit import B
from shapely import STRtree,polygons
import shapely
def check(name):
    b=B(0); registry()[name][1](b); b.unfight(); P=np.concatenate([p[0] for p in b.parts]); mt=[p[3] for p in b.parts]; M=np.repeat(np.arange(len(mt)),[len(p[0]) for p in b.parts])
    ids={m:i for i,m in enumerate(sorted(set(mt)))}; MI=np.array([ids[m] for m in mt])[M]
    n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); a=np.linalg.norm(n,axis=1)/2; k=a>.15; P,n,a,MI=P[k],n[k],a[k],MI[k]; n/=2*a[:,None]
    d=np.einsum('ij,ij->i',n,P[:,0]); out=collections.Counter(); where={}
    key=np.c_[np.round(n*200),np.round(d*150)].astype(np.int64); _,inv,c=np.unique(key,axis=0,return_inverse=True,return_counts=True); inv=inv.ravel(); o=np.argsort(inv,kind='stable'); s=np.r_[0,np.cumsum(c)]; nm=sorted(ids)
    for g in np.flatnonzero(c>1):
        ix=o[s[g]:s[g+1]]
        if len(set(MI[ix]))<2: continue
        N=n[ix[0]]; t=np.cross(N,[0,0,1.] if abs(N[2])<.9 else [1.,0,0]); t/=np.linalg.norm(t); u=np.cross(N,t); Q=np.stack([P[ix]@t,P[ix]@u],2); pg=polygons(Q); tr=STRtree(pg); A,Bq=tr.query(pg,predicate='intersects'); q=(A<Bq)&(MI[ix][A]!=MI[ix][Bq]); A,Bq=A[q],Bq[q]
        if not len(A): continue
        ar=shapely.area(shapely.intersection(pg[A],pg[Bq]))
        for i,j,r in zip(A,Bq,ar):
            if r>.1: kk=tuple(sorted((nm[MI[ix[i]]],nm[MI[ix[j]]]))); out[kk]+=r; where.setdefault(kk,P[ix[i]].mean(0).round(1).tolist())
    return name,[(k,round(v,1),where[k]) for k,v in out.most_common(8) if v>.5]
if __name__=='__main__':
    import multiprocessing as mp; R=registry(); names=sys.argv[1:] or list(R)
    with mp.Pool(4) as p:
        for n,r in p.imap_unordered(check,names):
            if r: print(n); [print('   ',*x) for x in r]
