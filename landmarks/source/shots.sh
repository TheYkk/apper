#!/bin/bash
# shots.sh "name:az:el[:zoom[:box]]" ... -> sheet.jpg
cd /home/user/lm; mkdir -p shots
/home/user/venv/bin/python - "$@" <<'P'
import sys,json,os
J=[]
for i,a in enumerate(sys.argv[1:]):
    p=a.split(':'); j=dict(glb=(f'/home/user/lm/baked/{p[0].split("@")[0]}/{p[0].replace("@","_lod")}.glb' if not os.environ.get('RAW') else f'/home/user/lm/out/models/{p[0]}.glb'),out=f'/home/user/lm/shots/s{i}.jpg',az=float(p[1]),el=float(p[2]),res=(760,570),spp=10)
    if len(p)>3 and p[3]: j['zoom']=float(p[3])
    if len(p)>4: v=list(map(float,p[4].split(','))); j['box']=[v[:3],v[3:]]
    J.append(j)
json.dump(J[::2],open('/tmp/j0.json','w'));json.dump(J[1::2],open('/tmp/j1.json','w'))
P
rm -f shots/s*.jpg
/home/user/venv/bin/python render.py /tmp/j0.json >/tmp/r0.log 2>&1 & /home/user/venv/bin/python render.py /tmp/j1.json >/tmp/r1.log 2>&1 & wait
grep -hE "Error|Traceback" /tmp/r0.log /tmp/r1.log
/home/user/venv/bin/python - $# <<'P'
import sys
from PIL import Image
n=int(sys.argv[1]);c=2 if n<=4 else 3;r=-(-n//c);S=Image.new('RGB',(760*c,570*r))
for i in range(n):
    try:S.paste(Image.open(f'/home/user/lm/shots/s{i}.jpg'),(760*(i%c),570*(i//c)))
    except Exception as e:print(e)
S.save('/home/user/lm/sheet.jpg',quality=88)
P
