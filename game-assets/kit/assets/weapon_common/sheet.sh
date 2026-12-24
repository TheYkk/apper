#!/bin/bash
# sheet.sh asset "hero view" view2 view3 view4 -> ~/out/asset/s.jpg
A=$1; H=$2; shift 2; cd ~/kit; ASP=.52 OUT=a ./ws.sh $A 1500 10 $H & OUT=b ./ws.sh $A 1000 12 "$@" & wait; cd ~/out/$A; ~/work/venv/bin/python - $# <<'P'
from PIL import Image; import sys
n=int(sys.argv[1]); s=Image.new('RGB',(2000,750*((n+2)//2))); s.paste(Image.open('a_0.png').convert('RGB').resize((1000,520)),(0,0))
for i in range(n): s.paste(Image.open(f'b_{i}.png').convert('RGB'),((i+1)%2*1000,(i+1)//2*750))
s.save('s.jpg',quality=88)
P
