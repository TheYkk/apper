import sys,numpy as np,collections; import designs,core
from multiprocessing import Pool
def chk(i):
    n,f=designs.ALL[i]; core.LOD=0; g=core.Mesh(); f(g); g.finalize(); T=[];M=[];N=[]
    for m,pp in g.b.items():
        if core.MATS[m]['alpha'] or m in('grass','tea','turf','bark'): continue
        for x in pp:
            t=x[0][x[3]]; T.append(t); M+=[m]*len(t)
    T=np.concatenate(T); M=np.array(M); nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); a=np.linalg.norm(nn,axis=1)/2; k=a>.002; T,M,nn,a=T[k],M[k],nn[k],a[k]; nn/=2*a[:,None]; d=(nn*T[:,0]).sum(1); R=np.random.default_rng(1); area=a.sum(); S=60000; idx=R.choice(len(T),S,p=a/area); r1=np.sqrt(R.random(S)); r2=R.random(S); P=(1-r1)[:,None]*T[idx,0]+(r1*(1-r2))[:,None]*T[idx,1]+(r1*r2)[:,None]*T[idx,2]
    G=collections.defaultdict(list)
    for j in range(len(T)): G[(*np.round(nn[j],2)+0.,int(np.floor(d[j]/.01)))].append(j)
    H=collections.Counter(); ex={}
    B=collections.defaultdict(list)
    for s in range(S): B[idx[s]].append(s)
    for t,ss in B.items():
        key=tuple(np.round(nn[t],2)+0.); q=int(np.floor(d[t]/.01)); c=[j for e in(-1,0,1) for j in G.get((*key,q+e),[]) if j!=t and abs(d[j]-d[t])<.0015]
        if not c: continue
        c=np.array(c); p=P[ss]; ax=np.argmax(np.abs(nn[t])); o=[k for k in range(3) if k!=ax]; A=T[c][:,:,o]; e1=A[:,1]-A[:,0]; e2=A[:,2]-A[:,0]; D=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]; v=p[:,None,:][:,:,o]-A[None,:,0]; u=(v[...,0]*e2[:,1]-v[...,1]*e2[:,0])/D; w=(e1[:,0]*v[...,1]-e1[:,1]*v[...,0])/D; hit=(u>1e-3)&(w>1e-3)&(u+w<.999)
        for a_,b_ in zip(*np.nonzero(hit)): k=tuple(sorted((M[t],M[c[b_]]))); H[k]+=1; ex.setdefault(k,(np.round(p[a_],2).tolist(),key))
    return n,[(k,round(v*area/S/2,2),ex[k]) for k,v in H.most_common(9)]
if __name__=='__main__':
    with Pool(4) as p:
        for n,r in p.imap(chk,range(10)): print(n); [print('   ',*x) for x in r if x[1]>.08]
