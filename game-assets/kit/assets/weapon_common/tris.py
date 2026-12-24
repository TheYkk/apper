import json,struct,sys,os
b=open(os.path.expanduser(f'~/out/{sys.argv[1]}/base.glb'),'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); a=j['accessors']; from collections import Counter; import re; c=Counter()
for nd in j['nodes']:
    if 'mesh' in nd: c[re.sub(r'\d+$','',nd['name'])]+=sum(a[p['indices']]['count']//3 for p in j['meshes'][nd['mesh']]['primitives'])
print(sum(c.values()),c.most_common(14))
