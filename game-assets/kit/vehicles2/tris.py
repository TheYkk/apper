"""tris.py asset: heaviest parts of base.glb (no Blender needed)"""
import sys,json,struct,os,collections
b=open(os.path.expanduser(f'~/out/{sys.argv[1]}/base.glb'),'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); C=collections.Counter()
for o in j['nodes']:
    if 'mesh' in o: C[o['name'].rsplit('_',1)[0] if o['name'].rsplit('_',1)[-1].isdigit() else o['name']]+=sum(j['accessors'][p['indices']]['count']//3 for p in j['meshes'][o['mesh']]['primitives'])
print(sum(C.values()),' '.join(f'{k}:{v}' for k,v in C.most_common(int(sys.argv[2]) if len(sys.argv)>2 else 30)))
