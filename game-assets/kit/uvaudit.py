"""uvaudit.py a.glb [b.glb ...] : doubly covered UV area of finished GLBs, with the place on the model (Z up metres, front -Y).
ov% = share of used texels claimed twice; cm2 = model surface that shows another spot's texture."""
import sys,json,struct,os,numpy as np
from numba import njit
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
S=4096
@njit(cache=True)
def rast(uv,own,cnt,hit,pas):
    e=2e-3
    for t in range(uv.shape[0]):
        ax,ay,bx,by,cx,cy=uv[t,0,0],uv[t,0,1],uv[t,1,0],uv[t,1,1],uv[t,2,0],uv[t,2,1]; d=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
        if abs(d)<1e-9: continue
        x0=max(int(np.floor(min(ax,bx,cx))),0);x1=min(int(np.ceil(max(ax,bx,cx))),S);y0=max(int(np.floor(min(ay,by,cy))),0);y1=min(int(np.ceil(max(ay,by,cy))),S)
        for y in range(y0,y1):
            for x in range(x0,x1):
                X=x+.5;Y=y+.5; u=((X-ax)*(cy-ay)-(cx-ax)*(Y-ay))/d; v=((bx-ax)*(Y-ay)-(X-ax)*(by-ay))/d
                if u>e and v>e and u+v<1-e:
                    if pas==0: 
                        if cnt[y,x]<255: cnt[y,x]+=1
                    elif cnt[y,x]>1: hit[t]+=1
def load(p):
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; T={5126:'f4',5125:'u4',5123:'u2',5121:'u1'}; K={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; assert 'byteStride' not in v or v['byteStride']==K[a['type']]*np.dtype(T[a['componentType']]).itemsize
        return np.frombuffer(B,T[a['componentType']],a['count']*K[a['type']],v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,K[a['type']])
    for m in j['meshes']:
        for q in m['primitives']:
            if 'TEXCOORD_0' not in q['attributes']: print('  no uv',m['name']); continue
            i=acc(q['indices']).ravel().astype(int) if 'indices' in q else None; P=acc(q['attributes']['POSITION']).astype(np.float64); U=acc(q['attributes']['TEXCOORD_0']).astype(np.float64)
            i=np.arange(len(P)) if i is None else i; yield m['name'],P[i].reshape(-1,3,3),U[i].reshape(-1,3,2)
if __name__=='__main__':
  for p in sys.argv[1:]:
    print('##',os.path.basename(p)[3:-4])
    for name,P,U in load(p):
        uv=U*S; cnt=np.zeros((S,S),np.uint8); hit=np.zeros(len(uv)); rast(uv,0,cnt,hit,0); rast(uv,0,cnt,hit,1)
        used=(cnt>0).sum(); ov=(cnt>1).sum(); E=uv[:,1]-uv[:,0]; F=uv[:,2]-uv[:,0]; a2=np.abs(E[:,0]*F[:,1]-E[:,1]*F[:,0])/2; a3=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1)/2
        cm=np.minimum(hit/np.maximum(a2,1e-9),1)*a3*1e4; out=((U<-1e-4)|(U>1.0001)).any()
        k=np.unique(np.concatenate([(U.reshape(-1,2)*1e6).round(),(P.reshape(-1,3)*1e5).round()],1).astype(np.int64),axis=0,return_inverse=True)[1].ravel().reshape(-1,3); r=np.r_[k[:,0],k[:,1]];c=np.r_[k[:,1],k[:,2]]; n=k.max()+1; lab=connected_components(coo_matrix((np.ones(len(r)),(r,c)),shape=(n,n)))[1][k[:,0]]
        s=np.bincount(lab,cm); A=np.bincount(lab,a3)*1e4; w=[i for i in np.argsort(-s)[:5] if s[i]>max(.02*0+.05,0)]
        print(f"  {name}: ov {100*ov/used:.3f}%  {cm.sum():.1f} of {a3.sum()*1e4:.0f} cm2{'  UV OUTSIDE 0-1' if out else ''}")
        for i in w:
            q=P[lab==i].reshape(-1,3)[:,[0,2,1]]*[1,-1,1]; print(f"     {s[i]:.2f} of {A[i]:.1f} cm2 at {(q.max(0)+q.min(0)).round(3)/2} size {np.ptp(q,axis=0).round(3)}")
