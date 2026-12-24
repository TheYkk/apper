import sys,json,struct,collections
b=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); c=collections.Counter()
for nd in g['nodes']:
    if 'mesh' in nd: c[nd.get('name','?').split('.')[0].rstrip('0123456789').rstrip('_')]+=sum(g['accessors'][p['indices']]['count']//3 for p in g['meshes'][nd['mesh']]['primitives'])
print(sum(c.values()),c.most_common(int(sys.argv[2])))
