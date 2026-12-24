"""tris.py <asset>: heaviest parts of base.glb"""
import json,struct,sys,os,re,collections
b=open(os.path.expanduser(f'~/out/{sys.argv[1]}/base.glb'),'rb').read(); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); T=collections.Counter()
for o in g['nodes']:
    if 'mesh' in o:
        for p in g['meshes'][o['mesh']]['primitives']: T[re.sub(r'[\d_.]+$','',o.get('name','?'))]+=g['accessors'][p['indices']]['count']//3
print(sum(T.values()),T.most_common(16))
