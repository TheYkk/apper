#!/bin/bash
# clay.sh asset view... : gen + model + clay closeups
A=$1; shift; cd ~/kit/assets/$A && python3 gen.py 2>/dev/null || ~/work/venv/bin/python gen.py || exit 1
~/kit/run.sh $A model; cd ~/out/$A; ~/work/venv/bin/python ~/kit/cu.py base.glb cu.png "$@" 2>&1 | grep -iE "error" ; ~/work/venv/bin/python - <<P
import json,struct
b=open('base.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); a=j['accessors']
print('parts',len(j['nodes']),'tris',sum(a[p['indices']]['count']//3 for nd in j['nodes'] if 'mesh' in nd for p in j['meshes'][nd['mesh']]['primitives']))
P
