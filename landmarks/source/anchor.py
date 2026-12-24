import json,struct,numpy as np
def verts(n):
    f=open(f'out/models/{n}.glb','rb'); f.read(12); l,_=struct.unpack('<II',f.read(8)); g=json.loads(f.read(l)); f.read(8); B=f.read(); V=[]
    for m in g['meshes']:
        for p in m['primitives']:
            a=g['accessors'][p['attributes']['POSITION']]; v=g['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); V.append(np.frombuffer(B,'<f4',a['count']*3,o).reshape(-1,3))
    return np.vstack(V)
if __name__=='__main__':
    for n in open('names.txt').read().split():
        v=verts(n); q=v[v[:,1]>min(4,v[:,1].max()*.2)]; lo,hi=q.min(0),q.max(0); print(n,'size x,z',round(hi[0]-lo[0],1),round(hi[2]-lo[2],1),'centre',round((lo[0]+hi[0])/2,1),round((lo[2]+hi[2])/2,1))
