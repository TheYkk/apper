# audit.py <file.glb>: UV overlap between meshes sharing a material, plus node pivots and parents
import sys,os,json,struct,numpy as np
sys.path.insert(0,os.path.expanduser('~/kit')); import uvaudit as U
p=sys.argv[1]; b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n])
it=U.load(p); by={}
for m in j['meshes']:
    for q in m['primitives']:
        name,P,uv=next(it); by.setdefault(j['materials'][q['material']]['name'],[]).append(uv)
for k,v in by.items():
    uv=np.concatenate(v)*U.S; cnt=np.zeros((U.S,U.S),np.uint8); hit=np.zeros(len(uv)); U.rast(uv,0,cnt,hit,0)
    print(f'{k}: {len(v)} meshes, overlap {100*(cnt>1).sum()/max((cnt>0).sum(),1):.3f}%, fill {(cnt>0).mean():.2f}')
par={c:i for i,x in enumerate(j['nodes']) for c in x.get('children',[])}
for i,x in enumerate(j['nodes']): print(' ',x['name'],'pivot',[round(a,4) for a in x.get('translation',[0,0,0])],'parent',j['nodes'][par[i]]['name'] if i in par else '-')
