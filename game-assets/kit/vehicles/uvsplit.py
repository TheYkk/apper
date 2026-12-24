"""Split star shaped / ring shaped UV islands into compact rectangular charts and square them up. Pure numpy."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def _cc(n,ek,ef):
    o=np.argsort(ek,kind='stable'); k=ek[o]; f=ef[o]; s=np.flatnonzero(k[1:]==k[:-1]); a,b=f[s],f[s+1]
    return coo_matrix((np.ones(len(a)),(a,b)),shape=(n,n)),a,b
ANG=np.radians(np.arange(0,90,3)); CS=np.stack([np.cos(ANG),np.sin(ANG)])
def _box(p):
    if len(p)>400: p=np.concatenate([p[np.argpartition(p@d,[0,-1])[[0,-1]]] for d in np.stack([np.cos(ANG*2),np.sin(ANG*2)],1)])
    X=p@CS; Y=p@np.stack([-CS[1],CS[0]]); w=X.max(0)-X.min(0); h=Y.max(0)-Y.min(0); i=np.argmin(w*h+1e-12*(w+h)); return i,w[i],h[i]
def split(uvs,ls,lt,lv,N,A,eff_min=.55,tiny=2e-5,log=print):
    nf=len(ls); nl=len(uvs); lf=np.repeat(np.arange(nf),lt); key=np.unique(np.concatenate([lv[:,None].astype(np.int64),np.round(uvs*2e5).astype(np.int64)],1),axis=0,return_inverse=True)[1].ravel()
    nx=np.arange(nl)+1; e=ls+lt-1; nx[e]=ls; a=np.minimum(key,key[nx]); b=np.maximum(key,key[nx]); ek=a.astype(np.int64)*(key.max()+1)+b
    G,ea,eb=_cc(nf,ek,lf); _,isl=connected_components(G,directed=False)
    cr=uvs[:,0]*uvs[nx,1]-uvs[nx,0]*uvs[:,1]; ua=np.abs(np.bincount(lf,cr,nf))/2
    fc=np.stack([np.bincount(lf,uvs[:,c],nf)/lt for c in(0,1)],1); tot=ua.sum(); G=G.tocsr(); G=G+G.T; out=np.zeros(nf,int); nout=0; done=[]
    o=np.argsort(isl,kind='stable'); st=np.flatnonzero(np.r_[True,np.diff(isl[o])>0]); groups=np.split(o,st[1:])
    lo_of=lambda fs:np.concatenate([np.arange(ls[f],ls[f]+lt[f]) for f in fs]) if len(fs)<50000 else np.flatnonzero(np.isin(lf,fs))
    stack=[(g,0) for g in groups]; charts=[]
    while stack:
        fs,d=stack.pop(); L=lo_of(fs); p=uvs[L]; i,w,h=_box(p); area=ua[fs].sum(); eff=area/max(w*h,1e-20)
        if len(fs)<2 or area<tiny*tot and d>0 or eff>=eff_min or d>7 or (area<tiny*tot and eff>.2): charts.append((fs,L,i)); continue
        sub=G[fs][:,fs]
        if d==0:                       # chart by normal cone around the largest faces
            lab=np.full(len(fs),-1); n=N[fs]; ar=A[fs]; k=0
            for q in np.argsort(-ar):
                if lab[q]>=0: continue
                ok=(lab<0)&(n@n[q]>.62); m=np.flatnonzero(ok); c=connected_components(sub[m][:,m],directed=False)[1]; c=c[np.searchsorted(m,q)]==c; lab[m[c]]=k; k+=1
                if k>400: lab[lab<0]=k; break
            # keep tubes whole: many equal charts that already form a strip are left to the bisect step
            if k>1:
                big=np.bincount(lab,ar); 
                for r in np.argsort(big):      # merge slivers into neighbour
                    if big[r]<.012*ar.sum() and big[r]>0:
                        m=lab==r; nb=np.unique(lab[np.unique(sub[np.flatnonzero(m)].indices)]); nb=nb[nb!=r]
                        if len(nb): t=nb[np.argmax(big[nb])]; lab[m]=t; big[t]+=big[r]; big[r]=0
        else: lab=None
        if lab is None or lab.max()<1 or len(np.unique(lab))<2:
            c=fc[fs]; c=c-np.average(c,axis=0,weights=ua[fs]+1e-15); u,s_,v=np.linalg.svd(c*np.sqrt(ua[fs]+1e-15)[:,None],full_matrices=False); x=c@v[0]; lab=(x>np.median(np.repeat(x,1))).astype(int)
            if lab.min()==lab.max(): charts.append((fs,L,i)); continue
        for r in np.unique(lab):
            m=np.flatnonzero(lab==r); cc=connected_components(sub[m][:,m],directed=False)[1]
            for j in range(cc.max()+1): stack.append((fs[m[cc==j]],d+1))
    # square up and lay out on shelves so nothing overlaps
    U=uvs.copy(); x=y=rowh=0.; W=np.sqrt(tot)*2.5; g=np.sqrt(tot)*1e-3
    for fs,L,i in charts:
        c,s=CS[:,i]; q=uvs[L]@np.array([[c,-s],[s,c]]); q-=q.min(0); w,h=q.max(0)
        if x+w>W: x=0; y+=rowh+g; rowh=0
        U[L]=q+(x,y); x+=w+g; rowh=max(rowh,h)
    log('islands',len(groups),'->',len(charts)); return U
